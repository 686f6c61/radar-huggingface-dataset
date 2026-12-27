# 63days/PDS

## Resumen
63days/PDS es una coleccion de checkpoints de DreamBooth afinados sobre Stable Diffusion v1.5 para realizar edicion 3D mediante Posterior Distillation Sampling (PDS), un metodo publicado en CVPR 2024 por el grupo KAIST Visual AI Group. El repositorio aloja varios subdirectorios dentro de `dreambooth_ckpt`, cada uno una `StableDiffusionPipeline` completa de diffusers lista para usarse como modelo guia en el pipeline de edicion 3D de PDS.

El modelo resuelve el problema de la edicion de objetos 3D generados a partir de una imagen: PDS utiliza el score de un modelo de difusion afinado con el objeto concreto para optimizar una representacion 3D (mallas, NeRF o Gaussianas) sin necesidad de reconstruir el objeto desde cero. Al estar construido sobre Stable Diffusion 1.5 con DreamBooth, hereda su arquitectura U-Net latente y el espacio latente de 4 canales a 512x512.

Es relevante ahora para investigadores y desarrolladores que replican resultados de edicion 3D o que necesitan checkpoints guia especificos para sus propios objetos. El repositorio, de 22,4 GB, contiene varios objetos afinados; cada checkpoint se corresponde con una escena distinta y dispone de su propio `prompts.txt` con el prompt de instancia. El ID actual no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion v1.5 (U-Net difusion latente + VAE + CLIP text encoder), afinado con DreamBooth |
| Parametros totales | No disponible (checkpoints completos de SD 1.5, nombre exacto de parametros no indicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image); resolucion de entrenamiento 512x512 en SD 1.5 |
| Tipos de cuantizacion | No disponible (repositorio en pesos diffusers; cuantizaciones GGUF/ONNX no indicadas) |
| Idiomas soportados | No disponible (los prompts se procesan con CLIP, principalmente ingles) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | Diffusers (safetensors), pipeline `StableDiffusionPipeline` |

## Arquitectura y entrenamiento
Cada checkpoint es una U-Net de difusion latente de Stable Diffusion 1.5 (4 canales en espacio latente, VAE con factor de compresion 8, codificador de texto CLIP ViT-L/14) afinada mediante DreamBooth sobre imagenes de instancia de un objeto concreto. El afinado se realizo con el pipeline estandar de DreamBooth de diffusers; el prompt de instancia empleado se guarda en `prompts.txt` dentro de cada subdirectorio de `dreambooth_ckpt`.

Posterior Distillation Sampling (PDS) es la innovacion tecnica asociada: en lugar de optimizar la representacion 3D mediante score distillation clasico (SDS), PDS hace un muestreo posterior condicionado al modelo de difusion afinado, lo que mejora la fidelidad al objeto y al prompt de edicion. El repositorio no documenta el numero de pasos de entrenamiento, el tamaño del dataset de DreamBooth ni el batch o learning rate usados.

## Capacidades
- Generacion de imagenes condicionada por texto en el dominio del objeto afinado.
- Proporciona el score de difusion necesario para la optimizacion de representaciones 3D (mallas, NeRF, Gaussianas) con PDS.
- Afinado de instancia: cada checkpoint reproduce un objeto especifico aprendido con DreamBooth.
- Integracion directa con la libreria diffusers mediante `StableDiffusionPipeline`.
- No dispone de tool calling, function calling, modo de razonamiento (etiquetas think) ni capacidades de audio o vision.
- No hay soporte multi-turno ni conversacional; el uso es exclusivamente como modelo de difusion text-to-image.

