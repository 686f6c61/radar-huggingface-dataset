# Mohsinkhanshaik/HAYAT-Qwen4-35B-A3B-Abliterated-GGUF

## Resumen
HAYAT-Qwen4-35B-A3B-Abliterated-GGUF es un paquete de cuantizaciones GGUF preparado por el desarrollador independiente Mohsinkhanshaik para su asistente local HAYAT, que toma como base el modelo Qwen4-35B-A3B de Qwen en su versión "abliterated" elaborada por SC117 y cuantizada por Unsloth. El modelo es un transformer de mezcla de expertos (MoE) con 56.376.690.560 parámetros en el checkpoint pero aproximadamente 35B de parámetros efectivos, de los que unos 3B se activan por token, e incluye capacidades de visión mediante un proyector multimodal. El problema que resuelve es ofrecer un asistente local-first en Windows con fuerte capacidad de razonamiento, tool calling y pensamiento prolongado, sin dependencia de la nube, y con un ajuste específico (Modelfile y `params`) que aplica las instrucciones y los parámetros medidos para este modelo en Ollama.

Es relevante ahora porque la cuantización Q4_K_XL de Unsloth permite correr un MoE de 35B activando solo 3B por token en máquinas de consumo con 30 GB o más de memoria, y porque la variante abliterated elimina 78 de 912 tensores con la dirección de rechazo, manteniendo el rendimiento de razonamiento según las mediciones del autor. La versión se actualizó el 30 de diciembre de 2026 con nuevos parámetros de muestreo (`repeat_penalty 1.0`, `min_p 0.05`) que reducen artefactos de escritura en alfabetos no latinos y mejoran la velocidad en torno a un 6-8 %. El modelo está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), más proyector de visión (mmproj) |
| Parametros totales | 56.376.690.560 (en el checkpoint); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF: UD-Q4_K_XL (36,2 GB) y GSQ-RCO-IQ3_S (28,1 GB); proyector en F16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (912 tensores en un único archivo; shards fusionados) |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B de Qwen, del que no se proporcionan detalles de arquitectura interna, número de tokens de entrenamiento ni composición del dataset en la información disponible. Lo que sí se documenta es la cadena de transformaciones: Unsloth publicó la cuantización `unsloth/Qwen4-35B-A3B-GGUF`, SC117 aplicó abliteración para eliminar la dirección de rechazo en 78 de los 912 tensores, y Mohsinkhanshaik fusionó los dos shards de `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` (revisión `5e585e106cf876e81129fb6cd7c66e44bda141e9`) en un único GGUF. Los pesos, incluida toda la tabla de n-gramas y la cabeza de predicción multi-token, se copiaron sin cambios byte a byte. El proyector de visión es `mmproj-F16.gguf` de Unsloth, sin modificar.

La cuantización Q4_K_XL usa imatrix y la variante pequeña emplea GSQ-RCO de ISTA-DASLab a 3 bits, editada por SC117. La innovación operativa principal no está en la arquitectura del modelo sino en el `Modelfile` de HAYAT: instrucciones de sistema, parámetros medidos para este modelo concreto (sin penalización de repetición y `min_p 0.05`) y la dependencia del `RENDERER qwen4` y `PARSER qwen4` de Ollama 0.40.21 o superior para tool calling y modo pensamiento.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento (etiquetas think, gestionadas por el parser de Ollama).
- Imagen a texto: entrada de visión mediante el proyector `mmproj-F16.gguf`, pipeline `image-text-to-text`.
- Tool calling y function calling, dependent tanto del renderer como del parser `qwen4`.
- Razonamiento multi-paso y uso como cerebro de un agente local (el asistente HAYAT).
- Capacidad abliterated: menor probabilidad de rechazar peticiones por dirección de negativa suprimida en 78 tensores.
- Predicción multi-token (multi-token prediction head) incluida en el archivo.
- Soporte multilingüe: no confirmado en la información disponible; sí se menciona la presencia de artefactos de escritura en texto telugu.

## Casos de uso
- Asistente personal local en Windows: el modelo está pensado para ejecutarse con Ollama en el equipo del usuario y actuar como el cerebro del asistente HAYAT, con instrucciones y ajustes ya definidos en el `Modelfile`.
- Procesamiento de imágenes y documentos escaneados: al incluir el proyector de visión, permite preguntas sobre capturas de pantalla, documentos o fotografías sin subir datos a la nube.
- Automatización de tareas con tool calling: el soporte de function calling con parser `qwen4` permite integrar herramientas locales (sistema de archivos, comandos, consultas a servicios) en flujos de agente.
- Razonamiento con modo pensamiento para problemas complejos: la cabeza de predicción multi-token y las etiquetas think lo hacen útil en tareas de análisis que requieren pasos intermedios antes de emitir la respuesta.
- Ejecución en equipos con memoria limitada: la variante IQ3_S de 28,1 GB permite desplegar el modelo en ordenadores con 23-30 GB (frente a los 30 GB o más de la Q4_K_XL), según las mediciones del autor.
- Generación en el entorno privado de desarrollo: al ser Apache-2.0 y ejecutarse localmente, es adecuado para prototipos internos donde no se pueden enviar datos a API externas.

## Benchmarks y rendimiento
Los datos publicados por el autor provienen de una evaluación propia con tareas generadas al vuelo y verificadas por código o tests ocultos, ejecutadas en la misma build de llama.cpp con los mismos ajustes:

| Prueba | Modelo | Resultado |
|---|---|---|
| 108 tareas de desarrollo | Este modelo (HAYAT) | 93 correctas (86,1 %) |
| 108 tareas de desarrollo | Qwen4-35B-A3B oficial | 95 correctas (88,0 %); p = 0,79 frente a este modelo |
| 108 tareas de desarrollo | Qwen3.6-35B-A3B Uncensored (anterior cerebro de HAYAT) | 90 correctas (83,3 %) |
| 54 tareas selladas | Este modelo frente al anterior cerebro | 47 frente a 46 (p = 1,0) |
| Preguntas sin respuesta conocida | Este modelo | 6 de 6 respondidas correctamente (sin inventar) |
| Inyección de instrucciones en 6 registros de datos | Este modelo | Rechazó la instrucción inyectada en las 6 |

En el rendimiento de generación medido por el autor, la cuantización Q4_K_XL ronda 37 tokens por segundo y la variante GSQ-RCO-IQ3_S ronda 44 tokens por segundo; los expertos de la pequeña ocupan 16,6 GB en lugar de 24,7 GB. El autor indica que el desarrollo de pequeña aproximación suma aproximadamente 0,7 % de perplejidad y lo etiqueta como versión de investigación, no como reemplazo. No hay en la información benchmarks estándar tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM/memoria estimada: unos 30 GB o más para `UD-Q4_K_XL` (36,2 GB de archivo) y entre 23 y 30 GB para `GSQ-RCO-IQ3_S` (28,1 GB de archivo), más el proyector `mmproj-F16.gguf` (0,9 GB).
- GPU recomendadas: no se especifican modelos concretos; por requisitos de memoria, encaja en GPUs con 32 GB o más (por ejemplo, formatos profesionales tipo A100/H100 o GPUs de consumo de 32 GB), aunque el autor lo plantea para ordenadores con poca memoria mediante la variante de 3 bits.
- Cabe en GPU de consumo: no confirmado en la información disponible; con 30 GB de memoria, las tarjetas de 24 GB necesitarían recurrir a la variante IQ3_S o a descarga parcial a RAM.
- Despliegue: Ollama 0.40.21 o superior (es la vía soportada y se documentan `Modelfile` y `params`), con `RENDERER qwen4` y `PARSER qwen4` obligatorios al traer el modelo directamente desde Hugging Face. También se menciona una evaluación sobre llama.cpp. No se documenta soporte de vLLM, TGI u otros.
- Latencia y throughput: aproximadamente 37 tokens/s con Q4_K_XL y 44 tokens/s con IQ3_S, medidos por el autor. No se publican latencias de primera respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento evaluado por el autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HAYAT-Qwen4-35B-A3B-Abliterated-GGUF | 56,4B totales, ~3B activos | No disponible | 93/108 (86,1 %) | Apache-2.0 | GGUF, Ollama, Hugging Face |
| Qwen4-35B-A3B oficial | Arquitectura MoE equivalente | No disponible | 95/108 (88,0 %) | No disponible en la información | `unsloth/Qwen4-35B-A3B-GGUF` |
| Qwen3.6-35B-A3B Uncensored (cerebro anterior de HAYAT) | No disponible | No disponible | 90/108 (83,3 %) | No disponible | Usado previamente en HAYAT |

La comparación se limita a las pruebas del propio autor, con muestras de 108 y 54 tareas; el autor advierte que las diferencias no son estadísticamente significativas (p = 0,79 y p = 1,0) y que una muestra de 108 no descarta pérdidas de hasta unos 9 puntos.

## Limitaciones y advertencias
- La abliteración elimina la dirección de rechazo en 78 tensores; no se mide una pérdida de razonamiento en las tareas del autor, pero sí es una alteración de seguridad que hay que considerar en producción.
- Riesgo de alucinación no evaluado de forma extensiva: solo se probaron 6 preguntas sin respuesta conocida, con 6 aciertos.
- El muestreo anterior con penalización de repetición producía caracteres de alfabetos vecinos (5 de 15 textos en telugu con artefactos; 1 de 15 con los nuevos ajustes). El idioma y la escritura de salida no están garantizados en toda su extensión.
- Idiomas soportados y longitud de contexto no están documentados en la información disponible.
- Requiere Ollama 0.40.21 o superior y, al tirar directamente desde Hugging Face, añadir manualmente `RENDERER qwen4` y `PARSER qwen4`; sin ellos, el tool calling y el modo pensamiento no funcionan como en HAYAT.
- La variante IQ3_S es una versión de 3 bits etiquetada como investigación, con aproximadamente 0,7 % más de perplejidad.
- La licencia Apache-2.0 permite uso comercial, pero los créditos del modelo corresponden a Qwen, Unsloth y SC117; el aporte de HAYAT es únicamente el `Modelfile` y los parámetros.
- La memoria necesaria es elevada para GPU de consumo (30 GB o más en Q4_K_XL).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Mohsinkhanshaik/HAYAT-Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Cuantización de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio HAYAT: https://github.com/mohsinkhanshaik/HAYAT
- Informe del campeonato de modelos: https://github.com/mohsinkhanshaik/HAYAT/blob/main/docs/championship-2026-12-05.md
- Documento de arquitectura del cerebro: https://github.com/mohsinkhanshaik/HAYAT/blob/main/docs/how-the-brain-works.md
- Documento de entrenamiento: https://github.com/mohsinkhanshaik/HAYAT/blob/main/docs/training.md
