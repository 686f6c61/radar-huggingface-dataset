# MedMLX/nnunet-liver-mlx

## Resumen

nnunet-liver-mlx es un paquete de pesos del modelo nnU-Net para segmentación de hígado y tumor hepático en tomografías computarizadas (TC) 3D, reempaquetado por MedMLX para su ejecución nativa en Apple Silicon mediante el framework MLX. El modelo original, nnU-Net, fue desarrollado por Fabian Isensee y colaboradores del MIC-DKFZ (German Cancer Research Center) y publicado en Nature Methods en 2021; los pesos del checkpoint de hígado son obra de Abbu J. Este repositorio no entrena ni modifica el modelo: únicamente adapta los pesos liberados en Zenodo (registro 18807203) para que puedan ejecutarse con Metal en equipos Mac con chip Apple.

El problema que resuelve es la segmentación automática de dos estructuras anatómicas (hígado y tumor hepático) a partir de volúmenes de TC en formato NIfTI, una tarea clásica en imagen médica que normalmente requiere GPU dedicadas o infraestructura en la nube. Al portarlo a MLX, MedMLX permite la inferencia local en hardware de consumo Apple, sin enviar datos clínicos a servidores externos, lo que resulta relevante para investigación y educación con requisitos de privacidad.

nnU-Net no es una arquitectura fija sino un método auto-configurable: adapta automáticamente la topología U-Net, el preprocesado y el entrenamiento al dataset concreto. El repositorio ocupa 0,1 GB y se distribuye con licencia CC-BY-4.0, con la advertencia explícita de que no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (U-Net 3D auto-configurada, tipo encoder-decoder con conexiones residuales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precisión original; el repo no documenta cuantizaciones) |
| Idiomas soportados | en (inglés, según metadatos) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible en la información proporcionada (repo de 0,1 GB; el README indica descarga de pesos vía Hugging Face en una revisión fijada, `3305c7d4ced25e41fbd47a62de52971e6624eaf5`) |

## Arquitectura y entrenamiento

nnU-Net es un framework de segmentación biomédica auto-configurable. En lugar de fijar una arquitectura, el método analiza las propiedades del dataset (resolución, tamaño de vóxel, número de clases, distribución de intensidades) y deriva automáticamente la configuración de red, el esquema de preprocesado, la estrategia de aumento de datos y el procedimiento de entrenamiento. La red resultante es una U-Net 3D con conexiones residuales, normalización por instancia y convoluciones isotrópicas, adaptada a la geometría concreta del volumen de TC de entrada.

El checkpoint de hígado fue entrenado por Abbu J sobre datos de TC abdominales para producir dos etiquetas: hígado y tumor hepático. El repositorio de MedMLX no documenta el número de tokens, la composición exacta del dataset ni si hubo etapas de refinamiento posteriores; esa información corresponde al repositorio original de nnU-Net y a la publicación en Nature Methods. La innovación técnica de este repositorio concreto no está en el entrenamiento sino en la portabilidad: la implementación en MLX permite ejecutar la inferencia sobre Metal en Apple Silicon, manteniendo los pesos originales sin alteración. El modelo se marca con `inference: false` en los metadatos, lo que indica que no está pensado para el pipeline de inferencia estándar de Hugging Face sino para ejecutarse mediante la CLI o el paquete `nnunet-mlx`.

## Capacidades

- Segmentación 3D de hígado y tumor hepático a partir de volúmenes de TC en formato NIfTI.
- Producción de máscaras de segmentación multiclase (fondo, hígado, tumor) sobre cortes axiales.
- Ejecución local en Apple Silicon mediante Metal, sin dependencia de GPU NVIDIA ni de servicios en la nube.
- Integración con la CLI de MedMLX (`medmlx run nnunet-liver`) y con un servidor MCP para flujos asistidos por agentes.
- Uso programático desde Python mediante `from nnunet_mlx.named_models.liver import run`.
- Descarga automática de pesos en la primera ejecución, fijada a una revisión concreta para reproducibilidad.
- Soporte de entrada en NIfTI y salida de máscara en el directorio indicado por el usuario.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales más allá de la imagen médica.

## Casos de uso

