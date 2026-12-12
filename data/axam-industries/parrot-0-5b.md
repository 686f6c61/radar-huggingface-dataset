# Axam-industries/Parrot-0.5B

## Resumen

Parrot-0.5B es un modelo de lenguaje ultracompacto de aproximadamente 470 millones de parámetros desarrollado por Axam Industries. Se trata de un transformer con bucles (looped transformer, clase `NanbeigeForCausalLM`) de 22 capas físicas ejecutadas en dos pasadas, lo que da 44 capas efectivas, con un vocabulario de 166.144 tokens y una ventana de contexto de 32K. Se ha obtenido mediante poda estructurada ponderada por activaciones y destilación de conocimiento profesor-alumno a partir de Condor-3B (a su vez derivado de Nanbeige4.3-3B), seguida de un pulido con cuantización INT4 Block-32 QAD. En la práctica supone una compresión de aproximadamente 9x respecto al modelo de 3B del que procede.

El modelo está pensado para inferencia en el borde (edge) con requisitos de memoria mínimos: cabe en torno a 513 MiB de VRAM en GGUF Q4_K_M y funciona en CPU pura con ONNX INT8 en unos 2,2 GB de RAM. Su rasgo diferencial es que el soporte de tool calling viene desactivado de fábrica: se ha entrenado con un objetivo de verosimilitud negativa (NPO) a nivel de raíz contra los tokens `<tool_call>` y `</tool_call>`, con neutralización de las filas correspondientes en `lm_head` y una plantilla de chat sin herramientas, de modo que no emite llamadas a funciones de forma espuria.

