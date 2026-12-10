# BUT-FIT/metakat-periodical-biblio-qwen

## Resumen

MetaKat Periodical Biblio Qwen es un modelo de vision-lenguaje (VLM) especializado en la extraccion de metadatos bibliograficos a partir de imagenes de portadas, cabeceras e imprentas de publicaciones periodicas (revistas, periodicos y actas de congresos). Lo desarrolla el grupo BUT-FIT y se distribuye como un fine-tuning LoRA fusionado sobre la base Qwen3.5-2B de Unsloth, con un total de 2.274.069.824 parametros. La tarea que resuelve es concreta y acotada: recibe una unica imagen de pagina escalada a `line24` junto con el texto OCR ALTO recortado al cuerpo de texto, sin prompt de sistema, y devuelve un JSON estructurado y disperso con los campos bibliograficos presentes.

Su relevancia actual radica en que aborda un cuello de botella clasico en la digitalizacion de fondos periodisticos historicos: la catalogacion manual de titulos, volumenes, numeros, suplementos, agentes responsables e imprentas. El modelo no solo extrae cadenas de texto, sino que las ancla (grounding) a la geometria de palabras del ALTO OCR para localizar cada valor en la pagina, lo que facilita la trazabilidad y la validacion humana. El esquema de salida sigue convenciones cercanas a MARC/Dublin Core, con codigos de idioma ISO 639-2/B y omision de campos opcionales ausentes.

