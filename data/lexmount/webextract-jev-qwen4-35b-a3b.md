# Lexmount/WebExtract-Jev-Qwen4-35B-A3B

## Resumen

WebExtract-Jev es un modelo de pesos abiertos especializado en extracción estructurada de información web bajo restricciones de esquema JSON, desarrollado por Lexmount sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un ajuste fino (finetune) de una arquitectura híbrida Gated-DeltaNet + Attention con Mixture-of-Experts disperso: 35.000 millones de parámetros totales y 3.000 millones activos por token. La licencia es Apache 2.0 y el modelo está pensado para servirse con vLLM.

Su propuesta técnica consiste en un sistema dual: un cabezal de decisión System-1 calibrado a posteriori (temperatura NLL) que resuelve consultas atómicas sin generar tokens autorregresivos, y una generación System-2 guiada por JSON sobre el mismo backbone para consultas complejas. El modelo se publica junto con un framework modular de inferencia que descompone la extracción web en tres etapas auditables: representación determinista del DOM en cuatro canales, decisión recursiva calibrada y enrutamiento dinámico entre System-1 y System-2.

Es relevante porque aborda problemas conocidos de la extracción web con LLM sobre HTML crudo, como el consumo excesivo de tokens, la paráfrasis de valores y la alucinación de esquemas o enlaces, mediante una representación determinista del DOM y una separación explícita entre selección verbatim y síntesis de sub-tramos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated-DeltaNet + Attention con Mixture-of-Experts disperso |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones por token) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible (los pesos distribuidos son `bfloat16`; no se documentan cuantizaciones alternativas) |
| Idiomas soportados | en, zh, de, ru, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards en `bfloat16`, pesos fusionados sin LoRA en tiempo de ejecución) |

## Arquitectura y entrenamiento

El backbone es el modelo base Qwen/Qwen4-35B-A3B, una arquitectura híbrida que combina capas Gated-DeltaNet (lineales, de tipo SSM/Mamba) con capas de atención, y un Mixture-of-Experts disperso con 35B parámetros totales y 3B activos por token. WebExtract-Jev es un ajuste fino supervisado de ese backbone al que se añaden pesos de decisión recursiva supervisada y un cabezal de decisión calibrado.

El framework de inferencia descompone la extracción en tres etapas. Primero, un parser determinista (`webextract/parser.py`) genera una representación del DOM en cuatro canales: bloques semánticos jerárquicos y nodos de texto verbatim; atributos HTML de alto valor (`@href`, `@src`, `@data-*`, `@content`, `@datetime`) con resolución determinista de URLs relativas a absolutas; metadatos estructurados embebidos (JSON-LD, Microdata, OpenGraph, entradas de formulario y pares clave-valor de scripts); y grupos estructurales repetidos y clústeres de tablas y tarjetas en 2D. Segundo, un modelo de decisión recursiva (RDM) System-1 calibrado con dos niveles: enfoque de bloques o contenedores (podando banners de cookies, barras de navegación y carruseles) y decisiones de campos y conjuntos sobre un prefijo de página idéntico byte a byte, con decodificación exacta de conjuntos por maximización de General F-Measure en O(m²) (`gfm_decode_set`). Tercero, un enrutamiento dinámico System-1 ↔ System-2 basado en la probabilidad calibrada `p_span`: las consultas verbatim atómicas o multivalor se resuelven en System-1 puro con cero tokens de generación autorregresiva, mientras que las consultas anidadas complejas (`array_of_objects`) o con `p_span` alto delegan únicamente los bloques enfocados por el RDM a generación Guided-JSON en System-2 sobre el mismo checkpoint.

