# MedMLX/swin-unetr-mlx

## Resumen
Swin UNETR es un modelo de segmentación semántica 3D para imágenes médicas que combina un backbone de Swin Transformer con una arquitectura en forma de U. En este caso se trata del repositorio MedMLX/swin-unetr-mlx, un reempaquetado del bundle oficial MONAI/swin_unetr_btcv_segmentation, convertido a formato nativo MLX para ejecutarse en Apple Silicon. Su tarea principal es segmentar órganos abdominales en volúmenes de TC (tomografía computarizada) en formato NIfTI, produciendo 13 etiquetas de órgano más el fondo a partir de un volumen 3D de entrada.

El modelo original fue desarrollado por el consorcio MONAI y el método Swin UNETR procede del trabajo de Yucheng Tang y coautores (2021). La relevancia de esta versión reside en que ofrece inferencia local en chips de Apple con Metal, lo que permite procesar estudios de imagen médica sin depender de GPU dedicadas ni de servicios en la nube. El repo pesa aproximadamente 0,3 GB y se publica con licencia Apache-2.0, si bien el uso previsto se limita a investigación y educación, sin validación clínica.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Swin UNETR (backbone Swin Transformer 3D con decoder en forma de U) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen 3D) |
| Tipos de cuantización | no disponible (pesos nativos MLX); el repo ocupa ~0,3 GB |
| Idiomas soportados | en (etiquetas y documentación) |
| Licencia | Apache-2.0 (uso para investigación y educación; no validado para uso clínico) |
| Formato de pesos | nativo MLX (reempaquetado desde el bundle MONAI, revisión fijada del repo) |

## Arquitectura y entrenamiento
Swin UNETR es una red de segmentación 3D híbrida: utiliza un Swin Transformer jerárquico como encoder, adaptado a volúmenes tridimensionales mediante ventanas desplazadas (shifted windows), y un decoder convolucional en forma de U que reconstruye la máscara de segmentación a la resolución original. El método original describe un preentrenamiento autosupervisado sobre datos de imagen médica 3D antes del ajuste fino para la tarea de segmentación, lo que mejora la representación de estructuras anatómicas con pocos datos etiquetados.

El checkpoint repaquetado corresponde al bundle de segmentación BTCV (Beyond the Cranial Vault) de MONAI, entrenado para delimitar órganos abdominales en TC. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de segmentación). Tampoco se documenta insight técnico adicional sobre optimizaciones de inferencia específicas de MLX como decodificación especulativa (no aplicable a segmentación densa).

## Capacidades
- Segmentación 3D de órganos abdominales en volúmenes de TC en formato NIfTI.
- Salida con 13 etiquetas de órgano más la clase fondo (máscara densa por vóxel).
- Compatibilidad con el pipeline `image-segmentation` de Hugging Face.
- Inferencia nativa en Apple Silicon mediante Metal y el stack MLX.
- Integración con la CLI de MedMLX y con un servidor MCP para flujos automatizados.
- Ejecución local sin conexión a servicios en la nube una vez descargados los pesos.
- No dispone de capacidades de generación de texto, tool calling de lenguaje, razonamiento textual ni visión natural.

