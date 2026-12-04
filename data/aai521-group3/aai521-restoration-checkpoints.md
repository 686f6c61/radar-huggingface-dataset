# aai521-group3/aai521-restoration-checkpoints

## Resumen

AAI-521 Group 3 restoration checkpoints es un repositorio que agrupa cuatro modelos de vision por computador ajustados (fine-tuned) para un pipeline de restauracion de fotografias historicas. Lo desarrolla el grupo 3 de la asignatura AAI-521 Applied Computer Vision de la University of San Diego, y cada componente resuelve una etapa distinta del proceso: colorizacion, eliminacion de ruido, rellenado de zonas perdidas (inpainting) y superresolucion. No se trata de un modelo unico, sino de un conjunto de pesos derivados de cuatro modelos base distintos (DDColor, SCUNet, Stable Diffusion 1.5 inpainting y Swin2SR), empaquetados juntos para que el pipeline los cargue de forma automatica.

El interes practico esta en el dominio de aplicacion: el ajuste se realizo sobre fotografias en color del Library of Congress, en concreto de los fondos FSA/OWI (1939-1944) y DOCUMERICA (1972-1977), degradadas de forma sintetica. Esto lo hace util como referencia para tareas de patrimonio digital, archivo fotografico y restauracion documental, donde los modelos genericos suelen fallar por la distribucion particular de grano, desaturacion y artefactos de esas epocas.

El repositorio ocupa 1.0 GB y esta etiquetado con licencia "other", ya que cada conjunto de pesos hereda la licencia de su modelo base. No declara idiomas ni pipeline en los metadatos de Hugging Face, y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro modelos independientes: DDColor (colorizacion), SCUNet (denoising), Stable Diffusion 1.5 inpainting con LoRA (inpainting), Swin2SR x4 (superresolucion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica a la tarea) |
| Licencia | other (cada peso hereda la licencia de su modelo base) |
| Formato de pesos | safetensors (`best.safetensors`; `best_lora/` para el LoRA de SD 1.5) |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo, sino cuatro checkpoints con arquitecturas distintas. La colorizacion usa DDColor, un modelo de colorizacion de imagenes basado en transformers con consultas de color; el checkpoint parte de `piddnad/ddcolor_modelscope` y se entreno durante 4000 pasos, alcanzando un LPIPS de validacion de 0.07213. El denoising emplea SCUNet, una red convolucional para restauracion de imagenes, partiendo de `deepinv/scunet`, con 6000 pasos y un PSNR de validacion de 35.53. El inpainting se basa en Stable Diffusion 1.5 inpainting ajustado mediante LoRA (`inpaint_sd15_lora/`), con 3000 pasos y LPIPS 0.05877. La superresolucion usa Swin2SR x4, un transformer basado en ventanas deslizantes, partiendo de `caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr`, con 6000 pasos y PSNR 33.81.

El entrenamiento se realizo sobre fotografias historicas en color del Library of Congress (FSA/OWI 1939-1944 y DOCUMERICA 1972-1977) a las que se aplico degradacion sintetica para generar pares de entrada y referencia. Cada carpeta incluye el mejor checkpoint, la configuracion de entrenamiento y las metricas de validacion por paso. El script `scripts/download_models.py` coloca las carpetas en `$AAI521_DATA_ROOT/checkpoints/`, desde donde el pipeline las carga automaticamente. No se detalla el numero de imagenes de entrenamiento ni la composicion exacta del dataset mas alla de las colecciones citadas.

## Capacidades

- Colorizacion de fotografias historicas en blanco y negro o desaturadas, con el checkpoint DDColor ajustado al dominio FSA/OWI y DOCUMERICA.
- Eliminacion de ruido y artefactos de compresion o escaneado mediante SCUNet.
- Rellenado de zonas danadas, rasgadas o ausentes en fotografias mediante inpainting con SD 1.5 y LoRA.
- Superresolucion x4 de imagenes de baja resolucion mediante Swin2SR.
- Encadenamiento de las cuatro etapas en un pipeline unico de restauracion.
- Carga automatica de checkpoints desde un directorio de datos configurable.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un conjunto de modelos de vision, no un modelo de lenguaje.
- No dispone de modo de razonamiento ni de procesamiento de audio.

## Casos de uso

