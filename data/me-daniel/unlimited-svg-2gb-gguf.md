# Me-Daniel/Unlimited-SVG-2GB-GGUF

## Resumen

Unlimited-SVG-2GB-GGUF es una cuantizacion GGUF del modelo baidu/Unlimited-SVG, un modelo multimodal de Baidu disenado para redibujar cualquier imagen de entrada como un SVG editable. El autor de esta cuantizacion es Me-Daniel, que publica el archivo bajo licencia MIT orientado a su uso con llama.cpp. El modelo resuelve el problema de la vectorizacion automatica de imagenes (iconos, emojis, diagramas, graficos, fotografias) generando codigo SVG como texto, lo que permite obtener resultados editables y escalables en lugar de mapas de bits.

La arquitectura subyacente es un transformer con mezcla de expertos (MoE): 64 expertos enrutados por capa mas dos expertos compartidos, con un total de 704 expertos, y 2.934.734.080 parametros totales. El pipeline declarado es image-text-to-text y el modelo incorpora un proyector de vision que procesa la imagen de entrada (1.057 tokens de vision en las pruebas del autor) y genera el SVG como secuencia de texto de hasta 8.192 tokens.

La relevancia de esta ficha esta en que el autor documenta de forma poco habitual una comparativa de cuantizaciones midiendo la divergencia KL respecto al modelo BF16 sobre 30 imagenes reservadas, con resultados que superan a otras cuantizaciones del mismo tamano. El archivo pesa 1,95 GB (repo de 2,8 GB incluyendo el proyector de vision de 0,87 GB) y esta pensado para ejecutarse en llama.cpp en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 64 expertos enrutados por capa mas 2 expertos compartidos (704 expertos en total) |
| Parametros totales | 2.934.734.080 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas usan hasta 8.192 tokens de SVG mas 1.057 tokens de vision) |
| Tipos de cuantizacion | GGUF mixta: expertos enrutados a 4-5 bits, atencion y expertos compartidos a 8 bits, capas de expertos sensibles en Q5_K o Q8_0; archivo de 1,95 GB |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision mmproj de 0,87 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: cada capa contiene 64 expertos enrutados y dos expertos compartidos, lo que da 704 expertos en total. La tarea es image-to-SVG: el modelo recibe una imagen (procesada por un proyector de vision que la convierte en 1.057 tokens en la configuracion de prueba) y genera como salida el codigo SVG que redibuja esa imagen. El autor de la cuantizacion indica que el proyector de vision necesita la vista unica de 2048 x 2048 que alimenta el codigo propio de Baidu.

El proceso de cuantizacion es la innovacion tecnica destacable de esta ficha. El autor bajo una parte del modelo a la vez y midio el dano por GB ahorrado: los 64 expertos enrutados por capa admiten 4-5 bits con poco coste, mientras que la atencion y los dos expertos compartidos cuestan entre 30 y 60 veces mas por GB, por lo que se mantienen a 8 bits y las capas de expertos mas sensibles pasan a Q5_K o Q8_0. Ademas, la matriz de importancia (imatrix) se calculo con la imagen incluida en el prompt, no solo con texto SVG, de modo que los 704 expertos reciben datos de calibracion suficientes; con el mismo esquema, esto dio un 13% menos de KL que la imatrix de Xylolabs (construida a partir de texto SVG) y un 7% menos que una imatrix construida con el mismo texto SVG sin imagenes, aunque esta segunda diferencia queda dentro del ruido. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo SVG a partir de una imagen de entrada (image-to-SVG), con salida editable y escalable.
- Redibujo de iconos, emojis, diagramas tecnicos, graficos de barras, graficos de sectores, diagramas de dispersion y fotografias (con simplificacion en el caso de fotos).
- Procesamiento multimodal image-text-to-text: acepta imagen y texto en el prompt.
- Generacion autoregresiva de secuencias largas de SVG (hasta 8.192 tokens en las pruebas del autor).
- Inferencia en llama.cpp con soporte de decodificacion greedy.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision, audio u otras capacidades especiales: no disponible (unicamente vision como entrada de imagen).

## Casos de uso

- Vectorizacion de iconografia en diseno: dado un conjunto de iconos en PNG o JPG, el modelo genera SVG editables que se pueden retocar en Illustrator o Inkscape; el autor documenta buenos resultados en iconos (KL 0.006 frente a BF16 en su test).
- Conversion de emojis a SVG para interfaces: util para equipos que necesitan emojis vectoriales coherentes en aplicaciones web o moviles, con resultados cercanos al original segun la comparativa del autor.
- Digitalizacion de diagramas tecnicos: a partir de un diagrama de piezas acotado, el modelo produce un SVG editable; el autor advierte de que en diagramas pueden aparecer marcas sueltas en el borde izquierdo.
- Recreacion de graficos estadisticos: para graficos de barras y de sectores, el modelo genera SVG que reproducen la estructura; en el test de dibujo libre el autor reporta 45 SVG validos de 55 intentos, con una similitud media SSIM de 0,765.
- Prototipado rapido de ilustraciones vectoriales: en un pipeline de llama.cpp sobre hardware de consumo, se puede integrar en un flujo de generacion de assets para maquetas y presentaciones.
- Simplificacion de fotografias a ilustracion vectorial: el modelo redibuja fotos como SVG simplificados; el autor muestra el ejemplo de un geiser con resultado valido aunque simplificado.
- Evaluacion y comparacion de cuantizaciones: el propio autor usa el modelo para medir KL frente a BF16, lo que sirve como referencia metodologica para equipos que evaluan cuantizaciones de modelos MoE multimodales.

