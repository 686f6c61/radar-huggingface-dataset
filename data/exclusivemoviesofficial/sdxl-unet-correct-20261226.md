# ExclusiveMoviesOfficial/sdxl-unet-correct-20261226

## Resumen
Repositorio que contiene una copia del objeto `unet/diffusion_pytorch_model.safetensors` de Stable Diffusion XL base 1.0, publicado por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD) el 26 de diciembre de 2026. No se trata de un modelo nuevo ni de un fine-tuning: es un redistribución de pesos con un propósito correctivo, destinada a servir los bytes exactos que declara el hash `sha256 357650fb...` del repositorio original `stabilityai/stable-diffusion-xl-base-1.0`.

El modelo subyacente es SDXL base 1.0, un modelo de difusion latente para generacion de imagenes a partir de texto, con un UNet de aproximadamente 2.567 millones de parametros (2,567,463,684 segun los metadatos del Hub). El autor documenta que el repositorio `ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0` sirve, en esa misma ruta, un blob corrupto con hash servido `5001cb35...` y que tres intentos de reemplazo no destructivo (subida en la misma ruta, reemplazo en un unico commit y una ruta nueva en el mismo repo) no lograron corregir el problema porque la corrupcion esta ligada al objeto.

Es relevante para desarrolladores porque documenta un fallo de integridad de blobs en el Hub con verificacion criptografica reproducible: la unica via de recuperacion observada pasa por publicar el objeto correcto desde un repositorio que no contenga ya el blob corrupto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion latente (componente UNet de Stable Diffusion XL base 1.0) |
| Parametros totales | 2.567.463.684 (solo el UNet) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion texto-imagen, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible en la model card; el repositorio solo distribuye safetensors en precision completa |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; el prompt de texto de SDXL trabaja principalmente en ingles) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (diffusers), fichero `unet/diffusion_pytorch_model.safetensors` de 10.270.077.736 bytes |

## Arquitectura y entrenamiento
El objeto distribuido es el UNet del modelo Stable Diffusion XL base 1.0: una red de difusion con bloques de atencion cruzada sobre embeddings de texto, responsable de la prediccion del ruido latente en el proceso de muestreo. El repositorio no aporta detalles de entrenamiento propios, ni numero de tokens de imagen, ni composicion del dataset, ni procesos de RLHF/DPO (no aplicables a este tipo de modelo). La model card se limita a documentar la integridad criptografica del fichero y los intentos de reparacion.

El aspecto tecnicamente destacable no es la arquitectura sino la verificacion: el autor declara `sha256 357650fbfb3c7b4d94c1f5fd7664da819ad1ff5a839430484b4ec422d03f710a` y tamano 10.270.077.736 bytes, coincidentes con los declarados por `stabilityai/stable-diffusion-xl-base-1.0` para la misma ruta. Frente al repositorio afectado, el tamano servido coincide pero el contenido difiere, con el primer byte discrepante en el offset 48.000.002. Los tres intentos de reemplazo documentados (mismo path, mismo commit con borrado y alta simultanea, y nueva ruta `.repaired.safetensors`) devolvieron el blob corrupto, lo que indica que la corrupcion reside en el oid almacenado y no en la ruta.

## Capacidades
- Generacion de imagenes a partir de texto (texto-imagen) mediante el pipeline de Stable Diffusion XL base, una vez montado el UNet completo junto con VAE y encoders de texto de SDXL.
- Componente individual: este repositorio solo sirve el UNet, no el pipeline completo; no es un modelo autocontenido.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues documentadas ni de modo de pensamiento.
- Verificacion de integridad reproducible: los consumidores pueden comprobar el sha256 del safetensors descargado contra el valor declarado.

