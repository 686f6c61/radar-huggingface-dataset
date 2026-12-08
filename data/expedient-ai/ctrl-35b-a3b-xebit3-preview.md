# expedient-ai/CTRL-35B-A3B-XeBit3-Preview

## Resumen

CTRL-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Expedient, derivado del Qwen4-35B-A3B mediante post-entrenamiento orientado a responder preguntas sobre historia documentada a partir de registros fechados. La arquitectura declara 35.000 millones de parámetros totales con 3.000 millones activos por token y una ventana de contexto de 1 millón de tokens. La versión aquí descrita, CTRL-35B-A3B-XeBit3-Preview, es una cuantización de 3 bits (aproximadamente 3,3 bits por peso) empaquetada en el formato XeBit de Sergio Barrientos para GPUs Intel Arc de arquitectura Xe2.

El checkpoint corresponde a la época 1 del entrenamiento y se conserva como referencia: la versión final se publica por separado como expedient-ai/CTRL-35B-A3B. El interés técnico de esta build reside en el motor xe-serve, que descomprime los pesos en registros y aprovecha los motores matriciales de Xe2, junto con decodificación especulativa nativa mediante la cabeza MTP. Es, por tanto, una pieza relevante para quien quiera evaluar modelos MoE grandes sobre hardware Intel Arc en lugar de NVIDIA.

Cabe advertir una discrepancia entre la model card y los metadatos del repositorio: el autor declara 35B de parámetros totales, mientras que el recuento real de safetensors suma 5.343.028.387 parámetros, y el tamaño del repo (38,2 GB) se reparte entre 17,4 GB de decodificador y 20,8 GB de tabla n-gram. Además, la model card indica que la build todavía no se ha ejecutado en hardware Intel por parte de Expedient, por lo que las cifras de velocidad y calidad en Arc están pendientes de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y atención completa, hiper-conexiones, cabeza MTP y cabeza draft; derivado de Qwen4-35B-A3B |
| Parametros totales | 35B declarados en la model card; 5.343.028.387 según safetensors |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | XeBit3 (3 bits, ~3,3 bits por peso), rotación Hadamard, escalas de grupo 16; tabla n-gram en INT8; variantes XeBit4 y XeBit3.6m disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (XeBit empaquetado para Intel Xe2) más tabla n-gram `ngram_int8_row128.bin` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con 35B de parámetros y 3B activos por token que combina capas de atención lineal y capas de atención completa, hiper-conexiones, un experto compartido y una cabeza MTP (multi-token prediction) empleada para decodificación especulativa. El post-entrenamiento de Expedient se aplica sobre ese sustrato para especializarlo en preguntas sobre historia documentada, con datos y método detallados en la model card del checkpoint base. La model card menciona el uso de datos Arete y Propaganda_Eval de Nous Research en el proceso.

La build XeBit3 no reentrena el modelo: es una re-cuantización. Sergio Barrientos publicó Qwen4-35B-A3B-XeBit3 y Expedient re-cuantizó 250 proyecciones densas (las `in_proj_qkv`, `in_proj_z` y `out_proj` de la atención lineal en 30 capas, las `q/k/v/o_proj` de la atención completa en 10 capas y las `gate/up/down_proj` del experto compartido en 40 capas) a partir de los pesos de CTRL, manteniendo el mismo ancho de bits, bloque Hadamard de 128 y semilla de signo 101. El resto de tensores (expertos enrutados, router, hiper-conexiones, cabezas MTP y draft, tabla n-gram) se copian byte a byte del checkpoint de Barrientos. La diferencia principal es que las 250 proyecciones re-cuantizadas usan la búsqueda de escalas propia del formato sin calibración, en lugar de GPTQ sobre texto de calibración, y el coste de esa decisión no está medido.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas sobre historia documentada a partir de registros fechados.
- Razonamiento multi-paso y decodificación especulativa nativa mediante la cabeza MTP (`--mtp-k`).
- Capacidades de visión y lenguaje declaradas en la model card del modelo base (vision-language MoE), aunque no se detallan en esta build.
- Procesamiento de contexto muy largo: hasta 1M de tokens, adecuado para corpus documentales extensos.
- Servidor compatible con la API de OpenAI a través de xe-serve, con soporte de concurrencia (`--max-concurrent`).
- Ejecución multi-GPU con paralelismo tensorial (`--tp 2`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Consulta sobre archivo histórico: el modelo responde preguntas sobre eventos fechados apoyándose en su ventana de 1M tokens para ingerir cronologías o dossiers completos sin trocear.
- Asistente de investigación documental: se le pasa un conjunto de fuentes primarias y se le piden síntesis con referencias temporales, aprovechando el post-entrenamiento específico en registros fechados.
- Despliegue en estaciones Intel Arc: con xe-serve y una o dos Arc Pro B70 se puede servir el modelo en local para equipos que ya tienen hardware Intel y no quieren adquirir GPUs NVIDIA.
- Servicio interno compatible con OpenAI: el modo `serve` expone un endpoint que se integra con clientes existentes (SDK de OpenAI, LangChain) sin cambios de código.
- Evaluación de cuantización extrema: útil como banco de pruebas para medir la degradación de un MoE de 35B a 3 bits frente a BF16, con la referencia de divergencia KL publicada por Barrientos.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens y la decodificación especulativa permiten iteraciones multi-paso sobre documentos extensos con latencia reducida.
- Investigación sobre formatos XeBit: sirve para validar el pipeline de empaquetado y descompresión en registros de Xe2 y comparar con las variantes XeBit4 y XeBit3.6m.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible para este checkpoint. Los únicos datos numéricos aportados son de eficiencia y fidelidad de cuantización, medidos por Sergio Barrientos sobre el modelo base:

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL WikiText-2 vs BF16 | 0,1525 | Modelo base, tier XeBit |
| Throughput | 182,8 tok/s | Dos Arc Pro B70 con MTP-1, xe-serve v0.1.0 |
| Similitud coseno de reconstrucción | 0,996 | Tensores empaquetados decodificados vs pesos Qwen4 base |

No hay mediciones propias de esta build en hardware Intel: la model card indica explícitamente que Expedient aún no la ha ejecutado en Arc.

## Requisitos de hardware

- VRAM estimada: el decodificador XeBit3 ocupa 17,4 GB; la tabla n-gram INT8 ocupa 20,8 GB adicionales, aunque puede sustituirse por la tabla de 4 bits de Barrientos (9,5 GB) o transmitirse desde NVMe.
- GPU compatibles: Intel Arc Pro B50, B60, B65 y B70 (arquitectura Xe2). No está pensado para GPUs NVIDIA ni AMD en este formato.
- Configuración mínima: una GPU para inferencia básica; dos GPUs con `--tp 2` para servidor concurrente.
- RAM de sistema: hosts con 8-16 GB pueden transmitir la tabla n-gram desde NVMe con `--ngram-residency auto`.
- Despliegue: exclusivamente mediante xe-serve v0.3.1 o superior. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en este formato; para esos motores habría que usar las variantes GGUF o BF16 del mismo modelo.
- Latencia y throughput: 182,8 tok/s en dos Arc Pro B70 con MTP-1 según la medición del modelo base; sin cifras verificadas para esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-35B-A3B-XeBit3 | 35B declarados / 5,34B en safetensors | 3B | 1M | Apache-2.0 | Hugging Face, solo xe-serve |
| Qwen4-35B-A3B-XeBit3 (Barrientos) | 35B | 3B | 1M | Apache-2.0 | Hugging Face, xe-serve |
| CTRL-35B-A3B-Preview (BF16) | 35B | 3B | 1M | Apache-2.0 | Hugging Face, vLLM/TGI estándar |
| CTRL-35B-A3B-GGUF-Preview | 35B | 3B | 1M | Apache-2.0 | Hugging Face, llama.cpp/Ollama |

La comparación con modelos de otros fabricantes (por ejemplo, MoE de tamaño similar de Mistral o DeepSeek) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de época 1: no es la versión final; el autor lo conserva como revisión etiquetada y será reemplazado por el checkpoint definitivo.
- Sin validación en hardware Intel por parte de Expedient: velocidad y calidad en Arc están pendientes de medición.
- Discrepancia de parámetros: la model card declara 35B, pero los safetensors suman 5,34B; conviene verificar la estructura real antes de dimensionar infraestructura.
- Cuantización sin calibración en 250 proyecciones densas: el impacto en calidad frente al checkpoint de Barrientos (que usó GPTQ) no está medido.
- Riesgo de alucinación en contenido histórico: aunque el modelo está especializado en registros fechados, no se documentan mecanismos de verificación ni citación de fuentes.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera del inglés sin evaluación previa.
- Dependencia de un único motor (xe-serve) y de un formato propietario (XeBit): no hay portabilidad a vLLM, llama.cpp u Ollama sin cambiar de checkpoint.
- La tabla n-gram INT8 de 20,8 GB puede dominar los requisitos de memoria; en hosts pequeños obliga a streaming desde NVMe, con impacto en latencia.
- Licencia Apache-2.0 permite uso comercial, pero el modelo hereda las limitaciones y sesgos del Qwen4-35B-A3B subyacente, no documentados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3-Preview
- Modelo base (BF16): https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Versión final: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Variante GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- Variante MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- Variante MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- Variante XeBit4: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4-Preview
- Variante XeBit3.6m: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m-Preview
- Checkpoint XeBit3 de Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
- Tabla n-gram 4-bit: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Código de empaquetado: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección CTRL: https://huggingface.co/expedient-ai
