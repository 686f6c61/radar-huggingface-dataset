# MedMLX/mlx-generate-ctmr

## Resumen

MLX-Generate-CTMR es una conversión a MLX de los pesos de NV-Generate (familia MAISI) de NVIDIA para síntesis de imagen médica 3D (TC y RM). Lo publica el proyecto MedMLX en Hugging Face y agrupa cuatro configuraciones: TC (incluido el ControlNet para máscaras de TC emparejadas), máscaras de TC aprendidas, RM general y RM de cerebro. Los pesos originales provienen de nvidia/NV-Generate-CT y nvidia/NV-Generate-MR-Brain, y la conversión se hizo a safetensors sin reentrenamiento; el objetivo es ejecutar los modelos en Apple Silicon mediante MLX.

El paquete del repositorio ocupa 3,5 GB y expone una librería `medmlx` con pipeline `unconditional-image-generation`. Se trata de modelos de difusión 3D (VAE de imagen más UNet, y en TC además ControlNet) que generan volúmenes sintéticos de alta resolución, una técnica relevante para aumentar datos en investigación médica cuando el acceso a estudios reales está limitado por privacidad.

Es relevante ahora porque permite prototipar generación de imagen médica 3D en portátiles y equipos Apple con GPU integrada, sin depender de infraestructura CUDA, aunque con restricciones de licencia estrictas y sin validación clínica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión 3D (VAE de imagen + UNet; TC añade ControlNet; máscaras de TC usan VAE + UNet propios) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: generación de imagen, no texto) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (metadatos) |
| Licencia | NVIDIA Mixed Model Terms: NVIDIA OneWay Non-Commercial License para RM general; para TC, máscaras emparejadas y MR-Brain se exige cumplir a la vez Open Model License y Community Model License mientras NVIDIA aclare los términos |
| Formato de pesos | safetensors (nativos de MLX) |

## Arquitectura y entrenamiento

La ficha describe pesos convertidos a MLX "sin reentrenamiento" a partir de NV-Generate-CT y NV-Generate-MR-Brain. La arquitectura subyacente corresponde a MAISI / MAISI-v2 de NVIDIA: síntesis 3D de alta resolución mediante modelos de difusión con VAE de imagen y UNet, con un ControlNet en la configuración de TC y un VAE y UNet específicos para máscaras emparejadas. MAISI-v2 introduce, según sus papers, rectified flow y una función de pérdida contrastiva específica por región.

No se documentan en la información disponible el número de tokens o volúmenes de entrenamiento, la composición del dataset, ni si hubo ajuste con RLHF o DPO; estos modelos son generativos de imagen, no de lenguaje. Tampoco se detallan innovaciones de inferencia como decodificación especulativa.

## Capacidades

