# CaiYuanhao/MST

## Resumen

MST (Mask-guided Spectral-wise Transformer) es una familia de modelos de visión por computador desarrollada por Yuanhao Cai y colaboradores (Universidad de Pekín, Universidad de Tsinghua, Universidad de Wurzburgo, ETH Zúrich y otros) para la reconstrucción de imágenes hiperespectrales a partir de mediciones comprimidas de tipo snapshot (spectral compressive imaging, SCI). El repositorio de Hugging Face actúa como un model zoo que agrupa 20 checkpoints de 12 familias de modelos (MST, CST, DAUHST, BiSRNet, MST++, HDNet, ADMM-Net, BIRNAT, DGSMP, GAP-Net, λ-Net y TSA-Net).

El modelo principal, MST, se presentó en CVPR 2022 y emplea una arquitectura transformer con atención guiada por máscara (mask-guided spectral-wise attention) que modela dependencias entre canales espectrales e incorpora la información de la máscara de sensado para guiar la reconstrucción. La implementación de simulación reconstruye cubos hiperespectrales de 28 bandas espectrales a partir de una única medición codificada.

Su relevancia radica en que la imagen hiperespectral comprimida permite capturar información espectral con un sensor 2D de bajo coste, y los modelos de esta familia han ganado competiciones NTIRE (MST++ ganador en NTIRE 2022 en Spectral Recovery from RGB Images; Retinexformer y MST++ subcampeones en NTIRE 2024 en Low-Light Image Enhancement). La licencia Apache 2.0 facilita su uso tanto en investigación como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención espectral guiada por máscara (mask-guided spectral-wise transformer) |
| Parametros totales | no disponible (hay variantes S, M y L en `mst/mst_s.pth`, `mst/mst_m.pth`, `mst/mst_l.pth`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión; la model card declara `en` como idioma de documentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (`.pth`) |
| Tamano del repositorio | 0.5 GB |
| Numero de checkpoints | 20 checkpoints en 12 familias de modelos |
| Bandas espectrales reconstruidas | 28 (en la simulación SCI) |

## Arquitectura y entrenamiento

MST es un transformer diseñado específicamente para la reconstrucción de imágenes hiperespectrales comprimidas. Su innovación principal es la atención espectral (spectral-wise self-attention), que calcula dependencias entre los canales espectrales en lugar de entre posiciones espaciales, lo que reduce la complejidad computacional frente a la atención espacial estándar. La máscara de sensado (sensing mask) se incorpora como guía en el mecanismo de atención, de modo que el modelo conoce la codificación aplicada durante la captura y puede invertirla de forma más precisa.

El repositorio incluye también variantes y líneas de trabajo relacionadas: CST (Coarse-to-Fine Sparse Transformer, ECCV 2022), DAUHST (Degradation-Aware Unfolding Half-Shuffle Transformer, NeurIPS 2022), BiSRNet (Binarized Spectral Compressive Imaging, NeurIPS 2023), HDNet (CVPR 2022) y MST++ (CVPR Workshops 2022). Los detalles concretos de datos de entrenamiento (número de tokens/epochs, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; se trata de modelos de visión supervisados, no de modelos de lenguaje, por lo que no aplican técnicas de alineación tipo RLHF.

## Capacidades

- Reconstrucción de cubos hiperespectrales de 28 bandas a partir de una única medición comprimida (snapshot) y su máscara de sensado.
- Modelado de dependencias entre canales espectrales mediante atención espectral.
- Integración de la máscara de sensado como guía en el proceso de reconstrucción.
- Familia de modelos con distintos compromisos eficiencia/calidad (variantes S, M, L de MST; múltiples etapas en DAUHST: 2, 3, 5 y 9 stages).
- Reconstrucción espectral a partir de imágenes RGB en el caso de MST++ (tarea distinta a la SCI).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica.

## Casos de uso

- Reconstrucción de imágenes hiperespectrales en laboratorio: a partir de una medición comprimida capturada con un sensor 2D y una máscara codificada conocida, el modelo reconstruye el cubo de 28 bandas para análisis posterior de la escena.
- Investigación en compresión espectral: el model zoo permite comparar 12 familias de modelos (MST, CST, DAUHST, BiSRNet, HDNet, etc.) bajo el mismo protocolo de simulación, lo que facilita la reproducibilidad de experimentos académicos.
- Evaluación de algoritmos de reconstrucción: los checkpoints preentrenados sirven como líneas base para medir métricas como PSNR y SSIM en nuevos datasets hiperespectrales.
- Prototipado de sistemas de imagen comprimida: los modelos permiten validar pipelines de captura y reconstrucción antes de invertir en hardware de sensado dedicado.
- Aplicaciones de teledetección y agricultura de precisión: la reconstrucción de cubos hiperespectrales es útil para clasificación de cultivos, detección de estrés hídrico o análisis de suelos, aunque el modelo debe adaptarse a los datos del dominio.
- Análisis de escenas en visión industrial: la información espectral reconstruida permite inspección de materiales o detección de defectos que no son visibles en RGB.
- Docencia y formación: el repositorio, con 20 checkpoints y demos en Hugging Face Spaces, sirve como material didáctico para explicar transformers aplicados a imagen espectral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona premios NTIRE (MST++ ganador en NTIRE 2022 en Spectral Recovery from RGB Images; Retinexformer y MST++ subcampeones en NTIRE 2024 en Low-Light Image Enhancement), pero no incluye tablas de métricas (PSNR, SSIM, SAM) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 0.5 GB, lo que sugiere que los checkpoints individuales son manejables en GPUs de consumo, pero no se especifican requisitos por variante.
- GPU recomendadas: no disponible. Por el tipo de modelo (transformer de visión con atención espectral) es razonable esperar que funcione en GPUs NVIDIA con CUDA, pero no hay datos concretos en la información.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: PyTorch (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Demos online: Hugging Face Spaces `CaiYuanhao/MST` (reconstrucción SCI) y `CaiYuanhao/MST-plus-plus` (RGB a HSI).

## Comparativa con modelos similares

| Modelo | Familia | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MST | Transformer espectral guiado por máscara | no disponible (S/M/L) | no aplica | Apache 2.0 | Checkpoints en este repo |
| CST | Coarse-to-Fine Sparse Transformer | no disponible (S/M/L/L+) | no aplica | Apache 2.0 | Checkpoints en este repo |
| DAUHST | Unfolding Half-Shuffle Transformer | no disponible (2/3/5/9 stages) | no aplica | Apache 2.0 | Checkpoints en este repo |
| HDNet | Dual-domain learning | no disponible | no aplica | Apache 2.0 | Checkpoint en este repo |
| BiSRNet | Binarized SCI | no disponible | no aplica | Apache 2.0 | Checkpoint en este repo |
| MST++ | Multi-stage spectral-wise transformer | no disponible | no aplica | Apache 2.0 | Repo separado `CaiYuanhao/MST-plus-plus` |

Todos los modelos comparados pertenecen al mismo ecosistema (toolbox MST) y comparten licencia Apache 2.0. No se dispone de datos de parámetros ni de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la reconstrucción puede producir artefactos espectrales en escenas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica (modelo de visión). La simulación reconstruye 28 bandas espectrales; no se especifican otras configuraciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar las obligaciones de la licencia en producción.
- Caveats para producción: el modelo reconstruye a partir de mediciones comprimidas con una máscara de sensado conocida; no debe usarse para reconstruir espectros directamente desde fotografías RGB ordinarias (esa es la tarea de MST++, no de MST). Los checkpoints son de investigación y no se documentan procesos de validación en producción.
- El repositorio incluye 20 checkpoints de 12 familias; es necesario seleccionar el checkpoint y la configuración de máscara adecuados para cada tarea.
- No se proporcionan requisitos de hardware ni métricas de latencia, por lo que el despliegue en producción requiere benchmarking propio.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/MST
- GitHub del proyecto: https://github.com/caiyuanhao1998/MST
- Demo SCI en Hugging Face Spaces: https://huggingface.co/spaces/CaiYuanhao/MST
- Demo RGB-to-HSI (MST++): https://huggingface.co/spaces/CaiYuanhao/MST-plus-plus
- Repositorio MST++: https://github.com/caiyuanhao1998/MST-plus-plus
- Paper MST (CVPR 2022): https://arxiv.org/abs/2111.07910
- Paper CST (ECCV 2022): https://arxiv.org/abs/2203.04845
- Paper DAUHST (NeurIPS 2022): https://arxiv.org/abs/2205.10102
- Paper BiSRNet (NeurIPS 2023): https://arxiv.org/abs/2305.10299
- Paper HDNet (CVPR 2022): https://arxiv.org/abs/2203.02149
- Explicación en Zhihu (MST): https://zhuanlan.zhihu.com/p/501101943
- Explicación en Zhihu (CST): https://zhuanlan.zhihu.com/p/544979161
- Explicación en Zhihu (DAUHST): https://zhuanlan.zhihu.com/p/576280023
- Resultados NTIRE 2024 Low-Light: https://codalab.lisn.upsaclay.fr/competitions/17640#results
- Pesos Retinexformer: https://huggingface.co/CaiYuanhao/Retinexformer
