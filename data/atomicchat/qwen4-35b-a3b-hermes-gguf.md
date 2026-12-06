# AtomicChat/Qwen4-35B-A3B-Hermes-GGUF

## Resumen

Qwen4-35B-A3B-Hermes-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Qwen, al que el equipo de Atomic Chat ha incorporado (fusionado) un adaptador LoRA propio denominado Hermes, orientado a tareas de codigo y comportamiento de agente. El resultado es un unico fichero GGUF autocontenido que puede ejecutarse directamente con llama.cpp sin necesidad de cargar el adaptador por separado. El modelo base es una arquitectura Mixture of Experts (MoE) con 56.376.690.560 parametros totales y 35B de parametros activos por token (denominacion A3B), segun los metadatos del repositorio.

La relevancia de esta publicacion es practica: elimina la friccion de desplegar base y adaptador en dos pasos, y demuestra una tecnica de fusion cuidadosa que preserva las actualizaciones de bajo rango en las proyecciones query y value de la capa 39, almacenandolas en F32 para evitar que una segunda cuantizacion Q8_0 las redondee a cero. El resto de tensores (910 de 912) mantiene sus tipos y bytes originales del base AD-IQ4_XS.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las del modelo base. El repositorio tiene 35,5 GB y fue verificado por el autor en una NVIDIA A100 SXM4 de 40 GB con una ventana de contexto de 65.536 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun denominacion A3B del modelo base |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 35B (segun nomenclatura A3B del base) |
| Longitud de contexto | 65.536 tokens (verificado por el autor en A100 40 GB) |
| Tipos de cuantizacion | AD-IQ4_XS (base), Q8_0 (proyecciones q/v de capa 39), F32 (matrices fusionadas); adaptador en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal); safetensors para el adaptador PEFT |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura Mixture of Experts con 56.376 millones de parametros totales y 35B activos por token. Sobre ese base, Atomic Chat entrena un adaptador LoRA (rank 8, alpha 16) mediante aprendizaje por refuerzo (tag reinforcement-learning) orientado a comportamiento de agente Hermes y generacion de codigo. El adaptador se distribuye en dos formatos: GGUF para llama.cpp y PEFT (safetensors + config) para Transformers.

La innovacion tecnica destacable esta en el proceso de fusion. En lugar de cuantizar de nuevo el modelo fusionado completo (lo que borraria las actualizaciones pequenas del LoRA), el autor decodifica las matrices del base en las proyecciones query y value de la capa 39, suma 2 x B x A procedente de los factores F16 del adaptador y almacena el resultado en F32. Los 910 tensores restantes conservan sus tipos y bytes originales. El autor verifico con un decodificador Q8_0 independiente que cada valor F32 almacenado se reproduce exactamente. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el detalle del pipeline de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional y de codigo, segun la orientacion del adaptador Hermes.
- Comportamiento de agente (hermes-agent): razonamiento multi-paso y ejecucion de tareas encadenadas.
- Aprendizaje por refuerzo aplicado al adaptador para mejorar la eficiencia de generacion (reduccion del 9,8% en tokens generados y 7,6% en tiempo de pared en las pruebas pareadas del autor).
- Compatibilidad con la API de Chat Completions de llama.cpp (endpoints_compatible), lo que facilita integracion con clientes OpenAI-like.
- Soporte de plantilla de chat Jinja (`--jinja`) para formateo correcto de turnos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede ejecutarse en una unica GPU de 40 GB (A100) con llama.cpp y servir respuestas de programacion a traves de la API Chat Completions en `http://localhost:1369/v1`, sin depender de servicios en la nube.
- Agente autonomo de desarrollo: gracias al entrenamiento con RL orientado a hermes-agent, puede encadenar pasos de razonamiento y ejecutar tareas multi-paso como refactorizaciones o correccion de tests.
- Despliegue en estaciones de trabajo con GPU consumer de gama alta: al estar cuantizado en AD-IQ4_XS (35,5 GB), es viable en GPUs con 24-48 GB de VRAM, aunque el autor solo verifico A100 40 GB.
- Integracion en pipelines de CI/CD: la API compatible con Chat Completions permite invocar el modelo desde scripts de revision de codigo o generacion de parches automaticos.
- Evaluacion de adaptadores LoRA en produccion: el repositorio incluye el adaptador en formato PEFT y GGUF, lo que permite comparar el modelo fusionado frente al base con adaptador externo en el mismo entorno.
- Prototipado de agentes conversacionales con contexto largo: la ventana de 65.536 tokens permite mantener historiales extensos de conversacion o documentos de codigo completos en memoria.
- Investigacion en fusion de LoRA: el metodo de preservacion en F32 de las proyecciones q/v de la capa 39 es un caso de estudio reproducible para quienes trabajan en tecnicas de merge sin perdida.

