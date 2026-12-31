# MedMLX/siam

## Resumen

SIAM (Segment It All Model) es una red de segmentación 3D para resonancia magnética (MRI) y tomografía computarizada (CT) de cabeza, desarrollada por Romain Valabregue y coautores. Este repositorio, MedMLX/siam, es un port nativo a MLX de los pesos publicados por los autores originales (Zenodo 17733431), empaquetados para ejecutar inferencia en Apple Silicon. La versión 0.3 segmenta un volumen de cabeza 3D en 17 etiquetas de tejido más una etiqueta de anomalía.

El modelo se basa en la arquitectura nnU-Net con encoder residual, entrenado con imágenes sintéticas generadas a partir de unas pocas plantillas de alta calidad. Esto le permite ser independiente del contraste de entrada: funciona con T1, T2, FLAIR, CT y otras modalidades sin reentrenamiento. Predice a resolución isotrópica de 0,75 mm y devuelve las etiquetas sobre la rejilla del volumen original.

Es relevante porque permite ejecutar segmentación cerebral y de tejidos de cabeza localmente en ordenadores con Apple Silicon, sin depender de un servicio en la nube, gracias a la conversión de los pesos a safetensors float32 y al soporte de MLX. El repositorio ocupa 2,8 GB y no se ha reentrenado, podado ni cuantizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nnU-Net con encoder residual |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen 3D) |
| Tipos de cuantización | no disponible (pesos en float32 safetensors) |
| Idiomas soportados | en (etiquetas en inglés) |
| Licencia | CC-BY-4.0 (pesos); Apache-2.0 (código upstream) |
| Formato de pesos | safetensors float32 |

## Arquitectura y entrenamiento

El modelo es una red nnU-Net con encoder residual, configurada en modo `3d_fullres` con el entrenador `nnUNetTrainerNoDA` (sin data augmentation) durante 4000 épocas. Entrenada por los autores originales sobre imágenes sintéticas generadas a partir de un conjunto reducido de plantillas de cabeza de alta calidad, lo que le confiere invariancia al contraste de entrada. La versión 0.3 añade la clase `Anomalies` para detección de patología.

La inferencia reproduce `siam-pred -m 0`: reorientación a orden de vóxeles RAS sin interpolación, ensamblado de los cinco pliegues con ventanas deslizantes gaussianas a paso 0,5 y sin espejado, y reorientación exacta de nuevo a la rejilla original. La conversión a MLX se realizó sin reentrenamiento, pruning ni cuantización; solo se omiten el estado del optimizador y los alias duplicados del decoder. La conversión se validó contra nnU-Net PyTorch 2.8.1 (CPU, float32): con un T1 de cabeza completa, el 99,995% de los vóxeles recibe la misma etiqueta y todas las clases salvo `Anomalies` alcanzan un Dice de al menos 0,9996; las probabilidades por clase difieren como máximo en 0,004.

## Capacidades

- Segmentación 3D de 17 tejidos de cabeza y cerebro: GM, WM, CSF, CSFv, cerGM, Thal, Pal, Put, Caud, Accu, Amyg, Hippo, Dura, vascular, Skull, Head (tejido blando extracraneal) y Anomalies.
- Funciona con cualquier contraste de entrada (T1, T2, FLAIR, CT, etc.) gracias al entrenamiento sintético.
- Predice a 0,75 mm isotrópico y devuelve las etiquetas sobre la rejilla del volumen de entrada.
- Soporte de ensamblado de los cinco pliegues (ensemble) o de un pliegue individual según el parámetro `fold`.
- Opción `voxel_size` para cabezas pequeñas (por ejemplo, neonatos).
- Inferencia local en Apple Silicon mediante MLX y Metal.
- No dispone de capacidad de generación de texto, tool calling ni razonamiento multi-paso; es exclusivamente un modelo de segmentación de imagen médica.

## Casos de uso

