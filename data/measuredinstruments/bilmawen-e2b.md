# measuredinstruments/bilmawen-e2b

## Resumen

BILMAWEN E2B (v0.1.0) es un modelo de traduccion y transliteracion especializado en dariya marroqui, desarrollado por Nathaniel Gibson y su equipo de agentes en Measured Instruments. Se construye como un ajuste fino mediante LoRA sobre `google/gemma-4-E2B-it` (revision `4adf15748de9e1a0097b6274cee9c15836c41c37`), y traduce frases cortas de dariya cotidiana hacia y desde ingles, espanol y frances, tanto en alfabeto arabe como en "Arabi" (transliteracion latina con digitos 3, 7 y 9, tambien llamada Arabizi), ademas de convertir palabras de dariya entre ambos sistemas de escritura.

El modelo esta disenado para despliegue en dispositivo ("on-device"): su variante cuantizada a 4 bits con matriz de importancia ocupa 3,42 GB en formato GGUF, lo que lo hace viable en moviles y equipos de gama consumer. El autor lo presenta como el miembro mas pequeno de una familia de modelos para lenguas marroquies, con el objetivo de cubrir un nicho poco atendido por los modelos generalistas: la dariya escrita en alfabeto latino informal, que rara vez aparece en corpus de entrenamiento convencionales.

