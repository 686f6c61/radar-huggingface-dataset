# GarvinBhati/s1-35b-pruned-fp8-v3

## Resumen

S1 Pruned FP8 v3 es un modelo de extraccion de informacion estructurada derivado de Qwen/Qwen3.5-35B-A3B mediante poda de expertos y cuantizacion FP8. Lo publica GarvinBhati como submission a la System One Extraction Challenge celebrada en Bengaluru el 13 de diciembre de 2026. Su tarea objetivo es convertir texto OCR (facturas, extractos bancarios) o transcripciones en JSON conforme a un esquema, no la generacion de texto generalista.

El checkpoint final conserva 8.974.758.528 parametros distribuidos en 40 capas, frente a los 35.000 millones nominales del modelo base. La arquitectura es un mezcla de expertos (MoE) podado que activa 8 de 52 expertos enrutados por token y capa, mas un experto compartido. Los pesos estan en FP8 con cuantizacion por bloques de 128 x 128, con algunos componentes en BF16.

Es relevante porque demuestra que un MoE grande puede podarse hasta ~9.000 millones de parametros manteniendo precision competitiva en extraccion estructurada (73,89% de Overall en el leaderboard privado) con una latencia media de 10,1 s por peticion end-to-end. La licencia Apache 2.0 y el soporte de vLLM con salidas JSON por esquema lo hacen directamente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos podada (qwen3_5_moe_text), 40 capas, 8 de 52 expertos enrutados por token y capa mas experto compartido |
| Parametros totales | 8.974.758.528 |
| Parametros activos | 8 de 52 expertos enrutados por token y capa (numero exacto de parametros activos no disponible) |
| Longitud de contexto | Hasta 262.144 tokens incluyendo la respuesta, sujeto a memoria del servidor |
| Tipos de cuantizacion | FP8 con cuantizacion por bloques 128 x 128; componentes seleccionados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 y BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-35B-A3B, un transformer de mezcla de expertos con atencion estandar. La intervencion principal es una poda de expertos que reduce el numero de expertos enrutados por capa de los originales del modelo base a 52, de los cuales se activan 8 por token, manteniendo un experto compartido siempre activo. El resultado son 40 capas y 8,97 mil millones de parametros totales. La cuantizacion FP8 por bloques de 128 x 128 reduce el tamano del repositorio a 10 GB.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset de poda o si hubo fases de RLHF o DPO especificas para este checkpoint. El modelo base Qwen3.5-35B-A3B si incorpora habitualmente un modo de razonamiento, pero en este checkpoint la decodificacion con pensamiento esta desactivada por defecto. La innovacion tecnica documentada es la combinacion de poda de expertos con cuantizacion FP8 y la integracion con salidas estructuradas de vLLM mediante `json_schema`.

## Capacidades

- Extraccion de informacion estructurada: devuelve JSON conforme a un esquema proporcionado, con soporte de `response_format` de tipo `json_schema` en vLLM.
- Procesamiento de texto OCR: orientado a facturas y extractos bancarios, con manejo de correcciones y valores finales.
- Procesamiento de transcripciones: extraccion de campos desde transcripciones de audio, aunque con menor precision (46,1% en transcripciones en la evaluacion publica).
- Contexto largo: ventana configurable de hasta 262.144 tokens, adecuada para documentos extensos.
- Generacion de texto conversacional segun el pipeline declarado (`text-generation`, `conversational`).
- Modo de razonamiento (thinking) disponible pero desactivado por defecto; se controla con `enable_thinking` en `chat_template_kwargs`.
- No se documenta soporte de tool calling, function calling, vision ni audio nativo en la informacion disponible. La entrada es texto.

## Casos de uso

- Extraccion de campos de facturas: el modelo recibe el texto OCR de una factura y devuelve JSON con identificador, importe y fecha, usando el esquema JSON para forzar la estructura. Es adecuado por su entrenamiento especifico en este dominio y su precision de texto del 86,9% en el leaderboard privado.
- Conciliacion de extractos bancarios: se le pasa el texto OCR de un extracto y un esquema con los campos de movimientos, y devuelve las transacciones estructuradas para su carga en un ERP. El contexto largo permite procesar extractos de varias paginas en una sola peticion.
- Procesamiento de correos para extraccion de datos: con los 30 ejemplos de correo de la evaluacion publica alcanza una precision de valor del 84,9% en texto, lo que lo hace util para pipelines de intake de solicitudes.
- Normalizacion de transcripciones de reuniones: extrae acuerdos, responsables y fechas de una transcripcion, aunque con precision mas baja (46,1%), por lo que conviene usarlo con validacion humana.
- Enriquecimiento de datos en pipelines ETL: integrado via vLLM con salidas JSON por esquema, permite transformar lotes de documentos en registros estructurados con temperatura 0 para reproducibilidad.
- Prototipado rapido de agentes de extraccion: al desplegarse con `vllm serve` y el cliente OpenAI, se puede conectar a un orquestador que valide el JSON contra el esquema antes de persistirlo.
- Procesamiento por lotes en una sola GPU: con 10 GB de pesos FP8 y una latencia media de 0,78 s en la evaluacion publica (una RTX PRO 6000, una peticion a la vez), es viable para cargas moderadas en hardware de una sola GPU.

