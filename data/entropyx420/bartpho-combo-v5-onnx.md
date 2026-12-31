# entropyx420/bartpho-combo-v5-onnx

## Resumen

BARTpho `combo_v5` ONNX (v2) es una exportación a formato ONNX de un modelo seq2seq encoder-decoder derivado de `bmd1905/vietnamese-correction-v2` (familia BARTpho, el BART preentrenado para vietnamita de VinAI), afinada mediante LoRA v5 sobre el conjunto `combo_v5` y el dataset `clean_e4`. Su tarea es la normalización de oraciones en vietnamita: corrección de argot, erratas y restauración de diacentos ausentes.

El modelo lo publica el usuario `entropyx420` en Hugging Face con 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 3,3 GB, repartidos entre tres variantes de precisión (INT8, FP16 y FP32) de los grafos de encoder y decoder. La relevancia práctica radica en que ofrece pesos ONNX cuantizados listos para ejecución en CPU vía WASM y en navegador con WebGPU, lo que permite desplegar normalización de vietnamita en entornos sin GPU dedicada.

No se dispone de información sobre el pipeline declarado, la licencia, el número de parámetros ni la longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (familia BARTpho) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (q8), FP16, FP32 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`encoder_q8.onnx`, `decoder_q8.onnx`, `encoder_fp16.onnx`, `decoder_fp16.onnx`, `encoder_fp32.onnx`, `decoder_fp32.onnx`) |

## Arquitectura y entrenamiento

La model card indica que se trata de pesos ONNX de encoder y decoder construidos sobre `bmd1905/vietnamese-correction-v2`, un modelo de corrección de vietnamita de la familia BARTpho. El ajuste se realizó con LoRA v5 (`combo_v5`) y el dataset `clean_e4`. La arquitectura subyacente es, por tanto, un transformer encoder-decoder de tipo BART adaptado al vietnamita, orientado a generación condicionada de texto (secuencia de entrada corrupta o informal, secuencia de salida normalizada).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es operativa más que algorítmica: la exportación a ONNX en tres precisiones (INT8 de ~482 MB para CPU WASM y móvil, FP16 de ~956 MB para WebGPU y FP32 de ~1,91 GB como respaldo de WebGPU), lo que facilita el despliegue en entornos de inferencia ligeros.

## Capacidades

- Normalización de texto en vietnamita: corrección de argot, erratas y restauración de diacentos ausentes.
- Generación seq2seq condicionada: transforma una oración de entrada en una versión normalizada.
- Ejecución en ONNX Runtime en CPU mediante WASM (variante INT8) y en navegador con WebGPU (variantes FP16 y FP32).
- Soporte multilingüe: únicamente vietnamita.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Preprocesado de reseñas y comentarios de usuarios: el modelo normaliza texto informal con argot y erratas antes de alimentar un clasificador de sentimiento o un buscador, mejorando la coincidencia léxica.
- Limpieza de corpus para entrenamiento: se usa como paso previo para restaurar diacentos en conjuntos de datos vietnamitas recopilados de redes sociales, donde los usuarios escriben sin marcas tonales.
- Moderación de contenido en tiempo real en el navegador: la variante INT8 (~482 MB) puede ejecutarse con ONNX Runtime Web en WASM sin GPU, integrándose en un cliente web para normalizar mensajes antes de aplicar reglas de filtrado.
- Normalización de consultas en buscadores y chatbots: convierte preguntas coloquiales o con erratas en formas canónicas que aumentan la tasa de acierto del retrieval.
- Procesado de formularios y transcripciones de voz: corrige y restaura diacentos en texto introducido por usuarios o generado por ASR, reduciendo errores en etapas posteriores de extracción de entidades.
- Despliegue en aplicaciones móviles offline: el grafo ONNX INT8 es compatible con runtimes móviles (ONNX Runtime Mobile), permitiendo normalización local sin conexión en aplicaciones de teclado o mensajería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada según variante: INT8 ~482 MB, FP16 ~956 MB, FP32 ~1,91 GB (tamaños de repo indicados en la model card; el pico de memoria de inferencia añade el coste del estado del decoder, no cuantificado).
- GPU recomendadas: no se especifican; ninguna GPU dedicada es necesaria para la variante INT8.
- Cabida en GPU de consumo: las tres variantes caben con holgura en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 en adelante), aunque el diseño apunta a ejecución en CPU y navegador.
- Opciones de despliegue: ONNX Runtime (CPU WASM, móvil, WebGPU); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| entropyx420/bartpho-combo-v5-onnx | no disponible | no disponible | vi | no disponible | ONNX (INT8/FP16/FP32) |
| bmd1905/vietnamese-correction-v2 | no disponible en la informacion | no disponible | vi | no disponible | no disponible |
| BARTpho (VinAI) | no disponible en la informacion | no disponible | vi | no disponible | no disponible |

No se han encontrado datos suficientes para una comparativa cuantitativa de rendimiento; la comparación se limita a la relación de derivación declarada en la model card.

## Limitaciones y advertencias

- Ámbito restringido a vietnamita; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinación en la reescritura: al ser un modelo generativo seq2seq, puede alterar el contenido semántico de oraciones poco comunes o muy degradadas.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento (`combo_v5`, `clean_e4`), lo que impide evaluar su cobertura.
- Licencia no indicada en la información disponible: el uso comercial no puede considerarse autorizado sin verificación adicional en el repositorio.
- El repositorio presenta 0 descargas y 0 likes, sin validación comunitaria conocida; conviene evaluar su calidad con casos propios antes de producción.
- No se documenta el pipeline ni la longitud máxima de entrada, por lo que el comportamiento con secuencias largas es desconocido.
- El tamaño total del repositorio (3,3 GB) puede resultar excesivo si solo se necesita una variante; conviene descargar únicamente los ficheros ONNX pertinentes.

## Enlaces

- Hugging Face: https://huggingface.co/entropyx420/bartpho-combo-v5-onnx
- Modelo base citado: https://huggingface.co/bmd1905/vietnamese-correction-v2
