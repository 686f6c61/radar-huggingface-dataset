# BUT-FIT/metakat-monograph-biblio-qwen

## Resumen

MetaKat Monograph Biblio Qwen es un modelo de vision-lenguaje (VLM) especializado en la extraccion de metadatos bibliograficos a partir de imagenes de portadas, portadillas y paginas de pie de imprenta de libros impresos (monografias). Lo desarrolla el grupo BUT-FIT y se distribuye como un fine-tuning del modelo Qwen3.5-2B de Alibaba, concretamente sobre la distribucion de Unsloth. El modelo resuelve un problema muy concreto de digitalizacion bibliotecaria: convertir una pagina escaneada, junto con su texto OCR en formato ALTO, en un JSON estructurado y escaso que sigue un esquema inspirado en MARC/FRBR.

La relevancia del modelo es su especializacion extrema. Con solo 2.274 millones de parametros, se posiciona como una alternativa ligera y autoalojable frente a VLM generalistas mucho mas grandes para tareas de catalogacion automatica. El modelo esta entrenado para trabajar sin prompt de sistema, recibiendo una imagen reescalada con el metodo `line24` y el texto ALTO asociado, y devolviendo un JSON que ademas permite anclar (grounding) cada cadena extraida a la geometria de palabras del OCR.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors de 16 bits (export fusionado del checkpoint 750), un repositorio de 4,6 GB y soporte declarado para despliegue con vLLM. No se han publicado datos de benchmarks ni una lista explicita de idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), fine-tuning del base Qwen3.5-2B; arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | 2.274.069.824 (2,27 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor configurado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | no disponible (el repo contiene un export fusionado en 16 bits; no se listan variantes GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponible (el esquema de salida usa codigos ISO 639-2/B, pero no se declara cobertura linguistica del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning mediante LoRA del checkpoint Qwen3.5-2B de Alibaba (distribucion de Unsloth), que posteriormente se fusiono y exporto en 16 bits. La arquitectura subyacente es un transformer multimodal de tipo image-text-to-text, capaz de procesar conjuntamente una imagen de pagina y texto (el OCR ALTO) y generar una respuesta estructurada. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal es el diseno de la tarea: el modelo trabaja sin prompt de sistema, con una unica imagen por peticion (limitacion configurada en vLLM mediante `--limit-mm-per-prompt '{"image":1}'`) y el modo de razonamiento desactivado (`enable_thinking: false`). La salida es un JSON escaso en el que los campos opcionales se omiten por completo (sin `null`, `[]`, `{}`, `""` ni `false`), y las cadenas extraidas se pueden anclar a la geometria de palabras del ALTO para localizar cada valor en la pagina. El preprocesado de imagen usa un reescalado denominado `line24`, definido en el motor de referencia del proyecto MetaKat.

## Capacidades

- Extraccion de metadatos bibliograficos estructurados desde imagenes de paginas de titulo, portadillas, titulos de parte y portadas de serie.
- Generacion de JSON conforme a un esquema formal (incluido `schema.json`) con campos como `titleInfo`, `series`, `agents`, `publication`, `manufacture`, `distribution`, `language` y `pageKind`.
- Clasificacion del tipo de pagina bibliografica (`titlePage`, `halfTitle`, `partTitle`, `seriesTitle`, `other`).
- Normalizacion de codigos de idioma a ISO 639-2/B.
- Manejo de multiples roles de agente (autor, editor, traductor, ilustrador, fotografo, compositor, revisor, cuerpo editor, etc.) y tipos de nombre (personal, corporativo, congreso, familia).
- Extraccion de datos de publicacion, impresion y distribucion por separado, incluyendo frases de autopublicacion.
- Grounding de cadenas extraidas a la geometria de palabras del OCR ALTO.
- Procesamiento de una imagen por peticion junto con su texto OCR.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito (de hecho, se recomienda desactivar el thinking).

## Casos de uso

- Catalogacion automatica en bibliotecas: el modelo recibe la imagen de la portadilla y el OCR ALTO y devuelve los campos de titulo, autoria y publicacion listos para volcar en un registro MARC, reduciendo la transcripcion manual en fondos historicos.
- Digitalizacion masiva de fondos antiguos: integrado en un pipeline de escaneo, procesa pagina a pagina las portadas de una coleccion y genera un JSON por libro que despues se valida contra el esquema formal.
- Enriquecimiento de repositorios digitales: a partir de imagenes ya escaneadas, extrae series, ISSN y editores de serie para completar metadatos ausentes en catalogos existentes.
- Grounding y control de calidad: como el modelo ancla las cadenas a la geometria de palabras del ALTO, permite resaltar en la imagen original donde se encontro cada valor y auditar extracciones dudosas.
- Extraccion de datos de imprenta y distribucion: separa lugar, impresor y fecha de fabricacion de los datos del editor, algo habitual en libros antiguos donde ambos bloques aparecen mezclados.
- Clasificacion de paginas en lotes heterogeneos: usa el campo `pageKind` para decidir automaticamente si una imagen es portada, portadilla, titulo de parte u otra, y enrutar solo las relevantes al extractor completo.
- Despliegue autoalojado de bajo coste: con 2,27 mil millones de parametros y licencia Apache 2.0, puede servirse con vLLM en una unica GPU para instituciones que no pueden enviar imagenes a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el export en 16 bits ocupa aproximadamente 4,5 GB de pesos, por lo que se necesita un margen adicional para cache KV y procesamiento de imagen; una GPU con 8-12 GB de VRAM deberia ser suficiente para contexto de 8192 tokens, aunque no se confirma en la informacion disponible.
- GPU recomendadas: no se especifican en la model card; por tamano, cabria en RTX 4090, RTX 3090, A10, L4 o A100. El ejemplo oficial usa vLLM, que requiere GPU NVIDIA.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con al menos 8 GB de VRAM en 16 bits; no se confirma con datos oficiales.
- Opciones de despliegue: vLLM es el unico documentado oficialmente, con los parametros `--max-model-len 8192`, `--limit-mm-per-prompt '{"image":1}'` y `--default-chat-template-kwargs '{"enable_thinking":false}'`. No se mencionan llama.cpp, Ollama ni TGI, y no se ofrecen variantes cuantizadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparaciones publicadas en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas plausibles de la misma categoria (VLM pequenos para documentos), marcando como no disponible cualquier dato que no se conozca.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MetaKat Monograph Biblio Qwen | 2,27 B | 8192 | Extraccion de metadatos bibliograficos | Apache 2.0 | Hugging Face (transformers, vLLM) |
| Qwen3.5-2B (base) | 2 B aprox. | no disponible | VLM generalista | no disponible en la informacion | Hugging Face |
| Alternativas VLM pequenas para documentos | no disponible | no disponible | Extraccion documental | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: esta entrenado para paginas de monografias (portada, portadilla, titulo de parte, portada de serie); su comportamiento fuera de ese dominio no esta documentado.
- Trabaja con una sola imagen por peticion y sin prompt de sistema; el formato de entrada (reescalado `line24` y texto ALTO) es parte del contrato y desviarse de el puede degradar la salida.
- Requiere el texto OCR en formato ALTO para el grounding; sin esa capa, la localizacion de valores en la pagina no es posible.
- Riesgo de alucinacion en campos como fechas, nombres de autor o lugares cuando la imagen es de baja calidad o el OCR es ruidoso; el esquema escaso no incluye marcadores de confianza.
- No se declara cobertura linguistica; el uso de codigos ISO 639-2/B en la salida no garantiza buen rendimiento en todos los idiomas.
- El modo de razonamiento debe desactivarse segun la configuracion recomendada; activarlo puede alterar el formato de salida.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B y su distribucion de Unsloth deben verificarse por separado para cumplir sus terminos.
- No hay variantes cuantizadas publicadas ni datos de benchmarks, por lo que la evaluacion en produccion debe hacerse con un conjunto de validacion propio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/BUT-FIT/metakat-monograph-biblio-qwen
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B/tree/fffbc0d8711cf87df6d1f97938c5e50ef94aadc7
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen3.5-2B
- Motor de referencia MetaKat (VLM monograph biblio): https://github.com/DCGM/MetaKat/blob/main/metakat/biblio/engines/core/biblio_core_engine_vlm_monograph.py
- Esquema JSON de salida: https://huggingface.co/BUT-FIT/metakat-monograph-biblio-qwen/blob/main/schema.json
- Licencia: https://huggingface.co/BUT-FIT/metakat-monograph-biblio-qwen/blob/main/LICENSE
