# loopdesk-ai/lipika-fontclip

## Resumen

lipika-fontclip es un adaptador LoRA sobre openai/clip-vit-large-patch14 que convierte descripciones en lenguaje natural (en ingles) en busquedas de familias tipograficas ordenadas por similitud. Lo desarrolla loopdesk-ai como componente de seleccion de estilo por lenguaje natural dentro de la familia Lipika de inteligencia tipografica para escrituras indicas, y se usa en el trabajo "Srijika: OpenType-Layout-Reusing Font Restyling for Nine Indic Scripts" (arXiv:2609.05661).

El problema que resuelve es la recuperacion de fuentes cuando el usuario no conoce el nombre de la familia: permite consultas como "a very heavy Devanagari font for posters" o "a friendly rounded Gurmukhi font" y devuelve familias como Gajraj One, Tillana, Modak o Baloo Paaji 2. El indice precomputado cubre 595 familias x hasta 3 pesos (regular, mas pesada, mas ligera) con especimenes por escritura, lo que suma 1250 entradas, y abarca 14 escrituras: Devanagari, Bengali, Tamil, Telugu, Kannada, Malayalam, Gurmukhi, Gujarati, Odia, Sinhala, Tibetan, Ol Chiki, Meetei Mayek y Latin.

Su relevancia es que, segun el autor, se trata del primer modelo abierto de embeddings fuente-lenguaje para escrituras indicas, frente a antecedentes como FontCLIP, centrado en Latin. No es un modelo generativo: es un modelo de extraccion de caracteristicas y recuperacion multimodal (texto-imagen) con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (dos torres, vision y texto) con adaptador LoRA (r=16, alfa=16) en las proyecciones q/v de los 8 ultimos bloques de ambas torres |
| Parametros totales | No disponible (el adaptador LoRA se distribuye como delta; el modelo base es CLIP ViT-L/14, ~427 M de parametros, dato no declarado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por el tokenizador CLIP, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (no se publican variantes cuantizadas; el adaptador admite el formato PEFT/safetensors del modelo base) |
| Idiomas soportados | Ingles (`language: en`); las consultas son en ingles y las escrituras indexadas cubren 14 sistemas de escritura |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA en PEFT); el indice se distribuye como index.npz, con attributes.json, vocab.json y especimenes PNG |

## Arquitectura y entrenamiento

El modelo parte de openai/clip-vit-large-patch14 con torre de vision ViT-L/14 y torre de texto tipo transformer; sobre ambas se inserta un adaptador LoRA de rango 16 y alfa 16 en las proyecciones query y value de los 8 ultimos bloques. Para buscar, se calcula el embedding de texto de la consulta con `get_text_features`, se normaliza en L2 y se hace producto escalar contra el indice precomputado de embeddings de fuentes (index.npz), que almacena hasta 3 caras por familia para capturar consultas dependientes del peso ("very heavy..."). Los resultados incluyen `family`, `score`, `matched_script`, `matched_face` y la lista de escrituras que cubre la familia.

El entrenamiento uso aproximadamente 13k combinaciones (fichero de fuente x escritura x texto de especimen) procedentes de 595 familias de licencia abierta (Google Fonts, SMC, Ekushey, RIT, Lohit y conversiones de fuentes DTP heredadas). Los prompts se muestrearon a partir de 48 atributos visuales puntuados por un VLM, fusionados con metadatos programaticos y contraste de trazo medido geometricamente, con refuerzo por frecuencia inversa; las sobreescrituras de peso, ancho y cursiva por fichero se tomaron de las metricas OS/2. El indice incluye metadatos por familia: 48 puntuaciones de atributo (0-100), escrituras cubiertas, ficheros por cara, flag `legacy` y `encoding` del cmap heredado (por ejemplo `krutidev010`) para las 326 familias DTP no Unicode, excluidas por defecto.

## Capacidades

- Recuperacion texto-fuente: dado un prompt descriptivo en ingles devuelve familias tipograficas ordenadas y filtrables por escritura.
- Busqueda con estadisticas: `search_with_stats` devuelve resultados junto con `n_candidates` y `n_shown`.
- Cobertura multiescritura: 14 escrituras indicas y asiaticas (Devanagari, Bengali, Tamil, Telugu, Kannada, Malayalam, Gurmukhi, Gujarati, Odia, Sinhala, Tibetan, Ol Chiki, Meetei Mayek y Latin), con 1250 entradas indexadas de 595 familias.
- Manejo de peso y estilo: indexa hasta tres caras por familia (regular, mas pesada, mas ligera) y expone `matched_face`.
- Filtrado de fuentes heredadas: distingue las 326 familias DTP no Unicode de las 90s y solo las incluye si se pide con `include_legacy=True`.
- Metadatos de atributos visuales: 48 puntuaciones de atributo por familia (0-100), incluyendo `serif` y `sans-serif` en la version v2 del vocabulario.
- Capacidades generativas, de tool calling, de agentes, matematicas o vision: no disponibles. Pese a derivar de CLIP, el uso documentado es de extraccion de caracteristicas y recuperacion de fuentes, no de generacion de texto ni de clasificacion de imagenes de fuentes (la tarea imagen-fuente corresponde al modelo companero `loopdesk-ai/lipika`).

## Casos de uso

