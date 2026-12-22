# LeeXiangNO1/atlas-topo-net

## Resumen

AtlasTopoNet es un modelo de segmentación 3D especializado en la reconstrucción de la superficie recto de rollos de papiro de Herculano a partir de tomografías computarizadas (CT). Lo desarrolla LeeXiangNO1 y se publica como un reemplazo directo de `atlas-mini-h`, el modelo ganador del premio de 20.000 dólares de noviembre de 2026 en el Vesuvius Challenge. El modelo se construye sobre el backbone DINOvol de ScrollPrize (`scrollprize/g256_compassrope_qknorm_step_781000`) y se entrena exclusivamente con 12.868 parches conformes con el criterio 3D Ink Prize de `ATLAS-15k@fabd0c54`.

Su relevancia radica en que aborda el problema principal de la segmentación de rollos carbonizados: el "pegado" entre láminas (merge), que fusiona capas de papiro distintas en una sola superficie. AtlasTopoNet reduce el merge VOI entre 2,13 y 2,65 veces respecto al modelo ganador, mejora el Dice de la superficie recto en 10 de 10 rollos evaluados y reduce los falsos positivos en aire entre un 37 % y un 44 %. El repositorio ocupa 0,2 GB y se distribuye en formato safetensors con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOvol (scrollprize/g256_compassrope_qknorm_step_781000) con cabeza de segmentacion 3D topologia-aware |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision 3D) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria safetensors, PyTorch) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | scrollprize/g256_compassrope_qknorm_step_781000 |
| Dataset de entrenamiento | Qualzz20/ATLAS-15k (12.868 parches conformes 3DINK_PRIZE_ALLOWED) |
| Dominio | Segmentacion 3D de rollos de Herculano (CT), superficie recto |

## Arquitectura y entrenamiento

AtlasTopoNet es un modelo de segmentación 3D construido sobre el backbone DINOvol de ScrollPrize, un transformer de visión con atención de tipo DINO adaptado a volúmenes de tomografía computarizada. Sobre ese backbone se añade una cabeza de segmentación diseñada para preservar la topología de las láminas de papiro: el objetivo es separar correctamente capas adyacentes en rollos carbonizados y fuertemente comprimidos, donde los modelos previos tienden a fusionarlas (merge) o a generar falsos positivos en el aire entre láminas.

El entrenamiento se realiza estrictamente sobre los 12.868 parches conformes del dataset `ATLAS-15k@fabd0c54`, excluyendo los cortes reservados del tercio superior en Z del Grand Prize para evitar fuga de datos. La evaluación se hace con el protocolo bloqueado de 300 cubos retenidos de 10 rollos (`validation[300:]`), con umbral crudo `band >= 0.50` sin modificar y con intervalos de confianza bootstrap apareados de 2.000 extracciones. El modelo incorpora además una variante con TTA diédrico 4x (TTA4) que mejora ligeramente las métricas a costa de mayor coste de inferencia.

## Capacidades

- Segmentación 3D de superficies recto en volúmenes CT de rollos de papiro de Herculano.
- Separación topológica de láminas adyacentes (anti-merge) en zonas de papiro fuertemente comprimido.
- Predicción de superficie con precisión de normal 3D (error mediano de 5,42° con TTA4).
- Reducción de falsos positivos en regiones de aire entre láminas.
- Evaluación por rollo individual: generaliza a 10 rollos retenidos distintos (PHerc0813, 0814, 0826, 0841, 0846A, 0846B, 1203, 1218, 1447, 1545).
- Compatible con el protocolo de benchmark de `atlas-mini-h-allowed` (mismo conjunto de 300 cubos, mismo umbral).
- Soporte de TTA diédrico 4x para mejorar métricas en producción.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reconstrucción de superficies recto en el Vesuvius Challenge: el modelo se usa como reemplazo directo de `atlas-mini-h` en el pipeline de segmentación de rollos, reduciendo el pegado entre láminas que arruina la legibilidad del texto recuperado.
- Segmentación de rollos densamente comprimidos: en los 40 cubos más densos (`dense40`), AtlasTopoNet reduce el merge un 2,16x frente a `atlas-mini-h` y un 1,90x frente a `atlas-mini-h-allowed`, lo que lo hace adecuado para las zonas donde la fusión de capas es más probable.
- Procesamiento por lotes de CT de múltiples rollos: el modelo generaliza a 10 rollos retenidos con mejora en Dice y reducción de falsos positivos en aire en todos ellos, lo que permite aplicarlo a conjuntos de rollos sin reentrenamiento.
- Generación de superficies 3D para visualización e inspección: la precisión de normal 3D (5,42° mediana con TTA4) permite reconstruir mallas de superficie utilizables para renderizado y revisión manual por parte de papirólogos.
- Integración en pipelines de investigación con requisitos de cumplimiento: al entrenarse solo con parches `3DINK_PRIZE_ALLOWED == True`, el modelo es apto para experimentos que deben respetar las reglas del 3D Ink Prize sin contaminar con cortes reservados.
- Evaluación comparativa de métodos de segmentación: el protocolo bloqueado de 300 cubos y el umbral crudo 0.50 permiten usar AtlasTopoNet como referencia reproducible en comparaciones apples-to-apples con otros modelos de segmentación de rollos.
- Detección de regiones de aire entre láminas: la reducción del 37 %–44 % en falsos positivos de aire ayuda a filtrar candidatos antes de etapas posteriores de detección de tinta.

