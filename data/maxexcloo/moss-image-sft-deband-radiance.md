# maxexcloo/moss-image-sft-deband-radiance

## Resumen

`maxexcloo/moss-image-sft-deband-radiance` es un modelo de generacion de imagenes texto-a-imagen (text-to-image) publicado por el usuario maxexcloo. Se trata de un merge de pesos derivado de los modelos oficiales `OpenMOSS-Team/MOSS-Image-SFT` y `OpenMOSS-Team/MOSS-Image-Base`, en el que se sustituyen las ultimas capas del transformer del modelo SFT por las correspondientes del modelo Base para corregir el artefacto de banding (bandas de color en gradientes). La modificacion sigue el enfoque de la correccion publicada por MATLOWAI en `MATLOWAI/MOSS-Image-SFT-DeBand`.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un entrenamiento adicional, sino una redistribucion de pesos en formato `.rad` para el runtime Radiance, orientada a servir el endpoint `/v1/images/generations`. Se ofrecen dos variantes: DeBand (capas 37-41 tomadas de Base) y DeBand Plus (capas 32-41 tomadas de Base). El repositorio ocupa 43,8 GB y contiene dos contenedores de 21.875.097.600 bytes cada uno.

El modelo esta pensado para desarrolladores que ya operan MOSS-Image en Radiance y quieren mitigar el banding sin reentrenar, manteniendo la licencia Apache 2.0 del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) en BF16, con text encoder en 8 bits; merge de capas del transformer entre MOSS-Image-SFT y MOSS-Image-Base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; no se especifica longitud de prompt maxima) |
| Tipos de cuantizacion | BF16 para el transformer y 8 bits para el text encoder, segun la receta `data/recipes/moss-image-bf16dit.recipe` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance): `moss-image-sft-deband-bf16dit.rad` y `moss-image-sft-deband-plus-bf16dit.rad` |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento nuevo. Parte de los pesos oficiales en BF16 de `OpenMOSS-Team/MOSS-Image-SFT` y sustituye las ultimas capas del transformer por las de `OpenMOSS-Team/MOSS-Image-Base`. En la variante DeBand se reemplazan las capas 37 a 41; en DeBand Plus, las capas 32 a 41. El objetivo declarado es aplicar la correccion de banding documentada por MATLOWAI en `MATLOWAI/MOSS-Image-SFT-DeBand`.

