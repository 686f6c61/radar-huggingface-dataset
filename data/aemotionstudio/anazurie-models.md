# AEmotionStudio/anazurie-models

## Resumen

`AEmotionStudio/anazurie-models` no es un modelo de lenguaje, sino un repositorio espejo (mirror) de 131,5 GB que agrupa copias de los modelos que utiliza el proyecto Anazurie, una herramienta de generacion y procesamiento 3D. El repositorio lo mantiene AEmotionStudio para garantizar que el proyecto siga funcionando aunque los modelos originales se muevan o desaparezcan; el autor declara explicitamente que no ha creado ninguno de los modelos y que sus creadores originales no respaldan esta copia.

El contenido es heterogeneo: incluye modelos de segmentacion de imagen (BiRefNet), de representacion visual (DINOv3, DINOv2, CLIP), de generacion 3D (TRELLIS.2, Pixal3D, Direct3D-V3, VecShape, Hi3D, LATO.2, SkinTokens), de generacion de imagen (FLUX.2 klein en versiones 4B y 9B base, Qwen-Image 2.1, MOSS-Image), de texturizado (UltraTex) y codificadores de texto para animacion (Qwen3-8B y CLIP para HY-Motion). No hay un unico modelo con arquitectura, tamano o contexto unificados: cada carpeta corresponde a un modelo distinto con su propia licencia.

Su relevancia es operativa, no de rendimiento: sirve como fuente estable de pesos para pipelines 3D reproducibles, pero obliga a revisar licencia por carpeta antes de cualquier uso, ya que dos de ellas (`ultratex` y `qwen-image`) son solo para uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio agregado de multiples modelos: transformers, difusion, segmentacion, 3D) |
| Parametros totales | no disponible (varia por carpeta; p. ej. FLUX.2 klein base 9B, Qwen3-8B, TRELLIS.2-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (Hi3D se distribuye reducido a INT8) |
| Idiomas soportados | no disponible |
| Licencia | other / several-see-each-folder (cada carpeta tiene su propia licencia; ver LICENSES.md) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: es una coleccion de copias sin modificar de pesos publicados por terceros, salvo donde el fichero `NOTICE` de una carpeta indique lo contrario. Por tanto, no hay datos de entrenamiento, numero de tokens, composicion del dataset ni proceso de RLHF/DPO asociados al repositorio en si.

Las arquitecturas presentes son diversas y corresponden a cada modelo original: redes de segmentacion binaria (BiRefNet), backbones de vision auto-supervisados (DINOv3, DINOv2), codificadores texto-imagen (CLIP), modelos de difusion para imagen (FLUX.2 klein 4B y 9B base, Qwen-Image 2.1, MOSS-Image), y modelos de generacion/reconstruccion 3D (TRELLIS.2-4B, Pixal3D, Direct3D-V3, VecShape, Hi3D, LATO.2, SkinTokens). La unica modificacion declarada es la reduccion de Hi3D a INT8. HY-Motion, por su licencia restringida fuera de la UE, Reino Unido y Corea del Sur, se aloja en un repositorio separado (`AEmotionStudio/anazurie-hy-motion`).

## Capacidades

- Segmentacion de primer plano y matting mediante BiRefNet.
- Extraccion de caracteristicas visuales densas con DINOv3 y DINOv2.
- Generacion de imagen a partir de texto con FLUX.2 klein 4B (Apache-2.0), FLUX.2 klein base 9B (no comercial), Qwen-Image 2.1 (Qwen Research License) y MOSS-Image (Apache-2.0).
- Texturizado de mallas 3D con UltraTex sobre FLUX.2 klein base 9B (no comercial).
- Generacion y reconstruccion 3D con TRELLIS.2-4B, Pixal3D, Direct3D-V3, VecShape, Hi3D (INT8) y LATO.2.
- Generacion de tokens de piel/UV con SkinTokens.
- Codificacion de texto para animacion con Qwen3-8B y CLIP, orientada a HY-Motion.
- No disponible: tool calling, modo agente, razonamiento multi-paso, capacidades conversacionales o multilingues propias del repositorio.

## Casos de uso

- Pipeline de generacion 3D reproducible: usar TRELLIS.2-4B, Pixal3D o Direct3D-V3 desde este mirror para reconstruir objetos a partir de imagenes, evitando que una retirada del modelo original rompa el flujo de trabajo.
- Segmentacion previa en flujos de captura 3D: aplicar BiRefNet para aislar el objeto de interes antes de pasarlo a un modelo de reconstruccion, reduciendo ruido de fondo en la entrada.
- Texturizado automatico de mallas: emplear UltraTex con FLUX.2 klein base 9B para generar texturas a partir de prompts, teniendo en cuenta que la licencia es no comercial.
- Generacion de imagenes de referencia: usar FLUX.2 klein 4B o MOSS-Image (ambos Apache-2.0) para producir imagenes de entrada que alimenten etapas posteriores de modelado 3D.
- Extraccion de caracteristicas para recuperacion o clasificacion visual: emplear DINOv3 o DINOv2 como backbone congelado en tareas de similitud y clustering de imagenes.
- Animacion basada en texto: combinar los codificadores Qwen3-8B y CLIP con HY-Motion (repositorio separado) para generar movimiento a partir de descripciones, respetando la restriccion geografica de su licencia.
- Entorno de investigacion con dependencias fijadas: clonar el mirror para disponer de versiones concretas y estables de todos los modelos, evitando cambios o eliminaciones en los repositorios originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende de la carpeta. El repo completo ocupa 131,5 GB en disco, por lo que el almacenamiento es el primer cuello de botella.
- Modelos grandes del conjunto: FLUX.2 klein base 9B y Qwen-Image 2.1 requieren GPU de gama alta (A100/H100 o RTX 4090 con cuantizacion) para inferencia comoda; TRELLIS.2-4B y Pixal3D son de tamano medio (4B) y pueden ejecutarse en GPUs de 24 GB con optimizaciones.
- Modelos pequenos (BiRefNet, DINOv2/v3, CLIP, SkinTokens, LATO.2): aptos para GPU de consumo (RTX 3060/4070 en adelante) e incluso CPU para inferencia por lotes.
- Opciones de despliegue: no especificadas en el repositorio; al tratarse de safetensors, son compatibles con los frameworks originales de cada modelo (Diffusers, Transformers, repositorios de TRELLIS.2/Pixal3D, etc.).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | anazurie-models (mirror) | Repositorios originales individuales | Repositorio HY-Motion separado |
|---|---|---|---|
| Contenido | Copias agregadas de ~13 modelos | Un modelo por repositorio | HY-Motion y dependencias |
| Parametros | Variados (hasta 9B) | Variados | No disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | Mixta por carpeta | La de cada autor | Restringida fuera de UE/UK/Corea del Sur |
| Disponibilidad | Espejo mantenido por tercero | Fuente canonica | Repositorio propio del mismo autor |

## Limitaciones y advertencias

- No es un modelo entrenado por AEmotionStudio: los creadores originales no respaldan esta copia.
- Licencias heterogeneas: `ultratex` (FLUX Non-Commercial License v2.1) y `qwen-image` (Qwen Research License) son solo para uso no comercial; el resto combina MIT, Apache-2.0, DINOv3 License y Hi3D Open License Agreement 1.0.
- Riesgo legal si se usa en produccion sin revisar `LICENSES.md` carpeta por carpeta.
- HY-Motion no esta incluido aqui por su restriccion geografica; usarlo fuera de la UE, Reino Unido y Corea del Sur requiere atencion adicional.
- El mirror puede quedar desactualizado respecto a los modelos originales; el autor recomienda obtener los modelos de sus paginas originales cuando sea posible.
- Sin benchmarks ni metricas de rendimiento publicadas en el repositorio.
- El repositorio no documenta requisitos de hardware ni instrucciones de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/anazurie-models
- Licencias por carpeta: https://huggingface.co/AEmotionStudio/anazurie-models/blob/main/LICENSES.md
- Proyecto Anazurie: https://github.com/AEmotionStudio/Anazurie
- Repositorio HY-Motion: https://huggingface.co/AEmotionStudio/anazurie-hy-motion
- Modelos originales citados en la model card: ZhengPeng7/BiRefNet, facebookresearch/dinov3, microsoft/TRELLIS.2-4B, TencentARC/Pixal3D, wushuang98/Direct3D-V3-1.1, wushuang98/VecShape, hi3d-official/Hi3Dv1.0, black-forest-labs/FLUX.2-klein-base-9B, yiboz2001/UltraTex, Qwen/Qwen-Image-2.1, black-forest-labs/FLUX.2-klein-4B, OpenMOSS-Team/MOSS-Image-SFT, LoHhhha/LATO.2, VAST-AI/SkinTokens, Qwen/Qwen3-8B, openai/CLIP.