- Investigación en segmentación hepática: el modelo permite reproducir experimentos de segmentación de hígado y tumor sobre TC sin infraestructura GPU dedicada, ejecutando la inferencia en un Mac con Apple Silicon y facilitando la comparación con los resultados publicados de nnU-Net.
- Docencia en imagen médica: en un curso o taller se puede demostrar el pipeline completo (carga de NIfTI, inferencia, visualización de máscaras) en el portátil del estudiante, sin necesidad de acceso a clústeres.
- Preprocesado de datasets privados: al ejecutarse localmente, permite segmentar volúmenes de TC que no pueden salir de la institución por requisitos de privacidad, generando máscaras para posteriores análisis estadísticos o de radiómica.
- Prototipado de herramientas de anotación asistida: un equipo puede integrar la salida del modelo como propuesta inicial de segmentación que un radiólogo revise y corrija, reduciendo el tiempo de anotación manual en estudios de investigación.
- Validación de pipelines de despliegue en MLX: desarrolladores que portan modelos médicos a Apple Silicon pueden usar este checkpoint como referencia funcional para verificar su implementación de nnU-Net en MLX frente a los pesos originales.
- Generación de datos sintéticos o aumentados para investigación: las máscaras de hígado y tumor permiten recortar regiones de interés y construir datasets derivados para experimentos de clasificación o detección, siempre en contexto de investigación.
- Evaluación comparativa de frameworks: investigadores que comparan MLX frente a PyTorch/CUDA en cargas de segmentación 3D pueden medir latencia y fidelidad de salida con este modelo como caso de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de Dice, IoU ni comparaciones cuantitativas con otros modelos; únicamente remite a la publicación original de nnU-Net (Nature Methods, 2021) y a la página del modelo en medmlx.org.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ejecutarse sobre MLX, la memoria se comparte con la memoria unificada del sistema Apple Silicon.
- GPU recomendadas: chips Apple Silicon con Metal (series M1, M2, M3, M4 y variantes Pro, Max y Ultra). No se documentan requisitos mínimos de memoria unificada.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de consumo; no aplica a GPU NVIDIA/AMD convencionales porque la implementación es específica de MLX.
- Opciones de despliegue: CLI de MedMLX (`medmlx run nnunet-liver`), paquete `nnunet-mlx>=0.11.0` con API Python, y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Entorno: Python 3.13, Apple Silicon, Metal; descarga de pesos vía `huggingface-hub` con revisión fijada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-liver-mlx (este) | nnU-Net 3D en MLX | Segmentación hígado/tumor en TC | no aplica | CC-BY-4.0 | Hugging Face, ejecución local Apple Silicon |
| nnU-Net original (MIC-DKFZ) | nnU-Net 3D en PyTorch | Segmentación biomédica general | no aplica | Apache-2.0 (código); pesos según checkpoint | GitHub y Zenodo, ejecución en GPU NVIDIA/CPU |
| Otros checkpoints nnU-Net de órganos (p. ej. páncreas, bazo) | nnU-Net 3D | Segmentación de órganos específicos | no aplica | según checkpoint | Repositorios de Zenodo y Hugging Face |

La comparación principal es frente al nnU-Net original: comparten pesos y arquitectura, pero difieren en el runtime (MLX/Metal frente a PyTorch/CUDA) y en el público objetivo (Apple Silicon frente a GPU NVIDIA). No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación; no debe usarse para diagnóstico ni decisiones médicas.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni su distribución demográfica o de equipos de adquisición, por lo que el rendimiento puede degradarse en TC con protocolos, contrastes o poblaciones distintas a las de entrenamiento.
- Riesgo de error en segmentación: como todo modelo de segmentación, puede producir falsos positivos o negativos en tumores pequeños o de bajo contraste; requiere revisión por personal cualificado en cualquier contexto de investigación clínica.
- Dependencia de plataforma: la implementación está atada a MLX y Apple Silicon; no es portable directamente a GPU NVIDIA ni a entornos Linux con CUDA sin usar el nnU-Net original.
- Idioma: los metadatos declaran solo inglés; la documentación y la interfaz están en inglés.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero la advertencia de no validación clínica limita su uso en productos sanitarios regulados; deben respetarse los avisos del archivo NOTICE y citar tanto nnU-Net como MedMLX.
- Reproducibilidad: los pesos se descargan en una revisión fijada; cambios en esa revisión o en el paquete `nnunet-mlx` podrían alterar el comportamiento.
- Metadatos incompletos: no se documentan parámetros totales, formato exacto de pesos ni cuantizaciones, lo que dificulta estimar requisitos de memoria con precisión.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-liver-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- Repositorio GitHub de MedMLX nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- Documentación de ejecución: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
- Repositorio GitHub de MedMLX (CLI y MCP): https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-liver-mlx/tree/main
- Licencia: https://huggingface.co/MedMLX/nnunet-liver-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/nnunet-liver-mlx/blob/main/NOTICE
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper original nnU-Net (arXiv): https://arxiv.org/abs/1809.10486
- Paper original nnU-Net (Nature Methods): https://doi.org/10.1038/s41592-020-01008-z
- Pesos originales (Zenodo): https://zenodo.org/records/18807203
- Paper de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Paper de MedMLX (URL): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
