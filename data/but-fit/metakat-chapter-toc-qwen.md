# BUT-FIT/metakat-chapter-toc-qwen

## Resumen

MetaKat Chapter Table of Contents Qwen es un modelo de visión-lenguaje especializado en la extracción de índices jerárquicos a partir de páginas de tabla de contenidos (TOC) de libros escaneados. Lo desarrolla el grupo BUT-FIT y se distribuye como un ajuste fino (fine-tuning) del modelo base Qwen3.5-2B, en concreto de la distribución publicada por unsloth. El modelo resuelve un problema muy concreto dentro de los pipelines de digitalización de patrimonio bibliográfico: convertir una imagen de una ventana de TOC, junto con su texto OCR en formato ALTO y el contexto de ventanas previas, en un JSON estructurado y jerárquico.

La relevancia del modelo es doble. Por un lado, es un ejemplo de especialización extrema sobre un modelo pequeño (2.274.069.824 parámetros), lo que permite desplegarlo con requisitos de hardware modestos. Por otro, integra una tarea de "grounding": las cadenas extraídas se anclan de vuelta a la geometría de las palabras del ALTO, de modo que cada entrada del índice se puede localizar en la página original. Esto lo hace útil en flujos de digitalización que necesitan no solo texto, sino también coordenadas.

La arquitectura subyacente es la de Qwen3.5-2B (transformer multimodal con entrada de imagen y texto), ajustada mediante LoRA y fusionada en un export de 16 bits. El modelo se sirve con vLLM y se ha diseñado para un contexto de hasta 7168 tokens y una sola imagen por prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-2B |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 7168 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | no disponible (el repo contiene un export merged de 16 bits) |
| Idiomas soportados | no disponible (la model card no los enumera; el esquema admite códigos ISO 639-2/B como `cze`, `ger`, `eng`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer multimodal que acepta imagen y texto como entrada. Sobre esa base se aplicó un ajuste fino con LoRA, cuyos pesos se fusionaron posteriormente en un export único de 16 bits incluido en este repositorio (checkpoint 850). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable no está en la arquitectura, sino en el diseño de la tarea: el modelo consume una ventana de imagen TOC recortada (`line24`), su texto OCR en ALTO y el contexto de ventanas anteriores, y devuelve un JSON jerárquico con entradas, niveles, tipos (heading/item), referencias de página y títulos. Además, el sistema MetaKat ancla las cadenas extraídas a la geometría de palabras del ALTO para localizar cada entrada en la página. El prompt y el ventaneo se gestionan en el motor `engine_vlm_windowed.py` del repositorio MetaKat.

## Capacidades

- Extracción de entradas de tabla de contenidos jerárquicas a partir de imágenes de páginas escaneadas.
- Salida estructurada en JSON conforme a un esquema formal (`schema.json`), con campos opcionales omitidos cuando no aplican.
- Clasificación de entradas como `heading` (agrupación) o `item` (capítulo/sección).
- Asignación de nivel jerárquico (entero ≥ 1) y de índice de página dentro de la vista (`tocPage`).
- Normalización de números de parte (`partNumber`) y conservación de la designación impresa (`designation`).
- Extracción de títulos con lecturas múltiples (`titleInfo`), incluyendo código de idioma ISO 639-2/B y descripción.
- Parseo de referencias de página (`pageReference`) y de rangos de páginas (`pages`).
- Grounding de las cadenas extraídas sobre la geometría de palabras del ALTO (a través del motor MetaKat).
- Uso conversacional y compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking; el ejemplo de despliegue desactiva el modo thinking (`enable_thinking: false`).

## Casos de uso

- Digitalización de fondos bibliográficos antiguos: el modelo procesa ventanas de TOC de libros escaneados y devuelve un índice estructurado, lo que permite generar metadatos de navegación sin transcripción manual.
- Generación de metadatos para bibliotecas digitales: a partir del JSON de salida se pueden poblar catálogos con capítulos, secciones y referencias de página, reduciendo el trabajo de catalogación.
- Anclaje de entradas a la página original: gracias al grounding sobre ALTO, cada entrada del índice se puede resaltar o enlazar a su posición en la imagen, útil en visores de documentos.
- Procesamiento por ventanas de páginas largas: el diseño de ventana con contexto previo permite recorrer TOC de varias páginas manteniendo coherencia jerárquica entre ventanas.
- Extracción multilingüe de índices: el esquema admite códigos de idioma y designaciones impresas variables (`Kapitola I.`, `§. 1.`), lo que encaja con fondos de distintas tradiciones tipográficas.
- Integración en pipelines de OCR existentes: al consumir texto ALTO, se puede encadenar tras motores OCR y antes de bases de datos documentales, sirviendo como capa de estructuración.
- Despliegue en infraestructura modesta: con 2.274.069.824 parámetros y servicio vía vLLM, es viable en entornos con una sola GPU para procesamiento por lotes de páginas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.274.069.824 parámetros en 16 bits, el peso de los pesos ronda los 4,5 GB, por lo que se necesita margen adicional para caché KV y procesamiento de imagen.
- GPU recomendadas: no especificadas en la información disponible; el despliegue documentado usa vLLM, que requiere GPU compatible con CUDA.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; por tamaño de pesos es plausible en GPUs de consumo con suficiente VRAM, pero no se aporta una lista concreta.
- Opciones de despliegue: vLLM (comando documentado con `--max-model-len 7168`, `--limit-mm-per-prompt '{"image":1}'` y `--default-chat-template-kwargs '{"enable_thinking":false}'`). No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el propio modelo se basa en Qwen3.5-2B (distribución de unsloth), pero no se aportan datos de rendimiento que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MetaKat Chapter TOC Qwen | 2.274.069.824 | 7168 tokens (config. vLLM) | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento está acotado a la extracción de TOC de libros escaneados; no es un modelo de propósito general.
- Dependencia del pipeline MetaKat: el ventaneo, el redimensionado `line24`, el formato de prompt y el grounding ALTO se implementan fuera del modelo, por lo que un uso aislado puede degradar los resultados.
- Riesgo de alucinación en la extracción de cadenas y referencias de página; conviene validar la salida contra el OCR y la geometría ALTO.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no enumerados; el esquema admite códigos ISO 639-2/B, pero no se garantiza cobertura lingüística.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y tener en cuenta que los pesos base provienen de Qwen3.5-2B.
- El modo thinking aparece desactivado en el ejemplo de despliegue; no se documenta su comportamiento si se activa.
- Contexto limitado a 7168 tokens y una sola imagen por prompt, lo que condiciona el tamaño de las ventanas procesadas.
- Sin datos de benchmarks ni de latencia, la evaluación en producción requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/metakat-chapter-toc-qwen
- Modelo base (unsloth/Qwen3.5-2B): https://huggingface.co/unsloth/Qwen3.5-2B/tree/fffbc0d8711cf87df6d1f97938c5e50ef94aadc7
- Qwen3.5-2B (original): https://huggingface.co/Qwen/Qwen3.5-2B
- Motor MetaKat windowed TOC extraction: https://github.com/DCGM/MetaKat/blob/12100d8/metakat/toc/engines/core/toc_extraction/engine_vlm_windowed.py
- Esquema JSON de salida: https://huggingface.co/BUT-FIT/metakat-chapter-toc-qwen/blob/main/schema.json
- Licencia Apache 2.0: https://huggingface.co/BUT-FIT/metakat-chapter-toc-qwen/blob/main/LICENSE