Es relevante ahora porque cubre el nicho de los modelos de menos de 1 GB que deben ejecutarse en GPUs de gama de entrada, portátiles, placas SBC o contenedores con memoria restringida, priorizando velocidad y huella sobre razonamiento complejo multi-paso. Se distribuye en GGUF (Q4_K_M, Q8_0), ONNX (INT8 y FP16 para CPU, con 44 ranuras explícitas de caché KV) y safetensors en BF16, bajo licencia Apache 2.0 y con soporte de inglés y español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), clase `NanbeigeForCausalLM`; 22 capas fisicas x 2 bucles = 44 capas efectivas |
| Parametros totales | 470.070.272 (~470,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (con imatrix), GGUF Q8_0, ONNX INT8, ONNX FP16, BF16 safetensors; pulido INT4 Block-32 QAD |
| Idiomas soportados | Ingles y espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M, Q8_0), ONNX (INT8, FP16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles: 22 capas fisicas que se reutilizan en dos pasadas para dar 44 capas efectivas, con un vocabulario de 166.144 tokens y contexto de 32K. El modelo se construyo mediante poda estructurada ponderada por activaciones sobre Condor-3B, seguida de destilacion de conocimiento profesor-alumno, y un pulido posterior con cuantizacion INT4 Block-32 QAD. El resultado es una compresion de aproximadamente 9x respecto al modelo de 3B original.

El entrenamiento incorpora un mecanismo especifico para suprimir el tool calling: un objetivo de verosimilitud negativa (NPO) a nivel de raiz aplicado a los tokens `<tool_call>` y `</tool_call>` (IDs 166105 y 166106), junto con la neutralizacion de las filas correspondientes en la cabeza de salida `lm_head` y una plantilla de chat limpia sin herramientas. El autor declara cero fugas de tool calling verificadas. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 32K tokens.
- Completado de texto de baja latencia, con velocidades declaradas de 328,5 tok/s en generacion y 7.551,9 tok/s en procesamiento de prompt (GGUF Q4_K_M sobre RTX 3070).
- Inferencia en CPU pura mediante ONNX Runtime INT8, con 29,4 tok/s medidos en un Ryzen 7 5700.
- Soporte bilingue ingles y espanol.
- Tool calling desactivado por diseno: el modelo no emite llamadas a funciones y la plantilla de chat omite esquemas de herramientas.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Completado de texto de baja latencia en el borde: con 513 MiB de VRAM en Q4_K_M y 328,5 tok/s en una RTX 3070, es adecuado para autocompletado en editores, terminales o interfaces interactivas donde la latencia percibida es critica.
- Enrutamiento y clasificacion ligeros: su tamano y velocidad permiten usarlo como clasificador o enrutador de intenciones dentro de un pipeline mayor, derivando las peticiones complejas a modelos de mayor capacidad.
- Despliegue en CPU sin GPU: la variante ONNX INT8 funciona con unos 2,2 GB de RAM y 29,4 tok/s, lo que lo hace viable en servidores sin acelerador, portatiles modestos o placas SBC.
- Prototipado rapido en local: al caber en GPUs de gama de entrada y en contenedores con poca memoria, sirve para validar flujos conversacionales antes de escalar a modelos mayores.
- Generacion de texto en espanol e ingles en entornos con memoria restringida: por ejemplo, resumenes cortos, respuestas plantilla o generacion de variaciones de texto en aplicaciones moviles o embebidas.
- Asistentes conversacionales simples sin herramientas: gracias a la supresion verificada de tool calling, es apropiado para chatbots de dominio acotado donde no se desea que el modelo intente invocar funciones externas.
- Inferencia por lotes de alto rendimiento en hardware modesto: los 7.551,9 tok/s de procesamiento de prompt permiten procesar contextos largos de forma economica en tareas de extraccion o etiquetado.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Valor | Entorno |
|---|---|---|
| Velocidad de generacion GGUF Q4_K_M | 328,5 tok/s | RTX 3070 |
| Velocidad de prompt GGUF Q4_K_M | 7.551,9 tok/s | RTX 3070 |
| Velocidad de generacion ONNX INT8 | 29,4 tok/s | Ryzen 7 5700 (CPU) |
| Precision en suite unificada de 8 tareas | 25% (2/8) | GGUF Q4_K_M |
| Fugas de tool calling | 0 | Verificado por el autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~513 MiB en GGUF Q4_K_M, ~686 MiB en GGUF Q8_0; 2 GB o mas en BF16 safetensors.
- RAM para CPU: 1-2 GB en GGUF, 2,5 GB o mas en ONNX INT8 (2.233 MiB RSS medidos), 5,5 GB o mas en ONNX FP16 (4.978 MiB RSS medidos).
- GPU recomendadas: cualquier GPU consumer con 1 GB o mas de VRAM; el autor reporta mediciones en RTX 3070. Tambien funciona en A100, H100 y GPUs de gama de entrada sin problema de capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, incluidas las de gama baja.
- Opciones de despliegue: llama.cpp y llama-server (API compatible con OpenAI), ONNX Runtime, Hugging Face Transformers con PyTorch. El autor no menciona vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 328,5 tok/s de generacion y 7.551,9 tok/s de prompt en Q4_K_M sobre RTX 3070; 29,4 tok/s en ONNX INT8 sobre CPU Ryzen 7 5700.
- Tamano en disco: 307,6 MB (Q4_K_M), 480,2 MB (Q8_0), 774,3 MB (ONNX INT8), 1.221,9 MB (ONNX FP16), 897 MB (safetensors BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Parrot-0.5B | ~470 M | 32K | Apache 2.0 | GGUF, ONNX, safetensors | Tool calling desactivado por diseno; bilingue en/es |
| Qwen2.5-0.5B | ~494 M | 32K | Apache 2.0 | safetensors, GGUF, ONNX | Referencia de la categoria; soporte multilingue amplio y tool calling |
| SmolLM2-360M | ~360 M | 8K | Apache 2.0 | safetensors, GGUF, ONNX | Enfocado a edge; contexto menor |
| Nanbeige4.3-3B (modelo base) | ~3 B | no disponible | Apache 2.0 | safetensors | Profesor del que deriva Parrot; mayor capacidad y huella |

Los datos de rendimiento de los modelos comparables no se incluyen en la informacion disponible; la comparacion se limita a parametros, contexto, licencia y formatos.

## Limitaciones y advertencias

- Precision declarada del 25% (2 de 8 tareas) en la suite propia del autor: el modelo prioriza velocidad y huella sobre razonamiento complejo, y no es adecuado para tareas multi-paso exigentes.
- Riesgo de alucinacion elevado por su escala (0,5B tras una compresion de 9x), especialmente en dominios especializados.
- Tool calling y function calling no estan soportados y se suprimen activamente; no debe emplearse en flujos que dependan de invocacion de funciones.
- Idiomas limitados a ingles y espanol; no se documenta cobertura adicional.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- Licencia Apache 2.0: permite uso comercial con atribucion; debe conservarse el aviso de licencia y la atribucion a Nanbeige y Axam Industries.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Axam-industries/Parrot-0.5B
- Modelo base intermedio: https://huggingface.co/Axam-industries/Condor-3B
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Artefactos incluidos en el repositorio: `Parrot_0.5b-Q4_K_M.gguf`, `Parrot_0.5b-Q8_0.gguf`, `onnx/parrot_0.5b_int8.onnx`, `onnx/parrot_0.5b_fp16.onnx`, `model.safetensors`, `chat_template.jinja`, `tokenizer_config.json`, `LICENSE`
