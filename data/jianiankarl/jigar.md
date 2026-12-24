# jianiankarl/JIGAR

## Resumen

JIGAR (Intrinsic Alignment by Generation) es un modelo de reconstrucción monocular de mano y objeto a partir de una única fotografía RGB. Lo desarrolla jianiankarl (Jiani Gong) y se presenta como aceptado en ICLR 2027. A diferencia de los modelos de reconstrucción 3D genéricos, JIGAR genera dos mallas separadas —mano derecha y objeto sostenido— en un mismo marco de cámara compartido, de modo que ambas pueden visualizarse juntas con la escala y el agarre estimados.

Técnicamente, JIGAR no es un modelo independiente, sino un conjunto de adaptadores (LoRA y tensores de adapter) que modifican el generador de imagen a 3D tencent/Hunyuan3D-2.1, junto con un clasificador de superficies entrenado de forma independiente para separar mano y objeto en la malla generada. Los tres ficheros suman 376,23 MB y se distribuyen en formato safetensors.

Es relevante porque aborda un problema concreto y poco cubierto: la reconstrucción de interacciones mano-objeto desde una sola vista, útil en robótica de manipulación, captura de movimiento, realidad aumentada y generación de datos sintéticos. El pipeline depende de modelos externos (DiT de Hunyuan3D-2.1, DINOv2, SAM 3, FLUX.2-dev 4-bit, WiLoR y MANO) y de un modelo de visión-lenguaje configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA + tensores de adapter sobre DiT de Hunyuan3D-2.1 (generador imagen-a-3D) más clasificador de superficies independiente |
| Parametros totales | No disponible (pesos del bundle: 376,23 MB en tres safetensors; 420 + 475 + 213 tensores) |
| Parametros activos | No es MoE |
| Longitud de contexto | No aplica / no disponible (modelo imagen-a-3D, no de lenguaje) |
| Tipos de cuantizacion | No disponible para los pesos JIGAR; el pipeline usa FLUX.2-dev en 4-bit y el checkpoint oficial de Hunyuan3D-2.1 en fp16 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; la interacción con el VLM depende del proveedor configurado) |
| Licencia | jigar-research-weights (uso no comercial en investigación; uso comercial, servicios públicos de inferencia y redistribución requieren autorización; código fuente bajo MIT) |
| Formato de pesos | safetensors (`u0.safetensors`, `jig.safetensors`, `split.safetensors`); salida en PLY (`hand.ply`, `object.ply`) y `metadata.json` |

## Arquitectura y entrenamiento

JIGAR se compone de tres piezas. `u0.safetensors` (176,38 MB, 420 tensores) es el generador condicionado por imagen: el script de preparación combina 336 matrices LoRA y 84 tensores de adapter con el DiT oficial de Hunyuan3D-2.1. `jig.safetensors` (182,70 MB, 475 tensores) añade condicionamiento por render de la mano y actualizaciones aprendidas para reconstruir el agarre. `split.safetensors` (17,15 MB, 213 tensores) es un clasificador de superficies entrenado de forma independiente que separa las superficies de mano y objeto en la malla generada e incluye cuatro contadores.

Los checkpoints publicados son los de entrenamiento sintético, anteriores al refinamiento con DexYCB descrito en el artículo. JIG corresponde al final de la etapa condicionada por render de siete épocas. El entrenamiento usa ObMan, ShapeNet y geometría MANO. El pipeline completo integra además DINOv2 (extracción de características), SAM 3 (segmentación), FLUX.2-dev 4-bit (revisión de completitud vía VLM), WiLoR (estimación de pose de mano) y MANO (modelo paramétrico de mano). La preparación de pesos se ejecuta en CPU y requiere unos 12,23 GB de disco adicional.

## Capacidades

- Reconstrucción monocular de una mano derecha y el objeto que sostiene a partir de una única fotografía RGB.
- Generación de dos mallas 3D separadas (`hand.ply` y `object.ply`) en un marco de cámara compartido (marco de cámara de WiLoR, unidades en metros).
- Estimación de escala y agarre consistentes entre mano y objeto, sin reescalado ni recentrado posterior.
- Separación automática de superficies mano/objeto mediante clasificador dedicado.
- Integración con un VLM configurable (endpoint y credencial vía `configs/local.json`) para revisión de completitud de la imagen de entrada.
- Flujo de inferencia por línea de comandos con comprobación previa de entradas (`--check`) y verificación de checksums SHA-256.
- No es un modelo de lenguaje: no ofrece generación de texto, tool calling, agentes ni capacidades multilingües propias.

## Casos de uso

- Robótica de manipulación: reconstruir el agarre y la geometría del objeto sostenido a partir de una imagen para inicializar políticas de agarre o planificación de pinzas; las mallas en metros permiten transferir directamente dimensiones al simulador.
- Generación de datos sintéticos de interacción mano-objeto: producir pares mano-objeto etiquetados para entrenar detectores de agarre o modelos de pose, aprovechando que el bundle ya se entrenó con datos sintéticos (ObMan, ShapeNet).
- Captura de movimiento y animación: obtener pose de mano (vía WiLoR) y malla del objeto en un mismo marco para animar avatares o prototipos de RA.
- Realidad aumentada: insertar el objeto virtual reconstruido en la escena respetando la oclusión y escala respecto a la mano real capturada en una foto.
- Visión por computador para investigación: banco de pruebas para estudiar reconstrucción monocular de interacciones y comparar con enfoques de reconstrucción 3D genéricos (Hunyuan3D-2.1 sin adaptadores).
- Catalogación de objetos en escenas domésticas: recuperar malla 3D de un objeto sostenido a partir de una foto de usuario, útil en inventarios o comercio electrónico (con las restricciones de licencia no comercial).
- Análisis ergonómico preliminar: medir dimensiones mano-objeto y geometría de agarre para estudios de accesibilidad o diseño de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que "las puntuaciones de benchmark del artículo no se han verificado para este bundle", al tratarse de los checkpoints de entrenamiento sintético previos al refinamiento con DexYCB.

## Requisitos de hardware

- Los autores ejecutaron un ejemplo completo en una RTX 4090 de 24 GiB usando decisiones de visión-grabadas; ese run no probó un servicio VLM en vivo.
- VRAM estimada para inferencia: no disponible de forma desglosada; el entorno de referencia es 24 GiB de VRAM.
- GPU recomendadas: RTX 4090 (verificada), y por capacidad superior A100/H100 si se dispone de ellas; no confirmado en la información.
- Cabe en GPU de consumo: sí, RTX 4090 de 24 GiB verificada; no hay datos para GPUs de menor VRAM.
- Espacio en disco: 376,23 MB de pesos JIGAR más ~12,23 GB adicionales durante la preparación, más los modelos externos (Hunyuan3D-2.1 DiT y ShapeVAE, DINOv2-large, SAM 3, FLUX.2-dev 4-bit, WiLoR, MANO).
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un LLM). Se ejecuta con el repositorio JIGAR (`install.py`, `prepare_weights.py`, `infer.py`) en Linux con Conda y Python 3.11.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JIGAR (jianiankarl) | Adaptadores LoRA sobre DiT imagen-a-3D + clasificador de superficies | No disponible (bundle 376,23 MB) | No aplica | jigar-research-weights (no comercial) | Abierto en HF, descarga directa |
| Hunyuan3D-2.1 (Tencent) | Generador imagen-a-3D (DiT + ShapeVAE) | No disponible en la información | No aplica | Licencia de Tencent (consultar términos) | Abierto en HF; modelo base de JIGAR |
| ObMan (Willow) | Reconstrucción mano-objeto monocular (dataset y método de referencia) | No disponible | No aplica | Licencia ObMan (uso de investigación) | Dataset público; usado en entrenamiento de JIGAR |

JIGAR se distingue de Hunyuan3D-2.1 en que añade condicionamiento específico de mano y separación de superficies mano/objeto, mientras que el modelo base reconstruye un único objeto sin distinción de partes. Frente a ObMan, JIGAR emplea un paradigma generativo con DiT y modelos fundacionales externos en lugar de un enfoque discriminativo puro. No hay datos comparativos de rendimiento publicados para esta versión del bundle.

## Limitaciones y advertencias

- Checkpoints de entrenamiento sintético: no incluyen el refinamiento con DexYCB y sus puntuaciones de benchmark no están verificadas.
- Solo admite una mano derecha sosteniendo un único objeto; no se ha documentado soporte para manos izquierdas, múltiples objetos o manos vacías.
- La reconstrucción de una sola vista puede fallar en superficies ocluidas y producir intersecciones entre mano y objeto.
- Cuando la revisión de completitud del VLM rechaza la imagen o es incierta, el pipeline conserva la superficie del objeto procedente de la malla separada, lo que puede degradar la fidelidad.
- El pipeline envía la fotografía e imágenes de revisión a un proveedor VLM externo configurable, con posibles costes y requisitos de permisos sobre las imágenes.
- Licencia restrictiva: uso no comercial en investigación únicamente; el uso comercial, los servicios públicos de inferencia y la redistribución requieren autorización separada. El código fuente es MIT, pero los pesos no.
- La distribución de los adaptadores es específica de esta implementación; no funciona con otros loaders sin adaptación.
- Dependencias externas con sus propios términos y procedimientos de acceso (SAM 3, MANO, FLUX.2-dev, WiLoR, Hunyuan3D-2.1), que pueden restringir el uso en producción o exigir registro.
- Riesgo de alucinación geométrica inherente a la generación 3D: superficies plausibles pero incorrectas en zonas no visibles de la foto.
- Sesgos de los datos de entrenamiento (ObMan, ShapeNet) hacia categorías de objetos y formas de mano presentes en esos corpus.
- Requiere verificación de la jurisdicción ("territorio licenciado") antes de descargar `u0` y `jig`; los términos completos están en el fichero LICENSE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/jianiankarl/JIGAR
- Página del proyecto: https://jianiangong.github.io/JIGAR/
- Galería interactiva: https://jianiangong.github.io/JIGAR/#interactive
- Código fuente: https://github.com/jianiangong/JIGAR
- Guía de instalación: https://github.com/jianiangong/JIGAR/blob/main/docs/SETUP.md
- Guía de pesos: https://github.com/jianiangong/JIGAR/blob/main/docs/WEIGHTS.md
- Modelo base Hunyuan3D-2.1: https://huggingface.co/tencent/Hunyuan3D-2.1
- DINOv2-large: https://huggingface.co/facebook/dinov2-large
- SAM 3: https://huggingface.co/facebook/sam3
- FLUX.2-dev 4-bit: https://huggingface.co/diffusers/FLUX.2-dev-bnb-4bit
- WiLoR: https://github.com/rolpotamias/WiLoR
- MANO: https://mano.is.tue.mpg.de/
- ObMan (licencia/dataset): https://www.di.ens.fr/willow/research/obman/data/license.html
- ShapeNetCore: https://huggingface.co/datasets/ShapeNet/ShapeNetCore
