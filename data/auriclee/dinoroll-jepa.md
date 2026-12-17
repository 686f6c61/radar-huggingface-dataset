# auriclee/DinoRoll-JEPA

## Resumen

DinoRoll-JEPA es una política robótica de tipo JEPA (Joint Embedding Predictive Architecture) para el benchmark LIBERO, desarrollada por el usuario auriclee (repositorio GitHub AuricTW/DinoRoll-JEPA). Se distribuye como checkpoints en formato LeRobot y está pensada para imitación de tareas de manipulación en entornos simulados. Su innovación principal es un latent rollout que solo se usa durante el entrenamiento: predice las características congeladas de DINOv2 del fotograma situado 16 pasos en el futuro, lo que actúa como señal auxiliar de representación.

Una única política cubre las 40 tareas de LIBERO condicionada por task-ID, con variantes que van de 11,4 M a 30,9 M de parámetros de inferencia (hasta 61,8 M en configuraciones de ensemble). Las evaluaciones publicadas por el autor alcanzan hasta un 97,30 % de tasa de éxito media en LIBERO (50 episodios por tarea, 2.000 rollouts, MuJoCo 3.3.2). Es relevante para quien investiga representaciones predictivas en robótica porque incluye ablaciones explícitas (sin pérdida de predicción futura, y con objetivo auto-predictivo estilo Roll-JEPA) que permiten aislar el efecto del mecanismo JEPA.

El modelo se publica bajo licencia Apache 2.0, con el repositorio de pesos en aproximadamente 1,0 GB, y depende de la librería LeRobot y de scripts de instalación del repositorio GitHub para su despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de imitación robótica con backbone convolucional (ResNet-18 hasta layer3) y mecanismo JEPA de predicción latente; tipo de política `litejepa` en LeRobot |
| Parámetros totales | 11,4 M (`xs_11m`), 21,9 M (`s_22m`), 30,9 M (`main_seed*`), 61,8 M (ensemble de dos `main_seed`) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el horizonte de predicción latente es de 16 pasos) |
| Tipos de cuantización | No disponible (pesos en safetensors de precisión estándar; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (directorio de política LeRobot con `config.json`, `model.safetensors` y pre/post procesadores) |

## Arquitectura y entrenamiento

DinoRoll-JEPA es una política de imitación para control robótico que combina un codificador visual convolucional (ResNet-18 truncado en layer3, con anchuras de 256 o 384 según la variante) con un mecanismo de predicción en espacio latente. Durante el entrenamiento, un latent rollout predice las características de DINOv2 congeladas correspondientes al fotograma 16 pasos por delante; esta pérdida de predicción futura es solo de entrenamiento y no se utiliza en inferencia, de modo que el coste computacional en despliegue se limita al de la política base.

El autor publica ablaciones que aíslan el efecto del componente JEPA: `ablation_nojepa` elimina la pérdida de predicción futura manteniendo EMA (30,9 M de parámetros, 96,30 % de éxito medio), y `ablation_self` usa un objetivo auto-predictivo estilo Roll-JEPA con EMA (30,9 M, 96,05 %). Frente a `main_seed1` (97,10 %) y `main_seed2` (96,70 %), las diferencias son de décimas o unidades porcentuales, lo que sugiere una contribución modesta pero medible del objetivo JEPA en este benchmark. No se documentan en la información disponible el número de tokens o pasos de entrenamiento, la composición del dataset ni el uso de RLHF/DPO (no aplicable en un modelo de imitación).

## Capacidades

- Control robótico por imitación en el benchmark LIBERO: una única política condicionada por task-ID cubre las 40 tareas del benchmark.
- Ejecución de tareas de manipulación en las cuatro categorías de LIBERO: Spatial, Object, Goal y Long.
- Predicción latente de características visuales futuras (DINOv2) como señal auxiliar de entrenamiento, no disponible en inferencia.
- Despliegue mediante la librería LeRobot con pre y post procesadores incluidos en el directorio de la política.
- Soporte de ensembles: combinación de checkpoints (`xs_11m` + `xs_11m_seed2`, o `main_seed1` + `main_seed2`) mediante `scripts/make_ensemble.py` para mejorar la tasa de éxito.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades multilingües ni visión generalista fuera del pipeline robótico.

## Casos de uso

- Evaluación de investigación en representaciones predictivas: el modelo sirve como baseline reproducible para estudiar el efecto de objetivos JEPA en políticas de imitación, gracias a las ablaciones publicadas (`ablation_nojepa`, `ablation_self`) y a las semillas múltiples.
- Benchmarking de políticas robóticas en LIBERO: permite comparar variantes de tamaño (11,4 M, 21,9 M, 30,9 M) bajo el mismo protocolo de evaluación (50 episodios por tarea, 2.000 rollouts, semilla 1000, temporal ensembling 0,01).
- Prototipado de políticas de bajo coste: la variante `xs_11m` (11,4 M de parámetros, 95,50 % de éxito medio) es adecuada para experimentos rápidos donde el presupuesto de cómputo o el tiempo de iteración son limitados.
- Despliegue en simulación con MuJoCo: integración en el entorno LeRobot LIBERO con MuJoCo 3.3.2 para validar políticas antes de trasladarlas a entornos reales.
- Ensembles para maximizar robustez: la combinación de dos `xs_11m` (22,8 M en total, 97,30 % de éxito medio) iguala o supera a políticas individuales más grandes, útil cuando se prioriza la tasa de éxito sobre el coste de inferencia.
- Estudio de generalización entre tareas: al cubrir las 40 tareas de LIBERO con una sola política condicionada por task-ID, permite analizar el rendimiento por categoría (Spatial 98,8 %, Object 99,6 %, Goal 97,8 %, Long 93,0 % en el mejor ensemble) y detectar dónde falla la generalización.

## Benchmarks y rendimiento

Resultados publicados por el autor en LIBERO (50 episodios por tarea, 2.000 rollouts, LeRobot LIBERO, MuJoCo 3.3.2, temporal ensembling 0,01, semilla de evaluación 1000):

| Checkpoint | Params (inferencia) | Spatial | Object | Goal | Long | Avg |
|---|---:|---:|---:|---:|---:|---:|
| Ensemble `xs_11m` + `xs_11m_seed2` | 22,8 M | 98,8 | 99,6 | 97,8 | 93,0 | 97,30 |
| `main_seed1` | 30,9 M | 97,8 | 100,0 | 98,6 | 92,0 | 97,10 |
| `main_seed2` | 30,9 M | 97,6 | 99,4 | 99,6 | 90,2 | 96,70 |
| `main_seed3` | 30,9 M | 97,6 | 99,4 | 96,0 | 88,8 | 95,45 |
| Ensemble `main_seed1` + `main_seed2` | 61,8 M | 98,6 | 99,4 | 98,0 | 92,6 | 97,15 |
| `s_22m` (ResNet-18 layer3, width 384) | 21,9 M | 97,8 | 99,6 | 98,0 | 87,8 | 95,80 |
| `xs_11m` (ResNet-18 layer3, width 256) | 11,4 M | 96,8 | 98,6 | 96,8 | 89,8 | 95,50 |
| `xs_11m_seed2` | 11,4 M | 96,6 | 98,0 | 95,8 | 85,6 | 94,00 |
| `ablation_nojepa` (sin pérdida de predicción futura, EMA) | 30,9 M | 98,6 | 98,8 | 97,4 | 90,4 | 96,30 |
| `ablation_self` (objetivo auto-predictivo estilo Roll-JEPA, EMA) | 30,9 M | 97,8 | 99,6 | 97,2 | 89,6 | 96,05 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparaciones con políticas externas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 11,4 M a 30,9 M de parámetros en safetensors, el peso de los parámetros es de decenas de MB, y el consumo dominante proviene del renderizado del entorno MuJoCo y del codificador visual, no de los pesos.
- GPU recomendadas: no disponible; al tratarse de una política convolucional pequeña, cualquier GPU con soporte CUDA debería ser suficiente, pero el autor no publica requisitos.
- GPU de consumo: previsiblemente cabe en cualquier GPU de consumo moderna, aunque no se documenta confirmación del autor.
- Opciones de despliegue: LeRobot (librería declarada), con scripts `scripts/install.sh`, `scripts/eval.sh` y `scripts/make_ensemble.py` del repositorio GitHub; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con políticas externas en la información proporcionada. La única comparación disponible es interna, entre las variantes del propio modelo:

| Variante | Parámetros | Avg LIBERO | Licencia |
|---|---:|---:|---|
| Ensemble `xs_11m` x2 | 22,8 M | 97,30 | Apache 2.0 |
| `main_seed1` | 30,9 M | 97,10 | Apache 2.0 |
| `s_22m` | 21,9 M | 95,80 | Apache 2.0 |
| `xs_11m` | 11,4 M | 95,50 | Apache 2.0 |
| `ablation_nojepa` | 30,9 M | 96,30 | Apache 2.0 |

No disponible la comparación con modelos comparables de terceros (por ejemplo, otras políticas para LIBERO).

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en el benchmark LIBERO en simulación (MuJoCo 3.3.2); no hay evidencia de transferencia a robots reales ni a entornos fuera de LIBERO.
- El rendimiento en tareas Long es consistentemente inferior al de Spatial y Object (por ejemplo, 93,0 % frente a 99,6 % en el mejor ensemble), lo que indica mayor dificultad en horizontes largos.
- La varianza entre semillas es apreciable: `main_seed1` (97,10 %) frente a `main_seed3` (95,45 %) con la misma arquitectura y tamaño, lo que aconseja evaluar múltiples semillas o usar ensembles.
- El campo `future_feat_dir` de las configuraciones apunta a objetivos DINOv2 precomputados y solo es relevante en entrenamiento; en evaluación no se lee, pero su ausencia en entrenamiento impediría reproducir el pipeline.
- La instalación requiere ejecutar `scripts/install.sh` del repositorio GitHub antes de cargar la política; no es un modelo utilizable directamente con la API estándar de transformers.
- No hay información sobre sesgos, alucinación (no aplicable a un modelo de control) ni restricciones adicionales de licencia más allá de Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de los resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/auriclee/DinoRoll-JEPA
- Repositorio GitHub: https://github.com/AuricTW/DinoRoll-JEPA
- Librería LeRobot: https://github.com/huggingface/lerobot
- Benchmark LIBERO: no disponible enlace en la información proporcionada
- DINOv2 (objetivo de características congeladas): no disponible enlace en la información proporcionada
