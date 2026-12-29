# esskayesss/pocketvec

## Resumen

PocketVec es un repositorio de modelos de embedding pequenos y cuantizados pensados para ejecutarse en telefonos moviles (Android) mediante LiteRT (`.tflite`) o como tablas de embeddings sin runtime. Lo publica el usuario `esskayesss` en Hugging Face y no entrena modelos propios: es un reempaquetado con conversion y cuantizacion de modelos de terceros (TinyCLIP, CLAP2 y los modelos Potion de Model2Vec) para cubrir imagenes, texto y audio en un unico paquete de 0,6 GB.

Incluye cinco modelos de embedding: `tinyclip-40m` (87 MB) y `tinyclip-8m` (25 MB) para imagen y texto en ingles; `clap2-xxs` (30 MB) para audio y texto en ingles; `potion-multilingual` (130 MB) para texto en 101 idiomas; y `potion-2m` (8 MB) para texto en ingles. Ademas incluye dos modelos de reconocimiento del habla en la carpeta `speech`: `peel-listen-1` (ingles, Apache 2.0) y `tinyasr` (18 idiomas con deteccion de idioma, GPL 3.0 o posterior).

La relevancia actual reside en que permite construir pipelines de busqueda multimodal y embeddings en dispositivos con recursos muy limitados, sin GPU y con modelos de decenas de megabytes, a costa de fijar tamanos de entrada y perder algo de fidelidad respecto a los originales en punto flotante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyCLIP: ViT para imagen + transformer de texto (conversion a LiteRT). CLAP2: encoder de audio y texto (conversion a LiteRT). Potion: tablas de embeddings estaticos (Model2Vec) sin runtime neuronal. |
| Parametros totales | No disponible de forma agregada; por componente: TinyCLIP ViT-40M + Text-19M, ViT-8M + Text-3M, CLAP2-xxs, potion-multilingual-128M, potion-base-2M |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible; TinyCLIP texto: 77 tokens fijos; CLAP2 texto: 256 tokens fijos; CLAP2 audio: hasta 10 segundos por fragmento |
| Tipos de cuantizacion | Pesos en 8 bits en los ficheros `.tflite` (TinyCLIP, CLAP2); tabla int8 con escala por fila en `potion-multilingual`; float en `potion-2m` |
| Idiomas soportados | Ingles (TinyCLIP, CLAP2, potion-2m, peel-listen-1); 101 idiomas en potion-multilingual; 18 idiomas en tinyasr con deteccion de idioma |
| Licencia | `mit-apache-2.0-and-gpl-3.0-per-folder` (cada carpeta conserva la licencia de su original; ver LICENSE.md) |
| Formato de pesos | `.tflite` (LiteRT) y safetensors; tablas de embeddings para los modelos Potion |

## Arquitectura y entrenamiento

El paquete no introduce arquitecturas nuevas ni reentrena ningun modelo. TinyCLIP y CLAP2 se convirtieron a LiteRT, se dividieron en dos mitades (imagen/texto o audio/texto), se les fijaron tamanos de entrada y se almacenaron sus pesos en 8 bits. La tabla de `potion-multilingual` se cuantizo a int8 con una escala por fila. Los modelos Potion son tablas de embeddings estaticos derivadas de Model2Vec, que no requieren ejecutar una red neuronal en inferencia: basta con buscar filas, multiplicar por la escala, promediar y normalizar.

La fidelidad de las conversiones se mide por similitud coseno media frente al modelo original en punto flotante sobre muestras pequenas: `tinyclip-40m` imagen 0,993 y texto 0,996; `tinyclip-8m` imagen 0,999 y texto 1,000; `clap2-xxs` audio 1,000 y texto 1,000. No se documenta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO, ya que todas proceden de los modelos originales de terceros (wkcn, LAION y Minishlab).

## Capacidades

