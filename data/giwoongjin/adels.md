# GiwoongJin/ADELS

## Resumen

ADELS es un estimador de estética de imágenes basado en un extractor de características visuales congelado (DINOv2-B/14) combinado con una regresión de kernel ridge. Lo desarrolla GiwoongJin y se distribuye como pesos ONNX más una cabeza de regresión en formato NumPy. No es un modelo generativo ni un LLM: es un sistema de puntuación que asigna a cada imagen una nota de calidad estética en las unidades del conjunto de datos APDDv2 (pintura y arte), donde una puntuación mayor indica mejor estética.

El modelo resuelve el problema de la evaluación automática de estética visual en dominios artísticos, donde los modelos multimodales generalistas rinden de forma deficiente. La innovación no está en el backbone (DINOv2-B/14 de Meta, con 86 millones de parámetros, congelado) sino en la cabeza de kernel ridge ajustada sobre los descriptores de las 8.019 imágenes de entrenamiento de APDDv2, con una selección de hiperparámetros guiada por validación sobre ese mismo conjunto.

Es relevante porque demuestra que un enfoque ligero (sin ajuste del backbone, sin datos de la benchmark de evaluación) alcanza un SROCC de 0,835 en el split de test de APDDv2, por encima de ArtCLIP (0,812) y cerca de ArtQuant (0,869), y porque el repositorio incluye además un ensemble de seis codificadores que llega a 0,884 de SROCC. El sistema corre en CPU y el repositorio ocupa 0,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-B/14 congelado (ViT-B/14) + regresion de kernel ridge sobre descriptores |
| Parametros totales | no disponible de forma agregada; backbone DINOv2-B/14 con ~86 M de parametros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen unica) |
| Tipos de cuantizacion | no disponible; exportacion ONNX en precision original |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | adels-per-file: `dinov2-base.onnx` Apache 2.0; `kernel_head.npz` uso no comercial en investigacion (terminos de APDDv2); codigo GitHub MIT |
| Formato de pesos | ONNX (`dinov2-base.onnx`) + NumPy `.npz` (`kernel_head.npz`) |
| Tamano del repositorio | 0,6 GB |
| Entrada | imagen individual |
| Salida | puntuacion escalar en unidades de APDDv2 (mayor es mejor) |
| Hardware minimo | CPU |

## Arquitectura y entrenamiento

El sistema es un pipeline en dos etapas. Primero, un DINOv2-B/14 congelado (procedente de `onnx-community/dinov2-base`, revision 31ef06c, licencia Apache 2.0 de Meta) extrae descriptores de la imagen. La configuracion seleccionada combina las características de la capa final con estadisticas de parches de los bloques 4 y 8. Sobre esos descriptores se aplica una regresion de kernel ridge con parametro de kernel γ = 2 y penalizacion ridge de 0,1.

El ajuste se realizo sobre las puntuaciones totales de las 8.019 imagenes de entrenamiento de APDDv2. La seleccion del descriptor, el parametro de kernel y la penalizacion ridge se hizo mediante SROCC de validacion sobre APDDv2, explorando una rejilla fija definida en el protocolo del estudio (capa final sola o con estadisticas de parches de los bloques 4 y 8; γ en {0,5, 2}; ridge en {0,1, 1}). Las etiquetas del Visual Aesthetic Benchmark (VAB) no se usaron ni para ajustar ni para seleccionar el estimador, aunque ambos conjuntos de test se evaluaron durante el desarrollo. El repositorio GitHub incluye una rejilla de sensibilidad de 200 configuraciones (`sensitivity.py`, `predictions/sensitivity.csv`).

No hay entrenamiento del backbone ni ajuste fino: el coste computacional de "entrenamiento" se reduce a calcular descriptores y resolver un sistema lineal de kernel ridge. No se documenta uso de RLHF, DPO ni datos sinteticos.

## Capacidades