Es relevante ahora porque la dariya marroqui tiene escasa cobertura en modelos abiertos, y este proyecto publica el adaptador LoRA (rango 16), el checkpoint fusionado en bf16, varias cuantizaciones GGUF, la matriz de importancia y la receta de entrenamiento con huella sha256 de los datos. El autor advierte explicitamente de que todas las metricas miden cercania al curso usado para entrenar, no correccion linguistica validada por hablantes nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 E2B) con adaptador LoRA de rango 16 en el decoder de texto |
| Parametros totales | 2,3B efectivos; 5,1B incluyendo embeddings (segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 4096`) |
| Tipos de cuantizacion | bf16, Q6_K, Q4_K_M con matriz de importancia (imat), Q4_K_M sin imat |
| Idiomas soportados | ary (dariya marroqui), en, fr, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado y adaptador LoRA), GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y aplica un ajuste fino LoRA de rango 16 limitado al decoder de texto. El adaptador se entrena sobre el curso de dariya de la aplicacion Wakha, complementado con lineas "hacia dariya" seleccionadas por un modelo mayor del propio equipo (etiquetadas). El entrenamiento usa un unico turno de usuario, sin system prompt y con el modo de razonamiento desactivado (etiquetas think deshabilitadas), y la evaluacion se realiza con decodificacion greedy (temperatura 0) conservando la primera linea de la respuesta.

El repositorio publica el adaptador como fuente de verdad (97 MB), el checkpoint fusionado en bf16 (10,2 GB), un GGUF sin perdida (9,27 GB) desde el que se recomienda cuantizar, y una matriz de importancia de 5,7 MB generada con 2.000 filas de entrenamiento para producir la cuantizacion Q4_K_M-imat de 3,42 GB. La receta (`RECIPE.json`) incluye la revision base, la huella sha256 de los datos de entrenamiento, los ajustes y las puntuaciones de dev y test, y `checks/sha256.txt` verifica todos los ficheros del repositorio.

## Capacidades

- Traduccion de frases cortas de dariya a ingles, espanol y frances, y a la inversa.
- Transliteracion de dariya entre alfabeto arabe y Arabi (latino con digitos 3, 7 y 9).
- Definicion del significado de palabras de dariya en frances (y, por extension, en los idiomas soportados).
- Manejo de tareas mediante lineas de instruccion en lenguaje natural (formato de prompt de un solo turno).
- Generacion de texto y conversacion basica heredadas del modelo base.
- Capacidad de imagen-a-texto declarada en los tags del repositorio (`image-text-to-text`), aunque la model card no detalla su uso ni su evaluacion.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Traduccion asistida en atencion al cliente marroqui: el modelo convierte mensajes de clientes en dariya (a menudo en Arabizi) a frances o espanol para agentes que no dominan la lengua, con una huella de 3,42 GB que permite ejecutarlo en el propio dispositivo.
- Normalizacion de texto para pipelines de datos: convertir dariya escrita en Arabizi a alfabeto arabe (o viceversa) antes de indexar, buscar o entrenar otros modelos, usando las tareas de transliteracion del prompt de entrenamiento.
- Aplicaciones moviles de aprendizaje de dariya: dado su tamano de 3,42 GB en Q4_K_M-imat y su origen en un curso de idiomas, encaja en apps que muestran traducciones y transcripciones de vocabulario cotidiano sin conexion.
- Traduccion de contenido turistico o comercial: traduccion de menus, carteles y avisos breves de dariya a espanol, frances o ingles para comercios y servicios en Marruecos.
- Asistencia a traductores humanos: generacion de una primera version de traduccion o de transliteracion que un hablante nativo revisa, aprovechando la baja latencia de un modelo de 2,3B efectivos.
- Procesamiento local con privacidad: al ejecutarse con llama.cpp u Ollama en el dispositivo, permite traducir mensajes personales sin enviarlos a servicios externos.
- Investigacion linguistica sobre dariya: el adaptador LoRA y la receta publicada permiten reproducir el ajuste y estudiar el comportamiento del modelo en variantes de escritura de la lengua.

## Benchmarks y rendimiento

Las puntuaciones publicadas miden cercania al curso de entrenamiento (chrF++ para frases con una sola referencia; exact match para palabras), no correccion validada por hablantes nativos.

| Metrica | Dev | Test (mirado una vez) |
|---|---|---|
| Frases, media de seis direcciones (dariya en Arabi hacia y desde en/es/fr) | 60,00 | 55,08 |
| Desde dariya (Arabi) a ingles / espanol / frances | 66,6 / 68,2 / 68,2 | 64,1 / 61,2 / 62,0 |
| Hacia dariya en Arabi desde ingles / espanol / frances | 52,6 / 52,2 / 52,2 | 47,0 / 47,8 / 48,4 |
| Palabras: alfabeto arabe a Arabi / Arabi a alfabeto arabe | no disponible (truncado en la informacion) | no disponible (truncado en la informacion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB para la cuantizacion Q4_K_M-imat, 3,8 GB para Q6_K, 9,3 GB para bf16 GGUF y 10,2 GB para el checkpoint safetensors en bf16 (mas overhead de runtime).
- GPU recomendadas: no se especifican en la informacion; por tamano, cualquier GPU consumer con 8 GB o mas puede ejecutar las cuantizaciones de 4 y 6 bits, y GPUs de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para Q4_K_M-imat; el autor lo describe como "the phone-size file" para despliegue movil.
- Opciones de despliegue: transformers (checkpoint fusionado en la raiz), llama.cpp (`llama-server` con `-ngl 99 -c 4096` y temperatura 0), Ollama (Modelfile incluido, no probado), vLLM (comandos en `SERVE.md`, no probados) y LiteRT-LM (resultados en `SERVE.md`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BILMAWEN E2B | 2,3B efectivos (5,1B con embeddings) | no disponible | Traduccion y transliteracion dariya | Apache 2.0 | Hugging Face, GGUF, LoRA |
| google/gemma-4-E2B-it (base) | 2,3B efectivos (5,1B con embeddings) | no disponible | Modelo generalista multimodal | Gemma (no confirmada en la informacion) | Hugging Face |
| Otros modelos especializados en dariya | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables especializados en dariya en la informacion proporcionada; la unica referencia directa es el modelo base sobre el que se ajusta.

## Limitaciones y advertencias

- Todas las metricas miden cercania al curso de entrenamiento, no correccion de la dariya; el curso fue escrito en parte por no nativos y solo parcialmente revisado por un hablante nativo.
- Ningun hablante nativo ha revisado las salidas del modelo y no existe un conjunto de test nativo; el autor recomienda verificar con un hablante cualquier contenido importante.
- Riesgo de alucinacion en traducciones y definiciones fuera del dominio del curso (frases cortas y cotidianas).
- El modelo esta pensado para un unico turno con una linea de tarea y decodificacion greedy; no se documenta su comportamiento en conversaciones multi-turno ni con system prompts.
- La evaluacion usa una sola referencia por frase, por lo que parafrasis correctas cuentan como erroneas.
- El Modelfile de Ollama y los comandos de vLLM no han sido probados por el autor.
- La licencia Apache 2.0 se aplica al repositorio, pero el modelo base Gemma tiene sus propios terminos (incluidos en `GEMMA_4_MODEL_CARD.md`); conviene revisar ambos antes de uso comercial.
- El repositorio ocupa 30,3 GB en total, aunque las cuantizaciones individuales son mucho menores.

## Enlaces

- Hugging Face: https://huggingface.co/measuredinstruments/bilmawen-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it (revision `4adf15748de9e1a0097b6274cee9c15836c41c37`)
- Ficheros de referencia en el repositorio: `SERVE.md`, `RECIPE.json`, `Modelfile`, `checks/sha256.txt`, `LICENSE`, `NOTICE`, `GEMMA_4_MODEL_CARD.md`
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
