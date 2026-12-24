# aangelakis/STOMA-VoxCPM2-F-LoRA

## Resumen

STOMA-VoxCPM2-F-LoRA es un adaptador LoRA para el modelo de sintesis de voz VoxCPM2 (openbmb/VoxCPM2) que especializa el modelo base en la voz de la hablante F, voz femenina principal del corpus de habla griega STOMA. Lo desarrolla el usuario aangelakis y se publica en Hugging Face bajo licencia Apache-2.0, con fecha de creacion el 19 de diciembre de 2026. El problema que resuelve es acotado pero relevante: adaptar un TTS generico a una voz concreta en griego moderno sin reentrenar el modelo completo, algo asequible con una sola GPU de consumo.

El repositorio contiene unicamente los pesos del adaptador; es necesario descargar tambien el modelo base VoxCPM2. El adaptador se entreno sobre aproximadamente 3.900 clips de habla leida de la hablante F, con fragmentos de 3 a 30 segundos, y modifica tanto el modelo de lenguaje como el diffusion transformer del TTS (no la proyeccion). La evaluacion publicada se limita a inteligibilidad medida con Whisper large-v3-turbo, sin pruebas formales de escucha.

Su interes practico reside en que demuestra un flujo reproducible de adaptacion de voz con LoRA a resolucion 48 kHz sobre una GPU de 12 GB (RTX 4070 Ti), con resultados medibles en CER y WER frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre VoxCPM2 (language model + diffusion transformer) |
| Parametros totales | No disponible (adaptador LoRA con rango 8; no se indica el numero de parametros totales del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego (codigo `el`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repositorio de adaptador; se carga con la libreria `voxcpm`) |

Datos adicionales del adaptador: rango 8, alpha 16, dropout 0.0; modulos activados `enable_lm: true`, `enable_dit: true`, `enable_proj: false`. Frecuencia de salida del modelo: 48 kHz; frecuencia de entrada del encoder AudioVAE: 16 kHz.

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre el modelo base VoxCPM2, un sistema text-to-speech que combina un modelo de lenguaje y un diffusion transformer (dit) en su pipeline de generacion. El LoRA modifica ambos componentes (`enable_lm` y `enable_dit` activados) con rango 8, alpha 16 y dropout 0.0, dejando sin adaptar el modulo de proyeccion.

El entrenamiento se realizo sobre la voz de la hablante F del corpus STOMA (habla leida en griego), con unos 3.900 clips de 3 a 30 segundos, remuestreados a 16 kHz para el encoder. Se uso tasa de aprendizaje 1e-4, weight decay 0.01, warm-up de 100 pasos y `max_batch_tokens: 4096`, en una unica RTX 4070 Ti de 12 GB. El checkpoint publicado corresponde al paso 1500 de un plan de 2.000. El preprocesado del texto normalizo espacios y mapeo letras latinas visualmente identicas a griegas (como "H" u "O") a sus equivalentes griegos, dejando intactos palabras y siglas extranjeras. La validacion se hizo con sesiones de grabacion completas apartadas (aproximadamente el 5% de los grupos de sesion), evitando compartir sesion entre entrenamiento y validacion.

## Capacidades

- Sintesis de voz (text-to-speech) en griego moderno con la voz de la hablante F.
- Generacion de audio a 48 kHz (el encoder del pipeline trabaja a 16 kHz).
- Carga del adaptador en tiempo de ejecucion mediante `lora_weights_path`, `load_lora(...)`, `unload_lora()` y `set_lora_enabled(False)`.
- Compatible con el pipeline `text-to-speech` de Hugging Face y la libreria `voxcpm`.
- Solicitud explicita de etiquetado como audio generado por IA.
- No hay constancia en la informacion disponible de soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Narracion de contenidos en griego: el adaptador permite generar locuciones en griego moderno con una voz femenina consistente, util para audiolibros, anuncios o videos divulgativos con un flujo de inferencia desde Python.
- Sistemas de lectura de noticias o articulos: con entradas de texto normalizado (numeros escritos en palabras, letras griegas en lugar de latinas) se puede automatizar la locucion de boletines informativos en griego.
- Prototipado de voces sinteticas en investigacion: sirve como ejemplo reproducible de adaptacion LoRA de un TTS de 48 kHz, entrenado en una GPU de 12 GB, para validar metodologias de voz personalizada.
- Evaluacion de inteligibilidad de TTS en griego: el adaptador, junto con Whisper large-v3-turbo como transcritor, permite medir CER y WER sobre frases de validacion y comparar frente al modelo base.
- Datasets de voz sintetica para pruebas de ASR: se puede usar para ampliar datos de evaluacion o entrenamiento de sistemas de reconocimiento del habla en griego, siempre etiquetando el audio como generado por IA.
- Demostraciones academicas del corpus STOMA: los clips de ejemplo del repositorio (frases sobre el clima, la Universidad de Creta o relatos) sirven para mostrar el corpus y el adaptador en publicaciones o clases, citando STOMA (CC-BY-4.0).

## Benchmarks y rendimiento

Los unicos datos publicados miden inteligibilidad con 40 frases de validacion transcritas con `openai/whisper-large-v3-turbo` (sin fine-tuning), tras pasar a minusculas y eliminar acentos y puntuacion:

| Sistema | CER | WER |
|---|---|---|
| Grabaciones reales (suelo del evaluador) | 1,70% | 5,14% |
| VoxCPM2 base | 2,53% | 6,90% |
| Este adaptador (paso 1500) | 1,60% | 4,65% |

El propio autor advierte de que la muestra es pequena y que diferencias de decimas de punto entran dentro del ruido; ademas, puntuar por debajo del suelo de grabaciones reales no implica que la voz sintetica sea mejor que la humana. No se realizo prueba formal de escucha ni hay benchmarks de MMLU, HumanEval o GSM8K por tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para el adaptador; el entrenamiento se realizo en una RTX 4070 Ti de 12 GB, lo que indica que el modelo base con el LoRA cabe con holgura en 12 GB en modo de entrenamiento.
- GPU recomendadas: no hay datos de inferencia publicados; el entrenamiento se ejecuto en RTX 4070 Ti (12 GB). No se documenta rendimiento en A100, H100 u otras GPU.
- GPU de consumo: el adaptador se entreno en una unica GPU de consumo de 12 GB.
- Opciones de despliegue: libreria `voxcpm` con `VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, lora_weights_path=...)`. En Windows conviene pasar `optimize=False` si aparece un error de `torch.compile` o Triton. No hay informacion sobre vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito de disco: el repositorio del adaptador ocupa 0,0 GB (solo pesos del LoRA), pero hay que descargar el modelo base VoxCPM2 completo.

## Comparativa con modelos similares

No disponemos de datos de otros adaptadores comparables en la informacion proporcionada. Como referencia de la misma categoria si hay cifras del modelo sobre el que se apoya:

| Modelo | Tipo | Idiomas | Parametros | Contexto | CER (griego) | WER (griego) | Licencia |
|---|---|---|---|---|---|---|---|
| STOMA-VoxCPM2-F-LoRA | Adaptador LoRA para TTS | Griego (`el`) | No disponible (LoRA rango 8) | No disponible | 1,60% | 4,65% | Apache-2.0 |
| VoxCPM2 base | TTS | No disponible en la informacion | No disponible | No disponible | 2,53% | 6,90% | Apache-2.0 (segun la model card del adaptador) |
| Otros TTS griegos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado con habla leida de una sola hablante y en una unica configuracion de grabacion; no se ha probado con otros estilos, emociones ni condiciones ruidosas.
- La pronunciacion de numeros, abreviaturas y nombres extranjeros puede ser poco fiable; el autor recomienda escribir numeros en palabras y usar letras griegas en lugar de latinas visualmente similares.
- Los clips de entrenamiento duran entre 3 y 30 segundos, por lo que entradas muy cortas (una sola palabra) no se vieron en entrenamiento y pueden ser inestables.
- La calidad de audio y el ancho de banda dependen en gran medida del decoder preentrenado de VoxCPM2; el adaptador solo modifica el modelo de lenguaje y el diffusion transformer.
- Riesgo de alucinacion o artefactos no evaluado formalmente: solo hay metricas de inteligibilidad via Whisper y con una muestra pequena de 40 frases.
- La voz reproduce a una persona real grabada para STOMA; el propio autor pide uso respetuoso y prohíbe su uso para suplantacion, fraude o desinformacion, en linea con la licencia del modelo base.
- El audio es sintetico y debe etiquetarse como generado por IA.
- Restricciones de licencia: los pesos del adaptador son Apache-2.0 (licencia del modelo base); el corpus STOMA esta bajo CC-BY-4.0 y requiere atribucion.
- El checkpoint publicado es el paso 1500 de un plan de 2.000; puede no ser la version final.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/aangelakis/STOMA-VoxCPM2-F-LoRA
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Articulo del corpus STOMA (DOI): https://doi.org/10.1007/s10579-026-09973-1
- Muestras de audio del adaptador: carpeta `samples/` dentro del repositorio (001.wav a 005.wav)
