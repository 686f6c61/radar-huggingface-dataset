# mkieffer/pEEG-v4-99M-2Hz

## Resumen

pEEG-v4-99M-2Hz es un codificador fundacional para electroencefalografía (EEG) de cuero cabelludo desarrollado por Max Kieffer, Serban Negoita y Edward Kempa en el laboratorio thepiglab. Se trata del checkpoint insignia de la generación pEEG v4, un encoder de 99,29 millones de parámetros (86,5M en inferencia) entrenado de forma auto-supervisada con un objetivo Fast-JEPA a 2 Hz. El modelo no genera texto ni imágenes: produce representaciones vectoriales de 768 dimensiones por canal y agregadas, pensadas para alimentar clasificadores lineales o cabezas específicas en tareas clínicas y de neurociencia.

El problema que aborda es la fragmentación de los modelos de EEG: la mayoría de sistemas se entrenan para una tarea concreta (detección de crisis, clasificación de sueño, interfaces cerebro-computadora) y sobre un montaje de electrodos fijo. pEEG propone un codificador generalista que acepta montajes arbitrarios de 2 a más de 128 canales en configuraciones 10-20, 10-10 o bipolar, sin reentrenamiento. En la evaluación estricta sobre 14 tareas con particiones de validación aisladas por sujeto, el modelo alcanza una media macro del 55,94%, una mejora de 2,88 puntos porcentuales frente al ancla v2_big (53,06%), con 8 victorias de 14 tareas.

La relevancia actual reside en su rendimiento en tareas de transferencia difíciles: 92,22% de AUROC en estimación de carga de trabajo (EEGMAT), 93,92% de AUROC en detección de crisis (Siena), 76,16% de exactitud balanceada en clasificación de sueño (HMC) y una mejora de 16,94 puntos en SSVEP. Además, el modelo procesa una ventana de 19 canales y 10 segundos en 1,32 ms en GPU, lo que lo sitúa como una opción de alto rendimiento para pipelines de extracción de características a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EEGV2 Fast-JEPA a 2 Hz (transformer, d_model=768, depth=12, n_heads=12, patch_samples=100) con EMA-JEPA, SIGReg y cabeza espectral |
| Parametros totales | 99,29 M (86,5 M en el encoder de inferencia) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como ventana de tokens; entrada de 200 Hz con ventanas de 4-50 s para continuación multi-escala |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales de EEG, no lingüístico) |
| Licencia | peeg-responsible-use-research (uso académico y evaluación no comercial) |
| Formato de pesos | ckpt.pt (checkpoint PyTorch sanitizado), config.json |

## Arquitectura y entrenamiento

El modelo pertenece a la familia EEGV2 Fast-JEPA, una adaptación de la arquitectura Joint-Embedding Predictive Architecture (JEPA) al dominio del EEG. El backbone es un transformer de 12 capas y 768 dimensiones con 12 cabezas de atención, que opera sobre parches de 100 muestras. La señal de entrada se muestrea a 200 Hz, se filtra entre 0,3 y 75 Hz con notch de red eléctrica, se normaliza dividiendo por 100 µV y se recorta al intervalo [-20, 20]. Los electrodos se codifican mediante `ElectrodePE6D`, un esquema de embedding posicional que permite manejar montajes arbitrarios de 10-20, 10-10 o bipolares sin reentrenamiento.

El entrenamiento es auto-supervisado con un objetivo EMA-JEPA (predicción en el espacio latente con un encoder objetivo actualizado por media móvil exponencial), complementado con SIGReg y una cabeza de supervisión espectral. Se emplea continuación multi-escala con ventanas de 4 a 50 segundos. El corpus de preentrenamiento se denomina Commercial-27 (pre-cuarentena), con un 0,42% de almacenamiento upstream marcado como no comercial, y el protocolo de evaluación utiliza un holdout de 5.791 sujetos con separación estricta por sujeto y cero fuga de datos entre train, validación y test.

## Capacidades

