# lihpro/gemma-4-E4B

## Resumen

Gemma 4 E4B es una variante de la familia Gemma 4 desarrollada por Google DeepMind, publicada en el repositorio de Hugging Face bajo el identificador `lihpro/gemma-4-E4B`. Se trata de un modelo multimodal de tipo any-to-any (entrada de texto, imagen y audio, salida de texto) con un tamaño efectivo de 4.500 millones de parametros y 8.000 millones de parametros totales contando las tablas de embeddings (7.996.156.490 segun los metadatos del Hub).

El modelo emplea una arquitectura transformer decoder-only con atencion hibrida (sliding window local de 512 tokens intercalada con atencion global) y Per-Layer Embeddings (PLE) para maximizar la eficiencia en dispositivos. Incorpora codificadores dedicados de vision (aproximadamente 150 millones de parametros) y de audio (aproximadamente 300 millones de parametros), y soporta una ventana de contexto de 128.000 tokens.

Su relevancia radica en que ofrece capacidades multimodales y de razonamiento en un tamano pensado para ejecucion local en portatiles y dispositivos moviles, con soporte de 140 idiomas, modos de razonamiento configurables y llamada a funciones nativa. El repositorio se ha publicado el 26 de diciembre de 2026 y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida (sliding window 512 tokens + atencion global) y Per-Layer Embeddings (PLE) |
| Parametros totales | 8.000 millones con embeddings (4.500 millones efectivos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 16,0 GB) |

Datos adicionales de la tabla de la model card: 42 capas, vocabulario de 262.000 tokens, codificador de vision de aproximadamente 150 millones de parametros y codificador de audio de aproximadamente 300 millones de parametros.

## Arquitectura y entrenamiento

Gemma 4 E4B es un modelo denso de 42 capas con un mecanismo de atencion hibrida que intercala capas de sliding window attention de 512 tokens con capas de atencion global completa, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para reducir la memoria en contextos largos. El vocabulario alcanza los 262.000 tokens.

La nomenclatura "E" significa parametros efectivos: el modelo incorpora Per-Layer Embeddings (PLE), que otorgan a cada capa decodificadora una tabla de embeddings propia por token. Estas tablas son grandes pero solo se usan para consultas rapida, de modo que el recuento efectivo (4.500 millones) es mucho menor que el total con embeddings (8.000 millones). Para procesar multimodalidad de forma nativa se anaden un codificador de vision (~150 millones de parametros) y un codificador de audio (~300 millones de parametros), ambos dedicados.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los modelos de la familia se publican en variantes preentrenada e instruction-tuned, pero la model card no especifica cual corresponde a esta ficha ni los detalles del post-entrenamiento.

## Capacidades

- Generacion de texto, razonamiento y codigo con modos de razonamiento configurables ("thinking modes").
- Entrada multimodal: texto, imagen con soporte de relacion de aspecto y resolucion variable, y audio de forma nativa en las variantes E2B, E4B y 12B.
- Salida exclusivamente textual (pipeline any-to-any con generacion de texto).
- Llamada a funciones y soporte nativo para agentes y flujos multi-paso.
- Soporte nativo del rol `system` en el prompt, lo que permite conversaciones estructuradas y mas controlables.
- Multilingue en mas de 140 idiomas.
- Capacidad de ejecucion en dispositivos locales (portatiles y moviles) por su diseno on-device.

## Casos de uso

