# ggufvault/Prism-4B-Flare-1213-GGUF

## Resumen

Prism-4B-Flare-1213-GGUF es la version cuantizada en formato GGUF del modelo Prism-4B-Flare-1213 (saurabh4269), un modelo conversacional de 4.022 millones de parametros derivado de la familia Qwen3 (linea upstream Qwen/Qwen3-4B-Instruct-2507). La cuantizacion la publica ggufvault mediante llama.cpp con metodos estaticos K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensados para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar un LLM de 4B en hardware consumer con ventanas de contexto muy largas: la arquitectura Qwen3ForCausalLM soporta hasta 262.144 tokens de contexto, lo que habilita tareas de extraccion de informacion y procesado de documentos largos sin fragmentacion agresiva. La model card enfatiza el uso para extraccion estructurada en JSON y en information extraction, con una plantilla de chat ChatML que, de forma llamativa, inyecta un prompt de sistema orientado a extraccion JSON cuando la conversacion no incluye mensaje de sistema.

Es relevante ahora porque combina licencia Apache 2.0, un tamano de 4B apto para GPU de consumo y contexto de 256K, un nicho en el que la oferta de modelos abiertos cuantizados sigue siendo limitada comparada con las variantes de 7B-14B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant); variantes iMatrix en repo separado ggufvault/Prism-4B-Flare-1213-i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M...) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); repo transformers con 20,2 GB totales |
| Modelo base | saurabh4269/Prism-4B-Flare-1213 |
| Linea upstream | Qwen/Qwen3-4B-Instruct-2507 |
| Plantilla de chat | ChatML (33.920 caracteres, lista para --jinja) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=0.0, top_p=1.0, top_k=-1 |
| Metodo de cuantizacion | K-Quant estatico via llama.cpp |

## Arquitectura y entrenamiento

La arquitectura es Qwen3ForCausalLM, un transformer decoder-only de 4,02B parametros densos (no MoE) con ventana de contexto maxima de 262.144 tokens. El modelo no se entrena desde cero: es un derivado (fine-tune) de Qwen3-4B-Instruct-2507 publicado por saurabh4269, del que ggufvault produce la conversion a GGUF. La model card no documenta el dataset de entrenamiento del fine-tune original ni si se empleo RLHF o DPO; esos datos figuran como no disponibles.

La informacion disponible solo describe el corpus de calibracion usado para la cuantizacion: el conjunto `bartowski_v6` en su variante "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por el `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibracion se ejecuto con `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens calibrados con mezcla estratificada de chat multiturno, tool calling, razonamiento matematico con cadena de pensamiento y codigo Python.

Detalle tecnico destacable: la plantilla Jinja2 embebida en el GGUF no es un ChatML estandar, sino un artefacto muy elaborado (33.920 caracteres) que, cuando no hay mensaje de sistema, inserta un prompt de sistema para extraccion JSON con reglas de normalizacion (fechas YYYY-MM-DD, IDs como cadenas, null para campos vacios) y macros para parsing de importes y facturas. Conviene revisar la plantilla antes de usarla en produccion fuera de tareas de extraccion.

## Capacidades

- Generacion de texto conversacional y multiturno en formato ChatML.
- Extraccion de informacion estructurada y generacion de JSON compacto (tag explicito `json`, `information-extraction`).
- Tool calling / function calling con formato `<tool_call>{"name": ..., "arguments": ...}</tool_call>` y bloque `<tools>` en el prompt de sistema.
- Razonamiento de multiples pasos y cadena de pensamiento (el corpus de calibracion incluye CoT y gsm8k), aunque la model card no detalla un modo thinking explicito.
- Generacion de codigo, orientada a Python segun las instrucciones de calibracion.
- Contexto muy largo (262.144 tokens) para documentos extensos y conversaciones de un solo tiro.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Vision y audio: no disponibles.

## Casos de uso