## Casos de uso
- Edicion 3D de objetos a partir de una imagen: usar un checkpoint del repositorio como `--pipeline.pds.sd_pretrained_model_or_path` en la guia de edicion 3D de PDS para modificar la geometria o apariencia de una representacion 3D generada.
- Replicacion de resultados academicos: cargar los checkpoints exactos del paper con el `prompts.txt` correspondiente para reproducir las tablas y figuras de CVPR 2024.
- Generacion de activos 3D de un objeto concreto: optimizar una malla o campo de densidad neural cuya apariencia coincide con el objeto afinado usando PDS como guia de difusion.
- Prototipado artistico: afinar DreamBooth sobre un producto o personaje propio y despues usar PDS para producir variantes 3D.
- Integracion en pipelines de investigacion con diffusers: servir el checkpoint como componente de una `StableDiffusionPipeline` en scripts de optimizacion personalizados.
- Experimentacion con score distillation: comparar PDS frente a SDS u otros metodos usando los mismos checkpoints guia como control.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La informacion proporcionada no incluye métricas de FID, CLIP-score ni comparaciones numericas con otros metodos.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4-6 GB en fp16 para un pipeline SD 1.5 completo con resolucion 512x512; el uso dentro de PDS anade memoria para la representacion 3D optimizada, que depende del metodo (malla, NeRF, Gaussianas).
- GPU recomendadas: cualquier GPU con al menos 8 GB para SD 1.5 en fp16; para optimizacion 3D con PDS se recomienda RTX 3090/4090, A100 o H100 segun el tamaño de la representacion.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 3080, RTX 4070 o superiores para SD 1.5 a 512x512; la optimizacion 3D completa puede requerir mas memoria.
- Opciones de despliegue: diffusers (`StableDiffusionPipeline`), scripts de PDS del repositorio `KAIST-Visual-AI-Group/PDS`; no se documentan conversiones a GGUF, Ollama, vLLM ni TGI (no aplicables a un modelo de difusion text-to-image).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 63days/PDS (DreamBooth ckpt) | no disponible | 512x512 | SD 1.5 + DreamBooth | CreativeML OpenRAIL-M | Hugging Face, 0 descargas |
| stable-diffusion-v1-5/stable-diffusion-v1-5 (base) | ~1.000 M (U-Net + VAE + CLIP) | 512x512 | SD 1.5 base | CreativeML OpenRAIL-M | Amplia, muy usado |
| Otros metodos de edicion 3D con SD 1.5 (p. ej. Zero123, DreamFusion) | no disponible | 512x512 | guias de difusion 3D | variables | Papers/repos publicos |

No se dispone de datos numericos de rendimiento en la informacion proporcionada para comparar objetivamente frente a estos modelos.

## Limitaciones y advertencias
- Sesgos conocidos: hereda los sesgos de Stable Diffusion 1.5 y de CLIP ViT-L/14, y ademas incorpora la distribucion de las imagenes de instancia usadas en DreamBooth.
- Riesgo de alucinacion: propio de los modelos de difusion; puede generar rasgos inconsistentes del objeto cuando se usa fuera del dominio afinado.
- Limitaciones de contexto o idioma: prompts en ingles; no se documenta soporte multilingue. El objeto afinado puede degradarse si se combina con prompts muy alejados de su prompt de instancia.
- Restricciones de licencia: CreativeML OpenRAIL-M, que permite uso comercial pero con restricciones de uso (no generar contenido ilegal, danino o de vigilancia, entre otras). Revisar los terminos antes de uso en produccion.
- Caveat importante: el repositorio pesa 22,4 GB por contener varios checkpoints completos; descargar solo el subdirectorio necesario con `allow_patterns` en `snapshot_download`. El uso de estos checkpoints fuera del flujo de PDS no ha sido documentado ni validado por el autor.
- El modelo es de diciembre de 2026 y no registra descargas ni likes; no hay evidencia publica de validacion por terceros en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/63days/PDS
- Dataset de imagenes: https://huggingface.co/datasets/63days/PDS
- Paper (arXiv): https://arxiv.org/abs/2311.13831
- Codigo (GitHub): https://github.com/KAIST-Visual-AI-Group/PDS
- Guia de edicion 3D: https://github.com/KAIST-Visual-AI-Group/PDS/blob/main/3d_editing/README.md
- Project page: https://posterior-distillation-sampling.github.io/
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