- Seleccion de tipografia en un editor o herramienta de diseno: el usuario escribe "a thin delicate Devanagari font" y el buscador filtra por `script="devanagari"` y devuelve Khula y alternativas concretas con su puntuacion, evitando tener que navegar por catalogos de cientos de familias.
- Recomendacion de fuentes en catalogo de un marketplace: indexar las familias propias con la misma receta y exponer busqueda por descripcion para que los clientes exploren por estilo (peso, contraste, serif/sans) en lugar de por nombre.
- Herramienta de accesibilidad tipografica: consultas del tipo "a friendly rounded Gurmukhi font" devuelven Baloo Paaji 2 o Mukta Mahee, utiles para interfaces infantiles o de lectura facil con cobertura de escrituras indicas.
- Recuperacion en un pipeline de restyling de fuentes: el modelo actua como selector de estilo por lenguaje natural antes de aplicar la reutilizacion de layout OpenType de Srijika sobre nueve escrituras indicas.
- Deteccion y conversion de fuentes heredadas: gracias al flag `legacy` y al campo `encoding`, un pipeline puede listar familias DTP de los 90 (Kruti Dev, DevLys) que requieren conversion de texto antes de renderizar y separarlas de las fuentes Unicode estandar.
- Prototipado rapido con la demo Gradio: la pestana "Search by description" de `anilpai/lipika-demo` permite evaluar consultas, ver renderizado en WOFF2, barras de similitud, conteo de coincidencias y filtro por escritura antes de integrar el modelo en una aplicacion.
- Curaduria de catalogos de fuentes: las 48 puntuaciones de atributo por familia permiten construir filtros facetedos (por ejemplo, contraste de trazo o peso) combinados con la busqueda semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia con el adaptador sobre CLIP ViT-L/14 (~427 M de parametros del modelo base): no se publica VRAM medida; por el tamano del modelo base es previsible que sea adecuada una GPU de 8-16 GB para lotes pequenos, aunque este dato no esta confirmado en la model card.
- GPU recomendadas: no disponibles; no hay datos de latencia ni throughput publicados.
- Capacidad en GPU de consumo: no declarada; el modelo base CLIP ViT-L/14 tiene un tamano inferior a 1 GB en fp16, pero no hay mediciones oficiales.
- Opciones de despliegue: `transformers` + `peft` (probado con `transformers==4.49.0`, `peft>=0.14`), el paquete `lipika[search]` del repositorio GitHub Loopdesk-AI/lipika como via recomendada, y la demo Gradio alojada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican directamente a un adaptador de recuperacion con indice NPZ.
- Nota tecnica: con `transformers>=5` cambia el tipo de retorno de `get_text_features`; hay que usar `<5` o el paquete `lipika`.
- El repo pesa 0.0 GB segun Hugging Face, pero incluye `index.npz`, `attributes.json`, `vocab.json` y 596 especimenes PNG de 1024x220 px, cuyo coste en disco y RAM de carga no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Escrituras | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lipika-fontclip | Adaptador LoRA sobre CLIP ViT-L/14 (~427 M base; no declarado) | No disponible | 14 escrituras, 595 familias | Apache 2.0 | Hugging Face (loopdesk-ai/lipika-fontclip) |
| FontCLIP (antecedente citado) | No disponible | No disponible | Centrado en Latin | No disponible | No disponible en la informacion |
| loopdesk-ai/lipika (modelo companero, imagen-fuente) | No disponible | No disponible | No disponible | No disponible en la model card | Hugging Face |

El unico comparable nombrado en la model card es FontCLIP, mencionado como antecedente centrado en Latin y anterior a este trabajo; no se aportan parametros, resultados ni licencia del mismo.

## Limitaciones y advertencias

- Las consultas estan documentadas en ingles; el campo `language` declara unicamente `en`, aunque el indice cubra 14 escrituras.
- Riesgo de alucinacion: el modelo no genera texto, pero las puntuaciones de similitud pueden ordenar mal familias con estilos similares; los resultados en la model card muestran similitudes bajas (valores como 0.21 en el ejemplo), por lo que conviene fijar umbrales o revisar los 5-10 primeros resultados.
- Las 326 familias heredadas no Unicode estan excluidas por defecto; incluirlas requiere conversion del texto al encoding antiguo (por ejemplo `krutidev010`) antes de renderizar.
- La tolerancia de versiones es estricta: `transformers>=5` rompe el codigo de ejemplo por el cambio en `get_text_features`.
- El indice es estatico (1250 entradas de 595 familias); las fuentes que no esten en `index.npz` no son recuperables sin regenerar el indice.
- No hay resultados de benchmarks publicados que permitan validar la calidad de recuperacion frente a alternativas.
- Restricciones de licencia: el modelo se publica con licencia Apache 2.0, pero las licencias de las fuentes indexadas son abiertas y heterogeneas (Google Fonts, SMC, Ekushey, RIT, Lohit); su uso comercial en producto depende de la licencia de cada familia, no solo de la del modelo.
- Uso en produccion: el ejemplo de busqueda manual itera sobre `sims.argsort()` sin indice ANN; con catalogos mucho mayores que 1250 entradas habria que evaluar el coste de la fuerza bruta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loopdesk-ai/lipika-fontclip
- Denominador base: https://huggingface.co/openai/clip-vit-large-patch14
- Familia Lipika: https://huggingface.co/loopdesk-ai/lipika
- Paper Srijika (arXiv:2609.05661): https://huggingface.co/papers/2609.05661
- Demo Gradio: https://huggingface.co/spaces/anilpai/lipika-demo
- Repositorio GitHub: https://github.com/Loopdesk-AI/lipika