## Casos de uso
- Investigación en segmentación abdominal: usar el modelo para generar máscaras de referencia en estudios retrospectivos de TC y comparar resultados entre cohortes.
- Prototipado en Apple Silicon: ejecutar segmentación 3D local sobre un Mac para validar pipelines antes de fijar una arquitectura de producción en servidor.
- Automatización de preprocesado radiológico: generar segmentaciones de órganos como entrada a análisis posteriores (volumetría, análisis morfológico) en un flujo reproducible con NIfTI como entrada y salida.
- Docencia y formación: mostrar a estudiantes de imagen médica cómo un transformer jerárquico resuelve una tarea densa 3D con un ejemplo ejecutable en hardware doméstico.
- Evaluación de modelos base: servir como línea base del bundle BTCV para comparar variantes o ajustes finos en tarea abdominal.
- Integración en flujos asistidos por agentes: exponer el modelo a través del servidor MCP de MedMLX para que un asistente local invoque la segmentación de forma programática en tareas de investigación.
- Reproducibilidad de benchmarks: ejecutar el checkpoint original con revisiones fijadas y entorno MLX para replicar experimentos sin depender de GPU CUDA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia orientada a Apple Silicon con Metal; el repo ocupa aproximadamente 0,3 GB, por lo que el peso en memoria es reducido.
- VRAM unificada estimada: no disponible de forma explícita, aunque el tamaño de pesos (~0,3 GB) es compatible con cualquier Mac con chip de la serie M; la memoria efectiva dependerá del tamaño del volumen 3D de entrada.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3 y superiores) con soporte Metal y Python 3.13; no se documenta soporte para CUDA, A100, H100 ni RTX 4090 en esta versión.
- Cabe en hardware consumer: sí, en equipos Apple Silicon; en GPU convencionales habría que usar el bundle original MONAI en lugar de esta variante MLX.
- Opciones de despliegue: CLI de MedMLX (`medmlx run swin-unetr`), servidor MCP de MedMLX, paquete Python independiente `swin-unetr-mlx>=0.5.2`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a segmentación de imagen).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/swin-unetr-mlx | Swin UNETR en MLX | Segmentación abdominal 3D (TC) | Apache-2.0 | Hugging Face, enfocado a Apple Silicon |
| MONAI/swin_unetr_btcv_segmentation | Swin UNETR (bundle original) | Segmentación abdominal 3D (TC) | Apache-2.0 | Hugging Face, entorno MONAI/PyTorch |
| Otros modelos de segmentación 3D abdominal | no disponible | Segmentación 3D | no disponible | no disponible |

La diferencia clave frente al bundle original de MONAI es el runtime: el repositorio MedMLX reempaqueta los pesos para ejecución nativa con MLX y Metal, mientras que el original está pensado para MONAI sobre PyTorch. Los parámetros y el contexto no aplican igual al tratarse de un modelo de segmentación.

## Limitaciones y advertencias
- Uso previsto exclusivamente de investigación y educación; no está validado para uso clínico ni diagnóstico.
- Riesgo de error en la segmentación en volúmenes con anatomía atípica, artefactos o adquisiciones fuera de la distribución de BTCV.
- Solo admite entradas NIfTI de TC abdominal 3D; no cubre otras modalidades (RM, PET) ni otras regiones anatómicas.
- Idiomas: el pipeline no procesa texto en producción; la documentación y etiquetas están en inglés.
- No se documentan sesgos específicos más allá de los derivados del conjunto de entrenamiento BTCV.
- La cuantización y el rendimiento numérico de los pesos MLX no están detallados; el repo no ofrece métricas publicadas.
- Compatibilidad restringida a Apple Silicon y Python 3.13 en los ejemplos oficiales; fuera de ese entorno no es directamente ejecutable.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/MedMLX/swin-unetr-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/swin-unetr-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub del repositorio MedMLX: https://github.com/MedMLX/swin-unetr-mlx
- Archivos del repo en Hugging Face: https://huggingface.co/MedMLX/swin-unetr-mlx/tree/main
- Artículo de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original MONAI model-zoo: https://github.com/Project-MONAI/model-zoo
- Paper de Swin UNETR: https://arxiv.org/abs/2111.14791
- Pesos originales MONAI (revisión fijada): https://huggingface.co/MONAI/swin_unetr_btcv_segmentation/tree/e3e994c2b1438f84f431162a6b319f2819500c65
- Documentación de ejecución: https://github.com/MedMLX/swin-unetr-mlx/blob/main/README.md#run
- Dataset de ejemplo AMOS22: https://doi.org/10.5281/zenodo.7262581
