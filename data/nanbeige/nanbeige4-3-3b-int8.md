# Nanbeige/Nanbeige4.3-3B-INT8

## Resumen

Nanbeige4.3-3B-INT8 es la versión cuantizada a 8 bits del modelo Nanbeige4.3-3B, desarrollado por Nanbeige. Se trata de un modelo de lenguaje de tipo transformer denso con aproximadamente 3.000 millones de parámetros no de embedding (4.170 millones totales incluyendo embeddings, según los pesos en safetensors) y una ventana de contexto que alcanza los 524.288 tokens (512K). Resuelve el problema de desplegar un modelo de razonamiento y uso de herramientas de contexto largo con un coste de memoria notablemente reducido respecto al checkpoint en BF16.

La relevancia de esta variante reside en su método de cuantización: no es un simple post-training quantization, sino que combina protección de capas sensibles en precisión mixta con QAD (quantization-aware distillation) y RL-QAT en línea. El resultado son pesos INT8 dinámicos por token en activaciones y por canal en pesos (w8a8_int8), manteniendo determinadas capas sensibles en BF16, junto con una caché KV en fp8_e4m3. El checkpoint ocupa 5,01 GiB, frente a los 10,8 GB del repositorio completo con todos los formatos.

El modelo está pensado para servir con SGLang en GPUs NVIDIA Ampere, Ada Lovelace y Hopper, y soporta modos de razonamiento (thinking) activables, tool calling y conversaciones multi-turno con preservación de trazas de razonamiento. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica detalle adicional en la informacion disponible) |
| Parametros totales | 4.169.800.704 (incluyendo embeddings); ~3B no de embedding |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 524.288 tokens (512K) |
| Tipos de cuantizacion | INT8 (w8a8_int8, dinamica, con capas sensibles en BF16); KV cache fp8_e4m3. Existen variantes FP8, INT4 y GGUF del mismo modelo base |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

La información disponible confirma que Nanbeige4.3-3B es un transformer denso con unos 3.000 millones de parámetros no de embedding y soporte de contexto de hasta 512K tokens. No se detalla en la model card la composición exacta del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO sobre el modelo base; estos datos figuran como no disponibles.

La innovación técnica destacable de esta variante es el proceso de cuantización: entrenamiento con protección de sensibilidad en precisión mixta (capas sensibles conservadas en BF16), QAD (quantization-aware distillation) y RL-QAT en línea (quantization-aware training con refuerzo durante el proceso). Las activaciones se cuantizan dinámicamente por token en INT8 y los pesos por canal en INT8, mientras que la caché KV se almacena en fp8_e4m3. El modelo base incorpora además un modo de razonamiento con etiquetas think, activable mediante la plantilla de chat.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo thinking activable (`enable_thinking`) y modo rápido sin razonamiento.
- Tool calling / function calling, con formatos de llamada `xml` (recomendado) y `json`.
- Uso en agentes: soporte de conversaciones multi-turno con preservación de trazas de razonamiento (`preserve_thinking`) para tareas de herramientas, ofimática y agentes de código.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos y sesiones de agente prolongadas.
- Capacidades multilingües limitadas a inglés y chino.
- Razonamiento matemático y de sentido común (el ejemplo de la model card plantea comparar 9.11 y 9.8).
- No se mencionan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Agentes de código multi-turno: con `preserve_thinking=True` y 65.536 tokens máximos de generación en escenarios agénticos, el modelo mantiene el hilo de razonamiento entre llamadas a herramientas, lo que encaja en pipelines de CI/CD y asistentes de programación.
- Automatización de oficina con herramientas: el soporte de tool calling en formato `xml` y la preservación de trazas permiten encadenar acciones sobre documentos y APIs en flujos de trabajo administrativos.
- Atención al cliente con contexto largo: la ventana de 512K tokens permite incluir historiales de conversación extensos o bases de conocimiento completas en el prompt sin truncar.
- Análisis de documentos largos en inglés o chino: resúmenes y extracción de información sobre contratos, informes o expedientes que superan la ventana de modelos de 8K-32K.
- Razonamiento matemático y QA de precisión: el modo thinking con temperatura 0,6 y top_p 0,95 está orientado a tareas que requieren cadenas de razonamiento verificables.
- Despliegue en infraestructura modesta: con 5,01 GiB de checkpoint INT8 y KV cache fp8, cabe en GPUs de 24 GB como la RTX 4090, lo que permite servir un modelo de contexto largo en hardware de consumo o de gama media profesional.
- Servicio de API compatible con OpenAI: mediante SGLang con `--reasoning-parser nanbeige` y `--tool-call-parser nanbeige`, se integra como backend en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint INT8 ocupa 5,01 GiB; con caché KV en fp8_e4m3 y overhead de runtime, el consumo total parte de aproximadamente 7-9 GB para contextos moderados y crece con la longitud de contexto.
- GPUs soportadas oficialmente: NVIDIA Ampere (A100, A800, RTX 3090), Ada Lovelace (L40S, RTX 4090) y Hopper (H100, H800, H20).
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) y RTX 4090 (24 GB) con `--tp-size 1`.
- Motor de despliegue: SGLang es el único motor indicado en la model card; requiere `--trust-remote-code` y `--kv-cache-dtype fp8_e4m3`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-INT8 | ~3B no embedding (4,17B totales) | 512K | INT8 w8a8 + KV fp8 | Apache 2.0 | Servido con SGLang |
| Nanbeige4.3-3B (BF16) | ~3B no embedding | 512K | BF16 | Apache 2.0 | Mismo modelo sin cuantizar |
| Nanbeige4.3-3B-FP8 | ~3B no embedding | 512K | FP8 | Apache 2.0 | Variante FP8 del mismo modelo |
| Nanbeige4.3-3B-INT4 | ~3B no embedding | 512K | INT4 | Apache 2.0 | Variante INT4 del mismo modelo |

No se dispone de datos de benchmarks ni de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano u otras lenguas no está garantizado ni documentado.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en modo no-thinking.
- Sesgos: no se detalla ningún análisis de sesgos en la model card.
- Cuantización: aunque se usa QAD y RL-QAT, la cuantización INT8 puede degradar ligeramente tareas sensibles; las capas más sensibles se mantienen en BF16 precisamente para mitigarlo, pero no se publican métricas de la pérdida de calidad.
- Dependencia de SGLang: el formato INT8 con `custom_code` requiere `trust_remote_code` y está validado solo para SGLang; otros motores (vLLM, llama.cpp, TGI) no están indicados para esta variante.
- Contexto largo: los 512K tokens son el máximo teórico; el coste de memoria de la caché KV crece con la longitud y puede limitar el despliegue real en GPUs de 24 GB.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las dependencias de `custom_code` y del tokenizador incluidas en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Modelo base BF16: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante FP8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-FP8
- Variante INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Variante GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Variante Dflash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Organización en Hugging Face: https://huggingface.co/Nanbeige
- Organización en ModelScope: https://modelscope.cn/organization/nanbeige
- Repositorio GitHub: https://github.com/Nanbeige/
- Discord: https://discord.gg/H6pNjbt8Ad
- Twitter/X: https://x.com/nanbeige
