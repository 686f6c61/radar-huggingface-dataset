# larry077/ReentryMem

## Resumen

ReentryMem es un modelo de generacion de video condicionado por camara que aborda el problema de la reentrada dinamica de entidades en modelos del mundo (world models). Desarrollado por larry077, parte del modelo base Wan-AI/Wan2.2-TI2V-5B y se distribuye como un fine-tune completo con los pesos del DiT fusionados y los parametros de condicionamiento de camara incluidos. Resuelve un fallo concreto de los modelos de video actuales: recuperar un sujeto en movimiento despues de que salga del campo de vision y vuelva a aparecer mas tarde.

La innovacion central es leer la presencia y la region espacial de la entidad a partir de la atencion cruzada de texto sobre los latentes de video ruidosos. Esa lectura compartida guia un entrenamiento de flow matching ponderado por entidad y, en inferencia, una correccion localizada con overshooting y re-ruido. El modelo tiene 5.010 millones de parametros en precision BF16 y genera continuaciones de 76 fotogramas a 832x480 y 15 fps.

Es relevante ahora porque los world models con control de camara son una linea activa de investigacion en generacion de video, y la persistencia de entidades fuera de plano es uno de sus puntos debiles mas visibles. ReentryMem ofrece una solucion entrenable y un checkpoint publico bajo licencia Apache-2.0, con codigo de inferencia propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de Wan2.2 con condicionamiento de camara |
| Parametros totales | 5,01 mil millones (5.01B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de video: 77 fotogramas observados, continuacion de 76 fotogramas a 15 fps) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 10,0 GB, libreria pytorch/diffusers) |

## Arquitectura y entrenamiento

ReentryMem se construye sobre Wan2.2-TI2V-5B, un Diffusion Transformer para generacion texto-imagen-a-video. El checkpoint liberado es el DiT completo fusionado, con los parametros de condicionamiento de camara incorporados, en precision BF16. El tokenizador, el codificador de texto UMT5 y el VAE no se incluyen en este repositorio y deben obtenerse por separado desde Wan2.2.

El entrenamiento emplea flow matching ponderado por entidad: cabezas seleccionadas de atencion cruzada estiman la presencia y la forma de la entidad directamente desde los latentes ruidosos, y las regiones predichas ponderan la funcion de perdida. El checkpoint publicado corresponde al paso 1496 de entrenamiento y a la variante de entidad unica (single-entity). En inferencia, la misma lectura de regiones alimenta una correccion localizada mediante overshooting y re-ruido, mientras el resto de posiciones conserva la actualizacion Euler. Existen dos modos de muestreo sobre el mismo checkpoint: `localized` (configuracion completa de ReentryMem) y `euler` (equivalente a ReentryMem-Train en la comparacion controlada).

## Capacidades

- Generacion de video a partir de un video observado, un caption, una frase de sujeto y controles de camara planificados.
- Reentrada dinamica de entidades: mantiene la identidad y el movimiento de un sujeto que sale y vuelve al campo de vision.
- Control de camara condicionado en la generacion del video.
- Localizacion de entidades mediante atencion cruzada de texto sobre latentes ruidosos.
- Generacion de continuaciones de 76 fotogramas a 832x480 y 15 fps.
- Muestreo configurable con correccion localizada (`localized`) o muestreo Euler estandar.
- Guardado opcional de los campos de region de entidad mediante `--save-masks`.
- Soporte de un unico sujeto por generacion (variante liberada).
- Capacidades multilingues: solo ingles.

## Casos de uso

