# MedMLX/swin-unetr-mlx

## Resumen

SwinUNETR para segmentación de CT abdominal es un modelo de segmentación de imágenes médicas en 3D empaquetado en formato nativo MLX para Apple Silicon. No se trata de un modelo nuevo: es el checkpoint `swin_unetr_btcv_segmentation` del consorcio MONAI, basado en el método Swin UNETR de Yucheng Tang y coautores (arXiv:2111.14791), reempaquetado por MedMLX para su ejecución sobre Metal en equipos Mac con chip de la serie M. El modelo y los pesos originales pertenecen a MONAI; este repositorio solo adapta el bundle para la librería MLX.

El modelo resuelve la tarea de segmentación semántica de órganos abdominales en volúmenes de tomografía computarizada (CT) en 3D, produciendo 13 etiquetas de órganos más fondo a partir de un volumen de entrada en formato NIfTI. La arquitectura combina un codificador Swin Transformer jerárquico con un decodificador en forma de U con conexiones de salto, lo que permite capturar contexto global en volúmenes grandes manteniendo resolución espacial fina.

Su relevancia actual es práctica: permite ejecutar un modelo de segmentación médica 3D de referencia en hardware de consumo Apple Silicon sin necesidad de GPU NVIDIA ni de infraestructura en la nube, con un repositorio de solo 0,3 GB. Está orientado a investigación y educación, y no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin UNETR (codificador Swin Transformer + decodificador U-Net con conexiones de salto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas y documentación) |
| Licencia | Apache-2.0 |
| Formato de pesos | formato nativo MLX (repositorio de 0,3 GB); pesos originales MONAI disponibles en el bundle de origen |

## Arquitectura y entrenamiento

Swin UNETR es una arquitectura híbrida que emplea un Swin Transformer como codificador para extraer representaciones jerárquicas multiescala de volúmenes 3D, y un decodificador con estructura de U-Net que fusiona esas representaciones con mapas de alta resolución mediante conexiones de salto. Esta combinación permite modelar dependencias de largo alcance en el volumen completo (ventaja del transformer) sin perder precisión en los contornos de los órganos (ventaja de la U-Net).

El checkpoint original fue entrenado por el consorcio MONAI sobre el conjunto de datos BTCV (Beyond the Cranial Vault), un benchmark de segmentación de órganos abdominales en CT. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional; esa información debe consultarse en el paper original (arXiv:2111.14791) y en el repositorio Project-MONAI/model-zoo. La innovación destacable de este repositorio concreto no es arquitectónica sino de despliegue: la portabilidad completa a MLX con ejecución sobre Metal en Apple Silicon.

## Capacidades

- Segmentación semántica 3D de órganos abdominales en volúmenes de CT en formato NIfTI.
- Producción de 13 etiquetas de órganos más la clase de fondo en una única pasada.
- Procesamiento de volúmenes 3D completos, no solo cortes 2D aislados.
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin dependencia de CUDA.
- Integración con la CLI de MedMLX y con su servidor MCP para flujos automatizados.
- Uso programático desde Python mediante la función `run` del paquete `swin_unetr_mlx`.
- No soporta tool calling, generación de texto, razonamiento multi-paso ni capacidades multimodales de lenguaje; es exclusivamente un modelo de segmentación de imágenes.

## Casos de uso

