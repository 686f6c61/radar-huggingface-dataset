# MedMLX/siam

## Resumen

SIAM (Segment It All Model) es una red de segmentación de imágenes médicas 3D desarrollada por Romain Valabregue y coautores, empaquetada aquí por MedMLX como port nativo para MLX en Apple Silicon. El modelo segmenta tejidos cerebrales y craneales a partir de cualquier volumen de resonancia magnética (T1, T2, FLAIR, contraste) o tomografía computarizada (CT) de cabeza, produciendo 17 etiquetas tisulares más una etiqueta de anomalía. La versión 0.3 añade la etiqueta `Anomalies` para patología.

La arquitectura es una red nnU-Net con codificador residual, entrenada sobre imágenes sintéticas generadas a partir de unas pocas plantillas craneales de alta calidad, lo que la hace independiente del contraste de entrada. Predice a 0,75 mm isotrópicos y devuelve las etiquetas sobre la rejilla del volumen original. El repositorio de MedMLX no reentrena ni cuantiza: repaqueta los pesos originales en safetensors float32 para ejecutarse localmente con Metal en Apple Silicon, con verificación de equivalencia frente a PyTorch nnU-Net 2.8.1 (99,995 % de acuerdo voxel a voxel en un T1 de cabeza completa).

Es relevante porque permite ejecutar un modelo de segmentación médica de referencia en hardware de consumo Apple sin depender de GPU NVIDIA ni de servicios en la nube, algo útil para investigación en neuroimagen y flujos de trabajo locales con datos sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net con codificador residual (3D fullres) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen) |
| Tipos de cuantizacion | no disponible (pesos en float32 safetensors; sin cuantización en el repo) |
| Idiomas soportados | en (documentación; el modelo no procesa texto) |
| Licencia | CC-BY-4.0 (pesos); código upstream Apache-2.0 |
| Formato de pesos | safetensors (float32), empaquetado para MLX |
| Resolución de predicción | 0,75 mm isotrópicos |
| Entrada | volumen 3D NIfTI (T1, T2, FLAIR, CT, ...) |
| Salida | 17 etiquetas tisulares + etiqueta de anomalía |
| Tamaño del repositorio | 2,8 GB |
| Librería | mlx (Apple Silicon / Metal) |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

SIAM emplea una red nnU-Net con codificador residual, una arquitectura de segmentación biomédica auto-configurable ampliamente validada (ver arXiv:1809.10486). El entrenamiento se realiza sobre imágenes sintéticas generadas a partir de un pequeño conjunto de plantillas craneales de alta calidad, lo que confiere al modelo independencia respecto al contraste de la imagen de entrada: el mismo modelo se aplica a T1, T1 con contraste, T2, FLAIR o CT sin reentrenamiento. La versión 0.3 incorpora una etiqueta adicional `Anomalies` para detectar patología.

El repositorio de MedMLX convierte la release de cinco folds de Zenodo 17733431 (`pred_DS108_LcsfP_Ano`, trainer `nnUNetTrainerNoDA`, `3d_fullres`, época 4000) a safetensors float32 sin reentrenamiento, poda ni cuantización. La inferencia replica `siam-pred -m 0`: reorientación a orden de vóxel RAS sin interpolación, ensamblado de los cinco folds con ventanas deslizantes gaussianas a paso 0,5 sin espejado, y reorientación exacta de la máscara a la rejilla de entrada. La verificación frente a PyTorch nnU-Net 2.8.1 muestra un 99,995 % de acuerdo voxel a voxel y un Dice mínimo de 0,9996 por etiqueta (0,998 para `Anomalies` en una cabeza sana).

## Capacidades

- Segmentación 3D de cabeza y cerebro en MRI (T1, T2, FLAIR, contraste) y CT.
- Independencia del contraste de entrada gracias al entrenamiento con imágenes sintéticas.
- 17 etiquetas tisulares: GM cortical, WM, CSF, ventrículos, GM cerebelosa, tálamo, pálido, putamen, caudado, accumbens, amígdala, hipocampo, duramadre, vascular, cráneo, tejido blando extracraneal y anomalías.
- Predicción a 0,75 mm isotrópicos con devolución de etiquetas sobre la rejilla original.
- Ensamblado de cinco folds con ventanas deslizantes gaussianas.
- Opción `voxel_size` para cabezas pequeñas (por ejemplo, neonatos) y selección de fold individual.
- Ejecución local en Apple Silicon mediante Metal y MLX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es un modelo puramente de segmentación de imagen.

## Casos de uso

