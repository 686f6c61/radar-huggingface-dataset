# ggufvault/Prism-4B-Torchlight-1213-i1-GGUF

## Resumen

Prism-4B-Torchlight-1213-i1-GGUF es la version cuantizada en formato GGUF del modelo saurabh4269/Prism-4B-Torchlight-1213, publicada por ggufvault el 13 de diciembre de 2026. Se trata de un modelo de generacion de texto de 4.022.468.096 parametros (4,02B) construido sobre la arquitectura Qwen3ForCausalLM, con una ventana de contexto maxima de 262.144 tokens (256K). El repositorio esta pensado para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La cuantizacion emplea el metodo iMatrix (edicion "i1-GGUF") con cuantizaciones no lineales IQ4_NL, IQ4_XS e IQ3_M, protegiendo a Q8_0 los tensores de salida y de embedding. El modelo se distribuye bajo licencia Apache 2.0 y el repo ocupa 6,9 GB. La model card lo etiqueta para extraccion de informacion en JSON y conversacion, con plantilla ChatML basada en etiquetas im_start/im_end y soporte de llamadas a herramientas.

Su relevancia practica es que permite ejecutar un modelo de 4B con contexto de 256K en hardware de consumo, con una cuantizacion calibrada con un corpus mixto de chat, tool calling, codigo y cadena de pensamiento, en lugar de las cuantizaciones K-quant estaticas habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, familia Qwen3) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es un modelo MoE segun los metadatos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF iMatrix: IQ4_NL, IQ4_XS, IQ3_M (con Q8_0 en tensores de salida/embedding); K-quants estaticas Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo ggufvault/Prism-4B-Torchlight-1213-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo cuantizado); transformers como libreria declarada y compatibilidad con endpoints/vLLM |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen3: arquitectura transformer causal Qwen3ForCausalLM con 4,02B de parametros, heredada de Qwen/Qwen3-4B-Instruct-2507 y refinada por saurabh4269 en la variante Prism-4B-Torchlight-1213. La ventana de contexto alcanza 262.144 tokens. La plantilla de conversacion es ChatML, copiada del modelo base, con 33.920 caracteres y preparada para `--jinja` en llama.cpp; los tokens de parada son im_start y im_end (etiquetas de la plantilla ChatML). La configuracion de generacion del autor fija temperature=0.0, top_p=1.0 y top_k=-1.

La cuantizacion i1 de ggufvault es una cuantizacion no lineal de tipo IQ con una calibracion estratificada: el corpus bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y cadena de pensamiento) combina calibration_datav5 de Bartowski con teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se utilizaron `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibracion. El perfil de cuantizacion es `sota_protect` con corpus de referencia bartowski_v6, protegiendo tensores de salida y embedding a Q8_0. No se detallan en la informacion disponible el volumen de tokens de entrenamiento del modelo base, su composicion completa ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multirro, con plantilla ChatML (system, user, assistant).
- Razonamiento con modo de cadena de pensamiento: la calibracion incluye muestras CoT y la plantilla declara soporte para razonamiento; la model card menciona etiquetas de razonamiento.
- Extraccion de informacion en JSON: la plantilla Jinja incrusta un prompt de sistema especifico que exige una unica salida JSON compacta, con esquema exacto, claves en orden, IDs como cadenas y fechas normalizadas a YYYY-MM-DD.
- Llamadas a herramientas y funciones: la plantilla incluye un bloque `# Tools` con JSON y un formato de respuesta `<tool_call>{"name": ..., "arguments": ...}</tool_call>`.
- Generacion y comprendion de codigo, posibilitada por el corpus de calibracion con instrucciones de Python de Alpaca (18k) y el linaje Qwen3-Instruct.
- Matematicas y resolucion de problemas, gracias a las muestras de GSM8K usadas en la calibracion.
- Contexto muy largo de hasta 262.144 tokens, util para documentos extensos y extraccion sobre material voluminoso.
- Conversacion en espanol: no confirmado; los idiomas no vienen listados, aunque el linaje Qwen3-Instruct soporta multiple idioma en su version original.

## Casos de uso

