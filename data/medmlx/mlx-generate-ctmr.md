# MedMLX/mlx-generate-ctmr

## Resumen

MLX-Generate-CTMR es un paquete de pesos convertidos a MLX (Apple Silicon) de la familia NV-Generate (MAISI) de NVIDIA, orientada a la síntesis incondicional de imágenes médicas 3D: tomografía computarizada (CT), máscaras pareadas de CT, resonancia magnética general (MR) y resonancia magnética cerebral (MR-Brain). El desarrollo original corresponde a Can Zhao, Pengfei Guo y colaboradores en NVIDIA; este repositorio lo mantiene MedMLX y solo reempaqueta los pesos publicados sin reentrenamiento, convirtiéndolos a safetensors para su ejecución nativa en MLX sobre hardware Apple.

El modelo resuelve un problema clásico en imagen médica: la escasez de datos etiquetados y las restricciones de privacidad que impiden compartir volúmenes reales de pacientes. NV-Generate genera volúmenes sintéticos 3D de alta resolución con control sobre la anatomía y el tamaño de los órganos, lo que permite aumentar datasets de entrenamiento, validar pipelines y hacer pruebas de robustez sin exponer datos clínicos.

Su relevancia actual radica en que permite ejecutar esta generación en un Mac con Apple Silicon mediante MLX, sin depender de GPUs NVIDIA, lo que facilita la investigación reproducible en entornos de escritorio. El repositorio ocupa 3,5 GB e incluye cuatro configuraciones (ct, mask, mr y mr-brain) con sus respectivos VAE, UNet y ControlNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente 3D (VAE de imagen + UNet + ControlNet para CT; VAE + UNet para MR y MR-Brain), según la familia MAISI de NVIDIA |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors para MLX; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (metadatos del repositorio; el modelo no procesa texto libre) |
| Licencia | NVIDIA Mixed Model Terms: OneWay Non-Commercial para MR general; Open Model License y Community Model License simultáneas para CT, máscaras pareadas y MR-Brain |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 3,5 GB |
| Modalidad de salida | Imagen médica 3D sintética (CT, máscaras CT, MR, MR-Brain) |
| Librería | MLX |
| Pipeline | unconditional-image-generation |

## Arquitectura y entrenamiento

La familia NV-Generate (MAISI) emplea un esquema de difusión latente en 3D: un VAE comprime el volumen médico a un espacio latente de menor dimensión y un UNet opera en ese espacio para la denoising. En la variante CT se añade un ControlNet que condiciona la generación con mapas de etiquetas anatómicas y una base de datos de tamaños de órganos (`all_anatomy_size_conditions.json`), lo que permite controlar la anatomía y el tamaño de las estructuras generadas. MAISI-v2 introduce rectified flow y una pérdida contrastiva específica por región para acelerar la síntesis 3D de alta resolución. El subdirectorio `mask/` contiene un VAE y un UNet para máscaras pareadas de CT aprendidas, con un mapeo de etiquetas (`label_dict_124_to_132.json`) que traduce entre esquemas de segmentación.

Los pesos de este repositorio son conversiones directas de los publicados por NVIDIA (`nvidia/NV-Generate-CT` y `nvidia/NV-Generate-MR-Brain`) sin reentrenamiento ni ajuste fino adicional. No se documentan en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de difusión de imagen). La innovación destacable es la disponibilidad de una implementación nativa en MLX para Apple Silicon, con descarga de pesos fijada a una revisión concreta y un runner que selecciona la configuración por directorio (`ct/`, `mask/`, `mr/`, `mr-brain/`).

## Capacidades

- Generación incondicional de volúmenes CT 3D sintéticos de alta resolución.
- Generación de máscaras pareadas de CT aprendidas, con mapeo de etiquetas entre esquemas de segmentación.
- Generación de resonancia magnética general (MR) y de resonancia magnética cerebral (MR-Brain) con secuencias configurables (por ejemplo, `mri_t1`).
- Control de anatomía y tamaño de órganos en CT mediante condiciones de tamaño y etiquetas.
- Ejecución nativa en Apple Silicon vía MLX, sin requerir GPUs NVIDIA.
- Integración con la CLI de MedMLX y con un servidor MCP para flujos automatizados.
- Reproducibilidad mediante semilla (`seed`) y descarga de pesos fijada a una revisión concreta.
- Soporte de generación por lotes a través del runner de Python (`mlx_generate_ctmr.run`).
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto libre: es un modelo de generación de imagen, no un LLM.

## Casos de uso