Se trata de un modelo pequeno (2,27 mil millones de parametros) pensado para despliegue eficiente en produccion, con licencia Apache 2.0 y exportacion en safetensors de 16 bits. No se dispone de informacion publica sobre idiomas soportados ni sobre resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base Qwen3.5-2B; detalles de atencion no disponibles |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (segun el comando de servicio vLLM de la model card) |
| Tipos de cuantizacion | no disponible (exportacion standalone en 16 bits; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (merged 16-bit, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, una distribucion de Qwen3.5-2B publicada por Unsloth, y se obtiene mediante fine-tuning LoRA cuyos pesos se fusionan posteriormente en un unico export de 16 bits (checkpoint 450). La arquitectura subyacente es la de Qwen3.5-2B, un transformer multimodal de tipo image-text-to-text; la model card no detalla la composicion interna del encoder visual ni el mecanismo de atencion. El pipeline declarado es `image-text-to-text` y la libreria de inferencia es transformers.

El entrenamiento se orienta a una tarea de extraccion estructurada con grounding geometrico: el modelo aprende a generar un JSON disperso cuyos valores se corresponden con cadenas impresas en la pagina, y el sistema MetaKat los proyecta sobre la geometria de palabras del ALTO OCR. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO. La model card menciona que el fine-tuning modifica los pesos base y que la exportacion contiene el checkpoint fusionado, pero no aporta hiperparametros ni detalles del corpus.

## Capacidades

- Extraccion de metadatos bibliograficos estructurados desde imagenes de portadas, cubiertas, cabeceras e imprentas de publicaciones periodicas.
- Generacion de JSON disperso conforme a un esquema formal (incluido `schema.json`), con omision de campos opcionales ausentes en lugar de usar `null`, `[]`, `""` o `false` como relleno.
- Anclaje (grounding) de las cadenas extraidas a la geometria de palabras del ALTO OCR para localizar cada valor en la pagina.
- Procesamiento conjunto de imagen de pagina (escalada a `line24`) y texto OCR recortado al cuerpo de texto, sin prompt de sistema.
- Extraccion de titulos principales y paralelos, subtitulos, volumen, numero, suplemento, frecuencia, declaraciones de responsabilidad, agentes (con roles como autor, editor, organismo emisor, etc.), imprenta, distribucion y codigos de idioma ISO 639-2/B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el esquema admite codigos ISO 639-2/B, pero no se documentan idiomas de entrada o salida.
- Capacidades especiales (modo thinking, vision, audio): vision si (image-text-to-text); el servicio recomienda desactivar el modo thinking mediante `enable_thinking: false`; audio no disponible.

## Casos de uso

- Catalogacion masiva de fondos periodisticos digitalizados: el modelo procesa cada pagina de portada o cabecera y devuelve un JSON con titulo, volumen, numero y fecha, reduciendo el trabajo manual de catalogacion en bibliotecas y hemerotecas.
- Enriquecimiento de registros MARC en pipelines de digitalizacion: las cadenas extraidas y ancladas al ALTO OCR pueden mapearse a campos MARC o Dublin Core, con trazabilidad hacia la posicion exacta en la pagina para revision humana.
- Extraccion de agentes responsables (editores, organismos emisores, autores) en publicaciones institucionales: el modelo distingue roles y tipos de nombre (personal, corporativo, congreso, familia) y captura afiliaciones y tratamientos impresos.
- Identificacion de suplementos y numeros especiales: el campo `supplement` permite detectar paginas de suplemento sin numeracion propia (objeto vacio `{}`) o con numero y fecha, util para separar series dentro de una coleccion.
- Normalizacion de declaraciones de imprenta y distribucion: extrae lugar, editor, frase de autopublicacion y fecha tal como aparecen impresos, lo que facilita la desambiguacion de imprentas historicas.
- Deteccion de idioma de la publicacion: la salida incluye codigos ISO 639-2/B, lo que permite clasificar automaticamente publicaciones multilingues o con titulos paralelos.
- Control de calidad en proyectos de OCR: al comparar las cadenas extraidas con el texto ALTO y su geometria, el modelo sirve como verificador de la calidad de la transcripcion en zonas de cabecera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,27 mil millones de parametros en 16 bits, los pesos ocupan aproximadamente 4,5 GB; con overhead de activaciones y cache KV para contexto de 8192 tokens, se estima un consumo de 6-8 GB en FP16/BF16. En cuantizacion de 8 bits podria reducirse a unos 3-4 GB y en 4 bits a unos 2-3 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: para servicio en produccion con vLLM, una A100 o H100 permite alto throughput; una L40S o A10G es suficiente para cargas moderadas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 3070) en FP16; con cuantizacion adicional cabria en GPUs de 6 GB.
- Opciones de despliegue: vLLM (comando documentado en la model card con `--max-model-len 8192`, `--limit-mm-per-prompt '{"image":1}'` y `--default-chat-template-kwargs '{"enable_thinking":false}'`); al ser un export transformers en safetensors, tambien es compatible con TGI y con llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque no se publican.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUT-FIT/metakat-periodical-biblio-qwen | 2,27 B | 8192 tokens | Extraccion de metadatos bibliograficos de publicaciones periodicas con grounding ALTO | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | VLM generalista image-text-to-text | no disponible | Hugging Face |
| unsloth/Qwen3.5-2B | ~2 B | no disponible | Distribucion del base para fine-tuning | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia; no se conocen alternativas especializadas equivalentes en extraccion de metadatos bibliograficos periodisticos.

## Limitaciones y advertencias

- Modelo altamente especializado: su entrenamiento se limita a paginas de titulo, cubierta, cabecera e imprenta de publicaciones periodicas; no debe esperarse buen rendimiento en otros tipos de documentos.
- Requiere una entrada muy concreta: una unica imagen escalada a `line24` mas el texto ALTO OCR recortado al cuerpo de texto, sin prompt de sistema; desviarse de este formato puede degradar la salida.
- Riesgo de alucinacion en cadenas impresas: al generar texto libre para cada campo, puede producir valores que no aparecen literalmente en la pagina; el grounding ALTO mitiga pero no elimina este riesgo, por lo que se recomienda validacion.
- Idiomas soportados no documentados: aunque el esquema admite codigos ISO 639-2/B, no se especifica que idiomas de entrada maneja con fiabilidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precision, recall o exactitud en la extraccion, lo que dificulta evaluar su idoneidad en produccion sin pruebas propias.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B y la distribucion de Unsloth deben verificarse por si imponen condiciones adicionales.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay senales de validacion por parte de la comunidad.
- La fecha de creacion del repositorio (2026-12-10) es posterior a la de esta ficha; conviene verificar la vigencia y posibles actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/BUT-FIT/metakat-periodical-biblio-qwen
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B/tree/fffbc0d8711cf87df6d1f97938c5e50ef94aadc7
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.5-2B
- Motor MetaKat periodical biblio VLM: https://github.com/DCGM/MetaKat/blob/main/metakat/biblio/engines/core/biblio_core_engine_vlm_periodical.py
- Esquema JSON: https://huggingface.co/BUT-FIT/metakat-periodical-biblio-qwen/blob/main/schema.json
- Licencia: https://huggingface.co/BUT-FIT/metakat-periodical-biblio-qwen/blob/main/LICENSE