- Extracción de características de EEG: genera embeddings agregados de 768 dimensiones (`pooled`) y por canal (`per_channel`) para cualquier montaje de electrodos.
- Soporte de montajes arbitrarios: 2-128+ canales en configuraciones 10-20, 10-10 y bipolar, sin ajuste fino.
- Clasificación de sueño: estadificación a partir de señales de EEG de cuero cabelludo.
- Detección de crisis epilépticas: discriminación de eventos ictales frente a actividad de fondo.
- Interfaces cerebro-computadora: decodificación de imaginación motora, potenciales P300 y respuestas SSVEP.
- Estimación de carga cognitiva: clasificación de estados de esfuerzo mental mediante EEG.
- Análisis de afecto: clasificación de estados emocionales a partir de señales EEG (FACED).
- Monitorización en UCI: clasificación de patrones EEG en entornos de cuidados intensivos (HMS-6).
- Tool calling / function calling: no disponible (no es un modelo generativo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Estadificación automática del sueño en estudios de polisomnografía: el modelo extrae embeddings de 768 dimensiones que un clasificador lineal ligero convierte en fases de sueño, con un 76,16% de exactitud balanceada en HMC y 74,03% en Sleep-EDF, lo que permite sustituir pipelines artesanales de extracción de características.
- Detección de crisis epilépticas en monitorización continua: con 93,92% de AUROC en Siena, los embeddings del encoder alimentan un detector de eventos que prioriza segmentos para revisión neurológica, reduciendo el volumen de señal que un especialista debe examinar.
- Interfaces cerebro-computadora para rehabilitación motora: la decodificación de imaginación motora (BCIC-IV-2a, 42,87% de exactitud balanceada) permite construir clasificadores de intención de movimiento sobre los embeddings sin entrenar un modelo profundo desde cero.
- Evaluación de carga cognitiva en entornos de trabajo: con 92,22% de AUROC en EEGMAT, el modelo sirve para estimar esfuerzo mental en tareas de monitorización o conducción, alimentando sistemas de adaptación de la interfaz.
- Investigación en neurociencia computacional: el encoder actúa como extractor de características congelado para estudios de transferencia entre cohortes y tareas, gracias a su protocolo de evaluación con separación estricta por sujeto y a la disponibilidad del JSON completo de validación.
- Sistemas BCI basados en SSVEP: con 52,50% de exactitud balanceada en SSVEP-Nakanishi (una mejora de 16,94 puntos frente a v2_big), el modelo permite construir selectores de frecuencia para comunicación asistida.
- Análisis de afecto y estados emocionales: los embeddings de FACED (30,06% de exactitud balanceada, +4,18 puntos) sirven como base para clasificadores de valencia y activación en estudios de neurociencia afectiva.
- Procesamiento a gran escala de registros EEG: con 1,32 ms por ventana de 19 canales y 10 segundos en GPU, el encoder puede procesar corpus de miles de horas en un pipeline de extracción por lotes.

## Benchmarks y rendimiento

Evaluación con sondas lineales congeladas (regresión logística L2, tres cabezas sobre `encoder_pooled`, `encoder_per_channel` y `encoder_pooled_time`), estrictamente sobre particiones de validación aisladas por sujeto. Las particiones de test permanecen selladas.

| Benchmark | Metrica | pEEG-v4-99M-2Hz (VAL) | v2_big (VAL) | Delta |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 53,25 | 56,78 | -3,54 pp |
| TUEV (eventos) | BAcc (%) | 59,28 | 54,62 | +4,66 pp |
| Siena (crisis) | AUROC (%) | 93,92 | 97,86 | -3,94 pp |
| HMC (sueño) | BAcc (%) | 76,16 | 75,14 | +1,02 pp |
| Sleep-EDF | BAcc (%) | 74,03 | 74,13 | -0,10 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 42,87 | 38,28 | +4,59 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 31,21 | 28,40 | +2,81 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 45,61 | 45,62 | -0,01 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 33,86 | 34,10 | -0,23 pp |
| FACED (afecto) | BAcc (%) | 30,06 | 25,88 | +4,18 pp |
| ERP-BCI (P300) | AUROC (%) | 72,47 | 59,54 | +12,93 pp |
| EEGMAT (carga) | AUROC (%) | 92,22 | 90,34 | +1,88 pp |
| SSVEP-Nakanishi | BAcc (%) | 52,50 | 35,56 | +16,94 pp |
| Inner Speech | BAcc (%) | 25,66 | 26,54 | -0,88 pp |
| Media 14 tareas | Macro mean | 55,94% | 53,06% | +2,88 pp (8/14) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 378,8 MB en disco; en FP32 requiere aproximadamente 0,4 GB de VRAM, y en BF16/FP16 alrededor de 0,2 GB, más el espacio de activaciones para lotes de ventanas EEG.
- GPU recomendadas: cualquier GPU con soporte CUDA y BF16, incluidas RTX 3090, RTX 4090, A100 y H100. El modelo es lo bastante pequeño para ejecutarse en GPU de gama media.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo mediante la librería `peeg` (carga con `eegfm.eval.run.load_encoder`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de lenguaje.
- Latencia y throughput: 1,32 ms por ventana de 19 canales y 10 segundos en GPU, con una mejora de 5,73x en throughput frente a v2_big.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v4-99M-2Hz | 99,29 M | EEG 200 Hz, ventanas 4-50 s, montajes 2-128+ canales | Media 14 tareas 55,94% (VAL) | Responsible-use research | Hugging Face |
| pEEG v2_big (ancla interna) | no disponible | EEG, montajes variables | Media 14 tareas 53,06% (VAL) | no disponible | Referencia interna del autor |
| Otros codificadores EEG fundacionales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos con modelos EEG fundacionales de terceros (por ejemplo, arquitecturas tipo BIOT, LaBraM o EEGPT); la única comparación documentada es con el ancla interna v2_big.

## Limitaciones y advertencias

- No es un dispositivo médico: el propio autor lo etiqueta como modelo de investigación e ingeniería, no apto para diagnóstico ni decisión clínica.
- Licencia restrictiva: la licencia `peeg-responsible-use-research` limita el uso a investigación académica y evaluación no comercial; cualquier uso comercial requiere revisión de los términos del archivo LICENSE.
- Corpus de procedencia mixta: el preentrenamiento usa Commercial-27 con un 0,42% de almacenamiento upstream marcado como no comercial, lo que condiciona la redistribución y el uso derivado.
- Rendimiento desigual por tarea: pierde frente a v2_big en HMS-6 (-3,54 pp), Siena (-3,94 pp) e Inner Speech (-0,88 pp), por lo que no es la mejor opción para todas las aplicaciones.
- Tareas con rendimiento bajo: Inner Speech (25,66%) y FACED (30,06%) están cerca o por debajo del azar en algunos regímenes, lo que limita su uso directo sin ajuste fino.
- Sesgos de población: el holdout de 5.791 sujetos no se describe en composición demográfica, por lo que se desconoce el sesgo por edad, sexo o procedencia en las representaciones aprendidas.
- Dependencia de preprocesado: el modelo espera una cadena concreta (200 Hz, filtro 0,3-75 Hz, notch, normalización por 100 µV y recorte a [-20, 20]); desviarse de ella degrada las representaciones.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los clasificadores lineales aguas abajo pueden producir falsos positivos en eventos raros (crisis, P300) con prevalencias bajas.
- Idiomas: no aplica; el modelo no procesa texto ni voz.
- Ecosistema limitado: la librería `peeg` y el repositorio thepiglab/pEEG son el único camino documentado de carga; no hay soporte en frameworks estándar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-v4-99M-2Hz
- Repositorio de código: https://github.com/thepiglab/pEEG
- Licencia: https://huggingface.co/mkieffer/pEEG-v4-99M-2Hz/blob/main/LICENSE
- Cita: Kieffer, M., Negoita, S., Kempa, E. (2026). pEEG: Scaling, Causal Physics, and Client-Side Generative Foundation Modeling for Scalp EEG.
