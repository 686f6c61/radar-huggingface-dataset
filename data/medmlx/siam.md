# MedMLX/siam

## Resumen

SIAM (Segment It All Model) es un modelo de segmentación de imágenes médicas 3D desarrollado por Romain Valabregue y coautores (Khemir, Bardinet, Rousseau, Auzias y Dorent). Resuelve la segmentación de tejidos cerebrales y craneales en volúmenes de resonancia magnética (T1, T2, FLAIR) y tomografía computarizada (CT), sin depender del contraste de la imagen de entrada. El repositorio MedMLX/siam no es el modelo original, sino un reempaquetado de los pesos liberados por los autores (Zenodo 17733431) para su ejecución nativa en Apple Silicon mediante MLX.

La arquitectura es una red nnU-Net con codificador residual, entrenada sobre imágenes sintéticas generadas a partir de unas pocas plantillas craneales de alta calidad. La versión 0.3 incorpora una etiqueta `Anomalies` para patología y predice a 0,75 mm isotrópicos, devolviendo las etiquetas sobre la rejilla de la imagen de entrada. El modelo es relevante porque ofrece segmentación multiclase (17 tejidos más anomalías) en un único paso, con independencia del contraste y ejecutable localmente en hardware de consumo Apple.

El paquete MLX incluye los cinco folds del ensemble original en formato safetensors float32, sin reentrenamiento, poda ni cuantización, y ha sido validado contra PyTorch nnU-Net 2.8.1 con una concordancia de vóxeles del 99,995 % en MRI de cabeza completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net con codificador residual (trainer `nnUNetTrainerNoDA`, configuración `3d_fullres`, época 4000) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 safetensors sin cuantizar |
| Idiomas soportados | en (metadatos); el modelo no procesa texto |
| Licencia | CC-BY-4.0 (pesos); código upstream Apache-2.0 |
| Formato de pesos | safetensors float32 (librería MLX) |
| Resolución de predicción | 0,75 mm isotrópicos |
| Número de clases | 17 etiquetas de tejido más etiqueta `Anomalies` |
| Tamaño del repositorio | 2,8 GB |
| Memoria unificada estimada | ~16 GB para una MRI de cabeza típica |

## Arquitectura y entrenamiento

SIAM se basa en nnU-Net, un framework de segmentación biomédica auto-configurable, con un codificador residual. El modelo se entrena sobre imágenes sintéticas generadas a partir de un conjunto reducido de plantillas craneales de alta calidad, lo que le permite generalizar a distintos contrastes (T1, T2, FLAIR, CT) sin reentrenamiento específico por modalidad. La inferencia replica el pipeline original `siam-pred -m 0`: reorientación del volumen a orden de vóxeles RAS sin interpolación, ensemble de los cinco folds con ventanas deslizantes gaussianas a paso 0,5 y sin espejado, y reorientación de la máscara resultante exactamente sobre la rejilla de entrada.

La conversión a MLX conserva únicamente los pesos de red en float32 safetensors; no se transfieren el estado del optimizador ni los alias duplicados del decodificador de los pesos del codificador. La validación frente a PyTorch nnU-Net 2.8.1 (CPU, float32) con la misma inferencia muestra un 99,995 % de vóxeles con la misma etiqueta en una MRI T1 de cabeza completa, con Dice mínimo de 0,9996 en todas las clases salvo `Anomalies` (0,998, con menos de 0,5 mL en esa cabeza sana), y diferencias de probabilidad de clase de como máximo 0,004. En el fold 0, con un glioma T1 sin cráneo en orientación LPS, la concordancia es del 99,990 % con Dice mínimo de 0,9995.

## Capacidades

- Segmentación 3D de tejidos cerebrales y craneales en volúmenes de MRI y CT.
- Predicción de 17 etiquetas: GM cortical, WM, CSF, ventrículos, GM cerebelosa, tálamo, pálido, putamen, caudado, accumbens, amígdala, hipocampo, duramadre, vascular, cráneo, tejido blando extracraneal y anomalías.
- Independencia del contraste de entrada: el mismo modelo se aplica a T1, T2, FLAIR y CT.
- Detección de patología mediante la etiqueta `Anomalies` (incorporada en la versión 0.3).
- Predicción a 0,75 mm isotrópicos con devolución de etiquetas sobre la rejilla original de entrada.
- Soporte de ensemble de cinco folds y selección de fold individual mediante el parámetro `fold=`.
- Opción `voxel_size=` para cabezas pequeñas, como neonatos, que reproduce la opción `-voxelsize` del SIAM original.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Integración con CLI y servidor MCP de MedMLX.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto: es un modelo puramente de segmentación de imagen.

## Casos de uso

