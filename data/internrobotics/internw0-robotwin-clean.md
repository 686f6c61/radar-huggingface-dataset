# InternRobotics/InternW0-RoboTwin-clean

## Resumen

InternW0-RoboTwin-clean es un checkpoint de robótica desarrollado por InternRobotics, obtenido mediante postentrenamiento de tarea sobre el modelo base InternW0-Base. Está especializado en el ajuste Clean2Random de RoboTwin 2.0: se entrena únicamente con demostraciones limpias y se evalúa tanto en escenas limpias como en escenas aleatorizadas no vistas durante el entrenamiento. El modelo no es un transformer de texto al uso, sino un world model de vídeo-acción pensado para manipulación robótica.

La arquitectura combina un planificador lento Wan2.2-TI2V-5B VideoDiT con un ejecutor rápido ActionDiT, unidos mediante un mecanismo de enrutamiento K/V condicionado por observación que adapta el contexto de vídeo futuro en caché a cada nuevo estado observado. El checkpoint contiene 7.352.528.643 elementos de parámetros en bfloat16, con una ventana de planificación de vídeo de 96 ticks de acción y chunks de acción de 16 pasos sobre un horizonte de 64. La relevancia actual reside en que demuestra que un world model heterogéneo preentrenado puede transferirse a un dominio robótico concreto (ALOHA en RoboTwin) manteniendo un rendimiento razonable en escenas aleatorizadas, y se publica con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | World model de vídeo-acción: planificador Wan2.2-TI2V-5B VideoDiT + ejecutor ActionDiT con enrutamiento K/V condicionado por observación |
| Parámetros totales | 7.352.528.643 elementos de parámetros (1.977 tensores) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en tokens de texto; ventana de planificación de vídeo de 96 ticks de acción, horizonte de acción 64 y chunk de acción 16 |
| Tipos de cuantización | No disponible; el checkpoint se serializa en bfloat16 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoint nativo PyTorch `.pt` (`InternW0-RoboTwin-clean.pt`) y alias LFS `pytorch_model.bin`; no es un modelo Transformers estándar |

## Arquitectura y entrenamiento

InternW0 acopla un planificador de vídeo lento, Wan2.2-TI2V-5B VideoDiT, con un ejecutor de acciones rápido, ActionDiT. El mecanismo de enrutamiento K/V condicionado por observación adapta el contexto de vídeo futuro almacenado en caché a cada nuevo estado observado, lo que permite reutilizar predicciones de horizonte largo y, al mismo tiempo, generar chunks de acción con baja latencia. El modelo trabaja con una dimensión canónica de acción y propriocepción de 37, con 14 slots válidos de articulación y pinza de ALOHA, y produce comandos absolutos de articulación al final del intervalo.

El postentrenamiento se realizó sobre el checkpoint de preentrenamiento heterogéneo InternW0-Base (paso de preentrenamiento 30.000) en el dominio objetivo `robotwin_wam/aloha`, con K=8 soft prompts. La receta retenida usa solo demostraciones limpias, datos nativos de RoboTwin en espacio articular, muestreo a 25 Hz (`sampling_stride=2` desde 50 Hz), todas las ventanas nativas válidas, ColorJitter con brillo 0,2, contraste 0,2, saturación 0,2 y tono 0, desplazamiento de acción 0, tamaño de lote 12 por proceso, 15 épocas, tasa de aprendizaje 3e-5 con decaimiento coseno y semilla 42. El entrenamiento se interrumpió una vez y se reanudó desde el estado del paso 5.000 sin cambiar ajustes. Los pesos publicados corresponden al paso final 10.545; no se seleccionó ningún checkpoint usando resultados de evaluación.

## Capacidades

- Generación de planes de vídeo futuro condicionados por observaciones robóticas, con horizonte de 96 ticks de acción y stride vídeo/acción de 8.
- Generación de chunks de acción de 16 pasos sobre un horizonte de 64 para manipulación robótica.
- Control de robots ALOHA en RoboTwin 2.0, con comandos absolutos de articulación y 14 slots válidos de articulación y pinza.
- Reutilización de contexto de vídeo en caché mediante enrutamiento K/V condicionado por observación para adaptarse a nuevos estados.
- Evaluación en escenas limpias y escenas aleatorizadas no vistas durante el entrenamiento (ajuste Clean2Random).
- No dispone de tool calling, razonamiento textual multilingüe ni capacidades de visión o audio en el sentido de un LLM; su modalidad es vídeo-acción robótica.

## Casos de uso

