# mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-GGUF

## Resumen

`gemma-4-26B-A4B-it-Rogue-Abliterated-GGUF` es una distribucion de pesos en formato GGUF del modelo `gemma-4-26B-A4B-it-Rogue-Abliterated`, publicado por el usuario de Hugging Face `italianconcerto` y cuantizado estaticamente por `mradermacher`. Se trata de una variante afinada a partir de la familia Gemma 4 de Google, en su configuracion de 26B de parametros totales con 4B activos, lo que indica una arquitectura de mezcla de expertos (MoE) con activacion dispersa. El sufijo "it" senala una version instruida y "Rogue-Abliterated" apunta a un ajuste orientado a eliminar o modificar comportamientos de rechazo del modelo base.

El repositorio no incluye model card descriptiva: el README solo contiene metadatos generados automaticamente por la herramienta de cuantizacion de mradermacher, con la lista de cuantizaciones disponibles y el enlace al modelo original. No se documentan datos de entrenamiento, licencia, idiomas ni benchmarks. El peso total declarado por los metadatos del Hub es de 25.233.142.046 parametros, y el repositorio ocupa 103,1 GB, coherente con la publicacion de multiples variantes de cuantizacion en un unico repositorio.

La relevancia de esta ficha es practica: permite desplegar localmente un modelo de la familia Gemma 4 de gran tamano con requisitos de computo reducidos gracias a la activacion de solo ~4B parametros por token, aunque con la advertencia de que el ajuste "abliterated" altera el comportamiento de seguridad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun la nomenclatura A4B del modelo base; detalles no disponibles |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (deducido del sufijo A4B); confirmacion oficial no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo original en safetensors presumiblemente |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que se deduce del nombre: un modelo de la familia Gemma 4 con 26B de parametros totales y 4B activos, lo que corresponde a un transformer con capas de mezcla de expertos y enrutamiento disperso. El modelo original fue ajustado por `italianconcerto` bajo la denominacion "Rogue-Abliterated", un tipo de fine-tuning que en la practica comun de la comunidad busca reducir o eliminar las respuestas de rechazo del modelo alineado, normalmente mediante tecnicas de abliteration (ablacion de direcciones de activacion asociadas al rechazo) o fine-tuning con datos que evitan conductas de negativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del ajuste. La cuantizacion la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf), que genera variantes GGUF estaticas a partir de los pesos en formato Hugging Face.

## Capacidades

- Generacion de texto conversacional en modo instruido (sufijo "it").
- Razonamiento y respuesta a instrucciones, heredado del modelo Gemma 4 base.
- Capacidad multilingue: presumible de la familia Gemma, aunque no documentada en este repositorio.
- Posible soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidad de agente y razonamiento multi-paso: no confirmada.
- Comportamiento "abliterated": se espera una reduccion de las negativas del modelo alineado, aunque no se especifica el alcance.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de ~25B con activacion de ~4B en GPUs de 24 GB o menos, usando llama.cpp u Ollama.
- Prototipado de asistentes conversacionales sin restricciones de contenido: el ajuste abliterated resulta util para experimentacion con prompts que el modelo base rechazaria, siempre en entornos controlados y con revision humana.
- Investigacion sobre alineacion y seguridad: permite estudiar como el abliteration afecta a la tasa de rechazo y a la calidad general de las respuestas frente al modelo Gemma 4 original.
- Generacion de texto en pipelines por lotes: el formato GGUF y las cuantizaciones Q4/Q5 ofrecen un buen equilibrio entre calidad y throughput para tareas de resumen, clasificacion o reescritura.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 12 variantes, lo que facilita medir la degradacion de calidad entre Q2_K y x-f16 en un mismo modelo.
- Fine-tuning posterior o destilacion: los pesos GGUF no son ideales para entrenamiento, pero el modelo original en safetensors (enlazado en el README) puede servir de base para ajustes adicionales.
- Experimentacion con arquitecturas MoE de activacion dispersa: util para medir el coste real de inferencia de un modelo 26B-A4B en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y pesos totales de ~25,2B):
  - x-f16: ~50 GB.
  - Q8_0: ~27 GB.
  - Q6_K: ~21 GB.
  - Q5_K_M: ~18 GB.
  - Q4_K_M: ~15 GB.
  - Q3_K_M: ~12 GB.
  - Q2_K: ~9 GB.
  - IQ4_XS: ~14 GB.
- GPU recomendadas: A100 40/80 GB o H100 para x-f16 y Q8_0; RTX 4090 (24 GB) o RTX 3090 para Q5_K_M y Q4_K_M; GPUs de 12-16 GB para Q3_K_M y Q2_K.
- Cabe en GPU consumer: si, en RTX 4090, 3090, 4080 y modelos con 12 GB o mas segun la cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; vLLM y TGI requeririan conversion a otros formatos.
- Latencia y throughput: no disponibles; al activar solo ~4B parametros por token, se espera un throughput notablemente superior al de un modelo denso de 25B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-Rogue-Abliterated-GGUF (este) | ~25,2B | ~4B | no disponible | no disponible | GGUF |
| gemma-4-26B-A4B-it (modelo base presumible) | ~25,2B | ~4B | no disponible | no disponible | safetensors |
| Gemma 3 27B IT | 27B | 27B (denso) | 128K (segun familia Gemma 3) | Gemma Terms | safetensors, GGUF |
| Mixtral 8x7B Instruct | 46,7B | ~12,9B | 32K | Apache 2.0 | safetensors, GGUF |

La comparativa con Gemma 3 27B y Mixtral se ofrece como referencia de categoria; los datos de este modelo concreto no estan publicados en el repositorio.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre licencia, datos de entrenamiento ni evaluaciones, lo que impide verificar el cumplimiento legal para uso comercial.
- El ajuste "abliterated" elimina o reduce los mecanismos de rechazo del modelo alineado, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado.
- Riesgo de alucinacion no evaluado; sin benchmarks no es posible estimar su fiabilidad frente al modelo base.
- La cuantizacion introduce degradacion adicional, especialmente en Q2_K y Q3_K_S; se recomienda Q4_K_M o superior para uso serio.
- El modelo original procede de un usuario de la comunidad (`italianconcerto`), no de Google, por lo que no cuenta con el respaldo ni las garantias del modelo oficial Gemma 4.
- No se documentan los idiomas soportados ni la longitud de contexto real, lo que dificulta planificar su uso en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- Uso en produccion desaconsejado sin una evaluacion previa de calidad, seguridad y cumplimiento de licencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-GGUF
- Modelo original: https://huggingface.co/italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated
