# danny2507/ai-thuc-chien-2026-qwen36-27b-capyura-lora

## Resumen

CapyURA es un adaptador LoRA (rango 32) entrenado sobre el modelo base Qwen/Qwen3.6-27B, publicado por el usuario danny2507 en Hugging Face. El adaptador se ha afinado mediante SFT durante 2 epocas sobre un conjunto de 22.743 lineas en vietnamita orientadas a dominios de administracion publica, legislacion, imagenes y video. El entrenamiento parte de un adaptador intermedio de 144 pasos procedente de una pasada previa sobre un corpus mas amplio que incluia 609 preguntas de los modulos 6.3 y 6.4 generadas por GPT y Claude.

El modelo esta disenado para tareas de evaluacion de tipo "examen" (ai-thuc-chien) con modulos M1 a M5 que cubren razonamiento, extraccion estructurada JSON, OCR de documentos, comprension de formularios, NER y llamadas a herramientas. El modo de pensamiento (etiquetas think) esta desactivado por defecto y se activa cuando `reasoning_effort` es medium o high. El repositorio ocupa 0,9 GB y contiene pesos en formato safetensors compatibles con PEFT.

Su relevancia radica en que demuestra un flujo de trabajo completo de adaptacion de bajo coste (LoRA) sobre un modelo de 27B para tareas administrativas y legales en vietnamita, con un benchmark interno amplio (1.863 preguntas) que compara el modelo base, el modelo afinado con y sin thinking, y un checkpoint MoE de Gemma ya evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.6-27B) con adaptador LoRA r32 |
| Parametros totales | 27B (modelo base); adaptador LoRA de 0,9 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT), base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-27B en la revision `1cda14dd71a3f47115850eb790f416f165da1cb5`. Se trata de un LoRA de rango 32 entrenado con SFT durante 2 epocas sobre 22.743 lineas en vietnamita que cubren administracion publica, legislacion, imagenes y video. El punto de partida no es el modelo base directamente, sino un adaptador de 144 pasos procedente de una pasada previa sobre un conjunto de datos mas amplio que contenia 609 preguntas de los modulos 6.3 y 6.4 generadas por GPT y Claude. El conjunto de datos de entrenamiento simplificado esta publicado en Hugging Face.

El modelo base Qwen3.6-27B es un modelo multimodal de texto e imagen (`AutoModelForImageTextToText`), lo que explica que el adaptador cubra tareas de OCR, deteccion de regiones (bbox) y comprension de formularios. El modo de pensamiento se controla mediante `reasoning_effort`: desactivado por defecto, se activa con medium o high. El autor publica un system prompt especifico (`serving/system_prompt.txt`) y una carpeta `serving/` con la configuracion de despliegue.

## Capacidades

- Generacion de texto y razonamiento en vietnamita, con modo de pensamiento activable.
- Extraccion estructurada en JSON (json_exact, json_action, json_tool_arguments) para tareas administrativas y legales.
- Comprension de imagenes y documentos: OCR (mcocr), TableVQA, deteccion de regiones con bbox_iou y bbox_iou_by_type.
- Reconocimiento de entidades nombradas (NER) en textos legales y administrativos.
- Llamada a herramientas y funciones (tool calling) con argumentos JSON; el modulo M5 incluye pruebas de `json_tool_arguments` sobre VNFC.
- Respuesta a preguntas de opcion multiple (mcq) en dominios legales (vlegal, gplx, vlsp, zalo).
- Procesamiento de formularios sinteticos y documentos con campos estructurados (fields).
- Capacidad multimodal heredada del modelo base (texto e imagen).

## Casos de uso

- Tramitacion administrativa automatizada: el adaptador extrae campos estructurados de documentos oficiales (modulo 1.4, `test_congvan` con 96,9 % en fields) y genera JSON valido para integrarlo en sistemas de gestion documental.
- Analisis de documentos legales: responde preguntas de opcion multiple sobre normativa vietnamita (vlegal, vlsp) y realiza NER sobre textos legales (modulo 5.1, `test_anle`).
- Digitalizacion de formularios: detecta regiones y campos en formularios sinteticos y documentos escaneados (bbox_iou_by_type, modulo 6.1), util para pipelines de captura de datos.
- OCR y comprension de tablas: extrae texto de imagenes (mcocr) y responde preguntas sobre tablas (TableVQA), aplicable a digitalizacion de expedientes.
- Asistentes con llamada a herramientas: genera argumentos JSON para funciones (modulo 7, `test_vnfc` con 87,5 % en mix2b) y puede integrarse en agentes que consulten APIs administrativas.
- Clasificacion y respuesta a preguntas tipo examen: el benchmark interno (modulos M1-M5) simula pruebas de oposicion o certificacion, por lo que sirve para preparacion automatizada de examenes.
- Analisis de imagenes y video: el modelo base es multimodal y el adaptador se entreno con datos de imagen y video, aunque el benchmark publicado se centra en imagen.

## Benchmarks y rendimiento