- Asistentes de accesibilidad en dispositivos moviles: el modelo puede transcribir y comprender audio de forma nativa (codificador de audio de ~300 millones de parametros) y responder en texto en mas de 140 idiomas, lo que permite construir aplicaciones de lectura de pantalla, subtitulado o dictado sin depender de la nube.
- Analisis de documentos con imagenes en un portatil: el soporte de imagen a resolucion variable y una ventana de 128.000 tokens permiten ingerir capturas, formularios o paginas escaneadas junto con texto para extraer informacion estructurada.
- Agentes autonomos con llamada a funciones: el soporte nativo de function calling y del rol `system` facilita la orquestacion de herramientas (APIs, consultas a bases de datos) en flujos multi-paso en entornos de escritorio.
- Generacion de codigo asistida integrada en el IDE: con 42 capas y un vocabulario de 262.000 tokens el modelo puede completar y explicar codigo localmente, sirviendo de alternativa privada a servicios en la nube para equipos con requisitos de confidencialidad.
- Razonamiento con modo de pensamiento configurable para tareas de matematicas y analisis: el modo "thinking" permite activar cadenas de razonamiento mas largas en tareas complejas y desactivarlas para reducir latencia en tareas sencillas.
- Procesamiento de audio en dispositivos sin conectividad: al incluir codificador de audio nativo y un tamano efectivo de 4.500 millones de parametros, es viable desplegar clasificacion de voz, deteccion de palabras clave o resumen de reuniones en entornos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en pesos nativos: el repo ocupa 16,0 GB, lo que implica como minimo entre 16 y 18 GB de VRAM para cargar el modelo completo en precision de publicacion (con embeddings y codificadores incluidos).
- Con cuantizacion a 8 bits el modelo podria situarse en torno a 8–10 GB, y a 4 bits en torno a 4–6 GB, aunque la model card no ofrece guias de cuantizacion especificas; estas cifras son estimaciones, no datos verificados.
- GPU recomendadas para ejecucion completa: tarjetas con 16 GB o mas (por ejemplo, RTX 4080/4090 en el segmento consumer; A10, L4 o A100 en el segmento servidor).
- Cabe en GPU consumer de gama alta (RTX 4090 y similares) en precision nativa; con cuantizacion podria ejecutarse en tarjetas de 8–12 GB.
- El modelo esta disenado para ejecucion on-device en portatiles y moviles, segun la model card.
- Opciones de despliegue: la libreria declarada es `transformers`; el repositorio es `endpoints_compatible` en el Hub. No se indica soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B (esta ficha) | 4,5B efectivos / 8B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face (lihpro/gemma-4-E4B) |
| Gemma 4 E2B | 2,3B efectivos / 5,1B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 | Familia Gemma 4 en Hugging Face |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Familia Gemma 4 en Hugging Face |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | Familia Gemma 4 en Hugging Face |

Los modelos comparables identificados pertenecen todos a la misma familia Gemma 4; no se dispone en la informacion proporcionada de datos de benchmarks ni de otros modelos de terceros para comparar rendimiento.

## Limitaciones y advertencias

- El repositorio es una copia alojada por un usuario (`lihpro`) y no la publicacion oficial en la cuenta de Google; la descarga y el "like" son cero, por lo que la procedencia y reproducibilidad de los pesos no estan verificadas mas alla de los metadatos mostrados.
- Existe una contradiccion en la licencia: los metadatos del Hub y la cabecera de la model card indican Apache 2.0, mientras que el enlace de la model card apunta a la licencia propia de Gemma 4 (`gemma_4_license`). Conviene revisar las condiciones reales antes de un uso comercial.
- Los datos de benchmarks no estan disponibles, por lo que no se puede verificar la calidad frente a otros modelos de tamano similar.
- No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion aplicadas, lo que limita la evaluacion de sesgos y riesgos.
- Como todo modelo generativo, existe riesgo de alucinacion, especialmente en tareas de razonamiento o extraccion de datos sin verificacion posterior.
- La salida es exclusivamente texto; no genera imagenes ni audio pese a aceptar esas entradas.
- La ventana de contexto de 128.000 tokens es menor que la de los modelos 12B y 31B de la misma familia (256.000).
- La cuantizacion permitida, el soporte en motores de inferencia como vLLM o llama.cpp y las cifras de latencia no estan documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lihpro/gemma-4-E4B
- Coleccion oficial de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind sobre Gemma: https://deepmind.google/models/gemma/
- Banner del modelo: https://ai.google.dev/gemma/images/gemma4_banner.png