## Benchmarks y rendimiento

El autor publica resultados de pruebas pareadas con el adaptador externo (no con el GGUF fusionado, que solo paso una prueba de carga y generacion):

| Metrica | Base AD-IQ4_XS | Base + LoRA Hermes (escala 1) | Variacion |
|---|---|---|---|
| Sesiones superadas (3 tareas de desarrollo) | 9/9 | 9/9 | sin cambio |
| Tokens generados medios | referencia | -9,8% | mejora |
| Tiempo de pared medio | referencia | -7,6% | mejora |

Prueba de humo del GGUF fusionado: respondio correctamente "42" a la pregunta "What is 17 plus 25?" con decodificacion greedy, y el inventario de adaptadores del servidor reporto cero adaptadores cargados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 35.482.583.328 bytes (unos 35,5 GB); se necesita al menos esa cantidad de VRAM para cargar todos los pesos en GPU con `-ngl 99`, mas overhead de contexto (65.536 tokens requieren memoria adicional para KV cache).
- GPU verificada por el autor: NVIDIA A100 SXM4 40 GB, con contexto de 65.536 tokens.
- GPUs consumer: no verificadas por el autor; por tamano, encajaria en GPUs de 48 GB (RTX 6000 Ada, A6000) y quedaria justa en 24 GB (RTX 4090) solo con offload parcial a CPU o contexto reducido.
- Despliegue: llama.cpp con la revision especifica `c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06` (compatible con Qwen4), compilada con `-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=80` para A100. El autor usa `llama-server` con `--jinja -ngl 99 -c 65536 -np 1`.
- Otras opciones de despliegue (vLLM, TGI, Ollama): no disponibles en la informacion proporcionada; el autor solo documenta llama.cpp.
- Latencia y throughput: no disponibles mas alla de la reduccion relativa del 7,6% en tiempo de pared reportada en las pruebas pareadas con adaptador externo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hermes (este) | 56,4B | 35B | 65.536 | Apache 2.0 | GGUF | Fusionado con LoRA Hermes, verificado en A100 40 GB |
| Qwen4-35B-A3B (base) | 56,4B | 35B | no disponible | Apache 2.0 | safetensors | Sin adaptador; requiere carga separada del LoRA |
| Qwen4-35B-A3B + Hermes LoRA (runtime) | 56,4B | 35B | 65.536 | Apache 2.0 | GGUF + LoRA | Mismo comportamiento, pero con dos ficheros y posible doble aplicacion si se confunde |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El GGUF fusionado solo paso una prueba de carga y generacion; los resultados pareados de eficiencia (9,8% menos tokens, 7,6% menos tiempo) se midieron con el adaptador externo en runtime, no con el fichero fusionado.
- Aplicar de nuevo el adaptador Hermes sobre el GGUF fusionado duplicaria la actualizacion; el autor lo advierte explicitamente.
- El redondeo y las secuencias generadas pueden diferir entre el fichero fusionado y el base con adaptador en runtime, porque el fusionado usa una unica matriz almacenada por proyeccion.
- Requiere una revision concreta de llama.cpp (`c1ba741d...`); otras versiones pueden no cargar el modelo correctamente.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue mas alla del ingles implicito en los ejemplos.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K); la evaluacion es limitada y de desarrollo interno.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base Qwen4-35B-A3B, no evaluados aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Uso comercial permitido por Apache 2.0, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Hermes-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Evaluacion pareada del adaptador: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Hermes-RL-Step-003/blob/9c79b025d08ef1a60f1dfca358bed12a3da63e8b/README.md
- Revision de llama.cpp compatible: https://github.com/ggml-org/llama.cpp/commit/c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
