# MannasAI/pratibha-1-small-40M

## Resumen

MANAS-1 small es un modelo fundacional de electroencefalografía (EEG) publicado por MannasAI bajo licencia Apache 2.0. Se trata de un codificador transformer de 12 capas y unos 38,2 millones de parámetros (etiquetado comercialmente como "40M") entrenado mediante masked autoencoder para extraer representaciones de señales EEG multicanal. No es un modelo generativo: su pipeline es `feature-extraction` y devuelve tensores de características en lugar de texto.

El modelo procesa EEG muestreado a 200 Hz en parches de 200 muestras (un segundo) con un desplazamiento de 180 muestras (solapamiento de 0,1 s), acepta un número variable de canales y longitudes de al menos 200 muestras, y utiliza las coordenadas 3D de los electrodos como entrada adicional. La salida tiene forma `[batch, patches, channels, 512]`, lo que permite agregar a nivel de ventana, canal o registro completo.

Su relevancia radica en que, según los resultados publicados por el autor con el código de EEG-FM-Bench y evaluación por linear probing, supera a modelos EEG fundacionales previos como CBraMod, BIOT, CSBrain y REVE en seis de las siete tareas evaluadas, con un tamaño de parámetros notablemente menor que varios de ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (masked autoencoder), 12 capas, 8 cabezas de atención, embeddings de 512 dimensiones |
| Parametros totales | 38.199.296 (etiquetado como ~40M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; procesa señales de al menos 200 muestras a 200 Hz (ventanas de 1 s con solapamiento de 0,1 s, sin límite máximo documentado) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32/safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | No aplica (modelo de señales EEG); la metadata declara `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

MANAS-1 small es un codificador transformer con 12 capas, 8 cabezas de atención y dimensión de embedding 512, entrenado como masked autoencoder (MAE) sobre señales EEG. La entrada es un tensor float32 de forma `[batch, channels, samples]` acompañado de las posiciones de los electrodos en forma `[batch, channels, 3]` en centímetros y en el mismo orden de canales que la señal. El modelo segmenta la señal en parches de 200 muestras a 200 Hz (1 segundo) con un desplazamiento de 180 muestras (0,1 s de solapamiento); las muestras finales incompletas se descartan. La salida son características de forma `[batch, patches, channels, 512]`.

El modelo no realiza filtrado, remuestreo, normalización ni pooling internamente: el usuario debe seleccionar los canales EEG, filtrar y remuestrear a 200 Hz y normalizar cada canal dentro de cada ventana antes de la inferencia. Incluye una tabla de posiciones de electrodos accesible mediante `get_channel_positions`, que devuelve coordenadas en centímetros; si un nombre de electrodo no está en la tabla, deben aportarse coordenadas explícitas en el mismo sistema de referencia y unidades.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplica a un modelo de representación) ni innovaciones técnicas adicionales más allá del esquema MAE y el uso de posiciones de electrodos como entrada.

## Capacidades

- Extracción de características de señales EEG multicanal con número variable de canales y longitudes de al menos 200 muestras.
- Representaciones por parche, por canal y por registro: la salida `[batch, patches, channels, 512]` permite agregar con `mean` sobre parches y canales para obtener un embedding de 512 dimensiones por registro.
- Condicionamiento por posición de electrodos en coordenadas 3D (centímetros), con tabla de búsqueda incluida para nombres de electrodos habituales.
- Ajuste fino (fine-tuning) para tareas downstream de EEG, con evaluación mediante linear probing en el benchmark del autor.
- Procesamiento de señales a 200 Hz con ventanas de 1 segundo y solapamiento de 0,1 s.
- No es un modelo generativo: no genera texto, código ni señales; no soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de tareas motoras en interfaces cerebro-computadora (BCI): el modelo obtiene 49,5 % en bcic_2a con linear probing, el mejor resultado de la comparativa publicada, por lo que puede usarse como extractor congelado y un clasificador lineal para decodificar imaginación motora en tiempo casi real.
- Detección de anomalías neurológicas: con 52,9 % en adftd (detección de Alzheimer/enfermedad de Alzheimer y demencia frontotemporal), sirve como base para pipelines de cribado donde se extrae un embedding por registro y se entrena un clasificador ligero.
- Monitorización de carga cognitiva y estrés: con 60,5 % en workload, puede integrarse en sistemas que estiman carga mental a partir de EEG de scalp en entornos de trabajo o conducción.
- Decodificación de imaginación visual: con 60,4 % en motor_mv_img, es adecuado para experimentos de neurociencia cognitiva que requieren representaciones robustas de señales de imaginación motora y visual.
- Análisis de sueño y estados de vigilia: con 62,1 % en tusl, puede emplearse como extractor para clasificación de etapas de sueño o transiciones de estado en estudios clínicos.
- Investigación en neurociencia computacional: al devolver características por parche y por canal, permite estudiar dinámicas espacio-temporales y comparar representaciones entre sujetos o condiciones experimentales.
- Preentrenamiento y transferencia a dominios EEG específicos: al ser un modelo pequeño (38,2 M parámetros) con licencia Apache 2.0, es viable reentrenarlo o ajustarlo con datos propios de un laboratorio o dispositivo concreto.
- Integración en pipelines de adquisición en tiempo real: con ventanas de 1 s y solapamiento de 0,1 s, la extracción de características puede ejecutarse de forma continua sobre flujos EEG a 200 Hz.

## Benchmarks y rendimiento

Resultados publicados por el autor con el código de EEG-FM-Bench (Xiong, 2026) y evaluación por linear probing. Valores en porcentaje (media +/- desviación estándar).

| Modelo | bcic_2a | adftd | workload | motor_mv_img | siena_scalp | tuar | tusl |
|---|---:|---:|---:|---:|---:|---:|---:|
| CSBrain | 28,5 +/- 1,81 | 47,2 +/- 2,36 | 53,0 +/- 2,09 | 26,4 +/- 0,78 | 50,0 +/- 0,00 | 27,2 +/- 2,12 | 54,6 +/- 6,86 |
| CBraMod | 36,4 +/- 0,43 | 37,5 +/- 2,40 | 48,5 +/- 0,41 | 52,4 +/- 0,29 | 67,8 +/- 1,63 | 27,4 +/- 0,32 | 44,5 +/- 1,77 |
| BIOT | 24,8 +/- 1,69 | 42,7 +/- 4,11 | 51,9 +/- 2,56 | 27,0 +/- 0,62 | 64,0 +/- 1,66 | 27,1 +/- 0,51 | 55,9 +/- 6,78 |
| REVE | 32,5 +/- 0,24 | 34,2 +/- 5,15 | **65,5 +/- 1,75** | 45,9 +/- 1,07 | 61,4 +/- 3,33 | 25,3 +/- 1,89 | 55,6 +/- 3,95 |
| MANAS-1-small | **49,5 +/- 1,00** | **52,9 +/- 2,94** | 60,5 +/- 2,26 | **60,4 +/- 0,21** | **68,7 +/- 1,77** | **35,7 +/- 3,90** | **62,1 +/- 5,43** |

MANAS-1-small obtiene el mejor resultado en seis de las siete tareas (bcic_2a, adftd, motor_mv_img, siena_scalp, tuar y tusl) y queda segundo en workload, por detrás de REVE (60,5 frente a 65,5). No se han publicado en la información disponible resultados de benchmarks adicionales fuera de esta tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 38,2 M parámetros en float32, los pesos ocupan aproximadamente 153 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer; el consumo real depende del tamaño del lote y de la longitud de la señal.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en float32; para lotes grandes o entrenamiento, se recomiendan GPU con 16 GB o más (RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en cualquier GPU moderna (GTX 1660, RTX 3060, RTX 4090, etc.) dado el reducido tamaño del modelo.
- Opciones de despliegue: la model card documenta el uso con `transformers` (>=4.57, <5) y `torch>=2.2`, con `trust_remote_code=True` y pesos en `safetensors>=0.4`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de extracción de características con código personalizado, estas herramientas no son aplicables directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| MANAS-1-small | 38,2 M | EEG a 200 Hz, parches de 200 muestras, canales variables | Apache 2.0 | Hugging Face (MannasAI) | Mejor en 6 de 7 tareas de EEG-FM-Bench |
| CBraMod | No disponible | EEG multicanal | No disponible | No disponible | 67,8 en siena_scalp, 52,4 en motor_mv_img |
| BIOT | No disponible | EEG multicanal | No disponible | No disponible | 64,0 en siena_scalp, 55,9 en tusl |
| CSBrain | No disponible | EEG multicanal | No disponible | No disponible | 53,0 en workload, 54,6 en tusl |
| REVE | No disponible | EEG multicanal | No disponible | No disponible | Mejor en workload (65,5) |

Los datos de parámetros, contexto y licencia de los modelos comparables no están disponibles en la información proporcionada; solo se dispone de sus resultados en la tabla de benchmarks del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre datos EEG, puede heredar sesgos de los conjuntos de datos utilizados (población, dispositivos, protocolos de adquisición).
- Riesgo de alucinación: no aplica en el sentido generativo, pero las representaciones pueden ser poco fiables fuera de la distribución de entrenamiento (dispositivos, tasas de muestreo o montajes distintos).
- Limitaciones de contexto o idioma: el modelo espera señales a 200 Hz y al menos 200 muestras; las muestras finales incompletas se descartan. No realiza filtrado, remuestreo, normalización ni pooling internamente, por lo que el preprocesado es responsabilidad del usuario. La metadata declara únicamente `en`, aunque al ser un modelo de señales el concepto de idioma no aplica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Caveats para producción: requiere `trust_remote_code=True` y versiones específicas de `transformers` (>=4.57, <5), lo que introduce dependencia de código personalizado del autor. Los resultados de benchmarks son los reportados por el propio autor con linear probing y no se han verificado de forma independiente en la información disponible. El repositorio ocupa 1,0 GB pese a los 38,2 M de parámetros, lo que sugiere pesos en float32 y posible material adicional. La fecha de creación (2026-02-16) y actualización (2026-12-18) indican un modelo reciente con posible evolución de la API.

## Enlaces

- Hugging Face: https://huggingface.co/MannasAI/pratibha-1-small-40M
- Perfil del autor: https://huggingface.co/MannasAI
- Repositorio del modelo (referenciado en la model card como `MannasAI/manas-1-small-40M`): https://huggingface.co/MannasAI/manas-1-small-40M
- Código de evaluación EEG-FM-Bench (Xiong, 2026): no disponible como enlace en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