- Aumento de datos para entrenamiento de segmentadores: generar volúmenes CT y MR sintéticos con anatomía y tamaños controlados para ampliar datasets pequeños sin exponer datos de pacientes reales, aprovechando el ControlNet de CT y la base de datos de tamaños de órganos.
- Validación de pipelines de imagen médica: usar los volúmenes sintéticos como entrada controlada para probar preprocesado, registro, segmentación y métricas antes de disponer de datos clínicos reales.
- Investigación en privacidad y datos sintéticos: estudiar la fidelidad de volúmenes sintéticos frente a reales y evaluar su utilidad en escenarios de aprendizaje federado o compartición restringida.
- Desarrollo en Mac sin GPU NVIDIA: prototipar y depurar modelos de imagen médica en Apple Silicon con MLX, evitando la dependencia de hardware CUDA para las fases de exploración.
- Docencia y formación: generar ejemplos de CT y MR cerebral con secuencias configurables (`mri_t1`, etc.) para ilustrar anatomía y artefactos en cursos de imagen médica.
- Automatización de experimentos vía MCP: integrar el servidor MCP de MedMLX en flujos de agentes que lancen generaciones con semillas y configuraciones concretas para barridos de parámetros reproducibles.
- Benchmarking de robustez: generar volúmenes con condiciones de tamaño extremas para evaluar cómo se comportan los modelos aguas abajo ante variaciones anatómicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 3,5 GB en safetensors; la inferencia en MLX requiere cargar los pesos de la configuración seleccionada (ct, mask, mr o mr-brain) más el estado intermedio de la difusión 3D, por lo que se recomienda al menos 8-16 GB de memoria unificada en Apple Silicon para las configuraciones individuales y más si se combinan CT y máscaras.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y superiores); no se documenta soporte para GPUs NVIDIA, AMD o Intel en esta implementación MLX.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPUs de consumo con CUDA en esta implementación.
- Opciones de despliegue: MLX (`mlx-generate-ctmr>=0.9.0`), CLI de MedMLX (`medmlx run mlx-generate-ctmr-ct output_dir=generated-ct`) y servidor MCP de MedMLX; descarga de pesos con `huggingface-hub` (`hf download`) fijada a una revisión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MLX-Generate-CTMR (este) | Difusión latente 3D (CT, máscaras, MR, MR-Brain) en MLX | No disponible | No aplica | No disponible | NVIDIA Mixed Model Terms (no comercial en MR; doble licencia en CT/máscaras/MR-Brain) | Hugging Face, MLX en Apple Silicon |
| NV-Generate-CT / NV-Generate-MR-Brain (NVIDIA) | Difusión latente 3D original | No disponible | No aplica | No disponible | NVIDIA Open Model License / Community Model License / OneWay Non-Commercial | Hugging Face, PyTorch/CUDA |
| MAISI / MAISI-v2 (NVIDIA) | Difusión latente 3D con rectified flow (v2) | No disponible | No aplica | No disponible | NVIDIA (según repositorio original) | GitHub NVIDIA-Medtech, papers arXiv |

La comparativa se limita a la familia NV-Generate/MAISI porque no se dispone de datos de otros modelos de síntesis 3D de imagen médica en la información proporcionada. La diferencia clave de este repositorio es el formato MLX para Apple Silicon y el reempaquetado de pesos sin reentrenamiento; el rendimiento numérico no está documentado.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigación y educación; no está validado para uso clínico.
- La salida sintética no es ground truth y no debe interpretarse como dato clínico real.
- Licencia restrictiva: MR general es solo para investigación no comercial (NVIDIA OneWay Non-Commercial License); CT, máscaras pareadas y MR-Brain tienen una ambigüedad documentada entre Open Model License y Community Model License, y el acuerdo Community restringe algunos usos de las salidas para desarrollar otros modelos de IA y condiciona el uso en producción. Hasta que NVIDIA aclare los términos de CT, deben cumplirse ambas licencias.
- Riesgo de artefactos y alucinaciones anatómicas propias de modelos generativos: los volúmenes sintéticos pueden contener estructuras plausibles pero incorrectas.
- Sesgos potenciales derivados de los datos de entrenamiento originales de NVIDIA, no documentados en la información disponible.
- El modelo no procesa texto libre ni instrucciones en lenguaje natural; la configuración se realiza mediante parámetros del runner (modalidad, semilla, rutas de pesos).
- Dependencia de Apple Silicon: no hay soporte CUDA en esta implementación.
- Los pesos se descargan fijados a una revisión concreta; cambios de revisión pueden alterar la reproducibilidad.
- No se documentan cuantizaciones ni requisitos exactos de memoria, por lo que el dimensionamiento debe validarse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MedMLX/mlx-generate-ctmr
- Página del modelo en MedMLX: https://medmlx.org/models/mlx-generate-ctmr/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de mlx-generate-ctmr: https://github.com/MedMLX/mlx-generate-ctmr
- GitHub de MedMLX (CLI y servidor MCP): https://github.com/MedMLX/medmlx
- Repositorio original NV-Generate-CTMR (NVIDIA): https://github.com/NVIDIA-Medtech/NV-Generate-CTMR
- Paper MAISI-v2 (arXiv:2508.05772): https://arxiv.org/abs/2508.05772
- Paper MAISI (arXiv:2409.11169): https://arxiv.org/abs/2409.11169
- Paper MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Pesos NV-Generate-CT (NVIDIA): https://huggingface.co/nvidia/NV-Generate-CT
- Pesos NV-Generate-MR-Brain (NVIDIA): https://huggingface.co/nvidia/NV-Generate-MR-Brain
- Mapeo de etiquetas CT (Apache-2.0): https://github.com/NVIDIA-Medtech/NV-Generate-CTMR/blob/5cb04e82fed71f2fe64a2617ab695be1f5a37fea/configs/label_dict_124_to_132.json
- Condiciones de tamaño anatómico CT: https://huggingface.co/nvidia/NV-Generate-CT/blob/48a68e95c77a095870e3374f5b2cca1dd211f317/datasets/all_anatomy_size_conditions.json