- Puntuacion de estetica de imagenes individuales en unidades de APDDv2 (mayor es mejor), sin dependencia del orden de candidatos.
- Evaluacion orientada a arte y pintura, con soporte para ilustracion y fotografia en el benchmark VAB.
- Ranking de conjuntos de imagenes: ordenar las puntuaciones permite identificar la mejor y la peor imagen de un lote.
- Ejecucion en CPU, sin requisito de GPU.
- Extraccion de descriptores DINOv2 reutilizable para otras tareas de vision (el ONNX es un DINOv2-B/14 estandar).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y de una sola pasada.
- El repositorio incluye ademas un ensemble de seis codificadores (publicado en la release de GitHub) con mejor rendimiento que el checkpoint individual.

## Casos de uso

- Curaduria de portfolios artisticos: puntuar lotes de obras y ordenarlas por calidad estetica estimada para priorizar la revision humana, aprovechando que la puntuacion es independiente del orden de candidatos.
- Filtrado previo en plataformas de arte digital: descartar imagenes con puntuacion muy baja antes de una revision manual, reduciendo el volumen de trabajo de moderadores.
- Investigacion en estetica computacional: usar el checkpoint como baseline reproducible en APDDv2 (SROCC 0,835, PLCC 0,866) y comparar con ArtCLIP o ArtQuant sobre los mismos ficheros.
- Evaluacion de pipelines generativos de imagen: medir si las imagenes producidas por un modelo de difusion mejoran en puntuacion estetica tras cambios de prompt o de sampler, ejecutando el scorer en CPU dentro del mismo pipeline.
- Seleccion automatica de la mejor variante: dado un conjunto de N generaciones para un mismo prompt, ordenar por puntuacion y quedarse con la mejor, sin coste de GPU.
- Docencia y prototipado: al correr en CPU y pesar 0,6 GB, permite montar un laboratorio de evaluacion estetica en portatiles sin GPU.
- Extraccion de embeddings visuales: reutilizar `dinov2-base.onnx` para tareas de recuperacion o clasificacion de imagenes, independientemente de la cabeza de estetica.

## Benchmarks y rendimiento

APDDv2 test split (puntuacion total, 1.002 imagenes):

| Metodo | SROCC | PLCC |
|---|---|---|
| ArtCLIP, reportado (Jin et al., 2024) | 0,81 | 0,84 |
| ArtQuant, reportado (Liu et al., 2026) | 0,871 | 0,894 |
| PSD Student, reportado (Doan et al., 2026) | 0,876 | 0,906 |
| PSD Teacher-WA, reportado (Doan et al., 2026) | 0,880 | 0,908 |
| ArtCLIP, checkpoint publico recomputado | 0,812 | 0,839 |
| ArtQuant, checkpoint publico recomputado | 0,869 | 0,893 |
| Kernel scorer (este checkpoint) | 0,835 | 0,866 |
| Ensemble de seis codificadores (release GitHub) | 0,884 | 0,909 |

Visual Aesthetic Benchmark (400 tareas):

| Scorer | Top-1 | Bot-1 | TB-1 | TB-1 fine art | TB-1 illustration | TB-1 photography |
|---|---|---|---|---|---|---|
| Eleccion aleatoria | 37,2 | 37,2 | 27,5 | 36,0 | 19,2 | 23,7 |
| Expertos humanos | 77,7 | 80,1 | 68,9 | 74,7 | 54,4 | 72,4 |
| RealQA-ava | 44,2 | 42,2 | 30,2 | 36,6 | 15,0 | 33,8 |
| Q-Instruct | 38,5 | 51,5 | 31,2 | 34,2 | 21,0 | 35,2 |
| ArtiMuse | 44,2 | 51,2 | 34,8 | 46,0 | 20,0 | 32,4 |
| PEAS-ava | 49,0 | 48,2 | 37,0 | 44,1 | 13,0 | 46,0 |
| PEAS-aes | 48,5 | 49,5 | 37,8 | 44,1 | 22,0 | 41,7 |
| Q-Align | 52,2 | 47,8 | 38,2 | 44,7 | 16,0 | 46,8 |
| ArtCLIP, checkpoint APDDv2 | 45,0 | 47,3 | 35,0 | 47,2 | 20,0 | 31,7 |
| Kernel scorer (este checkpoint, 170/400 tareas) | 51,8 | 55,8 | 42,5 | 57,1 | 20,0 | 41,7 |