- Investigación en neuroimagen estructural: segmentación automática de tejidos cerebrales en estudios de cohorte para obtener volúmenes regionales (hipocampo, tálamo, amígdala) y analizar diferencias morfométricas entre sujetos.
- Preprocesamiento para pipelines de análisis: generación de máscaras de cráneo y tejido blando extracraneal que alimenten etapas posteriores de registro, skull-stripping o normalización.
- Segmentación de casos con patología: la etiqueta `Anomalies` permite localizar regiones anómalas en gliomas y otras lesiones, útil en estudios retrospectivos y docencia.
- Análisis multimodal de un mismo sujeto: al ser independiente del contraste, se puede aplicar el mismo modelo a T1, T1 con contraste, T2 y FLAIR de un paciente sin recalibrar, facilitando comparaciones entre secuencias.
- Docencia y formación radiológica: generación de atlas de etiquetas sobre volúmenes de ejemplo para ilustrar anatomía craneal y cerebral en 3D.
- Prototipado local en Apple Silicon: investigadores con Mac equipados con chip Apple pueden ejecutar segmentaciones de cabeza completa sin GPU dedicada ni servicios en la nube, gracias a los ~16 GB de memoria unificada requeridos.
- Estudios pediátricos: el parámetro `voxel_size=` permite adaptar la resolución de predicción a cabezas de neonatos y niños pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (Dice por clase sobre datasets públicos, comparativas con otros métodos) en la información disponible. La model card únicamente reporta la validación de equivalencia entre la implementación MLX y PyTorch nnU-Net:

| Prueba | Concordancia de vóxeles | Dice mínimo | Diferencia máxima de probabilidad |
|---|---|---|---|
| MRI T1 cabeza completa (ensemble 5 folds) | 99,995 % | 0,9996 (salvo `Anomalies`: 0,998) | 0,004 |
| Glioma T1 sin cráneo, orientación LPS (fold 0) | 99,990 % | 0,9995 | no disponible |

## Requisitos de hardware

- Memoria unificada estimada: ~16 GB para una MRI de cabeza típica; el consumo crece con el campo de visión.
- Hardware objetivo: Apple Silicon (Metal), con Python 3.13.
- No se documentan requisitos para GPU NVIDIA ni CUDA en esta conversión; el runtime es MLX.
- Cabe en equipos Apple con 16 GB o más de memoria unificada; no se especifican modelos concretos de chip.
- Despliegue mediante el CLI de MedMLX (`medmlx run siam`) o el paquete `nnunet-mlx>=0.11.0` con la API `nnunet_mlx.named_models.siam.run`.
- Los pesos se descargan automáticamente a la caché compartida de MedMLX en el primer uso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIAM (MedMLX/siam) | nnU-Net residual, MLX | MRI/CT 3D, independiente de contraste | 17 + anomalías | CC-BY-4.0 | Hugging Face, Zenodo, GitHub |
| nnU-Net original (referencia) | nnU-Net | Dependiente del entrenamiento por tarea | Variable por dataset | Apache-2.0 | GitHub |
| Otros segmentadores cerebrales (p. ej. SynthSeg, FastSurfer) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación.
- La etiqueta `Anomalies` mostró un Dice de 0,998 en una cabeza sana con menos de 0,5 mL de volumen, por lo que su comportamiento en patología real no está cuantificado en la información disponible.
- El modelo está entrenado sobre plantillas craneales; cabezas con anatomía muy atípica, artefactos graves o campos de visión extremos pueden degradar la segmentación.
- El consumo de memoria crece con el campo de visión; volúmenes grandes pueden exceder los 16 GB estimados.
- Los metadatos declaran únicamente inglés, aunque al ser un modelo de imagen el idioma no afecta a la inferencia.
- La licencia CC-BY-4.0 exige atribución a Valabregue et al. y citar el paper de SIAM en cualquier uso.
- Esta conversión no incluye cuantización; no se han publicado versiones en otros formatos (GGUF, ONNX) en la información disponible.
- El repositorio tiene un uso muy bajo (13 descargas, 0 likes) y fue creado en 2026, por lo que la comunidad de validación es reducida.
- No se han publicado benchmarks independientes de calidad de segmentación por clase.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/siam
- Repositorio original de SIAM: https://github.com/romainVala/SIAM
- Paper de SIAM: https://arxiv.org/abs/2605.02737
- Pesos originales en Zenodo: https://zenodo.org/records/17733431
- Runtime nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Página del modelo en MedMLX: https://medmlx.org/models/siam/
- Paper de nnU-Net: https://arxiv.org/abs/1809.10486
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache-2.0 del código upstream: https://github.com/romainVala/SIAM/blob/main/LICENSE
- Dataset de ejemplo OpenNeuro ds000001: https://openneuro.org/datasets/ds000001
- Caso de glioma de Bartnik et al.: https://doi.org/10.5281/zenodo.22205631
