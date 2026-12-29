# Dgamez202/Converse-1.3

## Resumen

Converse 1.3 es un modelo de lenguaje de 1.543.714.304 parametros (~1,54B) desarrollado por dgAI, un proyecto independiente de IA. Se trata de un ajuste fino (fine-tuning) de Qwen2.5-1.5B-Instruct mediante LoRA, orientado a conversaciones de bajo coste ("Low-Cost-Conversations"), lo que sugiere un enfoque en despliegues ligeros y economicos.

El modelo parte de la arquitectura densa transformer de Qwen2.5-1.5B-Instruct y conserva su ventana de contexto declarada de 32.768 tokens, si bien el entrenamiento de ajuste se realizo con una longitud maxima de secuencia de 2.048 tokens. La distribucion se plantea en formato GGUF para ejecucion local con runtimes compatibles, y su licencia Apache 2.0 facilita el uso comercial.

Su relevancia actual reside en su tamano reducido (apto para GPU de consumo y CPU) y su licencia permisiva, lo que lo convierte en una opcion practica para prototipado y despliegue local de asistentes conversacionales. No obstante, la documentacion publica es escasa: no se detallan datos de entrenamiento, benchmarks ni cuantizaciones especificas disponibles en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | no aplica (arquitectura densa) |
| Longitud de contexto | 32.768 tokens (especificada); 2.048 tokens de secuencia maxima en fine-tuning |
| Tipos de cuantizacion | no disponible de forma detallada; la model card menciona distribucion en GGUF y carga en 4-bit durante el entrenamiento |
| Idiomas soportados | en (ingles, segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (metadatos Hub) y GGUF (según model card) |

## Arquitectura y entrenamiento

Converse 1.3 emplea una arquitectura transformer densa heredada de Qwen2.5-1.5B-Instruct, con todos los parametros activos en cada pasada de inferencia. El ajuste se realizo mediante LoRA (Low-Rank Adaptation) sobre el checkpoint base, utilizando Unsloth como framework de entrenamiento y carga del modelo en 4-bit para reducir el consumo de recursos. La configuracion de LoRA incluye rango 16, alpha 16 y dropout 0, con las modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO adicionales. La model card no reporta innovaciones tecnicas mas alla del propio proceso de ajuste fino iterativo (LoRA + Unsloth). La distribucion principal se indica en GGUF, y los metadatos del Hub muestran pesos en safetensors con un tamano de repositorio de 3,1 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y tareas de codigo y matematicas en la medida en que las soporte el checkpoint base.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no confirmado explicitamente en la model card).
- Razonamiento multietapa y agentes no documentados como capacidad especifica de este ajuste.
- Capacidades multilingues limitadas al ingles segun los metadatos (`language: en`).
- Modo "thinking" y etiquetas think: no documentado en la informacion disponible.
- Vision y audio: no soportados (modalidades de entrada y salida exclusivamente texto).

## Casos de uso

- Asistente conversacional local de bajo coste: el modelo puede gestionar dialogos multi-turno con una ventana declarada de 32.768 tokens, ejecutandose en GGUF sobre llama.cpp u Ollama sin necesidad de GPU dedicada.
- Prototipado rapido de chatbots para productos internos: su tamano (~1,54B) permite iterar en equipos de desarrollo con hardware limitado y licencia Apache 2.0 sin coste de licencia.
- Generacion asistida de texto en ingles: redaccion de respuestas, resumenes y reescritura mediante instrucciones, aprovechando el ajuste en instrucciones del checkpoint base.
- Integracion en pipelines de procesamiento por lotes: su bajo requisito de recursos facilita el despliegue en servidores con CPU o GPUs de gama media para clasificacion y generacion de texto.
- Educacion y experimentacion en ajuste fino: sirve como base para investigar tecnicas LoRA y comparar iteraciones de la serie Converse (1.3 frente a futuras versiones).
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente en GGUF, los datos conversacionales permanecen en la infraestructura del usuario.
- Evaluacion comparativa con modelos pequenos: util como referencia de linea base para medir mejoras de calidad con respecto a Qwen2.5-1.5B-Instruct original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas como MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en precision completa o fp16 (16 bits por parametro para ~1,54B); alrededor de 1-1,5 GB con cuantizacion 4-bit en GGUF; valores exactos no documentados.
- GPU recomendadas: no especificadas por el autor. Por tamano, resulta viable en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090; tambien en aceleradores de mayor capacidad (A100, H100) aunque no son necesarios.
- Cabre en consumer GPU: si; previsiblemente en cualquier GPU con 4 GB o mas de VRAM, y con cuantizacion 4-bit incluso en GPUs con 2-3 GB.
- Opciones de despliegue: llama.cpp y Ollama mediante los archivos GGUF; tambien vLLM o TGI si se usan los pesos en safetensors (no confirmado en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Converse 1.3 | ~1,54B | 32.768 tokens (entrenamiento a 2.048) | Apache 2.0 | safetensors, GGUF | Fine-tune LoRA de Qwen2.5-1.5B-Instruct |
| Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo base original |
| Llama 3.2 1B Instruct | ~1,2B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Comparativa habitual en el rango 1B |
| Qwen2.5-0.5B-Instruct | ~0,5B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa mas pequena de la misma familia |

Nota: los datos de rendimiento comparativo no estan disponibles; la comparativa se limita a especificaciones estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al heredar el checkpoint base Qwen2.5-1.5B-Instruct es previsible que conserve sus sesgos; el ajuste puede amplificar sesgos del dataset de fine-tuning, no publicado.
- Riesgo de alucinacion: no evaluado; en modelos de ~1,5B la tendencia a fabricar informacion es significativa, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: soporte documentado solo para ingles; aunque la ventana declarada es de 32.768 tokens, el ajuste se realizo con longitud maxima de 2.048, por lo que el rendimiento mas alla de ese rango no esta garantizado.
- Restricciones de licencia: licencia Apache 2.0 compatible con uso comercial, pero se debe respetar la atribucion del modelo base y sus terminos.
- Caveats para produccion: la documentacion no incluye evaluaciones de calidad, datos de entrenamiento ni verificacion de tool calling; la distribucion se describe en GGUF mientras el Hub aloja safetensors, lo que puede generar confusion sobre el paquete a usar. No se recomienda su uso en produccion critica sin validacion propia.
- Escasa adopcion (99 descargas, 1 like) y ausencia de benchmarks oficiales reducen la confianza para entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/Dgamez202/Converse-1.3
- Repositorio GitHub dgAI (Converse 1.3): https://github.com/scriptsnsenses-sys/dgAI/tree/main/Models/Converse/Converse%201.3
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