La conversion a formato Radiance se realizo con la herramienta `rad-convert` y la receta `data/recipes/moss-image-bf16dit.recipe`, que fija transformer en BF16 y text encoder en 8 bits. El autor indica que dos conversiones adicionales con Radiance 2.9.0 produjeron archivos identicos byte a byte salvo por la fecha de compilacion en la cabecera, lo que aporta una verificacion de reproducibilidad del proceso de conversion. No se proporcionan datos sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo etapas de RLHF o DPO en los modelos base.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (pipeline `text-to-image`).
- Mitigacion del artefacto de banding en gradientes y superficies de color plano, mediante la sustitucion de capas finales del transformer.
- Dos niveles de correccion: DeBand (capas 37-41) y DeBand Plus (capas 32-41), con mayor intervencion en la segunda variante.
- Servido mediante API compatible con el endpoint `/v1/images/generations` del runtime Radiance.
- No se documentan capacidades de edicion de imagen, inpainting, control por imagen de referencia, tool calling, agentes ni modo de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de fondos y gradientes en produccion: el modelo es adecuado cuando las imagenes resultantes contienen degradados amplios (cielos, fondos de interfaz, superficies lisas), donde el banding del modelo SFT original es mas visible; la variante DeBand Plus interviene mas capas y es la opcion a probar primero en esos casos.
- Servicio de imagenes bajo API OpenAI-compatible: al estar empaquetado como contenedor `.rad`, se integra directamente en un despliegue de Radiance que exponga `/v1/images/generations`, sin necesidad de convertir pesos ni reentrenar.
- Evaluacion comparativa de merges: util para equipos que quieran medir el efecto de sustituir capas finales del DiT sobre la calidad perceptual, comparando DeBand frente a DeBand Plus con el mismo prompt y semilla.
- Prototipado de pipelines de generacion en local: el formato `.rad` con transformer BF16 y text encoder de 8 bits reduce el peso del codificador de texto, lo que facilita el despliegue en una unica GPU de gama alta.
- Reproduccion de builds: los hashes SHA-256 publicados y la verificacion byte a byte permiten auditar que el artefacto desplegado corresponde exactamente al publicado.
- Base para merges adicionales: al estar bajo Apache 2.0 y documentarse la receta de conversion, sirve como punto de partida para experimentos de intercambio de capas entre SFT y Base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones numericas entre DeBand y DeBand Plus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de tamano, cada contenedor `.rad` ocupa 21.875.097.600 bytes (aproximadamente 20,4 GiB), con transformer en BF16 y text encoder en 8 bits; el peso en memoria debe ser al menos de ese orden, mas las activaciones del DiT.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del contenedor, un despliegue en BF16 requiere GPU de centro de datos con memoria suficiente (A100 80 GB, H100) o, como minimo, una GPU con mas de 24 GB si el runtime permite descarga por capas.
- Cabe en GPU de consumo: no confirmado. El tamano del archivo (aproximadamente 20,4 GiB) excede la VRAM de las GPU de consumo habituales de 16 GB y queda muy justo en modelos de 24 GB; no hay datos del runtime que confirmen un modo de descarga parcial.
- Opciones de despliegue: runtime Radiance (libreria declarada `radiance`), con endpoint `/v1/images/generations`. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `maxexcloo/moss-image-sft-deband-radiance` | Merge DiT, formato `.rad` | no disponible | no aplica | sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `OpenMOSS-Team/MOSS-Image-SFT` | Modelo base SFT | no disponible | no aplica | no disponible en esta ficha | apache-2.0 (segun el merge) | Hugging Face |
| `OpenMOSS-Team/MOSS-Image-Base` | Modelo base | no disponible | no aplica | no disponible en esta ficha | apache-2.0 (segun el merge) | Hugging Face |
| `MATLOWAI/MOSS-Image-SFT-DeBand` | Merge con correccion de banding | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face |

La diferencia principal frente a los modelos de OpenMOSS-Team es el formato de distribucion (`.rad` para Radiance en lugar de pesos originales) y la sustitucion de capas finales. Frente a `MATLOWAI/MOSS-Image-SFT-DeBand`, este repositorio anade la variante DeBand Plus (capas 32-41) y el empaquetado especifico para Radiance.

## Limitaciones y advertencias

- Es un merge de pesos sin entrenamiento adicional: no hay evidencia publicada de que la sustitucion de capas mejore metricas objetivas, solo la afirmacion del autor sobre la correccion del banding.
- No se han publicado benchmarks ni evaluaciones perceptuales; el impacto real de DeBand y DeBand Plus sobre la calidad de imagen no esta cuantificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- El formato `.rad` es especifico del runtime Radiance; no es directamente consumible por otros runtimes de difusion sin conversion.
- El tamano de cada contenedor (aproximadamente 20,4 GiB) limita el despliegue a GPU con memoria amplia; no hay datos de cuantizaciones mas agresivas.
- No se especifican idiomas soportados para los prompts, ni longitud maxima de prompt.
- La licencia Apache 2.0 se hereda de los modelos base y no otorga derechos adicionales; el autor lo indica explicitamente.
- No se documentan sesgos conocidos, tasa de alucinacion ni comportamiento en dominios sensibles.
- La fecha de creacion del repositorio indicada en los metadatos (2026-12-17) debe verificarse antes de citar el artefacto en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maxexcloo/moss-image-sft-deband-radiance
- Modelo base SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Correccion de banding de referencia: https://huggingface.co/MATLOWAI/MOSS-Image-SFT-DeBand
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