## Casos de uso
- Reparacion de pipelines de inferencia SDXL: sustituir el UNet corrupto de un despliegue que usaba el repositorio defectuoso, apuntando el `from_pretrained` al UNet de este repositorio y usando el resto de componentes (VAE, text encoders, scheduler) de un SDXL base 1.0 integro.
- Auditoria de integridad en CI: incluir la comprobacion del sha256 `357650fb...` y del tamano 10.270.077.736 en un test de pipeline que valide los artefactos descargados antes de servir generacion de imagenes en produccion.
- Entornos con requisitos de reproducibilidad: investigacion en generacion de imagenes donde los resultados deben ser bit-a-bit reproducibles y se necesita un objeto UNet verificable frente al hash upstream.
- Incident response y cadena de suministro de modelos: caso de estudio replicable sobre deduplicacion de blobs corruptos en el Hub, util para equipos que diseñan estrategias de espejado de pesos.
- Base para conversiones a GGUF: al estar el UNet en safetensors y diffusers, puede convertirse a formatos cuantizados para despliegue local (por ejemplo, con herramientas de cuantizacion de difusion) una vez verificada la integridad.
- Espejo interno de artefactos: servir el fichero desde un mirror propio con el hash declarado para evitar dependencias del repositorio afectado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de FID, CLIP Score ni comparativas cuantitativas; su contenido es integridad de ficheros y trazabilidad del fallo.

## Requisitos de hardware
- Inferencia del UNet a precision completa (FP16): aproximadamente 5,1 GB de VRAM solo para los pesos del UNet; el pipeline SDXL completo requiere del orden de 8 a 12 GB en FP16 con VAE y text encoders.
- GPU recomendadas: NVIDIA A100 o H100 para lotes y resolucion 1024x1024 con margen; RTX 4090 (24 GB) para uso de produccion con pipeline SDXL completo; RTX 3090/4080 (16-24 GB) tambien viables en FP16.
- Consumer GPU: cabe en GPUs de 12 GB o superiores con el pipeline completo en FP16; con cuantizacion a FP8 o INT8 pueden caber en GPUs de 8-10 GB, aunque no hay datos de cuantizacion publicados en este repositorio.
- Opciones de despliegue: diffusers (libreria declarada en la model card), pipeline estandar de SDXL; conversion a GGUF y despliegue via el ecosistema de herramientas de difusion locales (por ejemplo, ComfyUI/llama.cpp-style runners de difusion) es posible pero no documentada en este repositorio.
- Latencia y throughput: no disponibles; dependen del scheduler, numero de pasos, resolucion y GPU, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros (UNet) | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/sdxl-unet-correct-20261226 | 2.567.463.684 | 1024x1024 (SDXL base) | no disponible | CreativeML Open RAIL++-M | Repo publico con 0 descargas |
| stabilityai/stable-diffusion-xl-base-1.0 | 2.567.463.684 | 1024x1024 | benchmarks propios de SDXL base publicados upstream | CreativeML Open RAIL++-M | Repo publico de referencia |
| ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0 | 2.567.463.684 | 1024x1024 | afectado por blob corrupto (`5001cb35...` en ruta UNet) | CreativeML Open RAIL++-M | Repo publico, defectuoso segun la model card |
| SDXL-Turbo (stabilityai) | Arquitectura SDXL con destilacion | 512-1024 | inferencia en pocos pasos | CreativeML Open RAIL++-M | Repo publico |

## Limitaciones y advertencias
- El repositorio solo contiene el UNet: no es ejecutable por si mismo sin el resto de componentes de SDXL (VAE, text encoders, scheduler y configuracion de pipeline).
- El contenido de la model card incluye afirmaciones del autor sobre practicas del repositorio original; no se dispone de verificacion independiente de las mismas en la informacion proporcionada.
- Sesgos conocidos del modelo base SDXL (sesgos de generacion de imagenes en personas y cultura) no estan documentados en esta model card, pero aplican al modelo subyacente.
- Riesgo de alucinacion visual: SDXL puede generar contenido inconsistente o no fiel al prompt; no hay evaluaciones publicadas en este repositorio.
- Restricciones de licencia: CreativeML Open RAIL++-M incluye condiciones de uso restringidas para determinados fines (uso comercial permitido con restricciones de la licencia RAIL); revisar el fichero LICENSE del repositorio y el texto de la licencia upstream antes de uso en produccion.
- La fecha de creacion (2026-12-26) y la fecha de actualizacion (2026-12-26) indican un repositorio reciente con 0 descargas y 0 likes; no hay validacion comunitaria publica en la informacion disponible.
- Se recomienda verificar el sha256 del fichero descargado contra `357650fbfb3c7b4d94c1f5fd7664da819ad1ff5a839430484b4ec422d03f710a` antes de cualquier uso en produccion.
