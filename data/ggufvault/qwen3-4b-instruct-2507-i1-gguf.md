# ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF

## Resumen

`ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF` es una reedición cuantizada en formato GGUF del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por el usuario ggufvault. El repositorio ofrece ficheros IQ4_NL, IQ4_XS e IQ3_M generados con llama.cpp mediante cuantización de tipo iMatrix (perfil i1), pensados para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 4.022.468.096 parámetros (4,02B), arquitectura Qwen3ForCausalLM y una ventana de contexto máxima de 262.144 tokens (256K). Se distribuye bajo licencia Apache 2.0 y emplea plantilla de chat ChatML con soporte de llamadas a herramientas mediante etiquetas XML `tool_call` y `tool_response`.

Su relevancia práctica radica en que condensa un modelo de 4B con contexto de 256K en ficheros GGUF cuantizados de baja precisión (3 a 4 bits por peso aproximadamente), lo que permite desplegarlo en GPU de consumo, portátiles y equipos sin GPU dedicada, manteniendo las capas de embedding y salida en Q8_0 para limitar la degradación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (K-quants estándar Q8_0, Q6_K, Q5_K_M y Q4_K_M en repo separado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tokenizer y plantilla Jinja embebidos en el GGUF |
| Tamano del repositorio | 6,9 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Cuantizado por | ggufvault (edición i1-GGUF, iMatrix) |
| Plantilla de chat | ChatML, 2.630 caracteres, compatible con `--jinja` |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Defaults de muestreo | temperature=0.7, top_p=0.8, top_k=20 |
| Descargas / likes (a 31-12-2026) | 3.636 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal denso de la familia Qwen3, implementado en Hugging Face Transformers como `Qwen3ForCausalLM`, con 4,02B de parámetros y soporte de contexto nativo de 262.144 tokens. Esta edición no modifica la arquitectura: ggufvault convierte los pesos y los empaqueta en GGUF con metadatos de tokenizer, plantilla de chat y configuración de generación.

La cuantización se realizó con llama.cpp usando un enfoque iMatrix (perfil i1) y un conjunto de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + código + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La configuración de calibración fue `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens. Se aplica protección de tensores (`sota_protect`, corpus de referencia `bartowski_v6`), manteniendo embeddings y tensores de salida en Q8_0 para mitigar la pérdida de calidad de las cuantizaciones IQ de 3 y 4 bits. No se detalla en la información disponible el volumen total de tokens de entrenamiento del modelo base, la composición de su dataset ni si se empleó RLHF, DPO/ORPO o refuerzo post-entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo instructivo con razonamiento tipo chain-of-thought (la cuantización incluye un bloque `<think>`/`</think>` en su contexto de calibración; el modelo base Qwen3-4B-Instruct-2507 puede responder con etiquetas think según configuración).
- Soporte de tool calling / function calling mediante esquema JSON declarado en `<tools>` y respuesta en `<tool_call>`.
- Integración con tool responses del usuario mediante etiquetas `<tool_response>`.
- Generación de código y matemáticas, reforzada por la calibración mixta de código Python y GSM8K.
- Conversaciones en múltiples idiomas: no se enumeran los idiomas soportados en la información disponible.
- Compatibilidad nativa con llama.cpp, Ollama, LM Studio, Jan y Open WebUI (tag `endpoints_compatible`).
- Configuración de muestreo recomendada: temperature=0.7, top_p=0.8, top_k=20.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo sin GPU: los ficheros IQ4_XS e IQ4_NL ocupan aproximadamente 2,2-2,5 GB, por lo que se ejecutan en CPU con llama.cpp o en perfiles de Ollama accesibles desde 8-16 GB de RAM.
- Atención al cliente automatizada en modalidad multi-turno: con 262.144 tokens de contexto se pueden inyectar bases de conocimiento largas, historiales de conversación extensos o políticas de empresa sin trocear el prompt.
- Generación de código en producción con tool calling: la plantilla ChatML con `<tools>` y `<tool_call>` permite conectar el modelo a APIs internas, linters o repositorios y usarlo como orquestador de acciones en pipelines de CI/CD.
- Análisis de documentación técnica extensa: el contexto de 256K admite cargar manuales, expedientes o registros de incidencias completos y pedir resúmenes o extracción estructurada en una sola pasada.
- Prototipado de agentes multi-paso: los IQ3_M permiten pruebas rápidas de flujos con herramientas en bucles de razonamiento sobre hardware modesto antes de pasar a cuantizaciones mayores o al modelo base en precisión completa.
- Resolución de problemas matemáticos y de lógica: la calibración incluye GSM8K y OpenHermes, lo que favorece el razonamiento aritmético con ejemplos en formato CoT.
- Evaluación comparativa de cuantizaciones: el repositorio incluye una etiqueta `eval-results`, útil para desarrolladores que quieran comparar la degradación de IQ3_M frente a IQ4_XS o IQ4_NL en sus propias tareas.
- Despliegue en entornos de escritorio con LM Studio o Jan: al ser GGUF con plantilla Jinja embebida, el usuario final puede importar el fichero y conversar sin instalar dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio etiqueta las cuantizaciones con `eval-results`, pero no incluye tablas con métricas MMLU, HumanEval, GSM8K ni comparativas numéricas en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (contexto corto, sin KV cache de 256K):
  - IQ3_M: ~1,8-2,0 GB de VRAM.
  - IQ4_XS: ~2,2-2,4 GB de VRAM.
  - IQ4_NL: ~2,4-2,6 GB de VRAM.
  - Con contexto largo (por ejemplo, >32K tokens) el KV cache añade varios GB; con 262.144 tokens el consumo total puede superar ampliamente la propia huella de los pesos.
- GPU recomendadas:
  - Consumer: RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070/4080, RTX 4090 (holgado y con margen para contexto largo).
  - Consumer de gama baja: GTX 1660 6 GB, RX 6600 8 GB con offload parcial.
  - Profesional: A10G, L4, A100 40/80 GB y H100 orientados a contexto máximo y concurrencia alta.
- ¿Cabe en consumer GPU?: sí, cualquier GPU con 4 GB o más puede cargar las cuantizaciones IQ3_M, IQ4_XS e IQ4_NL con contexto moderado; las IQ4_NL/IQ4_XS se manejan cómodamente en 6-8 GB.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, Open WebUI y cualquier frontend compatible con GGUF; también es compatible con endpoints textuales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF | 4,02B | 262.144 | IQ4_NL, IQ4_XS, IQ3_M | Apache 2.0 | Cuantización iMatrix con protección Q8_0 |
| ggufvault/Qwen3-4B-Instruct-2507-GGUF | 4,02B | 262.144 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | K-quants estándar del mismo autor |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | 262.144 | BF16 (modelo base) | Apache 2.0 | Pesos completos para vLLM, TGI y Transformers |
| Alternativas de 4B instruct en GGUF | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparables en la información disponible |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo base; conviene asumir los sesgos habituales de modelos entrenados con corpus web multilingüe.
- Riesgo de alucinación estándar en modelos de 4B: en tareas factuales y de código complejo puede producir respuestas plausibles pero incorrectas.
- Los idiomas soportados no están listados en la información disponible; la calibración se centró en inglés y código, por lo que el rendimiento en castellano puede degradarse respecto al modelo base.
- Las cuantizaciones IQ3_M e IQ4_XS introducen pérdida de calidad observable respecto a Q4_K_M o al modelo en BF16; para tareas sensibles se recomienda IQ4_NL o K-quants superiores.
- La ventana nominal de 256K es mucha para un modelo de 4B; a contextos muy largos la atención puede degradar la precisión recuperada. El KV cache también crece de forma lineal.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin regalías, pero obliga a conservar avisos de copyright y atribución; el modelo base Qwen3-4B-Instruct-2507 está bajo la misma licencia según la información disponible.
- La plantilla ChatML y el formato de tool calling (`<tool_call>`, `<tool_response>`) son específicos de Qwen3; integrarlo con clientes que esperan otros formatos requiere adaptación.
- La cuantización iMatrix puede no ser compatible con todas las versiones antiguas de llama.cpp; conviene usar builds recientes que soporten IQ* y `--jinja`.
- El repositorio tiene 0 likes y 3.636 descargas: es una publicación de terceros, no oficial de Qwen; para producción conviene validar calidad frente al modelo base antes de fijar la versión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF
- Repositorio de K-quants estándar del mismo autor: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- llama.cpp: https://github.com/ggml-org/llama.cpp
