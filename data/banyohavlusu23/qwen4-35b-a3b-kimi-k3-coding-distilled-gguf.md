# banyohavlusu23/Qwen4-35B-A3B-Kimi-K3-Coding-Distilled-GGUF

## Resumen

Qwen4-35B-A3B-Kimi-K3-Coding-Distilled-GGUF es un ajuste fino (finetune) de tipo LoRA sobre el modelo base Qwen/Qwen4-35B-A3B, destilado a partir de trazas de codigo y depuracion generadas por Kimi K3 y publicadas en el dataset `greghavens/kimi-k3-coding-and-debugging-traces`. Lo desarrolla el usuario de Hugging Face banyohavlusu23 y se distribuye bajo licencia Apache 2.0. El objetivo es especializar el modelo base en tareas de generacion y depuracion de codigo dentro de flujos de agentes, aprovechando la arquitectura MoE del original.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 35.896.231.808 parametros totales y 3.000 millones de parametros activos por token (de ahi el sufijo A3B). Incorpora componentes GatedDeltaNet y una tabla de embeddings por capa (PLE/Engram) de 20.5B parametros que, en esta release, se distribuye como shard independiente y se reutiliza entre cuantizaciones.

Esta ficha cubre la version en formato GGUF, publicada en diciembre de 2026, que incluye cuantizaciones Q4_K_M, IQ4_XS y Q3_K_M, ademas del adaptador LoRA en BF16. Es relevante para desarrolladores que quieran desplegar un agente de codigo local con llama.cpp, OpenCode o Cline, aunque el autor advierte de que no ha sido evaluado de forma independiente en leaderboards publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet y tabla PLE (Engram) por capa |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de llama-server; no confirmado como maximo oficial) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q3_K_M (backbone); PLE en Q8_0 o IQ4_NL; LoRA en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone y PLE) y safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE que combina atencion clasica con capas GatedDeltaNet y una tabla de embeddings por capa (PLE, tambien llamada Engram) de 20.5B parametros. El ajuste fino se realizo como un LoRA nativo en BF16 de una sola epoca, con rango 32 y alpha 32, tasa de aprendizaje 5e-5 con decaimiento coseno, batch efectivo de 8 y los routers del MoE congelados. Los modulos objetivo del LoRA fueron la atencion, GatedDeltaNet y el experto compartido (shared_expert). El merge se hizo capa por capa acumulando en FP32 y volcando a shards BF16.

El entrenamiento uso 400 trayectorias curadas del dataset de trazas de codigo y depuracion de Kimi K3, con longitud maxima de secuencia de 4096 tokens y enmascaramiento de perdida solo sobre tokens del asistente. La progresion de la perdida reportada por el autor es de 0.8353 a 0.4218 en 50 pasos de optimizador. Como innovacion practica, la release separa la tabla PLE del backbone (`--no-ple`) para que el shard de embeddings se descargue una sola vez y se reutilice entre cuantizaciones, lo que reduce el tamano total de descarga.

## Capacidades

- Generacion de codigo y depuracion: especializado en trayectorias de codigo y debugging destiladas de Kimi K3.
- Razonamiento multi-paso orientado a agentes de codigo, con soporte de modo de razonamiento configurable (`reasoning_effort`).
- Tool calling / function calling nativo mediante XML `<tool_call><function=...>`, activable con `--jinja` en llama.cpp.
- Integracion con agentes de codigo como OpenCode, Cline y Roo.
- Capacidades multilingues: no disponibles (no declaradas en la model card).
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento (thinking): soportado mediante etiquetas think del template nativo, con opcion de desactivar la preservacion del razonamiento para turnos mas rapidos.

## Casos de uso

- Asistente de codigo en local: desplegado con llama-server y `--jinja`, el modelo puede resolver tareas de generacion y refactorizacion en el editor mediante OpenCode o Cline, aprovechando su especializacion en trayectorias de codigo.
- Depuracion automatizada: el ajuste sobre trazas de debugging permite al modelo analizar errores, proponer correcciones y verificar cambios en un bucle de agente multi-paso.
- Integracion en pipelines de CI/CD: con tool calling XML puede invocarse como paso de revision de codigo o generacion de parches dentro de un flujo automatizado.
- Agente de terminal: el modo de razonamiento configurable permite equilibrar latencia y profundidad segun la tarea, util para asistentes de shell que ejecutan comandos y leen salidas.
- Prototipado con presupuesto de VRAM ajustado: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el backbone en GPUs de consumo, reutilizando el shard PLE Q8_0 entre modelos.
- Evaluacion de destilaciones comunitarias: util para investigadores que quieran comparar el efecto de la destilacion de trazas de Kimi K3 sobre un MoE de 35B con 3B activos.
- Servicio de generacion de texto conversacional: la pipeline text-generation y el formato GGUF permiten montar un endpoint compatible con la API de OpenAI mediante llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la release no ha sido evaluada de forma independiente en leaderboards publicos y que solo se verifico mediante pruebas de humo (smoke testing) con llama-server.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 59.1 GB, pero la descarga por cuantizacion es menor. El backbone Q4_K_M mas el shard PLE Q8_0 (~20.8 GB) requiere del orden de 40-45 GB de VRAM para contexto largo; IQ4_XS reduce algo el peso del backbone; Q3_K_M es la opcion mas ligera. Cifras exactas por fichero no disponibles.
- GPU recomendadas: A100 80 GB o H100 para contexto completo de 65.536 tokens; RTX 4090 (24 GB) solo con cuantizaciones bajas y contexto reducido, probablemente insuficiente para el backbone completo mas PLE en Q8_0.
- GPU de consumo: Q3_K_M con PLE IQ4_NL (~11.5 GB) es la combinacion mas viable, aunque el backbone adicional puede exceder 24 GB; verificar antes de desplegar.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `--jinja`, `--cache-type-k q8_0` y `--cache-type-v q8_0`. Tambien compatible con endpoints tipo OpenAI. vLLM, TGI u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El autor sugiere `--no-reasoning-preserve` o `reasoning_effort: low` para turnos mas rapidos en VRAM baja.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Kimi-K3-Coding-Distilled (este) | 35.9B | ~3B | 65.536 (config.) | Apache 2.0 | GGUF + LoRA BF16 |
| Qwen/Qwen4-35B-A3B (base) | 35.9B | ~3B | no disponible | Apache 2.0 | safetensors |
| Otras destilaciones de codigo sobre Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No ha sido evaluado en leaderboards publicos; el autor solo realizo pruebas de humo con llama-server.
- Entrenado con solo 400 trayectorias y una epoca, con `max_seq=4096`; el ajuste puede ser limitado y no cubrir dominios de codigo fuera del dataset.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado de forma verificada en esta release.
- Idiomas soportados no declarados; el comportamiento multilingue no esta garantizado.
- La tabla PLE se distribuye por separado y debe descargarse aparte; usar el backbone sin el shard PLE correcto impedira la inferencia.
- El contexto de 65.536 tokens es el valor del ejemplo de despliegue, no un maximo oficial confirmado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del dataset de trazas de Kimi K3 y del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una release comunitaria sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Kimi-K3-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/greghavens/kimi-k3-coding-and-debugging-traces
- Shard PLE Q8_0 recomendado: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Articulo de referencia sobre vibe coding (resultado de busqueda): https://blog.darkthread.net/blog/vibe-coding-case/