El autor publica un benchmark interno de 1.863 preguntas organizado en modulos M1 a M5. La tabla siguiente resume los totales por modulo (TB) para las seis configuraciones evaluadas: `qwen-base`, `qwen-base-thi`, `qwen-base-thi-think`, `mix2b-thi`, `mix2b-thi-think` y `moe` (checkpoint MoE de Gemma ya evaluado).

| Modulo | qwen-base | qwen-base-thi | qwen-base-thi-think | mix2b-thi | mix2b-thi-think | moe |
|---|---|---|---|---|---|---|
| TB M1 | 60,4 | 61,5 | 70,0 | 72,5 | 75,5 | 77,7 |
| TB M2 | 60,0 | 57,9 | 47,6 | 65,9 | 64,2 | 80,2 |
| TB M3 | 35,3 | 26,7 | 32,7 | 71,6 | 68,0 | 86,8 |
| TB M4 | 43,7 | 50,2 | 48,2 | 76,3 | 74,9 | 80,8 |
| TB M5 | 65,3 | 66,0 | 59,3 | 78,9 | 76,7 | 92,2 |
| TB todos los modulos | 52,9 | 52,5 | 51,6 | 73,0 | 71,9 | 83,6 |

Resultados destacados del adaptador `mix2b-thi` frente al modelo base:

| Tarea | Test | qwen-base | mix2b-thi | moe |
|---|---|---|---|---|
| M2 6.2 json_exact | test | 75,0 | 100,0 | 100,0 |
| M3 1.3 json_exact | test | 32,5 | 100,0 | 100,0 |
| M3 1.6 bbox_iou | test | 60,0 | 100,0 | 100,0 |
| M4 4.1 json_exact | test | 5,0 | 100,0 | 100,0 |
| M5 5.1 test_agy json_exact | test_agy | 57,5 | 100,0 | 97,5 |
| M5 7 test_vnfc json_tool_arguments | test_vnfc | 57,5 | 87,5 | 95,0 |

El autor indica que la velocidad de generacion medida es de 66 token/s por peticion y que la regla de configuracion es activar thinking solo cuando la puntuacion sube 3 puntos o mas, con `max_tokens` igual a 1,5 veces el p99 de tokens de salida redondeado al alza a multiplos de 256. No se han publicado resultados de benchmarks externos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base tiene 27B parametros en bfloat16 (aproximadamente 54 GB de pesos) y el adaptador ocupa 0,9 GB.
- GPU recomendadas: no disponible; por tamano del modelo base, se requiere al menos una GPU con 80 GB (A100, H100) para inferencia en bfloat16 sin cuantizar.
- Cabida en GPU de consumo: no disponible; con cuantizacion a 4 bits el modelo base de 27B rondaria 14-16 GB, pero el autor no publica datos de cuantizacion.
- Opciones de despliegue: el autor publica una carpeta `serving/` y un `system_prompt.txt`, pero no detalla si usa vLLM, llama.cpp, Ollama o TGI. El codigo de ejemplo usa `transformers` con `PeftModel` y `merge_and_unload()`.
- Latencia y throughput: 66 token/s por peticion segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CapyURA (LoRA sobre Qwen3.6-27B) | 27B + LoRA r32 | no disponible | TB global 73,0 (mix2b-thi) | no disponible | Hugging Face, 0 descargas |
| Qwen3.6-27B base | 27B | no disponible | TB global 52,9 | no disponible | Hugging Face |
| Checkpoint MoE de Gemma (moe) | no disponible | no disponible | TB global 83,6 | no disponible | no disponible |
| mix2b-thi-think | 27B + LoRA | no disponible | TB global 71,9 | no disponible | no disponible |

La comparativa se limita a las configuraciones incluidas en el propio benchmark del autor. No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el benchmark interno mide exactitud en tareas cerradas, no la tasa de alucinacion en generacion abierta.
- Limitaciones de idioma: el adaptador esta entrenado solo en vietnamita (`language: [vi]`); no se garantiza un rendimiento correcto en otros idiomas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar si permite uso comercial. Conviene verificar la licencia del modelo base Qwen3.6-27B y del adaptador antes de usarlo en produccion.
- Caveat de produccion: el adaptador depende de una revision concreta del modelo base (`1cda14dd71a3f47115850eb790f416f165da1cb5`); usar otra revision puede degradar el rendimiento.
- El modo de pensamiento desactivado por defecto implica que, sin ajustar `reasoning_effort`, el modelo no activa la cadena de razonamiento, lo que afecta a tareas de razonamiento complejo.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.
- El benchmark es interno y disenado por el autor; no es directamente comparable con benchmarks publicos estandar.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/danny2507/ai-thuc-chien-2026-qwen36-27b-capyura-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento simplificado: https://huggingface.co/datasets/danny2507/ai-thuc-chien-2026-qwen36-capyura-data-simplified
- Resultados de busqueda web: no relevantes (las URLs devueltas corresponden a impots.gouv.fr y no guardan relacion con el modelo).