Nota: la fila del kernel scorer en VAB corresponde a 170 de las 400 tareas, no al conjunto completo. Las filas de referencia marcadas con 1 proceden de la Tabla 16 del paper del benchmark (Feng et al., 2026).

## Requisitos de hardware

- Inferencia en CPU: el autor indica explicitamente que el sistema corre en CPU. El repositorio completo ocupa 0,6 GB.
- VRAM estimada en GPU: no disponible de forma explicita; el backbone DINOv2-B/14 en precision FP32 ocupa del orden de 350 MB de pesos, por lo que cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (RTX 3060 o superior, A100, H100) puede acelerar la extraccion de descriptores, aunque no es necesaria.
- Cabe en GPU consumer: si, en practicamente cualquier modelo reciente con 4 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del checkpoint), con `scorer.py` del repositorio GitHub como punto de entrada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | SROCC APDDv2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ADELS kernel scorer | DINOv2 + kernel ridge | ~86 M (backbone) | no aplica | 0,835 | per-file (no comercial en la cabeza) | Hugging Face + GitHub |
| ADELS ensemble (6 codificadores) | Ensemble de extractores + regresion | no disponible | no aplica | 0,884 | MIT (codigo) | GitHub release |
| ArtCLIP | CLIP ajustado para arte | no disponible | no aplica | 0,812 | no disponible | checkpoint publico |
| ArtQuant | no disponible | no disponible | no aplica | 0,869 | no disponible | checkpoint publico |
| Q-Align | Modelo multimodal de calidad | no disponible | no aplica | no evaluado en APDDv2 | no disponible | publico (VAB: Top-1 52,2) |

## Limitaciones y advertencias

- La cabeza de regresion (`kernel_head.npz`) deriva de APDDv2 y esta limitada a uso no comercial en investigacion; solo el backbone ONNX es Apache 2.0. Verificar `LICENSE.md` antes de cualquier despliegue comercial.
- El modelo solo puntua estetica en el dominio de APDDv2 (arte y pintura); su generalizacion a fotografia o ilustracion es limitada (en VAB, TB-1 illustration se queda en 20,0, muy por debajo de expertos humanos en 54,4).
- La evaluacion en VAB cubre solo 170 de las 400 tareas, por lo que las cifras de esa tabla no son directamente comparables con las filas de referencia completas.
- Los hiperparametros se seleccionaron por validacion sobre APDDv2 y ambos conjuntos de test se evaluaron durante el desarrollo, lo que puede introducir un sesgo optimista en las cifras reportadas.
- El sistema no procesa lenguaje ni multiples imagenes de forma conjunta: cada imagen se puntua de forma independiente, sin contexto entre candidatas.
- No hay datos publicados sobre sesgos demograficos, culturales o de estilo; al entrenarse sobre un dataset artistico concreto, es probable que penalice estilos alejados de su distribucion.
- No se documentan tasas de error ni intervalos de confianza por imagen; la puntuacion es un escalar sin calibracion publicada.
- El rendimiento del ensemble (0,884) no esta incluido en este checkpoint individual; para reproducirlo hay que descargar la release de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GiwoongJin/ADELS
- Repositorio GitHub: https://github.com/GiwoongJin/ADELS
- Paper ArtCLIP (Jin et al., 2024): https://arxiv.org/abs/2411.08545
- Paper ArtQuant (Liu et al., 2026): https://arxiv.org/abs/2512.23413
- Paper del benchmark VAB (Feng et al., 2026): https://arxiv.org/abs/2605.12684
- Paper PSD (Doan et al., 2026): https://doi.org/10.1007/978-981-92-8104-6_5
- Backbone DINOv2-B/14 (Meta, Apache 2.0): https://huggingface.co/facebook/dinov2-base
- Exportacion ONNX del backbone: https://huggingface.co/onnx-community/dinov2-base
