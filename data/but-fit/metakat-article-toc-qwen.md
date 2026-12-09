# BUT-FIT/metakat-article-toc-qwen

## Resumen

MetaKat Article Table of Contents Qwen es un modelo de vision-lenguaje especializado en la extraccion de estructuras jerarquicas de indices (tablas de contenidos) a partir de imagenes escaneadas de paginas de sumario de publicaciones periodicas. Lo desarrolla el grupo BUT-FIT (Brno University of Technology, Faculty of Information Technology) como parte del motor de extraccion MetaKat, y se distribuye como un fine-tuning del modelo base Qwen3.5-2B de Alibaba, en su version no oficial publicada por Unsloth.

El modelo resuelve un problema muy concreto dentro de los pipelines de digitalizacion de patrimonio bibliografico: convertir una ventana de imagen de una pagina de indice, junto con su texto OCR en formato ALTO y el contexto de ventanas previas, en un JSON estructurado con entradas de nivel, tipo, titulos, autores, cifras de autor, obras resenadas y referencias de pagina. La salida se ancla despues sobre la geometria de palabras del ALTO, lo que permite conservar la trazabilidad entre el texto extraido y su posicion en la imagen original.

Con 2.274.069.824 parametros y un contexto de servicio configurado en 7168 tokens, es un modelo pequeno y desplegable en una sola GPU, pensado para ejecutarse en modo no-thinking y con una unica imagen por prompt. Su relevancia actual reside en que demuestra que un modelo de 2B puede asumir tareas de extraccion documental estructurada con esquema formal, sustituyendo heuristicas fragiles por un VLM afinado con LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (familia Qwen3.5), con torre de vision para image-text-to-text |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 7168 tokens (valor de servicio recomendado con `--max-model-len`) |
| Tipos de cuantizacion | no disponible (el repo contiene un export merged en 16 bits; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible en la model card; el esquema de salida admite codigos ISO 639-2/B para titulos (cze, eng, ger como ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (export merged de 16 bits, repo de 4,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only con capacidad multimodal de entrada imagen-texto. Sobre esos pesos se aplico un fine-tuning con LoRA cuyo checkpoint 700 fue fusionado (merged) en los pesos base para producir este export de 16 bits. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal no esta en la arquitectura sino en el diseno de la tarea: el modelo opera sobre ventanas de linea (`line24`) de paginas de indice, recibe la imagen recortada, el texto OCR ALTO correspondiente y el contexto de ventanas anteriores, y devuelve un JSON que cumple un esquema formal incluido en el repositorio (`schema.json`). El motor MetaKat se encarga del troceado en ventanas, el redimensionado, el formateo del prompt y el anclaje (grounding) de las cadenas extraidas sobre la geometria de palabras del ALTO. El modelo se sirve con `enable_thinking` desactivado, lo que indica que la familia base dispone de modo de razonamiento pero este fine-tuning no lo utiliza.

## Capacidades

- Extraccion de entradas de indice jerarquicas desde imagenes de paginas de sumario escaneadas, con niveles de profundidad (`level`) y distincion entre encabezados de agrupacion (`heading`) e items de articulo o resena (`item`).
- Lectura conjunta de imagen y texto OCR: combina la ventana de imagen con el texto ALTO para desambiguar titulos y nombres.
- Extraccion de metadatos de autoria: agentes personales y corporativos con rol (autor, compositor, editor, ilustrador, fotografo, traductor), frases de "y colaboradores" (`etal`) y cifras de autor separadas del nombre completo.
- Extraccion de obras resenadas en entradas de recension, con titulo, idioma y creadores de la obra reseñada.
- Normalizacion de referencias de pagina: cadenas impresas tal cual y numeros o rangos `{start, end}` parseados.
- Etiquetado de idioma de los titulos mediante codigos ISO 639-2/B.
- Salida estructurada conforme a un JSON Schema formal, con omision de campos opcionales ausentes.
- Procesamiento con contexto de ventana previa, lo que permite mantener coherencia entre fragmentos consecutivos de una misma pagina de indice.
- No se documentan capacidades de tool calling, uso como agente, audio ni otras modalidades mas alla de imagen y texto.

## Casos de uso

- Digitalizacion de revistas y publicaciones periodicas historicas: el modelo convierte las paginas de sumario escaneadas en registros estructurados listos para cargar en un catalogo bibliografico, sustituyendo el parseo manual de cientos de indices por un pipeline automatizado.
- Enriquecimiento de repositorios digitales con metadatos de articulos: a partir de cada entrada del indice se pueden generar registros de articulo con titulo, autores, idioma y paginas, que alimentan buscadores y APIs de descubrimiento.
- Extraccion de resenas bibliograficas: las entradas de recension incluyen las obras resenadas con sus creadores, lo que permite construir indices de recensiones y enlazar obras reseñadas con sus registros de autoridad.
- Alineacion texto-imagen para visores de documentos: el anclaje de las cadenas extraidas sobre la geometria ALTO permite resaltar en la imagen original cada titulo y autor detectado, mejorando la experiencia de consulta en visores de patrimonio digital.
- Control de calidad de OCR en proyectos de digitalizacion masiva: comparar el texto estructurado devuelto por el modelo con el ALTO de origen ayuda a detectar lineas mal reconocidas en las paginas de indice.
- Procesamiento por lotes en infraestructura modesta: al ser un modelo de 2B con contexto de 7168 tokens, puede servirse con vLLM en una unica GPU y procesar grandes volumenes de ventanas de indice de forma economica.
- Construccion de datasets de entrenamiento para modelos documentales: las salidas estructuradas y ancladas sirven como etiquetas de alta calidad para entrenar o evaluar otros extractores de indices.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el export es de 16 bits con 2.274.069.824 parametros, lo que supone aproximadamente 4,5 GB solo en pesos; con cache KV y overhead de vLLM conviene prever del orden de 8 GB o mas, aunque no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para el export de 16 bits; una A100 o H100 ofrece margen amplio para lotes mayores, aunque el modelo esta sobredimensionado para ellas.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090; en tarjetas de 8 GB puede requerir ajustes de longitud de contexto o cuantizacion no documentada.
- Opciones de despliegue: el autor documenta vLLM con `--max-model-len 7168`, `--limit-mm-per-prompt '{"image":1}'` y `--default-chat-template-kwargs '{"enable_thinking":false}'`. No se documentan instrucciones para llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados estas opciones no estan disponibles de forma directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUT-FIT/metakat-article-toc-qwen | 2,27B | 7168 tokens (servicio) | imagen + texto | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (aproximado) | no disponible | imagen + texto | no disponible en la informacion | Hugging Face |
| unsloth/Qwen3.5-2B (base del fine-tuning) | 2B (aproximado) | no disponible | imagen + texto | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos especializados en extraccion de indices de publicaciones periodicas en la informacion proporcionada, por lo que la comparacion se limita a los modelos base de la misma familia.

## Limitaciones y advertencias

- Modelo altamente especializado: su entrenamiento esta orientado a ventanas de paginas de indice de publicaciones periodicas; fuera de ese dominio su comportamiento no esta documentado.
- Dependencia del OCR: la entrada requiere texto ALTO correcto; errores sistematicos del OCR pueden propagarse a la salida estructurada.
- Dependencia del motor MetaKat: el troceado en ventanas, el redimensionado `line24`, el formato de prompt y el anclaje sobre ALTO los implementa el motor externo, no el modelo; usarlo fuera de ese pipeline requiere replicar esas convenciones.
- Ventana de contexto limitada: 7168 tokens de servicio y una unica imagen por prompt; documentos con paginas de indice muy densas requieren el esquema de ventanas del motor.
- Riesgo de alucinacion: como todo modelo generativo, puede producir titulos, nombres o referencias de pagina que no aparecen en la imagen; el anclaje sobre ALTO mitiga pero no elimina este riesgo, por lo que se recomienda validacion posterior.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo hereda los sesgos del corpus de entrenamiento y del modelo base Qwen3.5-2B.
- Idiomas: no se declara una lista de idiomas soportados; los ejemplos del esquema sugieren checo, ingles y aleman, pero no hay garantias documentadas para otras lenguas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B y de la distribucion de Unsloth, ya que la model card no las detalla.
- Madurez: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y no se han publicado benchmarks; tratarlo como un componente experimental en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/metakat-article-toc-qwen
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B/tree/fffbc0d8711cf87df6d1f97938c5e50ef94aadc7
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Motor MetaKat (extraccion de indices por ventanas): https://github.com/DCGM/MetaKat/blob/12100d8/metakat/toc/engines/core/toc_extraction/engine_vlm_windowed.py
- Esquema JSON de salida: https://huggingface.co/BUT-FIT/metakat-article-toc-qwen/blob/main/schema.json
- Licencia Apache 2.0: https://huggingface.co/BUT-FIT/metakat-article-toc-qwen/blob/main/LICENSE