- Generacion de embeddings de imagen y texto en ingles con TinyCLIP (512 dimensiones, salida normalizada), orientados a busqueda y recuperacion multimodal.
- Generacion de embeddings de audio y texto en ingles con CLAP2 (224 dimensiones, salida normalizada), con audio de hasta 10 segundos por fragmento; para audios mas largos se promedian los embeddings de los fragmentos.
- Generacion de embeddings de texto multilingue (101 idiomas) con `potion-multilingual` y en ingles con `potion-2m`, ambos con salida normalizada.
- Ejecucion en dispositivo movil mediante LiteRT (`.tflite`) sin dependencias de GPU.
- Uso sin runtime neuronal para los modelos Potion: solo aritmetica sobre tablas de tokens.
- Reconocimiento del habla en ingles (`peel-listen-1`, Apache 2.0) y en 18 idiomas con deteccion de idioma (`tinyasr`, GPL 3.0 o posterior).
- Preprocesado deterministico documentado (normalizacion de imagen con media 0,48145466/0,4578275/0,40821073 y desviacion 0,26862954/0,26130258/0,27577711; descripcion de piezas log-mel de 16x16 para CLAP2).
- No dispone de tool calling, modo de razonamiento ni generacion de texto libre: es exclusivamente un paquete de extraccion de caracteristicas.

## Casos de uso

- Busqueda visual en galeria del telefono: con `tinyclip-8m` (25 MB) o `tinyclip-40m` (87 MB) se indexan las fotos locales como vectores de 512 dimensiones y se consulta con texto en ingles ("dog on a beach"), todo en el dispositivo sin enviar imagenes a la nube.
- Etiquetado y clasificacion de imagenes offline: se comparan los embeddings de imagen de TinyCLIP frente a los embeddings de texto de un conjunto fijo de etiquetas y se elige la de mayor similitud coseno, util en apps de accesibilidad o notas fotograficas.
- Busqueda por sonido en bibliotecas de audio: `clap2-xxs` (30 MB) indexa fragmentos de hasta 10 segundos y permite consultas textuales como "A dog is barking."; para audios mayores se trocean y se promedian los embeddings.
- Deduplicacion de contenido multimedia en aplicaciones moviles: se calculan embeddings de imagen, texto o audio y se agrupan registros por umbral de similitud coseno, reduciendo almacenamiento en apps de notas o mensajeria.
- Clasificacion de texto multilingue ligera: `potion-multilingual` (130 MB) permite enrutar o etiquetar texto en 101 idiomas en servidor sin GPU, usando inferencia puramente aritmetica sobre la tabla int8.
- Deteccion de idioma y transcripcion en movil: `tinyasr` (GPL 3.0 o posterior) cubre 18 idiomas con deteccion automatica de idioma, adecuado para dictado y notas de voz locales; `peel-listen-1` sirve para transcripcion en ingles bajo licencia Apache 2.0.
- Filtrado de moda o recomendacion de contenido: embeddings conjuntos imagen-texto de TinyCLIP permiten recuperar productos visualmente similares a partir de descripciones en ingles en catologos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo publicado es la similitud coseno media entre cada fichero cuantizado a 8 bits y su modelo original en punto flotante, medida sobre muestras pequenas:

| Fichero | Modo | Similitud con el original |
|---|---|---|
| `tinyclip-40m` | imagen / texto | 0,993 / 0,996 |
| `tinyclip-8m` | imagen / texto | 0,999 / 1,000 |
| `clap2-xxs` | audio / texto | 1,000 / 1,000 |

## Requisitos de hardware