- Digitalizacion de archivos fotograficos historicos: aplicar el pipeline completo sobre escaneos de fondos como FSA/OWI o DOCUMERICA para obtener versiones restauradas y en color antes de su publicacion en catalogos digitales.
- Restauracion de fotografias familiares antiguas: usar el checkpoint de inpainting para recuperar zonas rasgadas o manchadas y el de superresolucion para aumentar la resolucion de copias de baja calidad.
- Preparacion de material para exposiciones y publicaciones: mejorar la calidad visual de imagenes de archivo sin intervencion manual, reduciendo el tiempo de retoque por imagen.
- Limpieza de escaneos con ruido de sensor o de compresion: aplicar SCUNet como paso previo a cualquier otro procesamiento para evitar amplificar artefactos.
- Colorizacion de material documental en blanco y negro: emplear DDColor ajustado para obtener versiones en color coherentes con la epoca, utiles en documentales y materiales divulgativos.
- Investigacion en vision por computador: servir como referencia reproducible de un pipeline de restauracion en cuatro etapas con metricas de validacion publicadas (LPIPS y PSNR) para comparar con otros enfoques.
- Preprocesado en proyectos de humanidades digitales: integrar el pipeline en flujos de trabajo que requieran normalizar y mejorar grandes lotes de imagenes historicas antes de su analisis.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de validacion del autor durante el ajuste, no comparaciones con otros modelos en benchmarks estandar.

| Tarea | Modelo base | Pasos | Metrica de validacion |
|---|---|---|---|
| Colorizacion | DDColor (piddnad/ddcolor_modelscope) | 4000 | LPIPS 0.07213 |
| Denoising | SCUNet (deepinv/scunet) | 6000 | PSNR 35.53 |
| Inpainting | SD 1.5 inpainting + LoRA | 3000 | LPIPS 0.05877 |
| Superresolucion | Swin2SR x4 (caidas) | 6000 | PSNR 33.81 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 1.0 GB en total, lo que sugiere que los checkpoints son ligeros, pero el inpainting con SD 1.5 requiere mas memoria en inferencia que los otros tres componentes.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de los modelos base, una GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente para inferencia, aunque no se confirma en la model card.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, pero no se especifica.
- Opciones de despliegue: el pipeline oficial se ejecuta mediante el repositorio de GitHub `NolanRobbins/AAI-521-Final-Project` y el script `scripts/download_models.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AAI-521 Group 3 restoration checkpoints | Colorizacion, denoising, inpainting, superresolucion | no disponible | no aplica | other (heredada de cada base) | Hugging Face, 1.0 GB |
| piddnad/ddcolor_modelscope | Colorizacion | no disponible | no aplica | no disponible | Hugging Face |
| deepinv/scunet | Denoising | no disponible | no aplica | no disponible | Hugging Face |
| caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr | Superresolucion x4 | no disponible | no aplica | no disponible | Hugging Face |

La comparativa se limita a los modelos base de los que derivan los checkpoints, ya que no se han publicado comparaciones con alternativas de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Al ser pesos derivados de cuatro modelos base, cada conjunto hereda la licencia de su origen; es necesario revisar las model cards de DDColor, SCUNet, SD 1.5 inpainting y Swin2SR antes de cualquier uso comercial.
- El ajuste se realizo sobre un dominio muy concreto (fotografia historica FSA/OWI y DOCUMERICA con degradacion sintetica), por lo que el rendimiento fuera de ese dominio no esta garantizado.
- No se documenta el numero de imagenes de entrenamiento ni la composicion exacta del dataset, lo que dificulta evaluar la robustez y los sesgos del ajuste.
- La colorizacion puede producir colores plausibles pero no historicamente exactos; no debe usarse como fuente de verdad para la reconstruccion cromatica de originales.
- El inpainting generativo (SD 1.5) puede introducir contenido inventado en las zonas rellenadas, con riesgo de alterar el significado de la imagen original.
- No hay informacion sobre sesgos demograficos o culturales del ajuste.
- No se declaran idiomas ni pipeline en los metadatos, y el repositorio no tiene descargas ni likes, lo que indica que no ha sido validado por la comunidad.
- No se proporcionan requisitos de hardware ni latencias, lo que complica la planificacion de despliegues en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aai521-group3/aai521-restoration-checkpoints
- Repositorio del proyecto en GitHub: https://github.com/NolanRobbins/AAI-521-Final-Project
- Modelo base de colorizacion: https://huggingface.co/piddnad/ddcolor_modelscope
- Modelo base de denoising: https://huggingface.co/deepinv/scunet
- Modelo base de inpainting: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-inpainting
- Modelo base de superresolucion: https://huggingface.co/caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr
