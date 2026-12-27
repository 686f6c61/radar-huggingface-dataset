# AEUPH/jinxai-qwen2.5-7b-pot71-v1

## Resumen

AEUPH/jinxai-qwen2.5-7b-pot71-v1 es una compilación cuantizada del modelo Qwen/Qwen2.5-7B, publicada por el usuario AEUPH bajo el esquema JINXAI EISEN-NC7 «PoT 7+1». Se trata de un fine-tune de Qwen2.5-7B en el que las capas lineales del transformer se representan con un codebook de potencias de dos por fila, `{0, ±s, ±2s, ±4s}` con `s = 2^e` (exponente int8 por fila), más un 2 % de valores de escape FP16 sin recortar. El resultado son aproximadamente 3,324 bits por peso en las capas cuantizadas, con un tamaño de repo de 4,9 GB en safetensors frente a los 14,19 GB del modelo original (reducción de 3,11x).

El problema que aborda es la evaluación práctica de modelos de 7B en entornos con VRAM limitada: manteniendo 143 tensores de frontera sin pérdida (embeddings, normas, `lm_head`, biases) y cuantizando 196 capas lineales, busca conservar fidelidad en los valores atípicos («outlier super-weight retention» 1,0) a un coste de almacenamiento de un tercio del FP16. La model card reporta una similitud coseno media de 0,981089 y una perplejidad casi idéntica a la baseline FP16 (38,62 frente a 38,18) en un corpus de 6 textos.

Es un proyecto experimental y reciente (creado el 26 de diciembre de 2026, con 0 descargas y 0 likes), por lo que su interés radica en el método de cuantización power-of-two y en su integración con flujos de MCP y agentes, no en un ecosistema consolidado. El contexto y la arquitectura heredan los de Qwen2.5-7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen2.5-7B (Qwen2) con capas lineales reparametrizadas en codebook potencias de dos (PoT 7+1); 196 capas lineales cuantizadas, 143 tensores de frontera sin cuantizar |
| Parametros totales | 7,61B (heredados de Qwen/Qwen2.5-7B) |
| Parametros activos | No procede (arquitectura densa, no MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Qwen2.5-7B; la model card no lo explicita) |
| Tipos de cuantizacion | PoT 7+1: codebook `{0, ±s, ±2s, ±4s}` con `s = 2^e` (exponente int8 por fila), 2 % de valores de escape FP16 sin recortar; ~3,324 bits por peso ponderado (3,26 bpw medidos en la ejecución de PPL) |
| Idiomas soportados | No disponible en la model card (Qwen2.5-7B es multilingüe, con 29 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model.pot71.safetensors`); requieren desempaquetado con `pot71_loader.py::unpack_pot71`; shapes en `telemetry.json` |

## Arquitectura y entrenamiento

La base es Qwen2.5-7B, un transformer decoder-only denso. Sobre sus pesos se aplica una cuantización de una sola pasada (zero-shot, RTN, según la model card) que sustituye cada tensor de peso lineal por tres componentes: un tensor empaquetado `pot71_packed` (u8), un exponente `pot71_exp` (i8) por fila y un tensor de escapes `pot71_esc` (FP16) que recoge el 2 % de pesos seleccionados para no ser recortados. La reconstrucción se hace llamando a `unpack_pot71(packed, exp, esc, shape)`. La model card indica que la selección de escapes se realizó por `|w|` (no por `|w| * activation_L2`), lo que puede introducir pequeñas diferencias respecto a la ejecución de perplejidad donde sí se usó la ponderación por activaciones; `lm_head`, embeddings, normas y biases permanecen en su tipo original.

No se documentan datos de entrenamiento adicionales sobre Qwen2.5-7B ni procesos de RLHF/DPO propios del autor. La innovación técnica destacable es el codebook de potencias de dos con exponente por fila y escapes FP16, que reduce el tamaño a 4,56 GB con 3,11x de compresión y una similitud coseno media de 0,981089 frente a FP16, con retención del 1,0 de los pesos atípicos. El SHA-256 publicado del archivo de pesos es `d626d4bfef3ecda01a2f7cccf34b8922f7082378fa83a1d25f5e515a89153050`.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, con etiquetas `conversational`).
- Razonamiento y matemáticas heredadas de Qwen2.5-7B (sin evaluaciones propias publicadas en la model card).
- Generación de código y soporte de tool calling/function calling de la base Qwen2.5.
- Flujos de agente y razonamiento multi-paso, con etiqueta `mcp` y enlaces a un gateway MCP 2.0 propio del autor.
- Capacidades multilingües según la base Qwen2.5-7B (la model card no detalla idiomas).
- No se documentan capacidades de visión, audio ni modo «thinking» en la información disponible.

## Casos de uso

- Atención al cliente multi-turno: el modelo admite conversaciones conversacionales con ventana de 32 768 tokens (heredada de Qwen2.5-7B), suficiente para mantener historial extenso y realizar function calling en un chatbot de soporte.
- Generación de código en pipelines: uso del modelo en tareas de autocompletado y revisión de código con integración de herramientas vía tool calling, empaquetado en 4,9 GB para despliegue en servidores con VRAM moderada.
- Agentes con MCP: el proyecto enlaza un gateway MCP 2.0 y un espacio «Agent Studio», lo que facilita pruebas de agentes que consumen herramientas externas.
- Evaluación de cuantización: uso del modelo y su cargador `pot71_loader.py` para reproducir protocolos de perplejidad, similitud coseno y retención de outliers en investigación sobre esquemas PoT.
- Despliegue en equipos con VRAM limitada: al ocupar 3,324 bpw, permite probar Qwen2.5-7B en GPUs consumer de 16 GB con margen, algo más ajustado en FP16.
- Prototipado rápido con un único archivo de safetensors y `telemetry.json`: utilizable para experimentos de inferencia parcial cargando capas sueltas con `safe_open`.

## Benchmarks y rendimiento

La model card publica mediciones de perplejidad sobre un corpus de 6 textos (2 837 bytes UTF-8), en fp16, zero-shot RTN, en una NVIDIA A16 con 423 tokens y sin plantilla de chat:

| Régimen | bpw | PPL | BPB | Top-1 vs FP16 | Top-5 vs FP16 | KL vs FP16 |
|---|---:|---:|---:|---:|---:|---:|
| FP16 baseline | 16,00 | 38,18 | 1,398 | 100,0 % | 100,0 % | 0,000 |
| PoT71_2pctEsc_3.26b | 3,26 | 38,62 | 1,402 | 80,8 % | 97,4 % | 0,136 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,9 GB en disco y los pesos cuantizados son 4,56 GB, por lo que la carga completa en GPU requiere del orden de 6-7 GB para pesos y KV-cache con secuencias cortas; con contexto largo el KV-cache crece y puede necesitar de 12 a 16 GB o más.
- La model card indica que las mediciones se hicieron en NVIDIA A16 (16 GB), sin reportar throughput ni latencia concretos.
- GPUs recomendadas: el modelo cabe en GPUs consumer de 16 GB (RTX 4080, RTX 4090, A16) para contextos moderados; para contextos de 32K con lote es recomendable H100, A100 40 GB o L40S.
- Opciones de despliegue: el cargador propio `pot71_loader.py` es imprescindible para reconstruir pesos, por lo que no es compatible directamente con llama.cpp/Ollama/GGUF ni con vLLM/TGI sin portar el esquema a esos motores. La inferencia debe hacerse en PyTorch con el cargador incluido.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / cuantización | Estado |
|---|---|---|---|---|---|
| AEUPH/jinxai-qwen2.5-7b-pot71-v1 | 7,61B (denso) | 32 768 (heredado) | Apache 2.0 | Safetensors PoT 7+1 (~3,32 bpw) | Experimental (0 descargas) |
| Qwen/Qwen2.5-7B (base) | 7,61B | 32 768 | Apache 2.0 | Safetensors FP16/BF16 | Consolidado |
| Qwen/Qwen2.5-7B-Instruct | 7,61B | 32 768 | Apache 2.0 | Safetensors FP16/BF16, GGUF | Consolidado |
| Qwen2.5-7B GGUF (cuantizaciones Q4/Q5) | 7,61B | 32 768 | Apache 2.0 | GGUF (~4-5 GB) | Ecosistema llama.cpp |

La comparativa con benchmarks concretos frente a estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que la selección de escapes usada en el empaquetado final (`|w|`) difiere de la usada en la ejecución de PPL (`|w| * activation_L2`), por lo que los pesos desplegados pueden diferir ligeramente de las métricas reportadas.
- La métrica Top-1 frente a FP16 por token cae al 80,8 %, aunque la PPL agregada apenas cambia; para tareas sensibles a tokens exactos (código, JSON estructurado) esto puede producir errores no capturados por la perplejidad.
- Evaluación muy limitada: 6 textos, 423 tokens, sin plantilla de chat y sin benchmarks estándar, lo que impide extrapolar el rendimiento a uso productivo.
- El modelo puede alucinar; no hay evaluaciones de seguridad, sesgos ni toxicidad publicadas.
- Los idiomas no están documentados en la model card; la cobertura multilingüe depende de la base Qwen2.5-7B.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no publica avisos adicionales de seguridad ni filtros.
- Dependencia de un cargador específico (`pot71_loader.py`): no se puede usar con los motores habituales sin desarrollo adicional.
- Repositorio sin descargas ni likes y con fecha de creación reciente (26 de diciembre de 2026), sin evidencia de mantenimiento ni de validación independiente.
- La model card menciona un gateway MCP 2.0 y un espacio de agentes externos; estos servicios no forman parte del archivo de pesos y su disponibilidad no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AEUPH/jinxai-qwen2.5-7b-pot71-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Espacio Agent Studio: https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks GPU verificados: https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0: https://mcp.dubwarz.live/MCP