- Extraccion de datos de facturas y albaranes: la plantilla ChatML embebida incluye macros especificas para parsear importes, tipos de IVA (0%, 3%, 5%, 12%, 18%, 28%) y subtotales, lo que la hace directamente aplicable a pipelines de bookkeeping sobre PDF convertidos a texto.
- Enriquecimiento de registros en ETL: el modo JSON estricto (sin explicaciones, claves en orden de esquema, null para faltantes) encaja en una etapa de normalizacion de registros antes de cargarlos en un almacen tipo Postgres o Snowflake.
- Atencion al cliente con contexto largo: los 262.144 tokens permiten cargar el historial completo de tickets o conversaciones previas sin resumir; el modelo mantiene el formato con `<|im_end|>` como token de fin.
- Asistentes locales en escritorio con Ollama o LM Studio: el tamano de 4B en Q4_K_M permite ejecucion en GPU de consumo y en portatiles, con la plantilla lista para `--jinja` en llama.cpp.
- Agentes con function calling en flujos acotados: la convencion `<tool_call>` permite orquestar llamadas a APIs (consultas de estado, obtencion de datos) desde un servidor de herramientas, con la limitacion de que no hay benchmarks publicados de fiabilidad de tool calling.
- Generacion y revision de scripts Python: el corpus de calibracion incorpora instrucciones Python de Alpaca, util para autocompletado, generacion de tests o refactorizacion en repositorios pequenos.
- Clasificacion y resumen de documentos largos: gracias al contexto de 256K, se pueden clasificar contratos o expedientes completos sin chunking, reduciendo perdida de contexto entre secciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion de la cuantizacion (bartowski_v6 hybrid) y no aporta metricas (MMLU, HumanEval, GSM8K u otras) del modelo cuantizado ni del base.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q8_0 ~4,3-4,8 GB; Q6_K ~3,5-3,8 GB; Q5_K_M ~3,1-3,4 GB; Q4_K_M ~2,6-2,9 GB, siempre anadiendo el overhead del contexto KV cache, que crece linealmente con la ventana (importante si se usan los 256K tokens completos).
- GPU recomendadas: una RTX 4090 o RTX 3090 permite ejecutar Q8_0 y contexto largo; GPU de 8-12 GB (RTX 3060, RTX 4070, L4) son suficientes para Q4_K_M o Q5_K_M con contextos moderados. Para ventanas de 256K completas se recomienda A100 40/80 GB, H100 o H200, o bien GPUs consumer con offload a CPU.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 4 GB o mas para las cuantizaciones bajas (Q4_K_M, Q5_K_M) sin contexto extremo; con contexto de 256K se requiere bastante mas memoria por el KV cache.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los tags tambien mencionan vLLM y "endpoints_compatible", aunque la model card solo documenta el camino GGUF.
- Latencia y throughput: no disponibles (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Prism-4B-Flare-1213-GGUF (este) | 4,02B | 262.144 | Apache 2.0 | Hugging Face, GGUF (Q8_0 a Q4_K_M) | Derivado de Qwen3-4B-Instruct-2507; plantilla de extraccion JSON |
| Qwen/Qwen3-4B-Instruct-2507 (upstream) | ~4B | 262.144 (segun familia Qwen3) | Apache 2.0 | Hugging Face, safetensors y GGUF | Modelo original del que deriva este; sin customizacion de plantilla |
| saurabh4269/Prism-4B-Flare-1213 (base) | 4,02B | 262.144 | Apache 2.0 | Hugging Face, safetensors | Fine-tune original; no cuantizado en este repo |
| Llama 3.2 3B Instruct (referencia por tamano) | 3,2B | 128.000 | Llama Community License | Hugging Face, GGUF ampliamente disponible | Licencia con restricciones comerciales, contexto menor |
| Gemma 3 4B IT (referencia por tamano) | ~4B | 128.000 | Gemma Terms of Use | Hugging Face, GGUF | Licencia con condiciones de uso comercial |

Las comparaciones con Llama 3.2 3B y Gemma 3 4B son por tamano y categoria; la informacion disponible no incluye datos de rendimiento que permitan ordenar los modelos en calidad.

## Limitaciones y advertencias

- Puede alucinar en extraccion estructurada: el modelo puede inventar campos o calcular importes a partir de cifras no impresas en el documento; se recomienda validar el JSON resultante con un esquema formal.
- La plantilla de chat embebida en el GGUF es atipica: inserta un prompt de sistema de extraccion JSON cuando no se provide uno. Si se usa el modelo para conversacion general, conviene sustituir o ajustar la plantilla para evitar comportamientos inesperados.
- No se declaran idiomas soportados en los metadatos; no hay evidencia publicada sobre calidad en castellano ni en lenguas distintas del ingles.
- Sesgos conocidos: no disponibles en la documentacion proporcionada.
- El fine-tune original no documenta dataset, proceso de alineacion ni evaluaciones; el riesgo de regresion frente al Qwen3-4B base no se puede cuantificar.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin regalias; sin embargo, conviene verificar las condiciones de la linea upstream Qwen3 y de los datasets de calibracion empleados en la cuantizacion.
- Contexto de 256K: aunque es la ventana nominal, la calidad en los extremos mas largos no esta verificada y el KV cache puede exceder la VRAM de GPU consumer.
- La generacion con temperature=0.0 por defecto puede producir salidas repetitivas en tareas creativas o conversacion abierta; ajustar el muestreo segun el caso.
- No hay benchmarks publicados del modelo cuantizado; los efectos de la cuantizacion sobre tareas de extraccion JSON no estan medidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Flare-1213
- Upstream Qwen3: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variantes iMatrix: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