- Generación incondicional de volúmenes médicos sintéticos 3D de TC, RM general y RM de cerebro.
- Generación de máscaras de TC emparejadas (paired CT) mediante configuración `mask/`.
- Control de anatomía y tamaño en TC mediante base de datos de condiciones (`all_anatomy_size_conditions.json`) y mapeo de etiquetas (`label_dict_124_to_132.json`).
- Múltiples modalidades de RM: el ejemplo de la model card usa `modality="mri_t1"`.
- Inferencia en Apple Silicon mediante MLX, con librería `medmlx` y CLI / servidor MCP.
- Modo de generación reproducible con semilla (`seed`).
- No se documentan capacidades de texto, visión natural, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Aumento de datos para investigación en imagen médica: generar volúmenes sintéticos de TC y RM para entrenar o validar modelos de segmentación, con lo que se reduce la dependencia de estudios reales sujetos a privacidad.
- Prototipado en equipos Apple Silicon: validar pipelines de síntesis 3D en un Mac con GPU integrada usando MLX antes de escalar a GPU CUDA, gracias a la conversión nativa de pesos.
- Educación y formación radiológica: crear ejemplos sintéticos anotados (máscaras de TC emparejadas) para material docente, siempre con la advertencia de que la salida no es verdad de referencia.
- Investigación en modalidades de RM: sintetizar secuencias como T1 para estudiar variabilidad de protocolos o para igualar distribuciones entre centros, usando las configuraciones `mr/` y `mr-brain/`.
- Control de condiciones anatómicas: usar la base de condiciones de tamaño y el mapeo de etiquetas 124→132 para generar TC con anatomías controladas, útil en estudios de robustez de algoritmos.
- Integración en flujos MCP: exponer la generación como herramienta MCP en asistentes internos de investigación, con descarga de pesos fijada a una revisión concreta para reproducibilidad.
- Evaluación de pipelines de imagen médica sintética frente a real: comparar métricas de calidad usando semillas fijas para reproducir experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de FID, SSIM, PSNR ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- Tamaño del repositorio: 3,5 GB en safetensors; la VRAM/unified memory necesaria para inferencia no está documentada, pero debe dimensionarse según el subconjunto cargado (`ct/`, `mask/`, `mr/`, `mr-brain/`) y la resolución del volumen generado.
- GPU recomendadas: no disponible. El objetivo explícito de esta conversión es Apple Silicon vía MLX; no se documentan requisitos para GPU NVIDIA/AMD.
- Compatibilidad con GPU de consumo: sí en Apple Silicon con MLX (requiere macOS con soporte MLX); no hay datos sobre GPUs de consumo NVIDIA.
- Opciones de despliegue: MLX mediante la librería `mlx-generate-ctmr>=0.11.0`, el CLI `medmlx` y el servidor MCP de MedMLX. La model card marca `inference: false` en metadatos de Hugging Face y no menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| MLX-Generate-CTMR (este) | Difusión 3D (TC, RM, máscaras) en MLX | NVIDIA Mixed Model Terms (no comercial en RM general; doble licencia en TC/máscaras/MR-Brain) | Hugging Face, 172 descargas | Conversión sin reentrenamiento de NV-Generate; solo Apple Silicon |
| nvidia/NV-Generate-CT | Difusión 3D de TC (original) | Open Model License / Community Model License (metadatos ambiguos) | Hugging Face NVIDIA | Pesos de referencia, orientados a GPU; fuente de CT y máscaras |
| nvidia/NV-Generate-MR-Brain | Difusión 3D de RM de cerebro (original) | NVIDIA OneWay Non-Commercial | Hugging Face NVIDIA | Fuente de la configuración MR-Brain |
| NV-Generate-MR | Difusión 3D de RM general (original) | NVIDIA OneWay Non-Commercial | Hugging Face NVIDIA | Fuente de la configuración MR general |

## Limitaciones y advertencias

- Uso previsto solo para investigación y educación; no está validado para uso clínico.
- La salida sintética no es verdad de referencia y no debe emplearse como diagnóstico ni sustituir imágenes reales.
- Licencias restrictivas: RM general es solo para investigación no comercial; TC, máscaras emparejadas y MR-Brain están sujetos simultáneamente a Open Model License y Community Model License hasta que NVIDIA aclare sus términos, y la Community Agreement restringe ciertos usos de salidas para desarrollar otros modelos de IA y condiciona el uso en producción.
- No se documentan sesgos del modelo; el riesgo de artefactos o volúmenes anatómicamente implausibles no está cuantificado en la ficha.
- Idiomas: los metadatos solo indican inglés; no aplica a texto, pero la documentación no está en castellano.
- Metadatos de inferencia `inference: false`; la ejecución requiere herramientas externas (MLX/MedMLX).
- Ambigüedad de licencia en el modelo CT original (Open Model vs Community Model), lo que exige revisión legal antes de cualquier uso más allá de investigación.
- No hay benchmarks publicados que permitan comparar calidad frente a los originales NVIDIA ni frente a otras alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/mlx-generate-ctmr
- Página de modelo MedMLX: https://medmlx.org/models/mlx-generate-ctmr/
- Guía de inicio MedMLX: https://medmlx.org/get-started/
- GitHub del proyecto: https://github.com/MedMLX/mlx-generate-ctmr
- CLI/MCP MedMLX: https://github.com/MedMLX/medmlx
- Repositorio NVIDIA NV-Generate-CTMR: https://github.com/NVIDIA-Medtech/NV-Generate-CTMR
- NV-Generate-CT: https://huggingface.co/nvidia/NV-Generate-CT
- NV-Generate-MR-Brain: https://huggingface.co/nvidia/NV-Generate-MR-Brain
- Paper MAISI-v2: https://arxiv.org/abs/2508.05772
- Paper MAISI: https://arxiv.org/abs/2409.11169
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
