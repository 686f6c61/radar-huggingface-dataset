# hituji412/krea2-pornmaster-v4

## Resumen

PornMaster Krea2 V4 (INT8) es un modelo de difusion para generacion y edicion de imagenes, distribuido originalmente en Civitai por el creador iamddtla bajo el identificador de modelo 2735032. Este repositorio de Hugging Face, publicado por el usuario hituji412, no es un desarrollo propio sino un espejo (mirror) tecnico de un unico archivo de pesos, pensado para que un endpoint privado de RunPod Serverless pueda cachear el modelo y resolverlo en el arranque del worker mediante `refs/main`.

El modelo se etiqueta como `krea2`, `comfyui` e `image-editing`, lo que situa su uso previsto en flujos de trabajo de ComfyUI orientados a la edicion y generacion de imagenes. El archivo tiene un peso de 14 132 270 197 bytes (aproximadamente 14,1 GB) en formato safetensors con cuantizacion INT8, lo que reduce el espacio en disco y la VRAM necesaria frente a una version en precision completa, a costa de una posible perdida de calidad frente al original.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo fundacional documentado con benchmarks, sino de un artefacto de inferencia de proposito especifico, con licencia restrictiva de Civitai y contenido para adultos. La informacion publica disponible es muy limitada y se reduce practicamente a metadatos del repositorio y a la model card del espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para imagenes, segun tags `krea2` e `image-editing`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion de imagen) |
| Tipos de cuantizacion | INT8 (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | civitai-model-license (license: other) |
| Formato de pesos | safetensors (`split_files/diffusion_models/pornmasterKrea2_v4_int8.safetensors`) |

Datos adicionales verificables: tamano del archivo 14 132 270 197 bytes, SHA256 `5428d68bfd4768355b12d98ea1b9b413f319bf60d6b5c2d35064a03637d0b8e0`, tamano del repositorio 14,1 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-06 y actualizado el mismo dia.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. Los tags `krea2` y `image-editing` apuntan a un modelo de difusion para imagenes integrable en ComfyUI, pero la model card no detalla si se trata de un UNet, un transformer de difusion (DiT), un modelo de edicion por instrucciones o una variante de otro modelo base. Tampoco se documentan el numero de parametros, la resolucion nativa, el scheduler recomendado ni los pasos de muestreo.

Respecto al entrenamiento, la informacion disponible es nula: no se indican tokens, numero de imagenes, composicion del dataset, tecnicas de ajuste fino (LoRA, DreamBooth, fine-tuning completo) ni procesos de alineacion. El unico dato tecnico relevante es la cuantizacion INT8 del archivo distribuido, que sugiere que el autor original publico una version en mayor precision y que esta variante se genero para reducir requisitos de memoria. Se desconoce si la cuantizacion se aplico con herramientas estandar (por ejemplo, quantizacion de pesos de difusion para ComfyUI) o con un procedimiento propio.

## Capacidades

- Generacion de imagenes a partir de prompts de texto, segun la categoria del modelo y los tags de ComfyUI.
- Edicion de imagenes (tag `image-editing`), presumiblemente mediante instrucciones o mascaras, aunque no se detalla el mecanismo exacto.
- Integracion en flujos de trabajo de ComfyUI como nodo de difusion.
- Contenido para adultos: el repositorio esta marcado como `not-for-all-audiences`, por lo que su especializacion declarada es la generacion de material explicito.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision de entrada ni capacidades multilingues.
- No se documenta modo de pensamiento ni ninguna capacidad especial adicional.

## Casos de uso

- Generacion de imagenes para proyectos creativos de tematica adulta: el modelo esta especializado en este dominio y se puede usar como nodo de muestreo en ComfyUI para producir imagenes a partir de prompts, siempre que el uso cumpla la licencia de Civitai.
- Edicion de imagenes existentes dentro de ComfyUI: el tag `image-editing` sugiere flujos de retoque o transformacion guiada por prompt sobre una imagen de entrada, util para iterar sobre composiciones ya generadas.
- Despliegue en RunPod Serverless con Model Cache: el repositorio esta disenado explicitamente para que un worker resuelva `refs/main` al arrancar, de modo que se puede usar como fuente de pesos en un endpoint privado sin descargar el archivo en cada arranque.
- Pruebas de integracion de pipelines de difusion cuantizada: sirve para validar el comportamiento de un modelo INT8 de unos 14 GB en infraestructura con VRAM limitada, comparando calidad frente a la version sin cuantizar.
- Prototipado de interfaces de generacion de imagen: al ser un unico archivo safetensors, se puede cargar en scripts de inferencia propios para experimentar con prompts y parametros de muestreo.
- Archivo y reproducibilidad: al incluir SHA256 y metadatos de origen (modelVersionId 3373630, fileId 3262057), el repositorio permite verificar la integridad del archivo y reproducir un entorno concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de imagen (FID, CLIP score, evaluaciones humanas) ni comparaciones con otros modelos. Tampoco se documentan latencia, throughput ni pasos de muestreo recomendados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un archivo INT8 de 14,1 GB requiere al menos esa cantidad de memoria para cargar los pesos, mas el overhead del runtime y de los tensores intermedios; en la practica se necesita una GPU con 16-24 GB de VRAM o mas, dependiendo de la resolucion y del pipeline.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, encajaria en A100, H100, L40S o RTX 4090/A6000; no se confirma compatibilidad con GPUs de 8-12 GB.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y modelos con 16 GB o mas, aunque no esta verificado por el autor.
- Opciones de despliegue: ComfyUI (uso previsto segun tags), RunPod Serverless con Model Cache (uso explicito del repositorio) y, en general, cualquier runtime que cargue safetensors de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, podria compararse con otros modelos de edicion de imagen para ComfyUI, pero no se dispone de sus especificaciones en esta busqueda y no se deben inventar cifras.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio esta marcado como `not-for-all-adversaries` (en realidad `not-for-all-audiences`), por lo que no es apto para todos los publicos y puede estar sujeto a restricciones legales segun la jurisdiccion.
- Licencia restrictiva: la licencia de Civitai exige credito al creador original (allowNoCredit: false); el uso comercial se limita a las imagenes generadas y al alquiler dentro de Civitai (allowCommercialUse: Image, RentCivit); vender el modelo o alquilarlo en servicios externos queda fuera del alcance listado.
- Derivados: se permiten, pero deben mantener la misma licencia (allowDifferentLicense: false).
- Es un espejo, no un relicenciamiento: todos los derechos pertenecen al creador original iamddtla; este repositorio solo existe para cachear el archivo en un endpoint privado.
- Ausencia de documentacion tecnica: no hay informacion sobre arquitectura, entrenamiento, resolucion nativa ni parametros de muestreo, lo que dificulta la reproducibilidad y la evaluacion de calidad.
- Riesgo de sesgos y contenido no deseado: al ser un modelo especializado en contenido explicito y sin documentacion de dataset, no se puede evaluar el sesgo ni la seguridad de sus salidas.
- Cuantizacion INT8: puede degradar la calidad frente al original en precision completa; no se documenta el impacto.
- Sin senales de adopcion: 0 descargas y 0 likes, sin pipeline declarado ni idiomas soportados; no hay evidencia de validacion por la comunidad.
- Riesgo de alucinacion: en modelos de difusion se traduce en artefactos visuales, incoherencias anatomicas o incapacidad de seguir el prompt; no hay datos que lo cuantifiquen.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/hituji412/krea2-pornmaster-v4
- Modelo original en Civitai: https://civitai.com/models/2735032
- Licencia Civitai: https://civitai.com/models/2735032 (referenciada como license_link en la model card)