- Evaluación reproducible en RoboTwin 2.0 Clean2Random: el checkpoint incluye configuraciones portables de postentrenamiento y evaluación, además de estadísticas de normalización, para reproducir la tasa de éxito publicada con 50 tareas, 15 episodios por tarea y 10 pasos de inferencia.
- Postentrenamiento continuado en dominios robóticos compatibles: al ser un checkpoint nativo `w0` con contrato semántico schema-v4 y configuración de receta, sirve como inicialización para ajustar el modelo a nuevas tareas de manipulación con datos propios.
- Planificación de manipulación de horizonte largo: la ventana de planificación de 96 ticks y el horizonte de acción de 64 permiten anticipar secuencias de movimiento antes de ejecutar chunks de 16 acciones.
- Control a 25 Hz con controlador de periodo fijo: el muestreo a 25 Hz y el stride vídeo/acción de 8 encajan en bucles de control de robótica de manipulación de frecuencia media.
- Estudio de robustez a aleatorización visual: el ajuste entrena solo con demostraciones limpias y aplica ColorJitter durante el entrenamiento, lo que permite medir la caída de rendimiento entre escenas limpias (83,20%) y aleatorizadas (68,00%).
- Investigación en world models de vídeo-acción: la combinación VideoDiT lento y ActionDiT rápido con enrutamiento K/V es un punto de partida para estudiar la reutilización de predicciones de vídeo en la generación de acciones.
- Integración en benchmarks de robótica de código abierto: el checkpoint se acompaña de configuraciones de evaluación y estadísticas de normalización compatibles con el código público de InternW0.

## Benchmarks y rendimiento

Resultados publicados en el artículo para RoboTwin 2.0 Clean2Random, con protocolo de 50 tareas, 15 episodios por tarea, 10 pasos de inferencia, horizonte de acción 64, cuatro chunks de acción por prefill de vídeo y controlador de 25 Hz de periodo fijo:

| Split | Tasa de éxito |
|---|---:|
| Clean | 83,20% |
| Randomized (no vista durante el entrenamiento) | 68,00% |
| Media | 75,60% |

No se han publicado en la información disponible resultados de benchmarks comparativos adicionales frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el checkpoint ocupa 14.705.453.767 bytes (14,7 GB) en bfloat16, por lo que se requiere capacidad de memoria suficiente para cargar los pesos además de las activaciones del planificador VideoDiT y del ejecutor ActionDiT.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el tamaño del checkpoint de 14,7 GB impide asumir que quepa en tarjetas de consumo sin datos adicionales.
- Opciones de despliegue: no es un modelo Transformers estándar; está diseñado para evaluación en RoboTwin o postentrenamiento continuado compatible mediante el cargador público `w0`. No se indican soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El protocolo de evaluación usa 10 pasos de inferencia, cuatro chunks de acción por prefill de vídeo y un controlador de 25 Hz de periodo fijo, pero no se publican medidas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Licencia | Disponibilidad | Rendimiento Clean2Random |
|---|---|---|---|---|---|
| InternW0-RoboTwin-clean | 7.352.528.643 | VideoDiT + ActionDiT con enrutamiento K/V | MIT | Pesos en Hugging Face, descargas: 116, likes: 3 | 83,20% clean / 68,00% randomized / 75,60% media |
| InternW0-Base | No disponible | Heterogéneo, checkpoint de preentrenamiento | No disponible en la ficha | Pesos en Hugging Face | No disponible |
| Alternativas de world models robóticos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está especializado en el dominio `robotwin_wam/aloha` y en el ajuste Clean2Random; no es un modelo generalista de lenguaje o visión.
- La caída de rendimiento entre escenas limpias (83,20%) y aleatorizadas (68,00%) indica una brecha de 15,2 puntos porcentuales frente a variación visual no vista en entrenamiento.
- El idioma declarado es únicamente inglés y no se documentan capacidades multilingües.
- Es un checkpoint nativo `w0`, no un modelo Transformers; no puede cargarse con pipelines estándar de Hugging Face sin el cargador específico de InternW0.
- Los pesos se publican como modelo-only, sin estado de optimizador; el postentrenamiento continuado requiere reconstruir el optimizador y la receta.
- El histórico de evaluación se basa en el protocolo del artículo y en configuraciones de referencia; no se seleccionó checkpoint por resultados de evaluación, por lo que el paso final puede no ser el óptimo para todos los escenarios.
- No se han publicado datos de sesgos, riesgos de alucinación en el sentido lingüístico ni latencias de producción en la información disponible.
- La licencia MIT permite uso comercial, pero el despliegue requiere datos de hardware y software no proporcionados en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InternRobotics/InternW0-RoboTwin-clean
- Modelo base: https://huggingface.co/InternRobotics/InternW0-Base
- Artículo arXiv: https://arxiv.org/abs/2609.27656
- Proyecto: https://sage-physicalai.github.io/internw0/
- Código en GitHub: https://github.com/InternRobotics/InternW0
