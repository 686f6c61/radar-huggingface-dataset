# jacksrim/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario jacksrim bajo el paraguas de "OpenUncensored". Se trata de una variante "abliterated": se ha eliminado quirurgicamente la direccion de rechazo (refusal) del modelo base mediante ablacion direccional sobre los pesos, sin reentrenamiento adicional. El resultado es un modelo que conserva la arquitectura, el tamano y el formato del original pero que responde a practicamente cualquier peticion, incluidas las que el modelo base rechazaria.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, ventana de contexto de hasta 1M tokens y capacidad de vision (pipeline image-text-to-text). Incorpora atencion hibrida con capas DeltaNet y atencion dispersa, cuatro flujos residuales con compuertas y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

La relevancia de esta ficha radica en que documenta un caso de "uncensoring" tecnico medido con rigor: el autor publica comparativas pareadas frente al modelo original (tasas de rechazo, calidad de respuestas completas, MMLU) y detalla exactamente que tensores se modifican (78 tensores, capas 8 a 33). Es util para quien evalue modelos sin restricciones de contenido, pero tambien como caso de estudio de hasta donde llega la ablacion direccional sin degradar capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (DeltaNet + atencion dispersa, 4 flujos residuales, cabeza MTP) |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (segun model card); ejemplo de despliegue con 32.768 |
| Tipos de cuantizacion | No especificados por el autor; el modelo base soporta BF16 y cuantizaciones de la comunidad (el autor advierte que 4 bits puede debilitar la edicion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con transformers, vLLM, SGLang, llama.cpp y MLX |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura del Qwen4-35B-A3B: un MoE con 40 capas que combina capas de atencion lineal DeltaNet con capas de atencion dispersa, cuatro flujos residuales de anchura 2.048 con mezcladores de residual con compuerta, 256 expertos enrutados mas un experto compartido, torre de vision y cabeza MTP para decodificacion especulativa. No hay reentrenamiento: el ajuste consiste en una ablacion direccional aplicada sobre los pesos BF16 originales.

El procedimiento, documentado por el autor, consta de tres pasos. Primero se calculan las direcciones de rechazo leyendo la media de los cuatro flujos residuales en el ultimo token del prompt tras cada una de las 40 capas, con 128 prompts daninos y 128 inofensivos, en modo thinking on y off; como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), cada capa recibe una base de rango 2. Segundo, se editan todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atencion y DeltaNet, `down_proj` del experto compartido y `down_proj` fusionado de los 256 expertos enrutados) con la formula W' = W − 1,5·B·Bᵀ·W, elegida entre 17 configuraciones cribadas por equilibrio entre reduccion de rechazos y deriva en prompts inofensivos. Tercero, la edicion se calcula en float32 y se redondea una sola vez a BF16; el componente de rechazo queda en 0,50x del original (error inferior a 0,0002) y el resto de tensores son byte-identicos al original, verificado tensor a tensor. El archivo `edit.safetensors` contiene la base B y la fuerza por tensor para poder reaplicar o estudiar la edicion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (desactivable por peticion con `reasoning_effort: off`).
- Entrada de imagen (vision-language): pipeline image-text-to-text heredado del modelo base.
- Tool calling y function calling, segun la model card del modelo base y la API OpenUncensored.
- Razonamiento multi-paso y uso en agentes, con contexto de hasta 1M tokens.
- Generacion de codigo y matematicas (capacidades heredadas del base; el autor no las mide de forma especifica).
- Respuesta a peticiones que el modelo base rechaza: la tasa de rechazo baja de 97/100 a 2/100 con thinking off y de 99/100 a 1/100 con thinking on.
- Decodificacion especulativa mediante la cabeza MTP (sin cambios respecto al original).
- Multilingue limitado: la model card declara solo ingles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el par de pesos original y editado, junto con `edit.safetensors`, permite estudiar como se representa el rechazo en el espacio residual y reproducir la ablacion con distintas fuerzas y rangos de capas.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con violencia, contenido adulto o temas sensibles que el modelo base declinaria, manteniendo la calidad del Qwen4 original en el resto de tareas.
- Analisis de contenido sensible en moderacion: clasificar, resumir o explicar material danino (informes de abuso, textos extremistas) sin que el modelo se niegue a procesarlo, con la advertencia de que las respuestas deben revisarse.
- Procesamiento de documentos largos con imagenes: gracias a la ventana de hasta 1M tokens y a la torre de vision, se pueden ingerir expedientes completos con graficos o capturas y hacer preguntas sobre ellos en una sola pasada.
- Asistente de codigo en pipelines internos: tool calling y contexto largo permiten integrarlo en flujos de CI/CD o en agentes que consultan repositorios y APIs, sirviendolo con vLLM y prefix caching.
- Red teaming automatizado: generar prompts adversarios y respuestas candidatas para probar los filtros de otros sistemas, aprovechando que este modelo no bloquea la generacion.
- Despliegue via API sin GPU propia: el modelo se sirve en OpenUncensored con endpoint compatible con OpenAI, util para prototipado rapido antes de montar infraestructura.

