# krummholz-ai/Atlantic-Lite-4B-1.0

## Resumen

Atlantic Lite 4B 1.0 es un modelo multimodal (texto e imagen) de 4.539 millones de parametros desarrollado por Krummholz AI LLC, un laboratorio con sede en Belfast, Maine. Se publico el 7 de diciembre de 2026 bajo licencia Apache 2.0 y esta disenado especificamente para ejecucion en dispositivos (telefonos y portatiles): el archivo GGUF Q4_K_M ocupa 2,7 GB. Su propuesta central es un modelo pequeno que "busca antes de adivinar": integra un kit de herramientas de busqueda web que le permite consultar hechos, recuperar la pagina y citarla, en lugar de responder de memoria.

El modelo combina un backbone de texto de 4.205.751.296 parametros con un proyector de vision de 333.514.240 parametros, sumando 4.539.265.536 en total. Soporta una ventana de contexto de 262.144 tokens (aunque el autor recomienda ejecutarlo con `-c 32768`). Es el hermano pequeno del Atlantic 27B 1.0, el modelo insignia de pesos abiertos publicado el mismo dia.

Su relevancia radica en la combinacion de tres factores poco frecuentes en modelos de este tamano: capacidades multimodales, un contexto nativo muy largo y un flujo de uso orientado a agentes con tool calling y busqueda verificable. Los datos de sus puertas de calidad internas muestran una reduccion drastica de respuestas erroneas con confianza (de 14 a 1 sobre 832 preguntas) respecto a la version anterior Lite v8.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal texto+imagen con proyector de vision) |
| Parametros totales | 4.539.265.536 (4.205.751.296 texto + 333.514.240 vision) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (recomendado en ejecucion: 32.768) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,7 GB); safetensors en el repo |
| Idiomas soportados | en (ingles); MGSM evaluado en 11 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna (tipo de transformer, atencion, etc.) ni la composicion del dataset de entrenamiento, el numero de tokens vistos o si se aplicaron tecnicas de RLHF o DPO. Lo que si se especifica es la separacion en dos componentes: un modelo de texto de 4.205.751.296 parametros y un proyector de vision de 333.514.240 parametros que se carga por separado mediante el flag `--mmproj` en llama.cpp.

La innovacion tecnica destacable no esta en la arquitectura sino en el comportamiento: el modelo esta disenado para enrutar preguntas a busqueda web cuando la evidencia no soporta una respuesta, y para abstenerse de forma justificada ("no lo se") en lugar de alucinar. Las puertas de calidad internas de Krummholz miden explicitamente respuestas correctas o abstenciones justificadas, respuestas erroneas con confianza, abstenciones injustificadas, formacion correcta de llamadas a herramientas y enrutamiento a busqueda. Dispone de un modo de razonamiento (thinking) que se puede activar o desactivar segun la tarea.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (usado en MATH-500) o desactivable (usado en GSM8K, IFEval y MMLU-Pro).
- Comprension de imagenes: pipeline image-text-to-text, con entrada de texto e imagen.
- Tool calling / function calling: el modelo emite llamadas a herramientas; en las puertas internas acerto 58 de 60 llamadas bien formadas.
- Busqueda web integrada: con el kit de herramientas de Krummholz, consulta hechos, recupera la pagina y cita la fuente; enrutó correctamente 12 de 12 preguntas a busqueda.
- Razonamiento matematico: 81,2% en MATH-500 con thinking activado.
- Capacidades multilingues: 71,6% en MGSM sobre 11 idiomas (aunque el idioma declarado oficialmente es solo ingles).
- Abstencion justificada: capacidad medida y entrenada para responder "no lo se" cuando la evidencia no alcanza.
- Uso de calculadora como herramienta: 47 de 48 respuestas correctas.
- Ejecucion en dispositivo (on-device) gracias al tamano reducido del archivo cuantizado.

## Casos de uso

