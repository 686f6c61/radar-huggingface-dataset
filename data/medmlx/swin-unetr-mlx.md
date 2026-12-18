# MedMLX/swin-unetr-mlx

## Resumen

Swin UNETR en formato MLX es un checkpoint de segmentación de órganos abdominales en TC 3D, empaquetado por MedMLX a partir del bundle `swin_unetr_btcv_segmentation` del consorcio MONAI. El método original, Swin UNETR (Tang et al., 2021), combina un encoder Swin Transformer con un decoder en forma de U para segmentación volumétrica de imágenes médicas. Esta variante traslada los pesos a MLX para ejecución nativa en Apple Silicon vía Metal.

El modelo recibe volúmenes TC abdominales en formato NIfTI y produce 13 etiquetas de órganos más fondo. Su relevancia actual radica en que permite ejecutar segmentación 3D en un portátil o Mac de escritorio sin GPU dedicada, algo útil para investigación, prototipado y educación en imagen médica. El repositorio ocupa 0,3 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin UNETR (encoder Swin Transformer + decoder U-Net) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas y documentación) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (repo de 0,3 GB) |

## Arquitectura y entrenamiento

Swin UNETR es un transformer jerárquico con ventanas desplazadas (Swin Transformer) usado como encoder, conectado mediante conexiones de salto a un decoder convolucional en forma de U que reconstruye la máscara de segmentación a resolución completa. El método original emplea preentrenamiento autosupervisado sobre volúmenes médicos 3D antes del ajuste fino en la tarea de segmentación. El checkpoint aquí distribuido corresponde al bundle BTCV de MONAI, entrenado para segmentar 13 órganos abdominales en TC.

Esta ficha no dispone de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset BTCV ni si se aplicaron técnicas de ajuste adicionales. La innovación relevante de este repositorio no es arquitectónica sino de despliegue: reempaqueta los pesos originales para MLX, lo que permite inferencia nativa en Apple Silicon con Metal y Python 3.13.

## Capacidades

- Segmentación semántica 3D de TC abdominal en 13 clases de órganos más fondo.
- Entrada en formato NIfTI (`.nii.gz`) y salida de máscara volumétrica.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Integración con la CLI de MedMLX y un servidor MCP.
- Uso como librería Python (`swin_unetr_mlx.run`).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente de segmentación de imagen.

## Casos de uso

- Investigación en imagen médica: segmentar órganos abdominales en cohortes de TC para cuantificar volúmenes y comparar entre sujetos, aprovechando que el checkpoint BTCV está validado en la literatura.
- Prototipado en Mac: desarrollar y depurar pipelines de segmentación 3D en un portátil Apple Silicon sin depender de un servidor con GPU.
- Educación y demostraciones: generar visualizaciones de etiquetas de órganos en 3D para docencia, usando la CLI de MedMLX y el servidor MCP.
- Preprocesado para otros modelos: obtener máscaras de órganos como paso previo a pipelines de registro, radiómica o análisis morfológico.
- Integración en herramientas de anotación: servir el modelo vía MCP para asistir a anotadores con máscaras iniciales que luego se revisan manualmente.
- Evaluación comparativa de métodos: usar el checkpoint como línea base reproducible frente a otros segmentadores 3D en experimentos académicos.
- Automatización de flujos de investigación: ejecutar lotes de volúmenes NIfTI con la API Python y almacenar máscaras para análisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo de pesos ocupa 0,3 GB, lo que sugiere un requisito de memoria moderado, pero no se especifica.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Metal, según la model card.
- Cabe en consumer GPU: sí, en equipos Apple Silicon; no se indica compatibilidad con GPU NVIDIA.
- Opciones de despliegue: MLX nativo, CLI de MedMLX (`medmlx run swin-unetr ...`), paquete `swin-unetr-mlx>=0.5.0` y servidor MCP de MedMLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/swin-unetr-mlx | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (MLX) |
| MONAI/swin_unetr_btcv_segmentation | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (PyTorch/MONAI) |
| Otros segmentadores 3D (p. ej. nnU-Net) | no disponible | no aplica | no disponible | variable | múltiples |

La comparativa se limita al modelo base original de MONAI, del que este repositorio es un reempaquetado para MLX; no se dispone de datos de rendimiento para comparar numéricamente con alternativas.

## Limitaciones y advertencias

- No validado para uso clínico; la model card lo restringe a investigación y educación.
- Entrenado para TC abdominal con 13 órganos; no cubre otras modalidades ni regiones anatómicas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de segmentaciones erróneas en casos fuera de distribución.
- Limitaciones de idioma: solo inglés en documentación y etiquetas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el aviso de "no validado para uso clínico" debe respetarse.
- Dependencia de Apple Silicon y Metal; no hay soporte indicado para CUDA.
- Requiere Python 3.13 según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/swin-unetr-mlx
- Página del modelo: https://medmlx.org/models/swin-unetr-mlx/
- GitHub: https://github.com/MedMLX/swin-unetr-mlx
- Archivos: https://huggingface.co/MedMLX/swin-unetr-mlx/tree/main
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original MONAI model-zoo: https://github.com/Project-MONAI/model-zoo
- Paper original Swin UNETR: https://arxiv.org/abs/2111.14791
- Pesos originales: https://huggingface.co/MONAI/swin_unetr_btcv_segmentation/tree/e3e994c2b1438f84f431162a6b319f2819500c65
- Documentación de ejecución: https://github.com/MedMLX/swin-unetr-mlx/blob/main/README.md#run
- CLI MedMLX: https://github.com/MedMLX/medmlx
- Licencia: https://huggingface.co/MedMLX/swin-unetr-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/swin-unetr-mlx/blob/main/NOTICE
- Dataset AMOS22 (imagen de ejemplo): https://doi.org/10.5281/zenodo.7262581
