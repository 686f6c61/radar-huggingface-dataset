# Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-6.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario Honkware. Se trata de un checkpoint de 30.000 millones de parametros en arquitectura densa de 52 capas, comprimido a 6,0 bits por peso (bpw) con un tamano resultante de aproximadamente 24 GB. El modelo base pertenece a meta-models y esta orientado a tareas de imagen-texto-a-texto (vision y lenguaje).

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 30B en GPUs de consumo de gama alta o en servidores de un solo acelerador, reduciendo el peso de los pesos respecto al checkpoint original en precision completa. El pipeline declarado es image-text-to-text, por lo que el modelo acepta imagenes y texto como entrada y genera texto como salida.

La cuantizacion emplea la receta de BlockQuant con codebook `mul1`, 128 filas de calibracion y 2048 columnas de calibracion, incluyendo la torre de vision tambien a 6 bits. La licencia declarada es Apache 2.0, heredada del modelo base, sin restricciones adicionales anadidas por la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (segun model card) |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 6,0 bpw (tambien existen variantes planificadas de 2,5 a 5,0 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | EXL3 (ExLlamaV3) |
| Tamano del checkpoint | ~24 GB |
| Bits por peso | 6,0 |
| Torre de vision | Cuantizada a 6 bits |
| Codebook | mul1 |
| Filas de calibracion | 128 |
| Columnas de calibracion | 2048 |
| Libreria | exllamav3 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 52 capas con 30.000 millones de parametros, segun los datos de la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se detalla si emplea atencion lineal, decodificacion especulativa u otras innovaciones tecnicas.

La cuantizacion EXL3 se realizo con la herramienta BlockQuant de Honkware. La receta incluye 128 filas de calibracion y 2048 columnas de calibracion, con un dataset de calibracion mixto que combina `c4`, `code`, `multilingual`, `technical`, `tiny` y `wiki`. El codebook es `mul1` y el modo paralelo esta habilitado. La torre de vision se cuantizo tambien a 6 bits, lo que preserva la capacidad multimodal del checkpoint. Existen repositorios hermanos planificados en la misma coleccion para 2,5, 3,0, 3,5, 4,0, 4,5 y 5,0 bpw, con tamanos estimados entre ~11 GB y ~20 GB.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): el modelo acepta imagenes y texto y produce texto.
- Razonamiento multimodal: al ser un modelo de vision-lenguaje, puede describir, analizar y responder preguntas sobre imagenes.
- Generacion de codigo y matematicas: no confirmado explicitamente en la informacion disponible, pero es esperable en un modelo de 30B de proposito general.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Descripcion y etiquetado automatico de imagenes: el modelo puede recibir una imagen y generar descripciones detalladas o etiquetas estructuradas, util en pipelines de catalogacion de productos o moderacion de contenido visual.
- Asistente visual para atencion al cliente: un chatbot que recibe capturas de pantalla o fotos de productos y responde con texto, aprovechando la ventana de contexto del modelo base (longitud no disponible, pero al ser un 30B moderno se espera un contexto amplio).
- Analisis de documentos escaneados: extraccion de informacion de facturas, formularios o recibos combinando vision y generacion de texto, con la ventaja de ejecutarse localmente en una unica GPU.
- Generacion de codigo asistida por capturas: el modelo puede interpretar diagramas, interfaces o capturas de errores y proponer codigo o correcciones, integrándose en flujos de desarrollo locales.
- Razonamiento visual sobre graficos y tablas: interpretacion de graficos de negocio o figuras cientificas para generar resumenes o responder preguntas concretas.
- Despliegue local en estaciones de trabajo con GPU de 24 GB o superior: gracias a los 24 GB del checkpoint a 6,0 bpw, es posible servir el modelo con TabbyAPI o text-generation-webui en un entorno sin conexion, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de agentes multimodales: mediante la API Python de ExLlamaV3, el modelo puede embeberse en pipelines propios que combinen vision y texto, por ejemplo para inspeccion de calidad en fabricacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24 GB para los pesos a 6,0 bpw, mas overhead de contexto KV y activaciones; se recomienda al menos 28-32 GB de VRAM para un uso comodo con contexto amplio.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX A6000 (48 GB) o RTX 6000 Ada. En GPUs de consumo, una RTX 4090 (24 GB) puede quedar justa y requerir reduccion de contexto o cuantizaciones menores (4,0-5,0 bpw, ~16-20 GB).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con margen limitado, o en GPUs de 32 GB o mas; para 24 GB exactos se recomienda usar las variantes de 4,0-5,0 bpw.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python de ExLlamaV3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-6.0bpw | 30B denso | No disponible | EXL3 6,0 bpw (~24 GB) | Apache 2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B (base) | 30B denso | No disponible | Pesos originales | Apache 2.0 | Hugging Face (meta-models) |
| Variantes EXL3 de 4,0-5,0 bpw | 30B denso | No disponible | EXL3 (~16-20 GB) | Apache 2.0 | Planificadas en la coleccion de Honkware |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del modelo base, los sesgos del checkpoint original se mantienen.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la cuantizacion a 6,0 bpw puede introducir degradacion adicional respecto al checkpoint original, aunque moderada por el regimen de 6 bits.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados, por lo que deben verificarse en la model card del modelo base antes de usarlo en produccion.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales anadidas por la cuantizacion; el uso y la licencia siguen al modelo base.
- Caveats para produccion: el campo `inference: false` en la model card indica que el repositorio no incluye una configuracion de inferencia lista para usar fuera de los loaders EXL3; es necesario usar TabbyAPI, text-generation-webui o la API de ExLlamaV3. La cuantizacion EXL3 no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue.
- El modelo es denso, no MoE, por lo que el coste de inferencia es proporcional a los 30B completos en cada token generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
