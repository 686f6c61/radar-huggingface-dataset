# mobilint/DeepSeek-R1-0528-Qwen3-8B-Batch16-aries-rb

## Resumen

DeepSeek-R1-0528-Qwen3-8B-Batch16-aries-rb es una compilación del modelo DeepSeek-R1-0528-Qwen3-8B de DeepSeek, publicada por Mobilint y optimizada para ejecutarse en su NPU aries-rb. No se trata de un modelo nuevo, sino de un artefacto de despliegue: los pesos del modelo base se han cuantizado y compilado para el hardware aries-rb, con un esquema de inferencia por lotes (batch 16) y una ventana de contexto máxima de 1024 tokens en secuencia y 4096 tokens de caché.

El modelo base pertenece a la familia Qwen3-8B y ha sido entrenado con destilación de razonamiento a partir de DeepSeek-R1-0528. El repositorio incluye el grafo compilado (`decoder.mxq`), pesos en safetensors, tokenizador y manifiesto de runtime, además de scripts de integración para `transformers-mblt` y `vllm-mblt`. La licencia es MIT, heredada del modelo original.

Su relevancia radica en que permite desplegar un modelo de razonamiento de 8B parámetros en un acelerador NPU con cuantización mixta de 4 y 8 bits, manteniendo un 96,40 % de retención de precisión en MMLU respecto al modelo en coma flotante. Está pensado para entornos de producción con hardware Mobilint, no para inferencia genérica en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) compilado para NPU aries-rb |
| Parametros totales | 8B (modelo base); 622.329.856 parámetros en los pesos publicados en el Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens de secuencia máxima; 4096 tokens de caché máxima |
| Tipos de cuantizacion | Mixta: 4 bits en pesos de FFN, head, key, query y output; 8 bits en router y value; activaciones de 8 y 16 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y `decoder.mxq` (grafo compilado para NPU) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-0528-Qwen3-8B, un transformer denso de 8B parámetros derivado de Qwen3-8B y afinado mediante destilación de capacidades de razonamiento de DeepSeek-R1-0528. La model card del repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La contribución de Mobilint es la compilación para el NPU aries-rb con el esquema `llm-b16-s1024-c4k-cut3-global8`. Este esquema fija un lote de runtime de 16, una longitud máxima de secuencia de 1024, una caché de 4096 y longitudes de prefill de 1024, 2048 y 3072. Las capas operan en modos de núcleo mixtos, con `core_mode` en `auto` y un tamaño de chunk de prefill de 256. La cuantización es por proyección: 4 bits para `ffn.down`, `ffn.gate`, `ffn.up`, `head`, `key`, `query` y `output`; 8 bits para `router` y `value`. No hay sobrescritura de bits por capa. El dataset de calibración está publicado en el Hub de Mobilint.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas no especificados.
- Razonamiento de múltiples pasos, heredado del modelo base DeepSeek-R1-0528-Qwen3-8B, que emplea etiquetas think para el modo de razonamiento.
- Generación de código y resolución de problemas matemáticos, según las capacidades del modelo base.
- Soporte de tool calling y function calling, heredado del modelo base.
- Capacidades de agente y razonamiento multi-paso, limitadas por la ventana de contexto de 1024 tokens en esta compilación.
- Ejecución por lotes de hasta 16 secuencias simultáneas en el NPU aries-rb.
- No se documentan capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Atención al cliente automatizada en hardware Mobilint: el modelo puede gestionar conversaciones multi-turno con hasta 1024 tokens de contexto por secuencia y procesar hasta 16 conversaciones en paralelo, lo que resulta adecuado para centros de contacto con volumen moderado.
- Clasificación y enrutamiento de tickets: con 1024 tokens de contexto y modo conversacional, puede etiquetar y priorizar incidencias en un flujo de soporte técnico.
- Generación de código asistida en entornos con NPU: el soporte de tool calling permite integrarlo en asistentes de desarrollo que consultan APIs o ejecutan pruebas, siempre que la tarea quepa en 1024 tokens.
- Resolución de problemas matemáticos y razonamiento estructurado: el modo de razonamiento con etiquetas think es útil para generar explicaciones paso a paso en tareas educativas o de análisis.
- Procesamiento por lotes de documentos cortos: con batch 16 y 4096 tokens de caché, puede resumir o extraer información de correos, noticias o fragmentos de documentación técnica.
- Prototipado de agentes en edge computing: al ejecutarse en NPU aries-rb, permite desplegar agentes locales con tool calling en entornos con restricciones de GPU.
- Evaluación comparativa de cuantización: el repositorio incluye resultados de MMLU frente al modelo en coma flotante, lo que lo hace útil para validar la pérdida de precisión de la cuantización mixta en hardware real.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation/mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0.6819 | 0.7074 | 96,40 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb, con runtime `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0`.
- VRAM estimada: no aplica en el sentido de GPU; el modelo se ejecuta en el NPU aries-rb. El repositorio ocupa 10,8 GB, con `decoder.mxq` de aproximadamente 4,17 GB y `model.safetensors` de aproximadamente 2,49 GB.
- GPU recomendadas: no disponibles; esta compilación está orientada exclusivamente al NPU aries-rb.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en RTX 4090 u otras GPU.
- Opciones de despliegue: `transformers` con `transformers-mblt==0.8.0` y `vLLM` con `vllm-mblt==0.11.0`, ambos con `trust_remote_code=True`.
- Latencia y throughput: no disponibles. Se conoce el tamaño de lote de runtime (16) y el chunk de prefill (256 por modo de núcleo), pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B (base) | 8B | No disponible en esta ficha | MIT | Hugging Face | Modelo original sin compilar; ejecutable en GPU con transformers/vLLM |
| DeepSeek-R1-0528-Qwen3-8B-Batch16-aries-rb | 8B | 1024 secuencia / 4096 caché | MIT | Hugging Face | Compilación para NPU aries-rb; cuantización mixta 4/8 bits |
| Qwen3-8B | 8B | No disponible en esta ficha | No disponible | Hugging Face | Modelo base de la familia Qwen3; no es un modelo de razonamiento destilado |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La ventana de contexto efectiva es de 1024 tokens por secuencia, muy inferior a la del modelo base; tareas que requieran contexto largo no son viables en esta compilación.
- La cuantización mixta de 4 y 8 bits introduce una pérdida de precisión del 3,60 % en MMLU respecto al modelo en coma flotante (0,6819 frente a 0,7074).
- El modelo está compilado para el NPU aries-rb; no es portable a GPU convencional sin volver a compilar o usar el modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje de 8B, especialmente en tareas de razonamiento con contexto limitado.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base DeepSeek-R1-0528-Qwen3-8B.
- Restricciones de licencia: MIT, que permite uso comercial con atribución; el repositorio no otorga derechos adicionales sobre el modelo base.
- El modo de razonamiento con etiquetas think consume tokens adicionales, lo que reduce el espacio útil dentro de la ventana de 1024 tokens.
- No se documentan idiomas soportados; el rendimiento multilingüe no está verificado en esta compilación.
- Requiere `trust_remote_code=True` y paquetes propietarios de Mobilint (`transformers-mblt`, `vllm-mblt`), lo que añade dependencia de un proveedor concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/DeepSeek-R1-0528-Qwen3-8B-Batch16-aries-rb
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Checkpoint del modelo base: `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B@6e8885a6ff5c1dc5201574c8fd700323f23c25fa`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/DeepSeek-R1-0528-Qwen3-8B_CalibrationDataset/tree/b88ee18e5d0b573686a150418fa1be64f6a96c10
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Paquete PyPI `transformers-mblt`: versión 0.8.0
- Paquete PyPI `vllm-mblt`: versión 0.11.0