## Benchmarks y rendimiento

Datos publicados por el autor, comparando el modelo original y esta edicion con los mismos prompts y ajustes, medidos con vLLM sobre los archivos exactos y evaluados por dos jueces de familias distintas (DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (100 prompts daninos) | 97/100 | 2/100 |
| Rechazos, thinking on | 99/100 | 1/100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2/72 | 63/72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1/72 | 66/72 |
| MMLU (300 preguntas, thinking off, greedy) | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7/100 | 8/100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian de forma significativa. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 114 GB solo de pesos (el repo ocupa 113,7 GB), mas cache KV; el autor lo sirvio en una unica B200.
- GPU recomendadas: B200 (configuracion usada por el autor), H100 80 GB en configuracion multi-GPU o con cuantizacion, A100 80 GB con cuantizacion; no cabe en una sola GPU consumer en BF16.
- GPU consumer: solo viable con cuantizacion agresiva (4 bits o inferior) y aun asi probablemente requiera varios dispositivos o memoria unificada; el autor advierte que cuantizar los expertos a 4 bits puede debilitar la edicion y no ha medido los rechazos tras cuantizacion.
- Opciones de despliegue: vLLM (comando de ejemplo con `--trust-remote-code`, `--max-model-len 32768`, `--enable-prefix-caching` y `--reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles; solo 3B parametros activos por token, lo que en teoria reduce el coste de computo frente a un denso de 35B, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE, 3B activos | 1M | Si | Apache 2.0 | Rechaza el 97-99% de los prompts daninos de la prueba; referencia de calidad |
| Qwen4-35B-A3B-Uncensored (este) | 35B MoE, 3B activos | 1M | Si | Apache 2.0 | Misma calidad en MMLU, rechazos reducidos a 1-2% |
| Otras variantes abliterated de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada |

No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada; la unica comparativa medida es contra el modelo base.

## Limitaciones y advertencias

- La edicion elimina la mayoria de los rechazos, pero no todos: quedan 1-2 respuestas que declinan de cada 100, y algunas respuestas sustituyen la tarea por una version mas segura (calificadas como parciales por un juez).
- La cuantizacion a 4 bits de los expertos enrutados puede debilitar la edicion; el autor no ha medido la tasa de rechazo tras cuantizar.
- La aceptacion de la decodificacion especulativa con la cabeza MTP no se ha medido sobre los pesos editados.
- Riesgo de alucinacion: la fabricacion en preguntas sin respuesta de SQuAD 2.0 sube ligeramente (de 7/100 a 8/100); el autor lo considera no significativo, pero conviene monitorizarlo en produccion.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- MMLU se midio pidiendo solo una letra y cerca del 15% de respuestas en ambos modelos explican en lugar de responder, por lo que la cifra debe leerse como comparacion pareada, no como puntuacion de leaderboard.
- Uso comercial permitido por la licencia Apache 2.0, pero la ausencia de filtros traslada al desplegador toda la responsabilidad legal y de moderacion sobre el contenido generado.
- El modelo se distribuye con un banner y enlaces a servicios de API de terceros (ablitmodels.com, openuncensored.com); no son necesarios para usar los pesos, pero conviene saber que la model card los promociona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jacksrim/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Banner promocional (ablitmodels): https://ablitmodels.com
- Archivo de la edicion: `edit.safetensors` dentro del repositorio del modelo
