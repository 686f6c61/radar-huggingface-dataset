# I-am-pakistani/Auden-v1-Release

## Resumen
Auden v1.2 es un modelo de lenguaje de aproximadamente 300 millones de parametros, desarrollado desde cero por Abubakar (usuario I-am-pakistani) en Pakistan y publicado en diciembre de 2026. Se trata de un proyecto de entrenamiento propio con arquitectura personalizada (`AudenModel`, `AudenConfig`) implementada en PyTorch, orientado a un caso de uso bilingue ingles-urdu.

El modelo se distribuye como pesos de ajuste supervisado (SFT) en un unico fichero `auden_v1_sft.pt`, junto con el codigo de la arquitectura, un tokenizador basado en `HuggingFaceTB/cosmo2-tokenizer` y la configuracion asociada. Su relevancia radica en ser un ejemplo de entrenamiento completo desde cero en un entorno con recursos limitados, con soporte explicito para urdu, un idioma poco representado en los modelos open source habituales.

El repositorio ocupa 1,4 GB y no registra descargas ni likes en el momento de la consulta, por lo que se trata de un lanzamiento inicial con poca validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizada (`AudenModel`, `AudenConfig`) implementada en PyTorch |
| Parametros totales | ~300 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`auden_v1_sft.pt`) |

## Arquitectura y entrenamiento
Auden v1.2 emplea una arquitectura de transformer personalizada definida en el fichero `auden_6h_pretrain.py`, con clases propias `AudenModel` y `AudenConfig`. El autor indica que el modelo fue construido y entrenado desde cero, con un preentrenamiento de aproximadamente seis horas segun sugiere el nombre del script, seguido de un ajuste supervisado (SFT) cuyos pesos son los que se publican en `auden_v1_sft.pt`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas como RLHF o DPO, ni sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). El tokenizador es una copia de `HuggingFaceTB/cosmo2-tokenizer`. El formato de prompt documentado es `<|user|>` seguido del mensaje y `<|assistant|>` para la respuesta.

## Capacidades
- Generacion de texto en ingles y urdu, con formato de conversacion basado en etiquetas `<|user|>` y `<|assistant|>`.
- Ajuste supervisado (SFT) orientado a seguir instrucciones en formato de dialogo.
- Capacidad multilingue limitada a los dos idiomas declarados (en, ur).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- No se documentan capacidades especificas de codigo o matematicas.

## Casos de uso
- Generacion de texto en urdu para contenidos locales: el modelo puede producir respuestas en urdu en un formato de chat sencillo, lo que resulta util para prototipos de asistentes dirigidos a hablantes de ese idioma, un nicho poco cubierto por modelos open source.
- Prototipado de chatbots bilingues ingles-urdu: con el formato `<|user|>`/`<|assistant|>` se puede integrar en un servidor de inferencia basico para experimentar con conversaciones multi-turno, siempre que se valide la calidad de las respuestas.
- Investigacion academica sobre entrenamiento desde cero: al incluir el codigo de la arquitectura (`auden_6h_pretrain.py`) y la configuracion, sirve como material de estudio para reproducir o adaptar un pipeline de preentrenamiento y SFT de ~300M de parametros.
- Educacion y formacion en IA: el repositorio expone de forma transparente arquitectura, tokenizador y pesos, lo que facilita su uso en cursos o talleres sobre construccion de modelos de lenguaje.
- Experimentos de ajuste fino (fine-tuning) en hardware de consumo: con ~300M de parametros, el modelo es manejable para fine-tuning en una GPU consumer, por ejemplo para adaptarlo a dominios concretos en ingles o urdu.
- Evaluacion comparativa de tokenizadores multilingues: al usar `cosmo2-tokenizer`, puede emplearse para medir el comportamiento de ese tokenizador en urdu frente a alternativas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y KV cache; en fp16/bf16, alrededor de 600 MB de pesos.
- Cabe en GPU consumer: cualquier GPU con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) es suficiente en fp16; en fp32 se recomienda al menos 6 GB.
- GPU recomendadas para entrenamiento o fine-tuning: RTX 3090, RTX 4090 o A100 para ajustes con lotes mayores; para inferencia basta una GPU consumer.
- Opciones de despliegue: al publicarse solo en formato PyTorch (`.pt`) con arquitectura personalizada, no hay soporte directo conocido en vLLM, llama.cpp, Ollama o TGI; el despliegue requeriria cargar el modelo con el codigo `auden_6h_pretrain.py` en un entorno PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Auden v1.2 | ~300M | no disponible | en, ur | Apache 2.0 | PyTorch (.pt) | Repo HF con 0 descargas |
| Qwen2.5-0.5B | ~500M | 32K | multilingue | Apache 2.0 | safetensors, GGUF | Ampliamente adoptado |
| SmolLM2-360M | ~360M | 8K | en (principalmente) | Apache 2.0 | safetensors, GGUF | Ampliamente adoptado |
| Gemma 3 270M | ~270M | no disponible | multilingue | Gemma license | safetensors | Disponible en HF |

Auden se diferencia de estas alternativas por su soporte explicito de urdu y por publicar el codigo de arquitectura propia, pero carece de formatos GGUF/safetensors estandar, de benchmarks publicados y de adopcion verificable.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; al ser un modelo entrenado con datos no documentados, el riesgo de sesgos en ingles y urdu no puede evaluarse.
- Riesgo de alucinacion: alto en ausencia de benchmarks y de datos de entrenamiento; no hay evidencia publicada de calidad factual.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte se limita a ingles y urdu.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no incluye avisos sobre datos de entrenamiento ni sobre posibles derechos de terceros en el corpus utilizado.
- Caveats para produccion: los pesos solo estan en formato PyTorch con arquitectura personalizada, sin integracion conocida en motores de inferencia estandar; el repo tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad; el prompt format requiere etiquetas `<|user|>` y `<|assistant|>` y no se documenta el comportamiento fuera de ese formato.

## Enlaces
- Hugging Face: https://huggingface.co/I-am-pakistani/Auden-v1-Release
- Tokenizador referenciado: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
