# kongbai-84/Soul-Tide-MOSS-V2

## Resumen

Soul-Tide-MOSS-V2 es un adaptador LoRA (en concreto, un módulo LyCORIS) para el modelo de difusión MOSS-Image, entrenado por el usuario kongbai-84. Su función es incorporar al modelo base el conocimiento visual de los personajes del videojuego móvil «灵魂潮汐» (Soul Tide), incluyendo todas las «muñecas» (personajes jugables), parte de los NPC y dos personajes originales (OC) creados por el autor y un colaborador. No es un modelo de lenguaje: es un adaptador de generación de imágenes anime que se carga sobre MOSS-Image dentro de flujos de trabajo tipo Stable Diffusion (Forge, ComfyUI).

El repositorio tiene un tamaño de 1,7 GB e incluye, además del peso LoRA (`r=64`, `alpha=64`, en modo bypass), el conjunto de datos de entrenamiento completo de la versión V2 en un archivo ZIP, una biblioteca de prompts bilingüe (chino e inglés) por personaje y skin, y un navegador HTML local para consultarlos. La licencia es «other» y remite a un archivo de condiciones de uso propio, con reglas diferenciadas para los personajes de la franquicia y para cada uno de los dos OC.

La relevancia de esta ficha es limitada fuera del nicho: se trata de un adaptador de personaje de un modelo de imagen concreto, sin métricas de rendimiento publicadas, sin descargas ni interacciones en el momento de la consulta, y con una licencia no estándar que condiciona el uso comercial. Es útil para quien quiera generar ilustraciones de los personajes de Soul Tide con MOSS-Image y necesite conocer los términos exactos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA / LyCORIS sobre modelo de difusión MOSS-Image (r=64, alpha=64, modo bypass) |
| Parametros totales | no disponible (peso del adaptador; el repo ocupa 1,7 GB incluyendo dataset y prompts) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de la biblioteca están en chino e inglés) |
| Licencia | other (condiciones propias en `使用协议.txt`) |
| Formato de pesos | safetensors (`灵魂潮汐-moss-V2.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA en formato LyCORIS con rango 64 y alpha 64, entrenado sobre MOSS-Image y configurado en modo bypass, lo que permite cargarlo tanto en Forge como en ComfyUI. El repositorio incluye el conjunto de datos de entrenamiento completo de la V2 (`灵魂潮汐-moss-image-训练集-V2.zip`), aunque la model card no detalla el número de imágenes, la resolución, el número de pasos ni la composición exacta del dataset. No se documenta el uso de regularización, captioning automático ni técnicas de entrenamiento adicionales.

La innovación destacable no está en el método de entrenamiento sino en el empaquetado: junto al peso se distribuye una biblioteca de prompts por personaje y skin (en chino e inglés) con un visor HTML local, lo que facilita la reproducibilidad de las generaciones. La versión publicada de la categoría `oc` conserva únicamente los dos personajes originales, «小白» (xiaobai) y «晓天南» (xiaotiannan).

## Capacidades

- Generación de imágenes de personajes anime del universo Soul Tide sobre el modelo base MOSS-Image.
- Cobertura de todas las «muñecas» del juego, parte de los NPC y dos personajes originales.
- Biblioteca de prompts bilingüe (chino e inglés) por personaje y skin, con visor HTML local.
- Compatibilidad con Forge y ComfyUI mediante el formato LyCORIS en modo bypass.
- Invocación mediante etiqueta de LoRA en WebUI, por ejemplo `<lora:灵魂潮汐-moss-V2:1>`.
- Permite entrenamiento posterior (continuación de fine-tuning) según las condiciones del autor.
- No incluye capacidades de texto, razonamiento, código, tool calling ni agentes: es exclusivamente un adaptador de imagen.

## Casos de uso

- Ilustración de fan art de Soul Tide: cargar el LoRA sobre MOSS-Image en ComfyUI y usar los prompts de la biblioteca incluida para reproducir fielmente cada personaje y skin sin tener que redactar descripciones desde cero.
- Creación de contenido para comunidades de fans: generar paneles o ilustraciones de los personajes para publicaciones no comerciales, citando personaje y origen del LoRA como exige la licencia.
- Prototipado de escenas con múltiples personajes: combinar el LoRA con prompts de composición para construir escenas corales del juego, aprovechando la cobertura de todo el elenco.
- Entrenamiento incremental: partir de este adaptador para añadir skins o variaciones nuevas, ya que el autor permite explícitamente el reentrenamiento (con la obligación de publicar el resultado si se delega el entrenamiento a terceros).
- Uso comercial con personajes originales: generar material con el OC «xiaobai» para fines comerciales, siempre que se cite personaje y LoRA; el OC «xiaotiannan» queda excluido de cualquier uso comercial.
- Referencia para entrenamiento de LoRA de personajes: el dataset V2 incluido sirve como ejemplo práctico de curación de datos y captioning para quien entrene adaptadores de personajes anime sobre MOSS-Image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende enteramente del modelo base MOSS-Image y de la resolución de generación, no del adaptador.
- GPU recomendadas: no disponible; el adaptador en sí es ligero (repo de 1,7 GB, mayoritariamente dataset y prompts) y se suma a los requisitos del modelo base.
- ¿Cabe en GPU de consumo? No disponible; condicionado por MOSS-Image, no por el LoRA.
- Opciones de despliegue: Forge y ComfyUI (soportados explícitamente en la model card); otros entornos compatibles con LyCORIS no están documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soul-Tide-MOSS-V2 | LoRA LyCORIS de personajes | MOSS-Image | Todo el elenco de Soul Tide + 2 OC | other (condiciones propias) | Hugging Face, 0 descargas |
| Adaptadores LoRA de personajes para otros modelos de difusión | LoRA | SDXL, Illustrious, etc. | Variable según autor | Variable | no disponible |
| Modelos de personaje completos (checkpoints) | Checkpoint | Propio | Variable | Variable | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada; la comparativa se limita a la categoría y al modelo base.

## Limitaciones y advertencias

- Licencia no estándar: el uso comercial de personajes de la franquicia requiere contacto previo con el autor (QQ indicado en la model card), y el OC «xiaotiannan» no puede usarse comercialmente en ningún caso.
- Obligación de atribución: al publicar imágenes de personajes de Soul Tide o del OC «xiaobai» debe citarse el personaje y el origen del LoRA.
- Restricción de reentrenamiento: si se delega el entrenamiento a terceros, el modelo resultante debe publicarse para no infringir la licencia de Anima (modelo base citado en las condiciones).
- Los derechos de los personajes de Soul Tide pertenecen a 星启兴; el autor no puede autorizar usos que el titular prohiba posteriormente.
- Sin métricas publicadas: no hay benchmarks, número de descargas ni validación de la comunidad en el momento de la consulta (0 descargas, 0 likes), lo que impide evaluar su calidad objetiva frente a otros adaptadores.
- Dependencia total del modelo base: el rendimiento y los sesgos visuales heredan los de MOSS-Image; el adaptador no corrige sesgos del base.
- Riesgo de sobreajuste y de fuga de estilo: al entrenarse sobre un elenco completo con rango 64, puede imponer el estilo del dataset sobre el prompt y reducir la variedad de composiciones.
- Idiomas: la documentación y los prompts están en chino e inglés; no se garantiza el funcionamiento de prompts en castellano.
- Contenido sensible: la licencia permite explícitamente temáticas explícitas con los OC, lo que exige filtrado y control de contenido en cualquier despliegue público.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kongbai-84/Soul-Tide-MOSS-V2
- Modelo base MOSS-Image: no disponible en la información proporcionada
- Paper o blog de MOSS-Image: no disponible
- Repositorio de LyCORIS: no disponible en la información proporcionada
- Dataset de entrenamiento: incluido en el repositorio como `灵魂潮汐-moss-image-训练集-V2.zip`
- Condiciones de uso: incluidas en el repositorio como `使用协议.txt`
