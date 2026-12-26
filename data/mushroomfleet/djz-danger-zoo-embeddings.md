# mushroomfleet/djz-Danger-Zoo-Embeddings

## Resumen

Danger Zoo es una coleccion de embeddings de inversion textual (textual inversion) para Stable Diffusion, creada por Drift Johnson (djz) y publicada bajo el usuario mushroomfleet. No es un modelo generativo completo, sino un conjunto de vectores entrenados que se cargan en el pipeline de Stable Diffusion 1.5 y Stable Diffusion 2.1-768 para modificar el comportamiento de la generacion sin necesidad de reentrenar la red.

La coleccion se organiza en cuatro pares de embeddings negativos, uno por cada version base del modelo, disenados para corregir defectos concretos: fotorrealismo (Danger Hawk / Danger Goose), anatomia y calidad en personajes y anime (Danger Mouse / Danger Moose), supresion de estetica CGI y render 3D (Danger Crow / Danger Owl) y estructura anatomica y rostros (Danger Donkey / Danger Horse). Se incluye ademas un embedding positivo, Clown World, para SD 2.1-768.

Su relevancia practica reside en que ofrecen mejoras de calidad y control estilistico con un coste de computo nulo en inferencia: son ficheros de pocos kilobytes que se insertan como palabras activadoras en el prompt negativo (o positivo) y se combinan entre si. Al estar disponibles en formato safetensors, permiten evitar la carga de ficheros pickle (`.pt`), reduciendo el riesgo de ejecucion de codigo arbitrario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo transformer: son embeddings de inversion textual (vectores de tokens) para Stable Diffusion (UNet + VAE) |
| Parametros totales | No disponible (los embeddings son ficheros de vectores, del orden de kilobytes, no redes neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica (los embeddings no se cuantizan; se usa el formato original en safetensors o pt) |
| Idiomas soportados | No disponible (el control es por tokens de prompt en ingles: `dangerhawk`, `dangergoose`, etc.) |
| Licencia | openrail++ |
| Formato de pesos | safetensors y pt (pickle); se recomienda safetensors |

## Arquitectura y entrenamiento

Los ficheros son embeddings de inversion textual: vectores aprendidos que representan un token nuevo (la palabra activadora, p. ej. `dangerhawk`) en el espacio de embeddings del codificador de texto de Stable Diffusion. No contienen pesos de UNet ni de VAE; su funcion es desplazar la representacion textual para que el modelo evite (o favorezca) ciertos atributos. Cada par cubre dos lineas base: los nombres con animal "de tierras" (Hawk, Mouse, Crow, Donkey) corresponden a SD 1.5 y los de "tierras frias" (Goose, Moose, Owl, Horse) a SD 2.1-768.

No se documenta en la model card el numero de pasos de entrenamiento, la tasa de aprendizaje, el volumen de imagenes de entrenamiento ni si se uso regularizacion. Si se indica que Clown World fue entrenado "enteramente con cuadrados rojos al 100%", con todos los ficheros de entrenamiento llamados `clown-world`. Los embeddings estan disenados explicitamente para combinarse entre si (por ejemplo, Danger Crow con Danger Hawk para eliminar tanto CGI como estilos dibujados).

## Capacidades

- Fotorrealismo: Danger Hawk / Danger Goose en prompt negativo mejora el realismo fotografico; en prompt positivo mejora pinturas y dibujos.
- Calidad de personajes y anime: Danger Mouse / Danger Moose en negativo mejora la calidad de personajes; en positivo produce imagenes de baja calidad o sin sentido, por lo que debe mantenerse en negativo.
- Supresion de CGI y render 3D: Danger Crow / Danger Owl en negativo elimina superficies y elementos de render 3D.
- Anatomia y rostros: Danger Donkey / Danger Horse en negativo mejora proporciones corporales, estructura y calidad facial de personajes humanoides.
- Control estilistico positivo: Clown World (SD 2.1-768) se inserta en prompt positivo y admite aumento de peso para mezclar con otros tokens.
- Combinabilidad: todos los helpers estan disenados para usarse juntos en el mismo prompt negativo.
- Compatibilidad: Automatic1111 WebUI y forks (los nombres de fichero sin extension actuan como palabra activadora).

## Casos de uso

- Retrato fotografico generado por IA: usar `dangerhawk` (SD 1.5) o `dangergoose` (SD 2.1-768) en el prompt negativo para reducir la estetica de "render" y acercar la salida a fotografia real, sin reentrenar ni hacer fine-tuning.
- Ilustracion y pintura digital: usar los mismos embeddings en el prompt positivo, donde el autor indica que favorecen estilos de pintura y dibujo en lugar de fotografia.
- Generacion de personajes anime: combinar `dangermouse` / `dangermoose` con `dangerdonkey` / `dangerhorse` en negativo para corregir manos, proporciones y rostros en pipelines de creacion de personajes consistentes.
- Arte conceptual 3D o videojuego: usar `dangercrow` / `dangerowl` en negativo cuando se quiere evitar la estetica CGI, o combinarlo con Danger Hawk para excluir ademas estilos dibujados en un estilo pictorico intermedio.
- Flujos con DreamBooth o tokens propios: mezclar Clown World en positivo con tokens personalizados y ajustar su peso, segun la model card, para obtener variaciones estilisticas controladas.
- Produccion en WebUI sin GPU dedicada adicional: al no anadir red neuronal, la inferencia no aumenta la VRAM ni el tiempo de paso; es una mejora de calidad "gratuita" en terminos de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de rendimiento son las imagenes de ejemplo incluidas en el repositorio (`embeddings-examples/`) que comparan resultados con y sin los embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: la de Stable Diffusion 1.5 o 2.1-768 que ya requiera el pipeline (los embeddings no anaden VRAM significativa, pues son ficheros de kilobytes).
- GPU recomendadas: ninguna especifica para los embeddings; dependera del modelo base (SD 1.5 corre en GPUs consumer de 4 GB en adelante con `--medvram`/`--lowvram`, SD 2.1-768 de 8 GB en adelante).
- Cabe en GPU consumer: si, siempre que Stable Diffusion 1.5 o 2.1-768 quepa (RTX 3060, 4060, 4090, etc.).
- Opciones de despliegue: Automatic1111 WebUI y forks (el autor indica explicitamente esta ruta); en general, cualquier pipeline de diffusers que admita inversion textual.
- Latencia y throughput: no disponible (instrumentado por el modelo base, no por los embeddings).

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Danger Zoo (este) | Coleccion de 9 embeddings (8 negativos + 1 positivo) | SD 1.5 y SD 2.1-768 | openrail++ | Hugging Face (mushroomfleet), 0 descargas, 0 likes |
| Embeddings negativos comunitarios tipo "EasyNegative" / "bad-hands-5" | Embeddings negativos individuales | SD 1.5 (y variantes 2.1) | Segun autor | Comunidad de Stability / Civitai, ampliamente difundidos |
| Johnson Diffusion Zenkai Collection | Checkpoints SD 2.1-768 y LoRA/LyCORIS | SD 2.1-768, SD 1.5, SDXL | openrail++ (segun autor) | Hugging Face, mismo autor |
| LoRA de calidad/anatomia | Adaptadores de bajo rango | SD 1.5 / SDXL | Segun autor | Civitai y Hugging Face |

Nota: no se dispone de comparativas cuantitativas de calidad con estos modelos en la informacion proporcionada; la comparativa anterior es cualitativa y de disponibilidad.

## Limitaciones y advertencias

- Riesgo de carga de codigo: los ficheros `.pt` son pickles y su carga puede ejecutar codigo arbitrario. El autor recomienda usar siempre `.safetensors`.
- Conflicto de palabras activadoras: `.pt` y `.safetensors` de un mismo embedding comparten palabra activadora; no deben coexistir en la misma carpeta `embeddings/`.
- Polaridad de uso: Danger Mouse / Danger Moose y los demas helpers (salvo Danger Hawk/Goose en positivo) estan pensados para el prompt negativo; usarlos en positivo puede degradar la imagen.
- Especificidad de version: cada embedding esta entrenado para un modelo base concreto (SD 1.5 o SD 2.1-768); mezclarlos con la version equivocada no garantiza el efecto documentado.
- Sesgos y contenido: la model card no documenta sesgos ni evaluaciones de seguridad; heredan los sesgos del modelo base y de los datos con los que se generaron las imagenes de entrenamiento.
- Alucinacion: no aplica en el sentido de generacion de texto; no obstante, el efecto sobre la imagen no esta cuantificado mas alla de los ejemplos aportados.
- Uso comercial: licencia openrail++ en los embeddings; el uso comercial queda supeditado ademas a las condiciones de los modelos base Stability AI (SD 1.5 y SD 2.1), con sus propias clausulas de uso.
- Reputacion y mantenimiento: el repositorio tiene 0 descargas y 0 likes; no hay senales de comunidad que validen su uso a gran escala.
- Documentacion incompleta: faltan datos de entrenamiento (pasos, dataset, hiperparametros) y no se han publicado benchmarks cuantitativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mushroomfleet/djz-Danger-Zoo-Embeddings
- Modelo base SD 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Modelo base SD 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Johnson Diffusion Zenkai Collection: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- djz Pegasus Zenkai: https://huggingface.co/mushroomfleet/djz-Pegasus-Zenkai
- djz Chimera Zenkai: https://huggingface.co/mushroomfleet/djz-chimera-zenkai