- Investigación en imagen médica: servir como línea base reproducible para comparar nuevos métodos de segmentación abdominal 3D sobre el benchmark BTCV, ejecutándose en un Mac de sobremesa sin GPU dedicada.
- Prototipado rápido en portátil: un investigador puede segmentar un CT de prueba en local con `medmlx run swin-unetr image_path=ct.nii.gz`, sin aprovisionar instancias cloud con GPU.
- Docencia y formación: demostrar en clase el funcionamiento de un transformer 3D para segmentación médica con resultados visuales inmediatos en hardware asequible.
- Preprocesado de datasets: generar máscaras de órganos abdominales de forma masiva para construir o ampliar conjuntos de datos de investigación, dado el bajo coste de ejecución en local.
- Validación de pipelines: integrar el modelo en un servidor MCP de MedMLX para probar cadenas de procesamiento de imagen médica de extremo a extremo antes de migrarlas a infraestructura de producción.
- Desarrollo de herramientas clínicas en fase de investigación: incorporar la segmentación como componente de una aplicación de escritorio para Mac orientada a exploración de imágenes, siempre con la advertencia de que no está validado para uso clínico.
- Reproducibilidad: al fijar la revisión de pesos (`--revision 0052abb4...`), permite reproducir exactamente los mismos resultados en distintos equipos Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (Dice, Hausdorff, etc.) sobre BTCV ni comparaciones numéricas con otros modelos; para datos de rendimiento del checkpoint original debe consultarse el paper arXiv:2111.14791 y el repositorio Project-MONAI/model-zoo.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; el repositorio de pesos ocupa 0,3 GB, por lo que la memoria unificada necesaria para inferencia es moderada y depende del tamaño del volumen de entrada.
- Hardware objetivo: Apple Silicon (serie M) con ejecución sobre Metal; el modelo está empaquetado específicamente para MLX y no para CUDA.
- GPU recomendadas: no aplica en el sentido tradicional; el requisito es un chip Apple M1 o superior con memoria unificada suficiente para el volumen 3D de entrada.
- Cabe en hardware de consumo: sí, en equipos Mac con Apple Silicon; no está pensado para GPU NVIDIA.
- Opciones de despliegue: CLI de MedMLX (`medmlx[segment,mcp]`), servidor MCP de MedMLX, paquete Python `swin-unetr-mlx>=0.4.1` con Python 3.13, o descarga manual de pesos con `huggingface-hub`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/swin-unetr-mlx | Swin UNETR (MLX) | Segmentación CT abdominal 3D | no disponible | Apache-2.0 | Hugging Face, MLX |
| MONAI/swin_unetr_btcv_segmentation | Swin UNETR (PyTorch) | Segmentación CT abdominal 3D | no disponible | Apache-2.0 | Hugging Face, MONAI bundle |
| Otros segmentadores 3D de referencia (p. ej. nnU-Net) | CNN U-Net 3D | Segmentación médica 3D | no disponible | variable | múltiples implementaciones |

La diferencia principal frente al checkpoint original de MONAI es el runtime: este repositorio ejecuta en MLX/Apple Silicon, mientras que el original está pensado para PyTorch. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación; no debe usarse para diagnóstico ni decisiones médicas.
- Dominio restringido: entrenado para CT abdominal (BTCV); su rendimiento fuera de esa modalidad, región anatómica o distribución de datos es desconocido.
- Idiomas: solo inglés en etiquetas y documentación.
- Sesgos: no documentados en la información disponible; los sesgos del dataset BTCV (población, equipos, protocolos de adquisición) se heredan del checkpoint original.
- Riesgo de error en la segmentación: al ser un modelo estadístico, puede producir máscaras incorrectas en casos límite, anatomías atípicas o imágenes de baja calidad; requiere revisión humana en cualquier contexto de investigación aplicada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la ausencia de validación clínica y las condiciones del modelo base deben verificarse en el NOTICE del repositorio antes de cualquier despliegue.
- Dependencia de plataforma: requiere Apple Silicon y MLX; no es portable directamente a CUDA sin volver al checkpoint original de MONAI.
- Fijación de revisión: los pesos se descargan en una revisión concreta; cambiar de revisión puede alterar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/swin-unetr-mlx
- Repositorio GitHub de MedMLX para este modelo: https://github.com/MedMLX/swin-unetr-mlx
- Documentación de ejecución: https://github.com/MedMLX/swin-unetr-mlx/blob/main/README.md#run
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Web del modelo: https://medmlx.org/models/swin-unetr-mlx/
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Checkpoint original MONAI: https://huggingface.co/MONAI/swin_unetr_btcv_segmentation/tree/e3e994c2b1438f84f431162a6b319f2819500c65
- Repositorio Project-MONAI/model-zoo: https://github.com/Project-MONAI/model-zoo
- Paper Swin UNETR: https://arxiv.org/abs/2111.14791
- Archivos del repositorio: https://huggingface.co/MedMLX/swin-unetr-mlx/tree/main
- Licencia: https://huggingface.co/MedMLX/swin-unetr-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/swin-unetr-mlx/blob/main/NOTICE