## Benchmarks y rendimiento

Leaderboard privado del desafio (cuatro submissions de la misma coleccion):

| Modelo | Overall | Texto | Imagen | Audio | E2E medio | Score final |
|---|---:|---:|---:|---:|---:|---:|
| s1-35b-pruned-fp8-v3 | 73,89% | 86,9% | 68,2% | 30,4% | 10,1 s | 73,15% |
| s1-35b-pruned-fp8 | 73,90% | 86,8% | 68,4% | 30,6% | 10,2 s | 73,12% |
| s1-extract | 74,33% | 81,9% | 66,4% | 33,3% | 13,1 s | 72,55% |
| s1-extract-v5 | 72,07% | 84,4% | 67,8% | 29,2% | 17,0 s | 69,18% |

Evaluacion publica (130 ejemplos de practica, una RTX PRO 6000, una peticion a la vez, esquema JSON, temperatura 0, limite de 2.048 tokens de respuesta):

| Overall estimado | Precision de valor | Texto | OCR | Transcripciones | Latencia media | Respuestas al limite |
|---:|---:|---:|---:|---:|---:|---:|
| 75,81% | 65,7% | 84,9% | 66,8% | 46,1% | 0,78 s | 0/130 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB solo para los pesos en FP8; hay que anadir la cache KV, que con contexto de 32K y arquitectura MoE puede requerir varios GB adicionales segun el numero de peticiones concurrentes.
- GPU recomendadas: NVIDIA RTX PRO 6000 (usada en la evaluacion publica), A100, H100 y GPUs con soporte de FP8 por bloques en vLLM.
- Cabe en GPU de consumo con 16 GB o mas (por ejemplo RTX 4080/4090) si se limita la longitud de contexto y la concurrencia; en 12 GB es ajustado y depende de la cache KV.
- Opciones de despliegue: vLLM es la opcion documentada, con una build que soporte Qwen3.5 MoE y el formato FP8 del modelo. No se documenta soporte en llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 0,78 s de media por peticion en la evaluacion publica con una peticion concurrente; 10,1 s de media end-to-end en el leaderboard privado. El autor advierte que los tiempos de practica no predicen la latencia a longitud de contexto completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (privado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1-35b-pruned-fp8-v3 | 8,97 mil millones | 262.144 | 73,89% | Apache 2.0 | Hugging Face |
| s1-35b-pruned-fp8 | no disponible | no disponible | 73,90% | Apache 2.0 | Hugging Face |
| s1-extract | no disponible | no disponible | 74,33% | no disponible | Hugging Face |
| s1-extract-v5 | no disponible | no disponible | 72,07% | no disponible | Hugging Face |

No se dispone de datos de modelos externos comparables (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Un esquema JSON puede forzar la estructura y aun asi producir valores incorrectos; hay que validar importes, fechas e identificadores contra la fuente.
- Precision baja en transcripciones (46,1% en la evaluacion publica) y en audio (30,4% en el leaderboard privado); no es adecuado para extraccion automatica sin revision en esos dominios.
- En transcripciones largas puede fallar la atribucion de hablantes y omitir elementos.
- Si una respuesta termina en el limite de tokens, debe tratarse como incompleta.
- El modelo no procesa imagenes ni audio directamente: la entrada es texto, por lo que requiere un OCR o transcripcion previos.
- Los resultados del leaderboard privado provienen de una sola submission por modelo y estan redondeados, por lo que diferencias de 0,03 puntos no son significativas.
- La evaluacion publica se uso para seleccion de modelo, lo que puede introducir sesgo de seleccion respecto al conjunto privado.
- No se documentan sesgos especificos ni cobertura de idiomas; la licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la licencia del modelo base Qwen3.5-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GarvinBhati/s1-35b-pruned-fp8-v3
- Commit de la submission: https://huggingface.co/GarvinBhati/s1-35b-pruned-fp8-v3/tree/a81f6b0ebbfacabf66161d7f9fc9696dfe21ec31
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Submission s1-35b-pruned-fp8: https://huggingface.co/GarvinBhati/s1-35b-pruned-fp8
- Submission s1-extract: https://huggingface.co/GarvinBhati/s1-extract
- Submission s1-extract-v5: https://huggingface.co/GarvinBhati/s1-extract-v5
- Dataset de practica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Desafio: https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026
- Documentacion de salidas estructuradas en vLLM: https://docs.vllm.ai/en/latest/features/structured_outputs/
