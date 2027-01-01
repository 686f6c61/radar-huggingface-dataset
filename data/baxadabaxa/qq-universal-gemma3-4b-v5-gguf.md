# BaxaDaBaxa/qq-universal-gemma3-4b-v5-GGUF

## Resumen

Qaraqalpaq Universal AI v5 es un ajuste fino (fine-tune) del modelo multimodal Google Gemma 3 4B Instruct, publicado por el usuario BaxaDaBaxa en formato GGUF para su uso en dispositivos locales, especialmente a traves de la aplicacion movil PocketPal AI. El modelo esta especializado en karakalpako escrito en alfabeto latino con caracteres propios (á, ǵ, ı, ń, ó, ú) y en traduccion de uzbeko a karakalpako, ademas de conservar la capacidad de vision heredada del modelo base.

El ajuste se ha realizado sobre el contenido de 8 libros de texto oficiales en karakalpako (Quimica 8-11, Biologia 11, Literatura 11, Lengua Karakalpaka 11, Humanidades 10-11) y anade soporte para escritura informal de teclado (a', n', u' y ASCII) que se mapea a los caracteres especiales. Con 3.880 millones de parametros y cuantizacion Q4_K_M (~2,32 GiB) mas un proyector de vision F16 (~812 MiB), es un modelo pensado para ejecucion en consumer hardware.

Su relevancia radica en ser uno de los pocos modelos disponibles publicamente para karakalpako, una lengua turquica de unos 500.000 hablantes, con capacidades de vision y despliegue offline en movil. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de google/gemma-3-4b-it) |
| Parametros totales | 3.880.263.168 (3,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Gemma 3 4B soporta 128K, pero no consta en la info del repositorio) |
| Tipos de cuantizacion | GGUF; Q4_K_M (2,32 GiB) recomendado; proyector de vision F16 (812 MiB) |
| Idiomas soportados | kaa (karakalpako), uz (uzbeko) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer multimodal con 3.880.263.168 parametros y capacidad de procesar texto e imagen. Sobre esa base se ha aplicado un ajuste fino supervisado orientado a dominio, usando como corpus 8 libros de texto oficiales en karakalpako (Quimica 8-11, Biologia 11, Literatura 11, Lengua Karakalpaka 11 y Humanidades 10-11) y pares de traduccion uzbeko→karakalpako. No se detalla el numero exacto de tokens de entrenamiento, la composicion precisa del dataset ni si se emplearon tecnicas de RLHF o DPO.

Como innovacion practica destaca la normalizacion de entrada para teclados informales: el modelo acepta transliteraciones ASCII (a', n', u') y las asocia con los caracteres karakalpakos correctos (á, ń, ú), facilitando su uso desde teclados sin soporte de esa escritura. La cuantizacion Q4_K_M reduce el peso a 2,32 GiB manteniendo un proyector de vision F16 separado de 812 MiB.

## Capacidades

- Generacion de texto en karakalpako con ortografia latina especifica (á, ǵ, ı, ń, ó, ú).
- Traduccion de uzbeko a karakalpako.
- Razonamiento y respuesta a preguntas dentro de las materias cubiertas por los libros de texto: quimica, biologia, literatura, lengua karakalpaka y humanidades.
- Vision: el proyector mmproj permite interpretar imagenes (heredado de Gemma 3 multimodal).
- Escritura informal de teclado: acepta a'/n'/u' y ASCII y produce la salida con caracteres correctos.
- Conversacion multi-turno (el tag del repositorio indica "conversational" y "endpoints_compatible").
- Capacidades multilingues limitadas a kaa y uz (mas lo heredado del base Gemma 3, no garantizado en el ajuste).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso.

## Casos de uso

- Educacion secundaria en karakalpako: el modelo puede responder dudas de quimica, biologia o literatura basandose en los libros de texto usados en el entrenamiento, util como tutor offline en zonas con conectividad limitada.
- Traduccion uzbeko→karakalpako en interfaces administrativas o educativas: genera textos escolares o comunicaciones oficiales en karakalpako a partir de originales en uzbeko.
- Aplicacion movil offline con PocketPal AI: el formato GGUF Q4_K_M (2,32 GiB) y el proyector de vision F16 permiten ejecutar el modelo en un smartphone de gama alta sin conexion.
- Reconocimiento de texto en imagenes de libros: gracias al proyector de vision, puede leer paginas escaneadas de manuales karakalpakos y responder preguntas sobre ellas.
- Correccion ortografica en karakalpako: el modelo conoce los caracteres especiales y puede normalizar entradas informales (a'/n'/u') a la escritura canonica.
- Preservacion linguistica: generacion de contenido en karakalpako para comunidades con pocos recursos, contribuyendo a datasets y aplicaciones de bajo recurso.
- Chat conversacional local de bajo coste: despliegue en puntos de atencion sin internet, con temperature 0.15 y repeticion penalizada segun la configuracion recomendada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion Q4_K_M ocupa 2,32 GiB y el proyector de vision F16 otros 812 MiB, por lo que se requiere aproximadamente 3,5-4,5 GiB de memoria considerando el contexto KV.
- GPU recomendadas: cualquier GPU con 6 GiB o mas (RTX 3060, RTX 4060, RTX 4070); en movil, un smartphone de gama alta con 8 GiB de RAM via PocketPal AI.
- Cabe en consumer GPU: si, en GPUs de gama media con 6-8 GiB de VRAM.
- Opciones de despliegue: PocketPal AI (recomendado por el autor), llama.cpp, y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo Hugging Face.
- Latencia y throughput estimados: no disponible.
- Configuracion recomendada por el autor: temperature 0.15, top P 0.9, top K 40, repeat penalty 1.10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qq-universal-gemma3-4b-v5-GGUF | 3,88 B | no disponible | no disponible | HF (0 descargas) |
| google/gemma-3-4b-it | ~4 B | 128K (segun el base) | Gemma Terms | Amplia |
| Qwen2.5-3B-Instruct | ~3 B | 32K (segun el base) | Apache 2.0 | Amplia |

No hay datos de benchmarks para comparar; el modelo se diferencia del base Gemma 3 4B por el ajuste a karakalpako y uzbeko, y frente a alternativas generalistas como Qwen2.5-3B, por su especializacion linguistica y el proyector de vision incluido.

## Limitaciones y advertencias

- Licencia no declarada: el uso comercial no esta claramente permitido; habria que contactar al autor o revisar los terminos de Gemma 3 heredados.
- Riesgo de alucinacion tipico de modelos de 4 B, especialmente fuera de los libros de texto usados en el ajuste.
- Cobertura linguistica limitada: solo kaa y uz, y posiblemente deterioro de idiomas del base distintos al karakalpako.
- Corpus de entrenamiento pequeno (8 libros de texto), por lo que la calidad fuera de quimica, biologia, literatura, lengua y humanidades no esta garantizada.
- Contexto efectivo no documentado; el base Gemma 3 4B soporta 128K pero no se indica si el ajuste conserva esa ventana.
- Cero validacion externa: 0 descargas y 0 likes; no hay evaluaciones independientes ni benchmarks publicados.
- La etiqueta "pocketpal" indica optimizacion para movil, no para servidores de produccion; throughput en GPU dedicada no esta medido.
- El proyector de vision F16 requiere memoria adicional y no se detalla que calidad tiene en tareas de OCR fuera del dominio.
- Se recomienda temperature 0.15 elevada penalizacion de repeticion; resultados fuera de esa configuracion no estan caracterizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BaxaDaBaxa/qq-universal-gemma3-4b-v5-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.
