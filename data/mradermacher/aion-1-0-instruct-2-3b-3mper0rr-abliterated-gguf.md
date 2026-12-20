# mradermacher/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-GGUF

## Resumen

`mradermacher/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-GGUF` es un repositorio de cuantizaciones estaticas en formato GGUF generadas por el usuario mradermacher a partir del modelo base `3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated`. No se trata de un modelo entrenado desde cero, sino de una conversion a GGUF del checkpoint original para su uso en motores de inferencia compatibles con llama.cpp y derivados (Ollama, llama-cpp-python, LM Studio, etc.).

El nombre indica que el modelo subyacente es un instruct de 2.3B parametros, presumiblemente derivado de una arquitectura tipo transformer de la familia Aion, y con el sufijo "Abliterated", que en la comunidad de modelos abiertos suele referirse a una variante con las capas de rechazo (refusal) atenuadas o eliminadas. El repositorio ofrece un conjunto amplio de niveles de cuantizacion (desde Q2_K hasta Q8_0, ademas de x-f16 e IQ4_XS), lo que permite desplegar el modelo en hardware muy modesto.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: no hay model card detallada, no se especifican licencia, idiomas ni datos de entrenamiento, y el repositorio no registra descargas ni likes en el momento de la consulta. Aun asi, se documenta lo disponible para que desarrolladores e investigadores puedan evaluar rapidamente si el artefacto les resulta util.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, segun nomenclatura "Aion-1.0-Instruct") |
| Parametros totales | 2.3B (segun el nombre del repositorio) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (static quants, convert_type: hf) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente en los datos disponibles. El nombre "Aion-1.0-Instruct-2.3B" sugiere un modelo de 2.3B parametros afinado para instrucciones, pero no se detalla si emplea attention estandar, grouped-query attention, sliding window, ni si incorpora innovaciones como decodificacion especulativa o atencion lineal.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO) ni sobre el proceso de "abliteration" aplicado. La unica informacion tecnica explicita en la model card son los metadatos de la conversion: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y la lista de cuantizaciones generadas. El repositorio es, por tanto, un artefacto de cuantizacion y no un modelo documentado de forma autonoma.

## Capacidades

- Generacion de texto en modo instruct (segun el sufijo "Instruct" del nombre).
- Razonamiento y conversacion multi-turno: no confirmado por documentacion, pero esperable en un modelo instruct.
- Generacion de codigo: no disponible.
- Matematicas: no disponible.
- Vision: no disponible (no se menciona mmproj ni capacidades multimodales).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Capacidad de audio: no disponible.

## Casos de uso

- Inferencia local en equipos de sobremesa: gracias a las cuantizaciones Q4_K_M y Q4_K_S, el modelo puede ejecutarse en GPUs consumer con 6-8 GB de VRAM o incluso en CPU via llama.cpp, lo que lo hace adecuado para prototipos offline.
- Despliegue en portatiles y dispositivos con recursos limitados: las variantes Q2_K y Q3_K permiten cargar el modelo en menos de 2 GB de memoria, util para pruebas de concepto en entornos sin GPU dedicada.
- Integracion en Ollama o LM Studio: al estar en formato GGUF, el modelo se puede importar directamente en estas herramientas para chat local sin infraestructura adicional.
- Evaluacion de modelos "abliterated": investigadores interesados en estudiar el efecto de eliminar capas de rechazo pueden usar esta variante para comparar comportamientos frente al modelo original.
- Generacion de texto en pipelines de bajo coste: para tareas de resumen, clasificacion o reescritura donde no se requiere un modelo grande, una variante Q5_K_M o Q6_K ofrece un compromiso razonable entre calidad y huella de memoria.
- Fine-tuning ligero o experimentacion: las cuantizaciones x-f16 y Q8_0 sirven como referencia de alta fidelidad para validar que la cuantizacion no degrada el comportamiento antes de desplegar variantes mas agresivas.
- Educacion y aprendizaje: el reducido tamano del modelo y la disponibilidad de multiples niveles de cuantizacion lo convierten en un caso practico para ensenar conceptos de cuantizacion GGUF y despliegue local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (2.3B parametros, aproximada segun cuantizacion):
  - Q2_K: ~1.5-2 GB
  - Q3_K_M: ~1.8-2.2 GB
  - Q4_K_M: ~2.2-2.8 GB
  - Q5_K_M: ~2.5-3.2 GB
  - Q6_K: ~2.8-3.5 GB
  - Q8_0: ~3.2-4 GB
  - x-f16: ~5-6 GB
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar comodamente las cuantizaciones Q4-Q8. En GPUs de datacenter (A100, H100) el modelo queda sobredimensionado en VRAM pero funciona sin problema.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con 4 GB o mas para cuantizaciones bajas; en CPU tambien es viable con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui, KoboldCpp. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones (vLLM tiene soporte experimental limitado).
- Latencia y throughput estimados: no disponibles. En una RTX 4090 con Q4_K_M se espera un throughput alto (decenas de tokens por segundo) por el reducido tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated (GGUF) | 2.3B | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-3B-Instruct (GGUF) | 3B | 32K | Apache 2.0 | GGUF | Hugging Face, Ollama |
| Llama-3.2-3B-Instruct (GGUF) | 3B | 128K | Llama 3.2 Community License | GGUF | Hugging Face, Ollama |
| Phi-3.5-mini-instruct (GGUF) | 3.8B | 128K | MIT | GGUF | Hugging Face, Ollama |

La comparativa se ofrece a efectos de referencia de categoria (modelos instruct de ~3B en GGUF). No hay datos de rendimiento del modelo Aion que permitan una comparacion cuantitativa con los alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles, pero al tratarse de un modelo "abliterated" es esperable que las capas de rechazo esten atenuadas, lo que puede incrementar la generacion de contenido sensible o inapropiado.
- Riesgo de alucinacion: no evaluado; los modelos de 2-3B parametros suelen tener mayor tasa de alucinacion que modelos de mayor tamano.
- Limitaciones de contexto o idioma: no disponibles; no se especifica ventana de contexto ni idiomas soportados.
- Restricciones de licencia: la licencia no esta declarada en el repositorio, por lo que no se puede garantizar el uso comercial. Es imprescindible consultar el repositorio del modelo base (`3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated`) antes de cualquier despliegue productivo.
- Caveat de produccion: el repositorio no registra descargas ni likes, y la model card es minima; se recomienda validar el comportamiento del modelo en el caso de uso concreto antes de adoptarlo.
- La cuantizacion Q2_K puede degradar notablemente la calidad; para uso real se recomienda Q4_K_M o superior.
- El sufijo "Abliterated" implica una modificacion no estandar del modelo original; los resultados pueden diferir de los del checkpoint base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated
