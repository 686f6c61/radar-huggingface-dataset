# davetha/LTX-2.5-Distilled-Radiance-IQ8R-R25

## Resumen

LTX-2.5-Distilled-Radiance-IQ8R-R25 es un contenedor de pesos derivado de LTX-2.5 de Lightricks, empaquetado en formato `.rad` para su uso con la libreria radiance (orientada a aceleracion ROCm/AMD). Lo publica el usuario davetha como parche de compatibilidad: la version 2.5.0 de radiance reescribio el esquema de nombres de pesos del vocoder de LTX-2 (BigVGAN mas extensor de ancho de banda), lo que rompia la carga de contenedores empaquetados con anterioridad. Este repositorio reincorpora el vocoder con los nombres nuevos y lo deja en f32, mientras que el resto de planos de pesos (encoder de texto, conectores, DiT, VAEs, upsamplers, cabeza de duracion y decodificador de difusion) se mantienen identicos byte a byte al contenedor original.

El modelo subyacente es un generador de video por difusion de la familia LTX-2.5 en variante destilada, cuantizado a int8 mediante el esquema IQ8R del ecosistema radiance. El pipeline declarado es text-to-video, con soporte adicional para image-to-video y text-to-audio-video segun las etiquetas del autor. El repositorio ocupa 40,1 GB, frente a los 39,58 GB del contenedor original, diferencia atribuible al vocoder reconstruido.

Es relevante ahora porque resuelve una rotura de compatibilidad concreta para usuarios de radiance 2.5.0 o superior sobre hardware AMD (ROCm, RDNA4), un nicho con pocas alternativas de empaquetado. El autor advierte que la validacion es solo estructural: `rad-convert` enlaza todos los pesos y `rad-info` lista los nombres nuevos, pero no se ha renderizado ningun video con este contenedor todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion (DiT) para generacion de video; incluye encoder de texto, conectores, VAEs, upsamplers, cabeza de duracion, decodificador de difusion y vocoder BigVGAN con extensor de ancho de banda |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (esquema IQ8R); vocoder en f32; bases de espectrograma (`voc.mel_basis`, `voc.stft_basis`) en bf16 |
| Idiomas soportados | no disponible |
| Licencia | LTX-2.x Community License Agreement (con restricciones de la Seccion 4 y el Anexo A) |
| Formato de pesos | `.rad` (contenedor radiance) |
| Tamano del repositorio | 40,1 GB (40,10 GB segun el autor; original 39,58 GB) |
| Libreria | radiance (2.5.0 o superior) |
| Modelo base | StillDeadcode/radiance-ltx-2.5-distilled-iq8r |

## Arquitectura y entrenamiento

El modelo subyacente es LTX-2.5 en variante destilada, un generador de video por difusion con backbone DiT (Diffusion Transformer). El contenedor integra multiples componentes: encoder de texto, conectores, el propio DiT, VAEs, upsamplers, una cabeza de duracion (duration head) y un decodificador de difusion, ademas de un vocoder compuesto por BigVGAN y un extensor de ancho de banda para la generacion de audio. La variante destilada reduce el numero de pasos de muestreo respecto al modelo completo, aunque la informacion proporcionada no detalla el numero exacto de pasos ni el proceso de destilacion.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La innovacion tecnica de este repositorio concreto no esta en el entrenamiento sino en el reempaquetado: radiance 2.5.0 cambio el esquema de nombres del vocoder (por ejemplo, `resnets.N.acts1.M` paso a `sS.ampA.dD.act1`), y la receta `ltx-2.5-iq8r.recipe` incluida en 2.6.0 conservaba reglas `cast dtype=f32` para los nombres antiguos, lo que producia un vocoder en bf16 que los kernels f32 rechazaban. Este contenedor reconstruye el vocoder desde `Lightricks/LTX-2.5-Diffusers` y lo castea a f32 con los nombres nuevos.

## Capacidades

- Generacion de video a partir de texto (text-to-video), el pipeline declarado.
- Generacion de video a partir de imagen (image-to-video), segun las etiquetas del autor.
- Generacion conjunta de audio y video a partir de texto (text-to-audio-video), segun las etiquetas del autor.
- Generacion de audio mediante vocoder BigVGAN con extensor de ancho de banda.
- Control de duracion del clip mediante la cabeza de duracion y el parametro `seconds`.
- Generacion en dos etapas (two-stage) con decodificador de difusion.
- API de video compatible con OpenAI, segun la model card.
- Soporte de distintos tamanos de salida (el autor remite a la model card original para el detalle).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Generacion de clips de video para prototipado creativo: el modelo permite producir video a partir de una descripcion textual usando la API de video compatible con OpenAI, adecuado para iterar ideas visuales antes de una produccion real.
- Image-to-video para animar ilustraciones o fotografias: util en estudios de diseno que necesitan convertir material estatico en clips cortos sin rodaje.
- Generacion de video con audio sincronizado: la variante text-to-audio-video y el vocoder integrado permiten obtener piezas con pista sonora en una sola pasada, apropiado para borradores de anuncios o contenido para redes.
- Despliegue en hardware AMD consumer: al estar empaquetado para radiance sobre ROCm y RDNA4, encaja en estaciones de trabajo con GPU AMD donde otras herramientas de generacion de video no ofrecen soporte nativo.
- Investigacion sobre cuantizacion int8 en modelos de difusion: el esquema IQ8R y la separacion de precisiones (int8 general, f32 en vocoder, bf16 en bases de espectrograma) sirven como caso de estudio de compromisos precision-rendimiento.
- Integracion en pipelines automatizados de contenido: la API compatible con OpenAI facilita conectar el modelo a orquestadores existentes para generar variaciones de video bajo demanda.
- Recuperacion de entornos rotos tras actualizar radiance: el script `fix-ltx-vocoder.sh` permite parchear contenedores existentes en lugar de reempaquetar desde cero, util para equipos con despliegues ya establecidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que aun no se ha renderizado ningun video con este contenedor y que la validacion es unicamente estructural (`rad-convert` y `rad-info`).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 40,1 GB, por lo que se requiere capacidad suficiente para cargar el contenedor completo en memoria de GPU o recurrir a offload.
- GPU recomendadas: el autor orienta el empaquetado a ROCm y RDNA4 (AMD); no se detallan modelos concretos.
- Cabe en GPU consumer: no confirmado; las etiquetas mencionan RDNA4 y el Discord del autor se centra en GPUs consumer y CDNA2, lo que sugiere ese objetivo, pero no hay cifras publicadas.
- Opciones de despliegue: radiance 2.5.0 o superior, con el comando `radiance --model ltx-2.5-distilled-iq8r-r25.rad --vision-tower-placement ram`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LTX-2.5-Distilled-Radiance-IQ8R-R25 (este) | no disponible | no disponible | `.rad` | LTX-2.x Community License | Vocoder parcheado para radiance 2.5.0+; validacion estructural, sin render verificado |
| StillDeadcode/radiance-ltx-2.5-distilled-iq8r | no disponible | no disponible | `.rad` | LTX-2.x Community License | Contenedor original; deja de cargar en radiance 2.5.0+ por el cambio de nombres del vocoder |
| Lightricks/LTX-2.5-Diffusers | no disponible | no disponible | safetensors (Diffusers) | LTX-2.x Community License | Distribucion oficial de referencia; origen del vocoder reconstruido |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Validacion incompleta: el autor confirma la integridad estructural pero no ha renderizado ningun video; pueden aparecer fallos en la inferencia real.
- Licencia restrictiva: la LTX-2.x Community License Agreement incluye restricciones de uso (Seccion 4 y Anexo A); las entidades con ingresos anuales de al menos 10.000.000 USD deben obtener una licencia de pago de Lightricks (licensing@ltx.io) para cualquier uso que no sea no comercial.
- No es una version oficial de Lightricks ni esta respaldada por la compania.
- Dependencia de version: requiere radiance 2.5.0 o superior; con versiones anteriores el vocoder no cargara correctamente.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue en las indicaciones de texto.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion de video; sin benchmarks publicados no hay medida objetiva de calidad.
- Sin datos de sesgos conocidos.
- Descargas y likes nulos en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El script de parcheo `fix-ltx-vocoder.sh` requiere docker, `huggingface_hub` y acceso a `Lightricks/LTX-2.5-Diffusers`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davetha/LTX-2.5-Distilled-Radiance-IQ8R-R25
- Modelo base: https://huggingface.co/StillDeadcode/radiance-ltx-2.5-distilled-iq8r
- Modelo oficial de referencia: https://huggingface.co/Lightricks/LTX-2.5-Diffusers
- Discord de la comunidad (Launch80): https://discord.gg/launch80
- Contacto de licencias de Lightricks: licensing@ltx.io