- Investigación en neuroimagen: segmentar automáticamente T1, T2 y FLAIR de estudios en OpenNeuro para cuantificar volúmenes de estructuras como hipocampo, amígdala o tálamo por sujeto, sin salir del equipo.
- Análisis de glioma: aplicar el mismo modelo a cada contraste de un caso de glioma (como el caso 100 de Bartnik et al.) para obtener etiquetas separadas de tejido sano y anomalía.
- Segmentación de tejido extracraneal en TC de cabeza: el modelo distingue hueso, duramadre y tejido blando extracraneal, útil para planificación de radioterapia o estudios de composición corporal craneal.
- Procesamiento de cohortes en local: al ejecutarse en Apple Silicon, permite procesar lotes de volúmenes NIfTI en estaciones de trabajo sin enviar datos clínicos a la nube.
- Estudios pediátricos o neonatales: el parámetro `voxel_size` permite adaptar la resolución de inferencia para cabezas pequeñas con la misma malla de etiquetas.
- Validación y benchmarking: usar el port MLX como referencia rápida en Mac para comparar con nnU-Net PyTorch antes de ejecutar pipelines completos en GPU.
- Educación y formación en radiología: generar máscaras de tejido sobre volúmenes defaced de acceso abierto (por ejemplo, ds000001) para practicar análisis estructural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas de equivalencia entre el port MLX y nnU-Net PyTorch 2.8.1 (CPU, float32) sobre dos casos: un T1 de cabeza completa con 99,995% de acuerdo de vóxeles y Dice mínimo de 0,9996 (salvo `Anomalies`, 0,998), y un T1 de glioma con cráneo eliminado en orientación LPS con 99,990% de acuerdo y Dice mínimo de 0,9995.

## Requisitos de hardware

- Memoria: un T1 de cabeza típico necesita aproximadamente 16 GB de memoria unificada; el consumo crece con el campo de visión.
- Plataforma: Apple Silicon con Metal y Python 3.13.
- GPU recomendadas: no disponible (el port está diseñado para GPU integradas de Apple Silicon; no se mencionan GPUs discretas como A100, H100 o RTX 4090).
- Cabe en GPU de consumo: no aplica; requiere un Mac con Apple Silicon y al menos 16 GB de memoria unificada para volúmenes típicos.
- Opciones de despliegue: CLI de MedMLX, servidor MCP, o paquete `nnunet-mlx` con la API `nnunet_mlx.named_models.siam.run`; la inferencia PyTorch original usa nnU-Net 2.8.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| SIAM (MedMLX/siam) | nnU-Net encoder residual | 0,75 mm isotrópico, 18 clases | CC-BY-4.0 (pesos) | MLX en Hugging Face |
| nnU-Net PyTorch (original SIAM) | nnU-Net | 0,75 mm isotrópico | Apache-2.0 (código) | GitHub romainVala/SIAM |
| Otros segmentadores cerebrales 3D | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada es la equivalencia funcional entre este port y la implementación PyTorch original de SIAM, con acuerdo de vóxeles superior al 99,99% en los dos casos validados.

## Limitaciones y advertencias

- Uso previsto para investigación y educación; no validado para uso clínico.
- Riesgo de alucinación en segmentación: etiquetas `Anomalies` pueden aparecer en tejido sano con volúmenes pequeños (en el caso validado, menos de 0,5 mL en una cabeza sana).
- Requiere reorientación a RAS; los volúmenes en LPS u otras orientaciones dependen del camino de reorientación, validado solo en un caso.
- El modelo se entrenó con imágenes sintéticas a partir de plantillas; puede degradarse en contrastes, intensidades o anatomías atípicas no representadas.
- Licencia CC-BY-4.0 para los pesos: obligación de atribución a Valabregue et al. y cita del paper SIAM en cualquier uso que redistribuya los pesos.
- Sin cuantización: los pesos en float32 ocupan 2,8 GB, lo que limita el despliegue en equipos con poca memoria unificada y con volúmenes grandes.
- Solo etiquetas e idioma inglés en la model card; no hay soporte multilingüe.
- No apto para diagnóstico autónomo ni para decidir tratamientos sin revisión radiológica humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/siam
- Página del modelo: https://medmlx.org/models/siam/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- Repositorio original SIAM: https://github.com/romainVala/SIAM
- Paper SIAM (arXiv:2605.02737): https://arxiv.org/abs/2605.02737
- Paper nnU-Net (arXiv:1809.10486): https://arxiv.org/abs/1809.10486
- Pesos originales (Zenodo 17733431): https://zenodo.org/records/17733431
- Dataset OpenNeuro ds000001: https://openneuro.org/datasets/ds000001
- Dataset Bartnik et al. (Zenodo 22205631): https://doi.org/10.5281/zenodo.22205631
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache-2.0 del código upstream: https://github.com/romainVala/SIAM/blob/main/LICENSE