- Investigacion en world models: evaluar la persistencia de entidades fuera de plano en entornos simulados con camara controlada, usando el checkpoint como referencia reproducible.
- Generacion de secuencias cinematograficas: crear tomas donde un personaje sale de cuadro y reaparece con continuidad de identidad y movimiento, util para previsualizacion y storyboards.
- Simulacion de entornos para robotica y conduccion: generar trayectorias de video donde peatones o vehiculos abandonan y reentran el campo de vision, para aumentar datasets de percepcion.
- Edicion y extension de video: prolongar un clip observado de 77 fotogramas con una continuacion coherente y control de camara, integrable en pipelines de postproduccion.
- Benchmarking de modelos de video: comparar arquitecturas sobre la metrica Rea-Score y las de consistencia de sujeto y temporal, usando el modo `euler` como linea base entrenada.
- Prototipado de efectos visuales: explorar reentradas de personajes en planos con movimiento de camara antes de pasar a produccion con herramientas tradicionales.
- Docencia y divulgacion: demostrar el funcionamiento de la atencion cruzada como mecanismo de localizacion de entidades en modelos generativos de video.

## Benchmarks y rendimiento

La comparacion controlada publicada en la pagina del proyecto es la siguiente:

| Metodo | Rea-Score (%) | SC | TCM |
|---|---:|---:|---:|
| Baseline | 96,1 | 0,8204 | 0,9154 |
| ReentryMem-Train | 99,2 | 0,8380 | 0,9231 |
| ReentryMem | 97,2 | 0,8378 | 0,9318 |

Rea-Score mide la reaparicion de la entidad, SC la consistencia del sujeto y TCM la consistencia temporal. No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el autor indica que el consumo depende del backend de atencion y de los ajustes de ejecucion. Un modelo DiT de 5B en BF16 requiere del orden de 10 GB solo para pesos, mas activaciones y VAE, por lo que se recomienda planificar con margen amplio.
- GPU recomendadas: A100 o H100 para generacion a resolucion completa 832x480; GPU de consumo de gama alta con suficiente VRAM para pruebas reducidas.
- Cabe en GPU de consumo: probablemente en modelos con 24 GB o mas, aunque no se ha confirmado en la informacion disponible.
- Opciones de despliegue: implementacion de inferencia propia del repositorio ReentryMem (Python 3.10 o superior, PyTorch con CUDA); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La generacion usa 50 pasos por defecto con CFG 5, sigma shift 5 y fuerza de correccion 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReentryMem | 5,01B | 77 fotogramas observados, 76 de continuacion, 832x480 a 15 fps | World model con reentrada de entidades y control de camara | Apache-2.0 | Pesos en Hugging Face y codigo en GitHub |
| Wan2.2-TI2V-5B | 5B | no disponible | Generacion texto-imagen-a-video base | no disponible en la informacion proporcionada | Pesos en Hugging Face |
| BiWM | no disponible | no disponible | World model base citado por el autor | no disponible en la informacion proporcionada | Codigo en GitHub |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas fuera de la comparacion controlada del propio proyecto.

## Limitaciones y advertencias

- La variante liberada es de entidad unica; no cubre multiples sujetos con reentrada simultanea.
- Solo soporta ingles en caption y frase de sujeto.
- La frase del sujeto debe aparecer en el caption; de lo contrario la localizacion por atencion cruzada puede fallar.
- La validacion del paquete incluye pruebas en CPU, carga estricta de pesos y un forward con caracteristicas de texto sinteticas, pero la generacion a resolucion completa en CUDA no se ha vuelto a ejecutar para este paquete.
- El consumo de VRAM es dependiente del backend de atencion y puede variar de forma significativa.
- Riesgo de alucinacion visual y de deriva de identidad en secuencias largas, aunque no se cuantifica en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Requiere obtener por separado tokenizador, codificador UMT5 y VAE de Wan2.2, lo que anade dependencias de descarga y versionado.
- Licencia Apache-2.0 permite uso comercial, pero debe revisarse el fichero NOTICE por la atribucion de componentes upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/larry077/ReentryMem
- Pagina del proyecto: https://reentrymem-project.pages.dev/
- Codigo de inferencia: https://github.com/LynnReal-AI/ReentryMem
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio Wan2.2: https://github.com/Wan-Video/Wan2.2
- Repositorio BiWM: https://github.com/LynnReal-AI/BiWM
- Licencia: https://huggingface.co/larry077/ReentryMem/blob/main/LICENSE
- NOTICE: https://huggingface.co/larry077/ReentryMem/blob/main/NOTICE