## Benchmarks y rendimiento

Resultados en los 300 cubos retenidos de 10 rollos (`validation[300:]`, umbral crudo `band >= 0.50`):

| Modelo | dice ↑ | merge ↓ | air ↓ | normal_deg ↓ | found ↑ | split ↓ |
|---|---:|---:|---:|---:|---:|---:|
| atlas-mini-h (20k pasos) | 0,8413 | 0,0799 | 0,0200 | 5,56° | 0,9847 | 0,0173 |
| atlas-mini-h-allowed (40k pasos) | 0,8456 | 0,0577 | 0,0184 | 5,48° | 0,9852 | 0,0178 |
| AtlasTopoNet (1 pasada) | 0,8589 | 0,0375 | 0,0116 | 5,54° | 0,9820 | 0,0245 |
| AtlasTopoNet (TTA4) | 0,8609 | 0,0302 | 0,0113 | 5,42° | 0,9822 | 0,0244 |

Resultados en `dense40` (40 cubos más densos):

| Modelo | dice ↑ | merge ↓ | air ↓ | normal_deg ↓ | found ↑ | split ↓ |
|---|---:|---:|---:|---:|---:|---:|
| atlas-mini-h | 0,8630 | 0,1259 | 0,0160 | 5,54° | 0,9857 | 0,0264 |
| atlas-mini-h-allowed | 0,8664 | 0,1107 | 0,0147 | 5,46° | 0,9860 | 0,0273 |
| AtlasTopoNet (1 pasada) | 0,8763 | 0,0584 | 0,0091 | 5,47° | 0,9822 | 0,0385 |
| AtlasTopoNet (TTA4) | 0,8776 | 0,0532 | 0,0090 | 5,35° | 0,9832 | 0,0360 |

Mejoras declaradas por el autor: Dice +0,0176 frente a `atlas-mini-h` y +0,0133 frente a `atlas-mini-h-allowed` (p = 0,0000); merge reducido 2,13x y 2,65x con TTA4; falsos positivos en aire reducidos 37 %–44 %; normal 3D de 5,42° con TTA4. Generalización por rollo: 10 de 10 rollos mejoran en Dice y en aire. El modelo empeora ligeramente en `split` (0,0245 frente a 0,0178 de `atlas-mini-h-allowed`), un compromiso que el autor no oculta.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 0,2 GB en safetensors, lo que sugiere un modelo compacto, pero no se especifica el pico de memoria en inferencia.
- GPU recomendadas: no disponible. Al ser un modelo de segmentación 3D sobre volúmenes CT, se espera que requiera GPU con memoria suficiente para procesar cubos 3D, pero no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo se distribuye como safetensors para PyTorch y el código de referencia está en el repositorio de GitHub `laoniandisko/atlas-topo-net`.
- Latencia y throughput: no disponibles. La variante TTA4 multiplica por 4 el coste de inferencia respecto a la pasada única.

## Comparativa con modelos similares

| Modelo | Tipo | Dice (300 cubos) | Merge (300 cubos) | Air (300 cubos) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| atlas-mini-h | Segmentación 3D de rollos | 0,8413 | 0,0799 | 0,0200 | no disponible | Referencia del Vesuvius Challenge |
| atlas-mini-h-allowed | Segmentación 3D de rollos (conforme) | 0,8456 | 0,0577 | 0,0184 | no disponible | Variante conforme del anterior |
| AtlasTopoNet | Segmentación 3D de rollos (conforme) | 0,8589 (0,8609 TTA4) | 0,0375 (0,0302 TTA4) | 0,0116 (0,0113 TTA4) | MIT | Hugging Face + GitHub |

AtlasTopoNet supera a ambos en Dice, merge y aire, a costa de un `split` algo mayor. No se dispone de comparación con otros modelos de segmentación de rollos fuera de la familia `atlas-mini-h`.

## Limitaciones y advertencias

- El modelo empeora en `split` (0,0245 frente a 0,0178 de `atlas-mini-h-allowed`), lo que implica un mayor riesgo de fragmentar una lámina en componentes separados.
- La evaluación se limita a 10 rollos retenidos del conjunto de Herculano; no hay evidencia de generalización a otros tipos de papiro o a volúmenes CT con características distintas.
- El umbral de evaluación es fijo (`band >= 0.50`); no se documenta el comportamiento con otros umbrales.
- No hay información sobre sesgos ni sobre el impacto de la calidad de la CT de entrada.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.
- La licencia MIT permite uso comercial, pero el modelo base (`scrollprize/g256_compassrope_qknorm_step_781000`) tiene su propia licencia que debe verificarse por separado.
- El modelo no es un modelo de lenguaje: no debe usarse para tareas de texto, razonamiento, código ni agentes.
- El autor declara cumplimiento del 3D Ink Prize, pero la verificación independiente de la conformidad del dataset de entrenamiento no está documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/LeeXiangNO1/atlas-topo-net
- Código y benchmarks (MIT): https://github.com/laoniandisko/atlas-topo-net
- Auto-Umbilicus multi-rollo (27 rollos públicos S3): https://github.com/laoniandisko/vesuvius-auto-umbilicus
- Repositorio de referencia atlas-mini-h: https://github.com/Qualzz/atlas-mini-h
- Modelo base: https://huggingface.co/scrollprize/g256_compassrope_qknorm_step_781000
- Dataset: https://huggingface.co/datasets/Qualzz20/ATLAS-15k
