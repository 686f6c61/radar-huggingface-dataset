# DepraAI/wan22-vae

## Resumen

DepraAI/wan22-vae es un repositorio espejo (mirror) del VAE (autoencoder variacional) de Wan 2.2, el modelo de generacion de video de Alibaba. El repositorio lo mantiene el usuario DepraAI con el unico proposito de servir los pesos a la aplicacion BekAI, y no introduce ninguna modificacion respecto al original: los ficheros conservan los mismos valores SHA256 que la fuente en Comfy-Org/Wan_2.2_ComfyUI_Repackaged.

El contenido se reduce a un unico fichero de pesos, `wan2.2_vae.safetensors`, de 1.409.400.960 bytes (aproximadamente 1,4 GB), que corresponde al modulo VAE del pipeline Wan 2.2. No se trata de un modelo de lenguaje ni de un modelo generativo completo, sino de un componente auxiliar que codifica y decodifica entre el espacio de pixeles y el espacio latente en un pipeline de difusion para video.

Su relevancia es practica: permite descargar el VAE de Wan 2.2 desde un repositorio independiente con licencia Apache 2.0, algo util para despliegues en ComfyUI u otros entornos que necesiten el fichero aislado. El repositorio no incluye model card tecnica, datos de entrenamiento, benchmarks ni configuracion de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (autoencoder variacional) para espacio latente de video; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors (presumiblemente fp16/bf16, no confirmado) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`wan2.2_vae.safetensors`) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el VAE de Wan 2.2, empaquetado originalmente por Comfy-Org en el repositorio `Wan_2.2_ComfyUI_Repackaged` (ruta `split_files/vae/wan2.2_vae.safetensors`, commit `5df3a4a3ed`). El fichero tiene un SHA256 `e40321bd36b9709991dae2530eb4ac303dd168276980d3e9bc4b6e2b75fed156` y un tamano de 1.409.400.960 bytes, identico al original.

No se dispone de informacion sobre la arquitectura interna (numero de canales latentes, factor de compresion espacial o temporal, bloques residuales), el dataset de entrenamiento, el numero de tokens o frames vistos, ni sobre tecnicas de regularizacion o perdidas empleadas. La model card del espejo no aporta ningun detalle tecnico adicional: se limita a declarar que es una copia sin cambios y a enlazar el origen.

## Capacidades

- Codificacion de fotogramas o clips de video desde el espacio de pixeles al espacio latente, y decodificacion inversa, como parte de un pipeline de difusion (Wan 2.2).
- Uso como componente en ComfyUI y en flujos de generacion de video que requieran el VAE de Wan 2.2.
- No es un modelo de lenguaje: no genera texto, no razona, no ejecuta codigo ni soporta tool calling.
- No tiene soporte de agentes, modo thinking, vision de proposito general ni capacidades multilingues.
- No se documentan capacidades adicionales en la informacion disponible.

## Casos de uso

- Integracion en ComfyUI: cargar `wan2.2_vae.safetensors` en el nodo VAE Decode del grafo de Wan 2.2 para reconstruir video a partir de latentes generados por el modelo de difusion. Es el uso previsto del fichero tal como lo empaqueta Comfy-Org.
- Despliegue en la aplicacion BekAI: el repositorio existe para que BekAI pueda descargar el VAE desde un endpoint propio sin depender del repositorio original; util si se necesita control de versiones o cache interna.
- Pipelines de generacion de video self-hosted: servir el VAE desde un almacen interno (S3, MinIO, registry de modelos) para entornos sin acceso directo a Hugging Face.
- Verificacion de integridad en produccion: usar el SHA256 publicado para validar que el fichero descargado coincide con el original antes de cargarlo en inferencia.
- Reproducibilidad de experimentos: fijar una copia concreta del VAE para garantizar que las reconstrucciones de video son identicas entre ejecuciones y entornos.
- Auditoria de licencias: al ser Apache 2.0 y con origen trazable a Comfy-Org, el fichero puede incluirse en artefactos internos con la atribucion correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El fichero de pesos ocupa 1,4 GB, por lo que en fp16 el modulo requiere al menos ese espacio en memoria, mas los tensores intermedios de codificacion/decodificacion, cuyo tamano depende de la resolucion y duracion del video.
- GPU recomendadas: no disponible. Al ser un componente de un pipeline de video, la GPU debe ser la misma que ejecute el pipeline completo de Wan 2.2; no se especifican modelos concretos.
- Cabe en GPU consumer: no confirmado; depende del pipeline completo, no solo del VAE.
- Opciones de despliegue: carga directa del safetensors en ComfyUI, o mediante librerias de difusion que soporten Wan 2.2. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a un VAE).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|
| DepraAI/wan22-vae (este repo) | VAE de Wan 2.2 (espejo) | 1,4 GB | Apache 2.0 | Hugging Face, repo espejo |
| Comfy-Org/Wan_2.2_ComfyUI_Repackaged | VAE de Wan 2.2 (origen) | 1,4 GB (mismo fichero) | Apache 2.0 | Hugging Face, repo oficial de repackaging |
| Otros VAE de video (p. ej. de pipelines de difusion) | VAE | no disponible | variable | no disponible |

La unica diferencia relevante frente al origen es el alojamiento: el contenido es byte a byte identico (mismo SHA256). No se dispone de datos para comparar con VAE de otros pipelines de video.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el resto del pipeline Wan 2.2 (UNet/diT, text encoder, scheduler) no produce resultados utiles.
- El repositorio no incluye model card tecnica, configuracion, ni documentacion de uso; cualquier integracion debe basarse en la documentacion de Wan 2.2 y de ComfyUI.
- El autor del espejo no es el desarrollador original; la trazabilidad depende del SHA256 publicado y del enlace al repositorio de Comfy-Org.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; no se anaden restricciones adicionales en el espejo.
- No hay informacion sobre sesgos, riesgo de alucinacion (no aplica a un VAE) ni limitaciones de idioma.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un espejo de uso interno y no una distribucion comunitaria.
- Al tratarse de un fichero de 1,4 GB, conviene verificar el SHA256 tras la descarga para descartar corrupcion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/wan22-vae
- Origen del fichero (Comfy-Org/Wan_2.2_ComfyUI_Repackaged): https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged
- Fichero original concreto: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/blob/5df3a4a3ed0628002308022198249dbbbd045d09/split_files/vae/wan2.2_vae.safetensors
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