- Extraccion de informacion estructurada de facturas y formularios: la plantilla de chat incluye un prompt de sistema para devolver JSON compacto con esquema fijo, normalizar fechas a YYYY-MM-DD y calcular importes no impresos (por ejemplo, impuestos y totales); cabe en GPU de consumo con cuantizacion IQ4.
- Procesado de documentos largos con 256K tokens de contexto: clasificacion, resumen o consulta sobre contratos, informes o normativa extensa sin troceo manual.
- Atencion al cliente automatizada multi-turno: la plantilla ChatML y el soporte de tool calling permiten dialogo de varios turnos con acceso a funciones externas (consultas de pedidos, estado de cuentas).
- Agentes de codigo en pipelines de desarrollo: generacion de parches, explicacion de codigo y uso de herramientas mediante el formato `<tool_call>`; integrable en llama.cpp u Ollama para revisiones locales de bajo coste.
- Asistente local de extraccion de datos en entornos sin nube: el formato GGUF y el soporte de Ollama, LM Studio, Jan y Open WebUI permiten desplegar en estaciones de trabajo sin dependencias de API externas.
- Generacion de pruebas y datos estructurados para validacion de esquemas: el modo de salida JSON con claves en orden declarado simplifica la validacion автомати para integrarlo en pipelines de CI/CD.
- Resolucion de problemas aritmeticos y de logica paso a paso: el modo CoT incrustado y la calibracion con GSM8K lo hacen adecuado para talleres de analisis y automatizacion de calculos fiscales o contables sobre facturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada de inferencia segun cuantizacion (estimacion a partir de los 4,02B de parametros; no figuran cifras oficiales en la model card):
  - IQ3_M: aproximadamente 2,5-3,0 GB de pesos, en torno a 3-4 GB con cache de contexto.
  - IQ4_XS: aproximadamente 2,2-2,5 GB de pesos, en torno a 3-4 GB con contexto normal.
  - IQ4_NL: aproximadamente 2,3-2,6 GB de pesos, en torno a 3-4,5 GB con contexto normal.
  - Contexto completo de 262.144 tokens: la cache KV crece de forma proporcional al contexto, por lo que requiere cuantizar la KV cache (`--cache-type-k q8_0` o similares) o disponer de GPU con decenas de GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, RTX A5000, L40S y A100/H100 para cargas concurrentes o contexto extremo.
- Cabe en GPU de consumo con 8-12 GB de VRAM con cuantizacion IQ4 y contexto moderado; con 6 GB de VRAM es posible con IQ3_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (tag declarado en los metadatos); el repo indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Prism-4B-Torchlight-1213-i1-GGUF | 4,02B | 262.144 | IQ4_NL, IQ4_XS, IQ3_M (iMatrix) | apache-2.0 | Hugging Face, GGUF |
| ggufvault/Prism-4B-Torchlight-1213-GGUF | 4,02B | 262.144 | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticas) | apache-2.0 | Hugging Face, GGUF |
| saurabh4269/Prism-4B-Torchlight-1213 | 4,02B | 262.144 | Pesos originales | apache-2.0 | Hugging Face, transformers |
| Qwen/Qwen3-4B-Instruct-2507 | 4B (familia Qwen3) | no disponible en la informacion | Pesos originales y cuantizaciones de terceros | Qwen3 (no indicada aqui) | Hugging Face |

La variante i1-GGUF se diferencia de las K-quants estaticas por el metodo iMatrix con proteccion de tensores `sota_protect` y calibracion en corpus mixto v6; el modelo base upstream, Qwen3-4B-Instruct-2507, es la referencia de la arquitectura. No hay datos de benchmarks que permitan comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; heredados del modelo base Qwen3-4B-Instruct-2507 y de los datasets de calibracion (OpenHermes-2.5, GSM8K, Python de Alpaca), compuestos mayoritariamente en ingles.
- Riesgo de alucinacion: inherente a modelos de 4B; con temperature=0.0 por defecto se reduce la variabilidad pero no la posibilidad de fabricar datos, especialmente en extraccion JSON sobre documentos con formatos irregulares.
- Idiomas: no se declaran los idiomas soportados; el uso en castellano no esta verificado y puede degradar respecto al ingles.
- Restricciones de licencia: Apache 2.0 del repo de cuantizacion; conviene verificar la licencia del modelo base y del linaje Qwen3 por si imponen condiciones adicionales de atribucion o de uso.
- Plantilla de chat: el Jinja incrustado contiene logica especifica de extraccion de facturas (macros `money`, `invoice`, prompt de sistema con esquema JSON) y no es una plantilla generica; en aplicaciones conversacionales generales puede forzar respuestas de tipo JSON. Conviene revisar la plantilla antes de usarla en produccion.
- Prompt de sistema forzado: si el primer mensaje no es `system`, la plantilla inserta automaticamente el prompt de extraccion JSON; en dialogos genericos habria que proporcionar un mensaje de sistema explicito o reemplazar la plantilla.
- Cuantizacion agresiva: IQ3_M puede perder precision en tareas de codigo o matematicas; se recomienda IQ4_XS/IQ4_NL o las K-quants para produccion.
- Contexto de 262K: requiere memoria KV significativa y la configuracion de cuantizacion de KV cache; sin ella, el uso de contexto completo es inviable en GPU de consumo.
- Modelo cuantizado por tercero (ggufvault): la calidad final depende de la calibracion y del llama.cpp; no hay evaluacion publicada de la perdida de precision respecto a los pesos originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-i1-GGUF
- Repo de cuantizaciones K-quants: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca referenciados: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