- Investigación en neuroimagen: segmentación automática de tejidos cerebrales en estudios de RM para análisis morfométrico, volumetría de estructuras subcorticales o pipelines de preprocessing en estudios OpenNeuro, ejecutándose localmente en un Mac con Apple Silicon sin enviar datos clíniecos a la nube.
- Estudios de glioma y patología: la etiqueta `Anomalies` permite identificar lesiones en casos de glioma aplicando el mismo modelo a T1, T1 con contraste, T2 y FLAIR, como se muestra en el caso 100 de Bartnik et al. (Zenodo 22205631).
- Segmentación de CT craneal: extracción de cráneo y tejido blando extracraneal para planificación quirúrgica o análisis de trauma, aprovechando la independencia del contraste.
- Segmentación en neonatos: el parámetro `voxel_size` reproduce la opción `-voxelsize` de SIAM para cabezas pequeñas, útil en estudios pediátricos.
- Flujos de trabajo con datos sensibles: al ejecutarse localmente en hardware de consumo, permite procesar volúmenes médicos sin salida a servicios externos, facilitando el cumplimiento de requisitos de privacidad en investigación.
- Integración en pipelines de preprocessing: el runner de `nnunet-mlx` y el CLI `medmlx` permiten encadenar la segmentación con otras herramientas de análisis (registro, volumetría) mediante Python o el servidor MCP.
- Educación y docencia: visualización de segmentaciones tisulares de cabeza completa para enseñar anatomía radiológica con datos públicos (por ejemplo, OpenNeuro ds000001).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la verificación de equivalencia frente a PyTorch nnU-Net 2.8.1 en CPU float32: 99,995 % de acuerdo voxel a voxel en un T1 de cabeza completa, Dice mínimo de 0,9996 por etiqueta (0,998 para `Anomalies`), diferencia máxima de probabilidades de clase de 0,004, y 99,990 % de acuerdo con Dice mínimo de 0,9995 en un T1 de glioma con cráneo eliminado en orientación LPS (fold 0).

## Requisitos de hardware

- VRAM/unified memory estimada: unos 16 GB de memoria unificada para una RM de cabeza típica; el consumo crece con el campo de visión.
- GPU recomendadas: Apple Silicon con Metal (M-series); no se especifican modelos concretos de GPU NVIDIA porque el port es exclusivo de MLX.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con al menos 16 GB de memoria unificada.
- Opciones de despliegue: `nnunet-mlx>=0.12.0` (Python 3.13), CLI `medmlx` con extra `segment,mcp`, o el servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIAM v0.3 (MedMLX port) | nnU-Net residual, segmentación 3D | no disponible | no aplica | CC-BY-4.0 | MLX / Apple Silicon |
| SIAM v0.3 original (Valabregue et al.) | nnU-Net residual, segmentación 3D | no disponible | no aplica | CC-BY-4.0 | PyTorch, Zenodo 17733431 |
| nnU-Net genérico (arXiv:1809.10486) | nnU-Net auto-configurable | depende del dataset | no aplica | Apache-2.0 (código) | PyTorch, múltiples repos |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación y educación: no está validado para uso clínico.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de falsos positivos o negativos en la etiqueta `Anomalies`, especialmente en lesiones pequeñas (en una cabeza sana la etiqueta `Anomalies` tuvo Dice 0,998 con menos de 0,5 mL).
- Dependencia de hardware: el port MLX solo se ejecuta en Apple Silicon con Metal; para otras plataformas hay que usar el repositorio original en PyTorch.
- Consumo de memoria elevado: unos 16 GB de memoria unificada para una RM de cabeza típica, creciendo con el campo de visión; puede no caber en equipos con menos memoria.
- Licencia CC-BY-4.0 en los pesos: exige atribución a Valabregue et al. y citar el paper de SIAM en cualquier uso.
- El repositorio no incluye cuantización; los pesos están en float32 safetensors, lo que limita reducir el uso de memoria sin conversión adicional.
- Idiomas: la documentación está en inglés y el modelo no procesa texto, por lo que no hay soporte multilingüe relevante.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el entrenamiento con pocas plantillas sintéticas puede limitar la generalización a anatomías atípicas o campos de visión muy distintos.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/siam
- Página del modelo: https://medmlx.org/models/siam/
- GitHub del port MLX: https://github.com/MedMLX/nnunet-mlx
- GitHub del proyecto MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original SIAM: https://github.com/romainVala/SIAM
- Paper SIAM: https://arxiv.org/abs/2605.02737
- Paper nnU-Net: https://arxiv.org/abs/1809.10486
- Pesos originales: https://zenodo.org/records/17733431
- Dataset OpenNeuro ds000001: https://openneuro.org/datasets/ds000001
- Caso de glioma Bartnik et al.: https://doi.org/10.5281/zenodo.22205631
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache-2.0 del código upstream: https://github.com/romainVala/SIAM/blob/main/LICENSE