## Benchmarks y rendimiento

El autor publica una comparativa de divergencia KL respecto al modelo BF16 sobre 30 imagenes reservadas (menor es mejor), por tipo de imagen:

| Metrica | Este archivo (1,95 GB) | Synchopate MaxQ-4bit (1,91 GB) | Xylolabs Q4_K_M (1,95 GB) | Nairod785 Q4_K_M (1,95 GB) | Xylolabs Q5_K_M (2,22 GB) | Synchopate MaxQ (2,38 GB) |
|---|---|---|---|---|---|---|
| Graficos | 0,021 | 0,040 | 0,087 | 0,087 | 0,026 | 0,009 |
| Diagramas | 0,012 | 0,019 | 0,059 | 0,053 | 0,014 | 0,004 |
| Emojis | 0,009 | 0,014 | 0,039 | 0,041 | 0,011 | 0,003 |
| Iconos | 0,006 | 0,017 | 0,035 | 0,044 | 0,011 | 0,002 |
| Fotos | 0,005 | 0,006 | 0,018 | 0,020 | 0,006 | 0,001 |
| Concordancia top-1 con BF16 | 95,9% | 95,8% | 93,7% | 93,5% | 95,8% | 98,1% |

Datos adicionales del autor: frente a Xylolabs Q4_K_M, el KL de este archivo es 0,22 veces el suyo (intervalo del 95%: 0,20 a 0,25, media geometrica sobre los cinco tipos de imagen) y menor en todos los tipos. Frente a Xylolabs Q5_K_M es 0,76 veces (0,70 a 0,84), con la diferencia no resuelta en diagramas. Frente a Synchopate MaxQ-4bit es 0,59 veces (0,56 a 0,62). El MaxQ de 2,38 GB es mas cercano: el KL de este archivo es 3,0 veces el suyo (2,7 a 3,4). En el test de dibujo libre (55 imagenes, greedy), este archivo produjo 45 SVG validos frente a 43 de BF16 y 42 de Xylolabs Q4_K_M, con similitud media SSIM de 0,765, 0,735 y 0,714 respectivamente; frente a Xylolabs Q4_K_M la diferencia es de +0,05 (intervalo del 95%: +0,01 a +0,11). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de texto pesa 1,95 GB y el proyector de vision 0,87 GB, lo que suma unos 2,8 GB de pesos; con overhead de contexto (hasta 8.192 tokens de SVG mas 1.057 tokens de vision) conviene reservar al menos 4-5 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo cuantizado; en GPU de datacenter (A100, H100) el modelo ocupa una fraccion minima de memoria.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna de 6 GB o mas; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (soporte confirmado por el autor); Ollama no confirmado; vLLM y TGI no confirmados para este formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-2GB-GGUF (este) | 2,93 B totales | no disponible | 0,0067 (media) | MIT | GGUF en HF |
| Synchopate MaxQ-4bit | mismo modelo base | no disponible | 0,0102 | no disponible | GGUF en HF |
| Xylolabs Q4_K_M | mismo modelo base | no disponible | 0,0278 | no disponible | GGUF en HF |
| Xylolabs Q5_K_M | mismo modelo base | no disponible | 0,0083 | no disponible | GGUF en HF |
| Synchopate MaxQ | mismo modelo base | no disponible | 0,0022 | no disponible | GGUF en HF |
| Q8_0 | mismo modelo base | no disponible | 0,0006 | no disponible | GGUF en HF |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base baidu/Unlimited-SVG, por lo que la comparativa se centra en la fidelidad respecto a BF16 por tamano de archivo, no en capacidades distintas. No se dispone de informacion sobre modelos comparables de otros autores para la tarea image-to-SVG.

## Limitaciones y advertencias

- El modelo puede generar SVG invalidos o incompletos: en el test de dibujo libre, 10 de 55 intentos no produjeron un SVG valido (bucles o salida sin cerrar antes del limite de tokens).
- En diagramas tecnicos pueden aparecer marcas sueltas en el borde izquierdo y en graficos puede colarse una palabra extra bajo el titulo, segun los ejemplos del autor.
- En fotografias el resultado es una simplificacion, no una reproduccion fiel.
- El modelo necesita el proyector de vision (mmproj, 0,87 GB) y la vista unica de 2048 x 2048 del codigo de Baidu; no funciona solo con el archivo de texto.
- La licencia es MIT, lo que permite uso comercial, pero se heredan las condiciones del modelo base baidu/Unlimited-SVG, que conviene verificar por separado.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- El autor advierte de que las diferencias pequenas en dibujo greedy no deben interpretarse como mejoras reales frente a BF16.
- No se dispone de datos de rendimiento en benchmarks estandar ni de latencia/throughput en produccion.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/Me-Daniel/Unlimited-SVG-2GB-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