Los artefactos de calibración incluidos son `decision_head.json` (proyección verbalizadora lineal de 24 vías y vector de sesgo de logits para los slots `Yes`/`No` y `A`..`P`) y `calibration.json` con temperaturas calibradas a posteriori por NLL (`T_noul = 1.152543`, `T_choice = 1.124308`). El modelo distingue explícitamente entre fallos de alcance (`EXPAND_SCOPE`, retroceso a bloques no seleccionados) y vacío global calibrado (`ABSTAIN_NULL`). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y extracción estructurada de información web bajo esquema JSON.
- Salida restringida por esquema (`json-schema`) con generación Guided-JSON en System-2.
- Decisión binaria y multichoice calibrada mediante el cabezal System-1 (`/v1/decide`), con proyección verbalizadora de 24 vías.
- Decodificación exacta de conjuntos multivalor mediante maximización de General F-Measure en O(m²).
- Razonamiento recursivo en dos niveles: enfoque de bloques y decisiones de campos y conjuntos.
- Enrutamiento dinámico System-1 ↔ System-2 según la probabilidad calibrada `p_span`.
- Separación epistémica entre fallo de alcance (`EXPAND_SCOPE`) y vacío calibrado (`ABSTAIN_NULL`).
- Soporte multilingüe en inglés, chino, alemán, ruso, coreano y árabe.
- Aprovechamiento de caché de prefijo SHA-256 y checkpoint de prefijo compartido Mamba para reutilizar el estado de página entre decisiones.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Extracción de fichas de producto en comercio electrónico: el modelo recibe el HTML de una página de producto y devuelve un JSON con precio, SKU y disponibilidad según el esquema; las consultas atómicas se resuelven en System-1 sin generar tokens, lo que reduce coste y latencia frente a la generación completa sobre HTML crudo.
- Enriquecimiento de catálogos a escala: el parser de cuatro canales y la caché de prefijo SHA-256 permiten procesar muchas páginas con el mismo prefijo de estado compartido, reutilizando el estado de página entre decisiones de campos y conjuntos.
- Monitorización de precios y disponibilidad: el enrutamiento System-1 puro para consultas verbatim atómicas hace viable el sondeo periódico de muchas URLs con presupuesto de generación nulo en la mayoría de las consultas.
- Extracción de datos estructurados embebidos: el canal 3 del parser captura JSON-LD, Microdata y OpenGraph, de modo que el modelo puede combinar metadatos estructurados con texto verbatim del DOM para completar esquemas.
- Procesamiento de tablas y listados repetidos: el canal 4 (grupos estructurales y clústeres de tablas y tarjetas en 2D) y la decodificación de conjuntos por General F-Measure permiten extraer listas multivalor con umbrales óptimos en lugar de heurísticos fijos.
- Limpieza y enfoque de páginas ruidosas: el nivel 1 del RDM poda banners de cookies, barras de navegación y carruseles de productos relacionados antes de evaluar los campos del esquema, lo que evita contaminar la extracción con evidencia irrelevante.
- Extracción de entidades anidadas complejas: para esquemas con `array_of_objects`, el modelo delega los bloques enfocados por el RDM a System-2 Guided-JSON, manteniendo la restricción de esquema en la generación.
- Auditoría de pipelines de extracción: la traza devuelta por `extract_rdm_hybrid` y la separación entre `EXPAND_SCOPE` y `ABSTAIN_NULL` permiten distinguir si un campo vacío se debe a un fallo de alcance o a ausencia real del dato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se distribuyen en `bfloat16` con 33 shards para 35B parámetros totales; el ejemplo de despliegue del autor usa una única GPU A100-80GB con `--tensor-parallel-size 1`, `--dtype bfloat16` y `--gpu-memory-utilization 0.93`.
- GPU recomendadas: A100-80GB para el despliegue de referencia en una sola GPU. No se documentan configuraciones para H100, RTX 4090 ni otras GPU en la información disponible.
- Cabe en consumer GPU: no disponible; el ejemplo oficial requiere una A100-80GB y no se documentan cuantizaciones alternativas que reduzcan el requisito de memoria.
- Opciones de despliegue: vLLM (librería declarada en el modelo y usada en el ejemplo oficial de Docker con la imagen `vllm/vllm-openai:qwen4` y el script `webextract/serve_decide_qwen4.py`). No se documentan llama.cpp, Ollama ni TGI.
- Parámetros de despliegue relevantes del ejemplo: `--max-model-len 32768`, `--enable-prefix-caching`, `--prefix-caching-hash-algo sha256`, `--logprobs-mode processed_logits`, `--max-logprobs 24`, `--max-num-seqs 32`, `--max-num-batched-tokens 16384`, `--async-scheduling`, `--engram-config '{"cpu_offload": true}'`, `--prefix-cache-retention-interval 1088`, `--enable-mamba-shared-prefix-checkpoint`, `--language-model-only`, `--trust-remote-code`.
- Latencia y throughput estimados: no disponible. El modelo declara ejecución en System-1 puro con cero tokens de generación autorregresiva para consultas verbatim atómicas o multivalor, pero no se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural, el modelo se apoya en el backbone Qwen/Qwen4-35B-A3B (35B parámetros totales, 3B activos, licencia Apache 2.0), sobre el que añade el cabezal de decisión calibrado y el framework de extracción web; no se documentan alternativas de la misma categoría (extracción estructurada web con esquema JSON) en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo está diseñado explícitamente para reducir la alucinación de esquemas y enlaces mediante selección verbatim del DOM y decodificación restringida por esquema, pero no se publican tasas de error ni evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: la ventana de contexto configurada en el ejemplo es de 32.768 tokens y los idiomas declarados son en, zh, de, ru, ko y ar; no se documenta el comportamiento en otros idiomas.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con las obligaciones de atribución y aviso correspondientes; el modelo base es Qwen/Qwen4-35B-A3B y el código del framework también se declara Apache 2.0.
- Caveats para producción: el despliegue de referencia requiere una GPU A100-80GB en `bfloat16` y depende de vLLM con opciones específicas (`--enable-mamba-shared-prefix-checkpoint`, `--engram-config` con `cpu_offload`, `--trust-remote-code`); el modelo necesita el parser determinista y el cliente del framework (`webextract`) para funcionar según lo documentado; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción; no se documentan cuantizaciones que permitan desplegarlo en hardware de menor memoria.
- El modelo se publica con fecha de creación 2026-12-15 y no se documentan evaluaciones independientes ni resultados de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/Lexmount/WebExtract-Jev-Qwen4-35B-A3B
- Repositorio de código (Apache 2.0): https://github.com/lexmount/webextract-jev
- Demo interactiva: https://huggingface.co/spaces/Lexmount/WebExtract-Jev-Demo
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en la model card; no se proporciona URL directa en la información disponible)