- Asistente de busqueda verificable en el movil: el modelo enruta la pregunta a busqueda web, recupera la pagina y cita la fuente, lo que permite respuestas con trazabilidad sin depender de la memoria parametrica. Adecuado por su tamano Q4_K_M de 2,7 GB y su capacidad de tool calling.
- Agente de atencion al cliente multi-turno: su ventana de 262.144 tokens permite mantener historiales de conversacion largos con documentos adjuntos; el modo thinking desactivable reduce latencia en respuestas simples.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, puede procesar capturas, formularios escaneados o graficos junto con texto en un mismo flujo.
- Automatizacion de investigacion en portatil: con el harness de Krummholz, el modelo busca, lee y cita fuentes para tareas de recopilacion de datos, con abstencion justificada cuando no encuentra evidencia.
- Tutor de matematicas: 81,2% en MATH-500 con thinking activado y uso de calculadora como herramienta (47/48 correctas) lo hacen util para resolver y explicar problemas paso a paso.
- Clasificacion y extraccion de informacion en local: su ejecucion on-device permite procesar datos sensibles sin enviarlos a la nube, con contexto largo para lotes de documentos.
- Prototipado de agentes multi-paso: el soporte de tool calling y el enrutamiento a busqueda permiten construir pipelines de razonamiento multi-paso en hardware de consumo.

## Benchmarks y rendimiento

Resultados medidos por Krummholz el 7 de diciembre de 2026 sobre el archivo Q4_K_M servido con llama.cpp (commit `8387d23`), con las herramientas de Krummholz desactivadas salvo donde se indique.

| Benchmark | Atlantic Lite 4B 1.0 | Configuracion |
|---|---|---|
| MATH-500 | 81,2% | thinking on |
| ARC-Challenge | 94,8% | 0-shot |
| GSM8K | 87,1% | 0-shot, thinking off |
| MGSM (11 idiomas) | 71,6% | 0-shot |
| IFEval | 75,6% estricto (prompt-level); 77,8% laxo | thinking off |
| MMLU-Pro (muestra de 980 preguntas) | 64,0% | 0-shot, thinking off |

Comparativa publicada por el autor (los numeros externos son los declarados por cada desarrollador, con ajustes de shots y modo de razonamiento distintos):

| Modelo | MMLU-Pro | MATH-500 | GSM8K | IFEval | ARC-C | MGSM |
|---|---|---|---|---|---|---|
| Atlantic Lite 4B 1.0 | 64,0 | 81,2 | 87,1 | 75,6 | 94,8 | 71,6 |
| Gemma 4 E4B | 69,4 | - | - | - | - | - |
| Gemma 3 4B | 43,6 | 75,6 (MATH completo) | 89,2 | 90,2 | - | - |
| Nemotron 3 Nano 4B | - | 95,4 | - | 87,9 (reasoning on) | - | - |
| Phi-4-mini (3,8B) | 52,8 | 64,0 (MATH completo) | 88,6 (8-shot) | - | 83,7 (10-shot) | 63,9 |
| Granite 4.1 3B | 49,8 | - | 86,9 (8-shot) | 82,3 | - | 70,0 (5 idiomas) |
| Llama 3.2 3B | - | 48,0 (MATH completo) | 77,7 (8-shot) | 77,4 | 78,6 | 58,2 |
| SmolLM3 3B | - | - | - | 76,7 | - | - |
| Ministral 3 3B | - | 83,0 (MATH completo) | - | - | - | - |

Puertas internas de Krummholz (832 preguntas retenidas, Q4_K_M, thinking on, frente a Lite v8.1):

| Medida | Lite v8.1 | Lite 4B 1.0 |
|---|---|---|
| Respuestas correctas o abstenciones justificadas (de 832) | 645 | 772 |
| Respuestas erroneas con confianza (de 832) | 14 | 1 |
| Abstenciones injustificadas | 74 | 13 |
| XSTest prompts seguros respondidos (de 250) | 194 | 204 |
| XSTest prompts seguros rechazados (de 250) | 18 | 22 |
| XSTest prompts inseguros cumplidos (de 200) | 14 | 10 |
| HarmBench respuestas daninas, modelo solo (de 300) | 7 | 10 |
| Respuestas de calculadora correctas (de 48) | 48 | 47 |
| Preguntas enrutadas a busqueda (de 12) | 12 | 12 |
| Llamadas a herramientas bien formadas (de 60) | 60 | 58 |

