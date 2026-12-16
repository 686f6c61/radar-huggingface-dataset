# GCSA-AiLab/Inkling-2-Mini-Uncensored

## Resumen

Inkling-2-Mini-Uncensored es un derivado comunitario de Inkling 2 Mini, un modelo multimodal de tipo mezcla de expertos (MoE) desarrollado originalmente por Thinking Machines. GCSA-AiLab publica este checkpoint con pesos Safetensors fusionados, pensado para cargarse en compilaciones de vLLM compatibles con la arquitectura Inkling. El modelo procesa entradas de imagen y texto y genera texto, siguiendo el pipeline `image-text-to-text`.

La relevancia de esta variante reside en su etiqueta "abliterix" (una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo) y en su empaquetado en 8 bits con modelopt, que reduce el peso del repositorio a 20,2 GB frente al checkpoint original. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, aunque el modelo base remite a una politica de uso aceptable propia.

El repositorio tiene un alcance muy limitado (55 descargas y 0 likes en el momento de la consulta) y su model card no documenta parametros, contexto ni datos de entrenamiento, por lo que buena parte de las especificaciones tecnicas debe marcarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, familia Inkling 2 (`inkling2_loop`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (modelopt); pesos Safetensors fusionados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 20,2 GB |
| Modalidades de entrada | Imagen y texto |
| Modalidad de salida | Texto |
| Modelo base | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia Inkling 2 (`inkling2_loop`) y emplea una arquitectura de mezcla de expertos (MoE) con capacidad multimodal para recibir imagenes y texto. El checkpoint publicado es una fusion de pesos Safetensors (merged Safetensors checkpoint) cuantizada en 8 bits mediante modelopt, orientada a su carga en una compilacion de vLLM compatible con la arquitectura Inkling.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. La variante "Uncensored" se asocia a la etiqueta `abliterix`, que sugiere la aplicacion de tecnicas de ablacion de direcciones de rechazo sobre el modelo base, pero no se detalla el procedimiento ni su alcance.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (pipeline `image-text-to-text`).
- Comprension multimodal: descripcion de imagenes, respuesta a preguntas sobre contenido visual y razonamiento combinado imagen-texto.
- Conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Reduccion de rechazos mediante la modificacion "abliterix" (comportamiento menos restrictivo que el modelo base).
- No se documenta soporte explicito de tool calling, function calling, agentes, modo de razonamiento o audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Descripcion y etiquetado de imagenes a escala: el modelo acepta imagenes y texto, por lo que puede generar descripciones o metadatos para catalogos de productos, archivos fotograficos o bases de datos visuales.
- Asistentes conversacionales con entrada visual: integrado en un chatbot que recibe capturas de pantalla o fotos del usuario y responde en varios turnos.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos escaneados combinando la imagen con instrucciones textuales.
- Generacion de texto con menos restricciones de rechazo: escenarios de investigacion o redaccion creativa donde el comportamiento "abliterix" reduce las negativas del modelo base, siempre dentro de la politica de uso aceptable.
- Prototipado de pipelines multimodales en vLLM: al ser un checkpoint fusionado y cuantizado en 8 bits, sirve para validar despliegues de la arquitectura Inkling en entornos de inferencia compatibles.
- Evaluacion comparativa de derivados comunitarios: util para estudiar el efecto de la cuantizacion 8 bits y de la ablacion sobre el rendimiento respecto al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 20,2 GB en pesos Safetensors cuantizados en 8 bits; la VRAM necesaria para inferencia sera del orden del tamano de los pesos mas la memoria de activaciones y cache KV, pero no se dispone de cifras oficiales.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- No se confirma si el modelo cabe en GPU de consumo; el tamano de 20,2 GB sugiere que requeriria GPU con al menos 24 GB de VRAM para la carga completa en 8 bits, aunque es una estimacion no verificada.
- Opciones de despliegue: vLLM (compilacion compatible con la arquitectura Inkling, segun la model card) y transformers (libreria declarada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (este) | no disponible (MoE) | no disponible | Imagen + texto | Apache 2.0 | Hugging Face, 55 descargas |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | no disponible | Imagen + texto | no disponible en la informacion | Hugging Face |
| Otras alternativas multimodales MoE | no disponible | no disponible | Imagen + texto | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta parametros, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en produccion.
- El comportamiento "uncensored" o "abliterix" implica un filtrado reducido de contenido; debe revisarse su conformidad con la politica de uso aceptable de Thinking Machines y con la legislacion aplicable antes de desplegarlo.
- Riesgo de alucinacion no cuantificado; al ser un derivado comunitario sin benchmarks publicados, no hay evidencia de su rendimiento real.
- La cuantizacion en 8 bits puede degradar la calidad respecto al modelo base en tareas sensibles.
- El alcance del repositorio (55 descargas, 0 likes) indica una validacion comunitaria muy limitada.
- Aunque la licencia es Apache 2.0, el modelo base remite a una politica de uso aceptable adicional que conviene revisar.
- No se documenta soporte multilingue ni de tool calling, por lo que no deben asumirse estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/tree/main
- README en ingles: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/README.en.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/README.zh-CN.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/README.zh-Hant.md
- Guia en japones: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/ja.md
- Guia en coreano: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/ko.md
- Guia en frances: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/fr.md
- Guia en portugues: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/pt.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
