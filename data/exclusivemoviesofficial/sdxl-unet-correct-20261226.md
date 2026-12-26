# ExclusiveMoviesOfficial/sdxl-unet-correct-20261226

## Resumen

Repositorio que contiene el objeto `unet/diffusion_pytorch_model.safetensors` del modelo Stable Diffusion XL base 1.0 de Stability AI, publicado por el usuario ExclusiveMoviesOfficial (que se identifica en la model card como EXCLUSIVE MOVIES LTD). No es un modelo entrenado desde cero ni un fine-tuning: es una copia del UNet original de SDXL con 2.567.463.684 parámetros, empaquetada en formato safetensors (10.270.077.736 bytes) para la librería diffusers.

Su relevancia es operativa más que técnica. La model card documenta que el repositorio `ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0` sirve, en la ruta del UNet, un fichero cuyo contenido no coincide con el sha256 que declara el propio puntero del repositorio (`357650fb...` declarado frente a `5001cb35...` servido), pese a que el tamaño coincide exactamente. Este repositorio se publica como copia correcta verificada por hash tras descarga y relectura desde el Hub.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, se creó y actualizó el 26 de diciembre de 2026 y ocupa 10,3 GB. No incluye pipeline, scheduler, encoder de texto ni VAE: solo el UNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (stable-diffusion / SDXL), componente unet de diffusers |
| Parametros totales | 2.567.463.684 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors en precision de origen; no se declaran variantes cuantizadas) |
| Idiomas soportados | no disponible (generacion de imagenes, sin condicionamiento textual incluido en el repositorio) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (`unet/diffusion_pytorch_model.safetensors`, 10.270.077.736 bytes) |

## Arquitectura y entrenamiento

El objeto corresponde al UNet de Stable Diffusion XL base 1.0, una red de difusion latente con bloques residuales y atención, que opera sobre latentes del VAE de SDXL y se condiciona con embeddings de texto y de tamaño. El repositorio declara la librería `diffusers` y las etiquetas `stable-diffusion`, `sdxl`, `unet`, y el sha256 del fichero (`357650fbfb3c7b4d94c1f5fd7664da819ad1ff5a839430484b4ec422d03f710a`) coincide con el declarado por `stabilityai/stable-diffusion-xl-base-1.0` para la misma ruta.

No se aporta información sobre datos de entrenamiento, número de tokens, composición del dataset, etapas de ajuste (RLHF, DPO u otras) ni innovaciones técnicas propias: el contenido es el peso original de SDXL base 1.0 y el autor no declara ningún entrenamiento adicional. La model card se centra en la verificación de integridad del fichero y en documentar tres intentos no destructivos de reparar el repositorio defectuoso (subida en la misma ruta, reemplazo en un único commit y ruta nueva `unet/diffusion_pytorch_model.repaired.safetensors`), concluyendo que la corrupción está ligada al blob almacenado para ese oid y no a la ruta.

## Capacidades

- Generación de imágenes latentes como componente UNet de un pipeline SDXL, siempre que se combine con el VAE, los encoders de texto y el scheduler de SDXL base 1.0.
- Denoising iterativo condicionado por texto y por resolución, heredado de la arquitectura SDXL.
- No incluye en el repositorio capacidades de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- No se declara soporte multilingüe ni modo de razonamiento (thinking mode).
- Integración con `diffusers` mediante carga directa del componente `unet`.

## Casos de uso

- Reconstrucción de un pipeline SDXL funcional: cargar este UNet junto con el VAE, los encoders de texto y el scheduler de `stabilityai/stable-diffusion-xl-base-1.0` para obtener un pipeline completo cuando el repositorio original sirve un UNet corrupto.
- Verificación de integridad en cadena de suministro de modelos: usar el par declarado (tamaño 10.270.077.736 bytes y sha256 `357650fb...`) como referencia para auditar copias locales o espejos internos antes de desplegarlas.
- Espejos internos en entornos con control de artefactos: publicar el UNet verificado en un registro propio (S3, Artifactory, registry OCI) y servir desde ahí en lugar del repositorio defectuoso.
- Reproducibilidad de experimentos: fijar el hash del UNet para garantizar que dos ejecuciones de generación de imágenes parten de los mismos pesos.
- Evaluación comparativa de pipelines de difusión: sustituir el UNet de un pipeline SDXL por esta copia verificada para descartar diferencias debidas a pesos corruptos.
- Docencia y depuración de fallos de descarga: ilustrar cómo un puntero con oid correcto puede servir un blob corrupto y cómo detectarlo comparando hashes en lugar de tamaños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de imagen (FID, CLIP score), latencia ni comparativas; el único dato verificable que aporta es el hash sha256 del fichero y su tamaño en bytes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del componente, el fichero del UNet pesa 10,27 GB en precisión de origen, por lo que la carga del UNet completo exige al menos esa cantidad de memoria, a la que hay que sumar VAE, encoders de texto y activaciones del pipeline.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; no se documentan variantes cuantizadas ni formatos GGUF en este repositorio.
- Opciones de despliegue: carga como componente con la librería `diffusers` (etiqueta declarada). No se declaran otros formatos de despliegue (vLLM, llama.cpp, Ollama, TGI) por tratarse de un modelo de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/sdxl-unet-correct-20261226 | 2.567.463.684 (UNet) | no aplica | no disponible | CreativeML Open RAIL++-M | Hugging Face, 0 descargas, 0 likes |
| stabilityai/stable-diffusion-xl-base-1.0 (UNet) | 2.567.463.684 (UNet) | no aplica | no disponible | CreativeML Open RAIL++-M | Hugging Face (repositorio de referencia; según la model card, sirve un blob con hash distinto al declarado) |
| ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0 | no disponible | no aplica | no disponible | no disponible | Hugging Face (repositorio citado como defectuoso en la model card) |

## Limitaciones y advertencias

- El repositorio no contiene un pipeline completo: sin VAE, encoders de texto, scheduler ni configuración de pipeline, el UNet por sí solo no genera imágenes.
- La model card afirma que el repositorio de origen sirve un fichero con sha256 `5001cb35...` distinto del declarado `357650fb...`; este dato procede únicamente del autor y no se ha verificado de forma independiente en la información disponible.
- El autor indica que tres intentos de reparación no destructivos fallaron por deduplicación contra el blob corrupto; no hay confirmación independiente de ese diagnóstico.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el mismo día de la consulta: no existe historial de uso ni validación comunitaria.
- La publicación en modo público se justifica en la model card por un rechazo de cuota de almacenamiento privado; conviene tratar la procedencia con cautela y verificar el hash tras la descarga.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de artefactos y sesgos en las imágenes generadas, heredados de SDXL base 1.0.
- Sesgos conocidos de SDXL base 1.0 en representación de personas y estereotipos: no se documentan en la información disponible.
- La licencia CreativeML Open RAIL++-M incluye restricciones de uso (cláusulas de uso aceptable) que deben revisarse antes de un despliegue comercial; el repositorio no añade términos propios.
- No se declaran idiomas soportados ni datos de cuantización, por lo que no hay garantías documentadas de despliegue en hardware de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/sdxl-unet-correct-20261226
- Repositorio base citado: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Repositorio citado como defectuoso: https://huggingface.co/ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0
- Licencia base referenciada en la model card: `LICENSE_BASE.txt` (CreativeML Open RAIL++-M) dentro del repositorio