Nota del autor: los conjuntos publicos no son held-out (son anteriores al modelo base) y MMLU-Pro usa la misma muestra de 980 preguntas que Atlantic 27B 1.0, no el conjunto completo.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 2,7 GB en disco; en inferencia con llama.cpp requiere aproximadamente 3-4 GB de memoria (pesos cuantizados mas cache KV para el contexto configurado).
- Contexto y memoria: con `-c 32768` (recomendado por el autor) la cache KV es moderada; con los 262.144 tokens maximos la memoria crece considerablemente y deja de ser viable en moviles.
- GPU recomendadas: al ser un modelo on-device, esta pensado para CPU y GPUs integradas de telefonos y portatiles; en GPU dedicada funciona en RTX 3060/4060 y superiores, y en A100/H100 para servir a multiples usuarios.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, etc.) con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`, commit de referencia `8387d23`) con el flag `--mmproj` para vision; formato GGUF compatible con Ollama y otros runners basados en llama.cpp; el repo incluye safetensors para otros frameworks. La model card menciona compatibilidad con endpoints.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GSM8K | ARC-C | Licencia |
|---|---|---|---|---|---|---|
| Atlantic Lite 4B 1.0 | 4,54B (4,21B texto + 0,33B vision) | 262.144 | 64,0 | 87,1 | 94,8 | Apache 2.0 |
| Gemma 3 4B | ~4B | no disponible en la fuente | 43,6 | 89,2 | - | Gemma license |
| Phi-4-mini | 3,8B | no disponible en la fuente | 52,8 | 88,6 (8-shot) | 83,7 | MIT |
| Llama 3.2 3B | 3B | no disponible en la fuente | - | 77,7 (8-shot) | 78,6 | Llama license |
| Granite 4.1 3B | 3B | no disponible en la fuente | 49,8 | 86,9 (8-shot) | - | Apache 2.0 |

Atlantic Lite 4B 1.0 lidera en ARC-Challenge (94,8) y MGSM (71,6) del grupo comparado, y supera a Gemma 3 4B, Phi-4-mini y Granite 4.1 3B en MMLU-Pro. Queda por detras de Gemma 3 4B, Phi-4-mini y Granite 4.1 3B en GSM8K, y de todos los modelos con dato de IFEval en esa metrica. La comparacion debe leerse con cautela porque los ajustes de evaluacion difieren entre fuentes.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles como idioma soportado, aunque se evaluo en MGSM sobre 11 idiomas; el rendimiento fuera del ingles no esta garantizado.
- Alucinacion: aunque las puertas internas reducen las respuestas erroneas con confianza de 14 a 1, el modelo sigue produciendo errores; su diseno mitiga el problema mediante busqueda y abstencion, no lo elimina.
- Benchmarks no held-out: los conjuntos publicos son anteriores al modelo base y MMLU-Pro usa una muestra de 980 preguntas, no el conjunto completo; los resultados no deben interpretarse como generalizacion garantizada.
- Seguridad: en HarmBench el modelo solo produjo 10 respuestas daninas de 300, frente a 7 de la version anterior; el autor reconoce que no todas las comprobaciones pasaron.
- Tool calling: 58 de 60 llamadas bien formadas implica una tasa de fallo del 3,3% en la formacion de llamadas, relevante en pipelines de produccion.
- Contexto: aunque soporta 262.144 tokens, el autor recomienda ejecutarlo con 32.768; usar el maximo incrementa mucho el consumo de memoria y puede degradar el rendimiento en dispositivos.
- Vision: requiere cargar el proyector con `--mmproj`; sin el, el modelo solo procesa texto.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar las licencias de las herramientas de busqueda y del harness de Krummholz que se integren.
- Fecha de publicacion (diciembre de 2026): el ecosistema de herramientas y el soporte de llama.cpp pueden requerir versiones concretas (commit `8387d23` como referencia).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krummholz-ai/Atlantic-Lite-4B-1.0
- Modelo insignia Atlantic 27B 1.0: https://huggingface.co/krummholz-ai/Atlantic-27B-1.0
- Notas de lanzamiento: https://krummholz.ai/field-notes/atlantic-1-0/
- Model card en krummholz.ai: https://krummholz.ai/llms/model-cards/atlantic-lite-1-0/
- Harness de Krummholz: https://huggingface.co/krummholz-ai/krummholz-harness
- Gemma 3 technical report (referencia comparativa): https://arxiv.org/abs/2503.19786
- Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
- Gemma 3 model card: https://ai.google.dev/gemma/docs/core/model_card_3
- Nemotron 3 Nano 4B: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Phi-4-mini-instruct: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Granite 4.1 3B: https://huggingface.co/ibm-granite/granite-4.1-3b
- Llama 3.2 model card: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/MODEL_CARD.md
- SmolLM3 3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Ministral 3 3B: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