- VRAM no necesaria: los ficheros estan disenados para ejecucion en CPU en dispositivos Android mediante LiteRT; en escritorio solo requieren RAM suficiente para cargar el fichero, desde 8 MB (`potion-2m`) hasta 130 MB (`potion-multilingual`).
- GPU recomendadas: no disponibles ni exigidas; el paquete no documenta soporte de aceleracion por GPU dedicada, solo LiteRT en dispositivo.
- Cabe en cualquier telefono moderno: dimensiones de 8, 25, 30, 87 y 130 MB por modelo, dentro de los limites de memoria de aplicaciones Android habituales.
- Opciones de despliegue: LiteRT (`.tflite`) para TinyCLIP y CLAP2; lectura directa de tablas safetensors para los modelos Potion sin runtime neuronal. No se documenta integracion con vLLM, TGI, Ollama o llama.cpp por ser modelos de embedding.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Contexto / entrada | Licencia | Notas |
|---|---|---|---|---|---|---|
| PocketVec `tinyclip-40m` | Embedding imagen-texto (LiteRT, 8 bits) | 87 MB | Ingles | Entrada fija 224x224 y 77 tokens de texto | Segun original por carpeta (LICENSE.md) | Reempaquetado de TinyCLIP ViT-40M/Text-19M LAION400M |
| PocketVec `tinyclip-8m` | Embedding imagen-texto (LiteRT, 8 bits) | 25 MB | Ingles | Entrada fija 224x224 y 77 tokens de texto | Segun original por carpeta | Reempaquetado de TinyCLIP ViT-8M/Text-3M YFCC15M |
| PocketVec `clap2-xxs` | Embedding audio-texto (LiteRT, 8 bits) | 30 MB | Ingles | Fragmentos de 10 s y 256 tokens de texto | Segun original por carpeta | Reempaquetado de laion/clap2-xxs-audioxl-s1B |
| PocketVec `potion-multilingual` | Embedding de texto (tabla int8) | 130 MB | 101 idiomas | no disponible | Segun original por carpeta | Reempaquetado de potion-multilingual-128M; sin runtime |
| Modelos originales (TinyCLIP, CLAP2, Potion) en Hugging Face | Embeddings en punto flotante | Mayor que las versiones cuantizadas | Mismos idiomas | Igual que sus conversiones | Licencias MIT/Apache 2.0/GPL 3.0 segun proyecto | Alternativa de mayor fidelidad, sin conversion LiteRT |

## Limitaciones y advertencias

- Los embeddings de modelos distintos no son comparables entre si; no se pueden mezclar vectores de TinyCLIP, CLAP2 y Potion en un mismo espacio.
- Las entradas estan fijadas por la conversion: imagenes a 224x224 con normalizacion concreta y texto TinyCLIP truncado a 77 tokens, con tokens y relleno gestionados manualmente; CLAP2 limita cada fragmento a 10 segundos.
- CLAP2 y TinyCLIP solo entienden texto en ingles; para otros idiomas se debe usar `potion-multilingual`, que a su vez solo cubre texto.
- La cuantizacion a 8 bits introduce perdida de fidelidad, especialmente en `tinyclip-40m` (similitud 0,993 en imagen); los limites y sesgos de los modelos originales siguen aplicando.
- Las licencias son mixtas por carpeta: `tinyasr` se distribuye bajo GPL 3.0 o posterior, lo que restringe la integracion en productos propietarios cerrados; conviene revisar LICENSE.md antes de uso comercial.
- No se documentan sesgos, riesgos de alucinacion, cobertura idiomatica de los modelos de reconocimiento del habla ni resultados de evaluacion estandar.
- El repositorio es un reempaquetado de trabajos ajenos sin reentrenamiento ni garantias de mantenimiento por parte de los autores originales.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/esskayesss/pocketvec
- TinyCLIP ViT-40M-32-Text-19M LAION400M (original): https://huggingface.co/wkcn/TinyCLIP-ViT-40M-32-Text-19M-LAION400M
- TinyCLIP ViT-8M-16-Text-3M YFCC15M (original): https://huggingface.co/wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M
- clap2-xxs-audioxl-s1B (original): https://huggingface.co/laion/clap2-xxs-audioxl-s1B
- potion-multilingual-128M (original): https://huggingface.co/minishlab/potion-multilingual-128M
- potion-base-2M (original): https://huggingface.co/minishlab/potion-base-2M
- README de peel-listen-1: https://huggingface.co/esskayesss/pocketvec/blob/main/speech/peel-listen-1
- README de tinyasr: https://huggingface.co/esskayesss/pocketvec/blob/main/speech/tinyasr
- Licencias por carpeta (LICENSE.md): https://huggingface.co/esskayesss/pocketvec/blob/main/LICENSE.md
