# mushroomfleet/djz-Danger-Zoo-Embeddings

## Resumen

Danger Zoo: Johnsons Negative Embeddings es una coleccion de embeddings de Textual Inversion para modelos de difusion de imagenes, desarrollada por Drift Johnson (djz) y publicada bajo el usuario mushroomfleet. No es un modelo generativo completo, sino un conjunto de vectores entrenados que se insertan en los prompts de Stable Diffusion para modificar el comportamiento del modelo base sin reentrenarlo. La coleccion incluye cuatro pares de embeddings negativos (uno para SD 1.5 y otro para SD 2.1-768 en cada par) mas un embedding positivo, Clown World, exclusivo para SD 2.1-768.

Cada par cumple una funcion concreta: mejora del fotorrealismo (Danger Hawk / Danger Goose), calidad de anatomia para personajes y anime (Danger Mouse / Danger Moose), supresion de estetica CGI y render 3D (Danger Crow / Danger Owl) y correccion de estructura, proporciones y rostros (Danger Donkey / Danger Horse). Los embeddings estan disenados para combinarse entre si, de modo que un usuario puede encadenar varios en el prompt negativo para atacar varios artefactos a la vez.

El modelo base declarado es stabilityai/stable-diffusion-2-1, con compatibilidad adicional con stable-diffusion-v1-5/stable-diffusion-v1-5. La relevancia practica es directa: permiten mejorar la calidad de salida de checkpoints de SD 1.5 y SD 2.1 sin necesidad de LoRAs adicionales ni de reentrenar, con un coste de almacenamiento minimo (el repositorio ocupa 0,0 GB segun los metadatos de Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Textual Inversion sobre modelos de difusion (Stable Diffusion 1.5 y Stable Diffusion 2.1-768) |
| Parametros totales | no disponible (vectores de embedding; el numero de tokens por embedding no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; los prompts se redactan en texto) |
| Licencia | openrail++ |
| Formato de pesos | safetensors y .pt (pickle original) |

## Arquitectura y entrenamiento

Los embeddings son vectores de Textual Inversion: representaciones aprendidas que se asocian a una palabra clave (trigger word) y que, al aparecer en el prompt, el codificador de texto del modelo de difusion las interpreta como un concepto aprendido. No son redes neuronales completas ni transformers independientes; su "arquitectura" es la de un conjunto de tokens de embedding insertados en la capa de entrada del text encoder de Stable Diffusion. Cada embedding tiene una version especifica para SD 1.5 y otra para SD 2.1-768, porque los text encoders de ambos modelos base no son compatibles.

No se detallan en la informacion disponible el numero de tokens por embedding, el dataset de entrenamiento, el numero de pasos ni si se emplearon tecnicas de regularizacion. La unica referencia al proceso de entrenamiento es la de Clown World, descrito como el primer embedding entrenado integramente con cuadrados rojos al 100 %, con todos los archivos de entrenamiento nombrados "clown-world". Los embeddings negativos se entrenan para actuar como "anti-conceptos": al colocarlos en el prompt negativo, empujan la generacion lejos de los artefactos que representan (CGI, baja calidad anatomica, estetica de dibujo no deseada, etc.).

## Capacidades

- Modificacion del comportamiento de Stable Diffusion 1.5 y SD 2.1-768 mediante prompts negativos, sin reentrenar el modelo base.
- Mejora del fotorrealismo con Danger Hawk (SD 1.5) y Danger Goose (SD 2.1-768); el mismo par, usado en prompt positivo, favorece pinturas y dibujos.
- Mejora de anatomia y calidad en personajes y anime con Danger Mouse (SD 1.5) y Danger Moose (SD 2.1-768).
- Supresion de elementos CGI y render 3D con Danger Crow (SD 1.5) y Danger Owl (SD 2.1-768).
- Correccion de anatomia, estructura, proporciones y rostros con Danger Donkey (SD 1.5) y Danger Horse (SD 2.1-768).
- Composicion entre embeddings: los helpers estan disenados para combinarse en el prompt negativo.
- Clown World (solo SD 2.1-768): embedding positivo que se mezcla con modelos propios o tokens de DreamBooth y cuyo peso puede incrementarse.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Generacion de retratos fotorrealistas: colocar `dangerhawk` (SD 1.5) o `dangergoose` (SD 2.1-768) en el prompt negativo reduce el aspecto plastico y los artefactos tipicos de la piel, mejorando el realismo sin cambiar el checkpoint.
- Ilustracion y pintura digital: usar los mismos embeddings en el prompt positivo favorece texturas pictoricas y estilos dibujados, util para pipelines de ilustracion editorial.
- Creacion de personajes de anime: `dangermouse` o `dangermoose` en negativo corrigen manos, proporciones y calidad general de personajes, un problema recurrente en checkpoints de anime.
- Limpieza de estetica 3D en pipelines de arte conceptual: `dangercrow` o `dangerowl` en negativo eliminan brillos, superficies CGI y acabados de render 3D cuando se busca un acabado fotografico o ilustrado.
- Correccion de rostros y cuerpos en generacion de personajes humanoides: `dangerdonkey` o `dangerhorse` en negativo mejoran proporciones y estructura facial, adecuado para hojas de personaje y concept art.
- Flujos combinados con LoRAs y DreamBooth: los embeddings se pueden encadenar con LoRAs de estilo o personaje; Clown World se mezcla con tokens de DreamBooth para reforzar el concepto aprendido subiendo su peso.
- Integracion en Automatic1111 WebUI y forks: basta copiar los archivos en `stable-diffusion-webui/embeddings/` y escribir el trigger (el nombre del archivo sin extension) en el prompt correspondiente, lo que facilita su adopcion en estudios con flujos ya montados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye imagenes de ejemplo comparativas (con y sin cada embedding) en la carpeta `embeddings-examples/`, sin metricas cuantitativas como FID, CLIP score ni evaluaciones humanas.

## Requisitos de hardware

- VRAM: los embeddings no anaden carga apreciable; los requisitos son los del modelo base. Stable Diffusion 1.5 funciona en GPUs consumer con 4-6 GB de VRAM en fp16; SD 2.1-768 requiere del orden de 8 GB en fp16 para inferencia comoda.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para uso local; A100 o H100 solo si se sirven muchos usuarios o se usa SD 2.1-768 a resoluciones altas.
- Cabe en GPU consumer: si, tanto SD 1.5 como SD 2.1-768 en tarjetas de 8 GB o mas; SD 1.5 puede ejecutarse en 4 GB con optimizaciones.
- Opciones de despliegue: Automatic1111 WebUI y forks (Forge, reForge) son el destino principal segun la model card; tambien ComfyUI y otros frontends que soporten Textual Inversion en formato safetensors.
- Latencia y throughput: no disponibles; dependen integramente del modelo base, la GPU y el sampler, no del embedding.

## Comparativa con modelos similares

| Modelo | Tipo | Modelos base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Danger Zoo (este) | Coleccion de embeddings negativos y uno positivo | SD 1.5 y SD 2.1-768 | openrail++ | Hugging Face (mushroomfleet) |
| EasyNegative | Embedding negativo unico | SD 1.5 | no disponible en la informacion | Comunidad (Hugging Face / Civitai) |
| Bad Hands / Bad Anatomy embeddings | Embeddings negativos especificos | SD 1.5 | no disponible en la informacion | Comunidad |
| Johnson Diffusion Zenkai Collection | Checkpoints, LoRAs y LyCORIS del mismo autor | SD 2.1-768, SD 1.5, SDXL | no disponible en la informacion | Hugging Face (mushroomfleet) |

La diferencia principal frente a EasyNegative o los embeddings de manos es que Danger Zoo cubre varias funciones separadas (fotorrealismo, anatomia, anti-CGI, estructura) y ofrece versiones emparejadas para dos familias de modelos base, lo que permite combinarlos de forma granular. Frente a los LoRAs de estilo, los embeddings ocupan menos espacio y no alteran los pesos del modelo, aunque su efecto es mas suave y depende del peso asignado en el prompt.

## Limitaciones y advertencias

- Los embeddings estan entrenados para SD 1.5 y SD 2.1-768; no hay versiones para SDXL, Flux ni otros modelos, y usarlos con bases distintas produce resultados impredecibles.
- Cada embedding tiene un trigger distinto por familia de modelo (`dangerhawk` frente a `dangergoose`, etc.); usar el trigger equivocado con el modelo base equivocado no aplica el efecto esperado.
- No se deben cargar a la vez el `.pt` y el `.safetensors` del mismo embedding: comparten trigger y colisionan en la carpeta de embeddings.
- Los archivos `.pt` son pickles de Python y su carga puede ejecutar codigo arbitrario; la model card recomienda explicitamente usar los `.safetensors`.
- Danger Mouse y Danger Moose, usados en prompt positivo, producen imagenes sin sentido y de baja calidad; deben mantenerse en negativo.
- No hay datos publicados de evaluacion cuantitativa ni de sesgos; el efecto depende del checkpoint, el sampler, el CFG y el peso asignado, por lo que requiere ajuste empirico.
- La licencia openrail++ impone restricciones de uso comercial y de redistribucion que deben revisarse antes de integrar los embeddings en productos.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento comunitario; la fecha de actualizacion es de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/mushroomfleet/djz-Danger-Zoo-Embeddings
- Modelo base SD 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Modelo base SD 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Johnson Diffusion Zenkai Collection: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- djz Pegasus Zenkai: https://huggingface.co/mushroomfleet/djz-Pegasus-Zenkai
- djz Chimera Zenkai: https://huggingface.co/mushroomfleet/djz-chimera-zenkai
