# Lexmount/WebExtract-RDM-Qwen4-35B-A3B

## Resumen

WebExtract-RDM es un modelo y framework de inferencia de pesos abiertos bajo licencia Apache-2.0, desarrollado por Lexmount, especializado en extraccion estructurada de informacion web con restricciones de esquema (schema-constrained structured web information extraction). Se construye como un fine-tune del modelo base Qwen/Qwen4-35B-A3B, una arquitectura hibrida Mixture-of-Experts de 35B parametros totales y 3B activos por token con Gated-DeltaNet mas atencion.

El modelo implementa un diseno de doble sistema (System-1 y System-2) dentro de un mismo motor vLLM. El System-1 es una cabeza de decision calibrada de 1 token que selecciona nodos DOM verbatim y decide si la consulta puede resolverse sin generacion autoregresiva; el System-2 es una generacion Guided-JSON sobre los bloques previamente enfocados por el RDM. Adicionalmente, un enrutador dinamico `p_span` estima la probabilidad de que la consulta requiera sintesis de sub-span dentro de prosa o normalizacion de formato, delegando en System-2 solo cuando es necesario.

Su relevancia actual radica en que la generacion directa sobre HTML crudo consume muchos tokens y produce parafraseo de valores y alucinacion de enlaces o esquemas; WebExtract-RDM descompone la extraccion en tres etapas auditables (representacion determinista de 4 canales HTML/DOM, decision recursiva calibrada con decodificacion GFM exacta O(m^2), y enrutado dinamico System-1/System-2) para reducir coste y errores en pipelines de extraccion a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts hibrida Gated-DeltaNet + Attention (base Qwen4-35B-A3B) |
| Parametros totales | 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible en la model card (la configuracion de despliegue usa `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bfloat16) |
| Idiomas soportados | en, zh, de, ru, ko, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards BF16) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B, una arquitectura MoE dispersa de 35B parametros totales y 3B activos por token que combina Gated-DeltaNet con atencion. Sobre ese backbone, Lexmount anade pesos supervisados de decision recursiva (RDM) fusionados en los 33 shards de safetensors, sin sobrecarga de LoRA en tiempo de ejecucion. El repositorio incluye ademas `decision_head.json` (proyeccion verbalizadora lineal de 24 vias con vector de sesgo de logits para slots Yes/No y A-P) y `calibration.json` con temperaturas calibradas post-hoc mediante NLL (`T_noul = 1.152543`, `T_choice = 1.124308`).

La innovacion tecnica principal es la descomposicion en tres etapas auditables. Primero, un parser determinista (`webextract/parser.py`) construye una representacion de 4 canales: bloques DOM semanticos y nodos de texto verbatim; atributos HTML de alto valor (`@href`, `@src`, `@data-*`, `@content`, `@datetime`) con resolucion determinista de URL relativa a absoluta; metadatos estructurados embebidos (JSON-LD, Microdata, OpenGraph, inputs de formulario); y grupos de rutas estructurales repetidas y clusters 2D de tablas o tarjetas. Segundo, el RDM calibrado opera en dos niveles: enfoque de bloques/contenedores (descartando banners de cookies, navegacion y carruseles) y decisiones de campos y conjuntos sobre un prefijo de estado de pagina identico byte a byte, maximizando los aciertos de cache de prefijo SHA-256 Mamba+Attention. Los campos de lista multivalor se decodifican mediante maximizacion exacta del General F-Measure O(m^2) (`gfm_decode_set`). Tercero, el enrutado `p_span` decide entre System-1 puro (0 tokens de generacion autoregresiva) y System-2 Guided-JSON sobre los bloques enfocados por el RDM.

## Capacidades

- Generacion de texto y extraccion estructurada con restricciones de esquema JSON.
- Decisiones calibradas de 1 token mediante cabeza System-1 (`/v1/decide`) con verbalizador de 24 vias.
- Generacion Guided-JSON (System-2) sobre bloques DOM previamente enfocados.
- Enrutado dinamico System-1 / System-2 basado en la probabilidad `p_span`.
- Decodificacion exacta de conjuntos multivalor mediante maximizacion de General F-Measure O(m^2).
- Separacion epistemica entre fallos de alcance (`EXPAND_SCOPE`, backtracking a bloques no seleccionados) y vacio global calibrado (`ABSTAIN_NULL`).
- Soporte de cache de prefijo SHA-256 y checkpoint de prefijo compartido Mamba.
- Capacidades multilingues en ingles, chino, aleman, ruso, coreano y arabe.
- Integracion con vLLM mediante API compatible con OpenAI (`/v1/chat/completions` y `/v1/decide`).

## Casos de uso

- Extraccion de fichas de producto en comercio electronico: el modelo recibe el HTML de una pagina de producto y un esquema JSON con campos como precio, SKU y disponibilidad; el System-1 enfoca el bloque principal y resuelve valores verbatim sin generacion autoregresiva, reduciendo coste y evitando parafraseo.
- Monitorizacion de precios y stock a escala: gracias a la cache de prefijo SHA-256 y al enrutado System-1 puro (0 tokens de generacion), se pueden procesar miles de paginas por hora con un solo A100-80GB, delegando en System-2 solo las consultas con `p_span` alto.
- Extraccion de datos estructurados de tablas y tarjetas: el canal 4 del parser agrupa tablas y clusters 2D, y la decodificacion GFM O(m^2) resuelve campos de lista multivalor (por ejemplo, listados de ofertas o especificaciones) sin umbrales heuristicos fijos.
- Pipelines de enriquecimiento de catalogo con JSON-LD y Microdata: el canal 3 aprovecha metadatos estructurados embebidos (JSON-LD, OpenGraph, Microdata) para validar y completar los campos extraidos del DOM.
- Agentes de investigacion web con salida verificable: el esquema JSON forzado y la separacion entre `EXPAND_SCOPE` y `ABSTAIN_NULL` permiten distinguir "dato no presente en la pagina" de "dato fuera del bloque enfocado", algo critico para agentes que deben decidir si reintentar o reportar ausencia.
- Extraccion multilingue de paginas en seis idiomas: el modelo cubre en, zh, de, ru, ko y ar, lo que permite un unico despliegue para catalogos internacionales.
- Auditoria y trazabilidad de extracciones: el framework devuelve un `trace` junto con los datos, lo que facilita depurar por que un campo se resolvio por System-1, por System-2 o se abstuvo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se distribuyen en 33 shards BF16 (tamano de repo 58.7 GB); el ejemplo de despliegue usa un unico A100-80GB con `--gpu-memory-utilization 0.93`.
- GPU recomendadas: A100-80GB para `TP=1` segun la configuracion oficial; no se documentan otras configuraciones.
- Cabe en consumer GPU: no disponible; el tamano de pesos en BF16 (58.7 GB) excede la VRAM de GPUs de consumo habituales.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`) con `--enable-prefix-caching --prefix-caching-hash-algo sha256`, `--enable-mamba-shared-prefix-checkpoint`, `--language-model-only`, `--trust-remote-code`, `--max-num-seqs 32`, `--max-num-batched-tokens 16384`, `--async-scheduling` y `--engram-config '{"cpu_offload": true}'`.
- Latencia y throughput estimados: no disponible; la model card no publica cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo base Qwen/Qwen4-35B-A3B comparte arquitectura MoE de 35B/3B activos, pero no se han facilitado cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WebExtract-RDM-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible (despliegue a 32768) | apache-2.0 | Fine-tune especializado en extraccion web estructurada |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Modelo base |
| Alternativas de extraccion web | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: el diseno mitiga la alucinacion de esquema y enlaces mediante seleccion verbatim y Guided-JSON, pero no se han publicado tasas de error medidas.
- Limitaciones de contexto o idioma: la model card no especifica la longitud de contexto nativa; el despliegue de ejemplo fija `--max-model-len 32768`. Los idiomas soportados son en, zh, de, ru, ko y ar; no se menciona el castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B, cuya licencia no se detalla en la informacion proporcionada.
- Caveats para produccion: el despliegue requiere `--trust-remote-code`, `processing_qwen4.py` y la imagen `vllm/vllm-openai:qwen4`, lo que implica dependencias de version especificas de vLLM. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-15, por lo que su madurez en produccion no esta contrastada.
- El ejemplo de codigo de la model card aparece truncado en la informacion disponible; no se puede verificar la API completa del cliente `DualSystemClient`.

## Enlaces

- Hugging Face: https://huggingface.co/Lexmount/WebExtract-RDM-Qwen4-35B-A3B
- Repositorio de codigo: https://github.com/lexmount/webextract-rdm
- Demo interactiva: https://huggingface.co/spaces/Lexmount/WebExtract-RDM-Demo
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
