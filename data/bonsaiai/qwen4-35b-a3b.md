# bonsaiai/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por Qwen (Alibaba) que combina 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token. Incorpora ademas una tabla de embeddings n-gram, una innovacion que complementa la arquitectura transformer dispersa. El repositorio analizado aqui no contiene los pesos originales, sino la conversion que el proyecto bonsaiai realiza para ejecutar el modelo sobre unidades de procesamiento neuronal (NPU) de AMD (XDNA2, presente en Ryzen AI Strix Point y posteriores) y sobre el Apple Neural Engine mediante Core AI en macOS 27 o superior.

La relevancia de esta ficha reside en que demuestra la viabilidad de ejecutar un modelo MoE de 35.000 millones de parametros en hardware de consumo sin GPU dedicada, recurriendo a cuantizaciones agresivas (2, 3 y 4 bits) y a una gestion hibrida de memoria que mantiene parte de los expertos en la NPU y el resto en disco, leyendolos bajo demanda. El contexto declarado alcanza 131.072 tokens, con el indexador de atencion dispersa y la atencion propiamente dicha ejecutandose en CPU en el caso de AMD.

El modelo razona antes de responder y admite un parametro de esfuerzo de razonamiento (`reasoning_effort`) con valores low, high y xhigh. La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. El repositorio ocupa 232,7 GB en total, aunque cada maquina descarga unicamente los artefactos que su NPU puede ejecutar (entre 27 y 29 GB segun plataforma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) transformer con atencion dispersa y tabla de embeddings n-gram |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Expertos en 2, 3 y 4 bits; claves y valores en 4 u 8 bits; tabla n-gram en 4 bits; MXFP4 a partir de 48 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Exportaciones propietarias de bonsaiai: IRON para AMD XDNA2 (`.amd-npu2-q4-*`), Core AI para Apple Neural Engine (`.coreai`), safetensors para tablas y tokenizer |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos por capa, de los cuales se activa un subconjunto por token (3B activos sobre 35B totales). A esto se suma una tabla de embeddings n-gram que el runtime explota para mejorar la prediccion local de tokens. La atencion es dispersa e incluye un indexador propio que, en la implementacion para AMD, se ejecuta en CPU junto con la atencion, mientras que las claves y valores cuantizados residen en la NPU.

El proceso de conversion de bonsaiai no reentrena el modelo: parte del checkpoint original (commit `849378c8db0d4537b7c6731738147378729d8920`) y genera artefactos especificos por plataforma. En AMD XDNA2 los expertos se cuantizan a 2 bits en maquinas de 16 GB (manteniendo 48 de los 256 expertos de cada capa en memoria y leyendo el resto de disco), a 3 bits en 24 GB y a 4 bits desde 48 GB. En Apple Core AI los expertos se ejecutan en CPU, con cuantizacion a 2 bits en 16 GB, 3 bits en 24 y 32 GB, y 4 bits MXFP4 desde 48 GB; la tabla n-gram se mapea desde disco en 4 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto con modo de razonamiento previo, ajustable mediante `reasoning_effort` (low, high, xhigh).
- Razonamiento multi-paso gracias a la fase de pensamiento configurable.
- Ejecucion local en NPU sin GPU dedicada, con contexto largo de hasta 131.072 tokens.
- Gestion hibrida de expertos: parte en memoria de la NPU y parte leida de disco bajo demanda, lo que permite ejecutar un MoE de 35B en 16 GB de memoria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales en portatiles con Ryzen AI: el modelo se ejecuta integramente en la NPU XDNA2 con 16 GB de memoria, permitiendo un chatbot privado sin conexion a la nube y con contexto de hasta 131.072 tokens para conversaciones largas.
- Procesamiento de documentos extensos en Mac: con Core AI y 24 o 32 GB de memoria, el modelo puede resumir o extraer informacion de contratos, informes o codebases completos aprovechando la ventana de contexto completa.
- Razonamiento asistido con esfuerzo configurable: en tareas de analisis que requieren cadenas de pensamiento largas se puede fijar `reasoning_effort: xhigh`, y en tareas de baja latencia `low`, ajustando el coste computacional al caso.
- Prototipado de agentes en hardware de consumo: al ejecutarse en NPU de portatiles y Macs, permite iterar sobre flujos de agentes sin depender de infraestructura cloud, con la salvedad de que el soporte de tool calling debe verificarse en la model card del modelo base.
- Despliegue en entornos con restricciones de privacidad: sectores como sanidad o legal pueden ejecutar el modelo en equipos locales con licencia Apache 2.0, evitando enviar datos sensibles a terceros.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores pueden comparar el comportamiento del mismo modelo en 2, 3 y 4 bits sobre la misma plataforma, ya que el repositorio incluye variantes para cada nivel de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 9,1 GB en AMD XDNA2 con 16 GB de maquina; 8,6 GB en Apple Core AI con 16 GB. La descarga completa por plataforma es de 29,01 GB (AMD) y 27,14 GB (Apple).
- Plataformas soportadas: AMD Ryzen AI NPU XDNA2 (Strix Point y posteriores) en Linux (Windows mediante XRT, no verificado) y Apple Neural Engine en macOS 27 o superior con chips M1 a M5 y sus variantes c/s/d.
- GPU dedicadas: no aplica; el modelo esta disenado para NPU, no para CUDA ni ROCm.
- Opciones de despliegue: exclusivamente el runtime bonsaiai (`bonsaiai-chat -m Qwen4-35B-A3B`); no es compatible con transformers, llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (bonsaiai) | 35B | 3B | 131.072 | Apache 2.0 | NPU AMD XDNA2, Apple Neural Engine |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | 131.072 | Apache 2.0 | GPU (transformers, vLLM, etc.) |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos MoE de tamano similar no esta disponible en la informacion proporcionada; la unica comparacion fiable es con el checkpoint original del que deriva, que comparte arquitectura y licencia pero requiere GPU y no incluye las optimizaciones para NPU.

## Limitaciones y advertencias

- El modelo solo funciona con el runtime bonsaiai; no es un modelo transformers, llama.cpp ni ONNX, y el `config.json` incluido no es un config de transformers.
- La cuantizacion a 2 bits de los expertos en maquinas de 16 GB implica perdida de calidad respecto al checkpoint original; el propio autor recomienda 3 o 4 bits cuando la memoria lo permite.
- En configuraciones de 16 GB, parte de los expertos se leen de disco bajo demanda, lo que puede introducir latencia variable segun el almacenamiento.
- El soporte en Windows mediante XRT no ha sido verificado por el autor.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica en la documentacion disponible; deben evaluarse con el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen y conviene revisar los terminos originales.
- El repositorio completo ocupa 232,7 GB, aunque la descarga efectiva por maquina es de aproximadamente 27-29 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
