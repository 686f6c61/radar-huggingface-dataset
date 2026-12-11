# Brianhero23/PebbleLM-V1-80M-Release-GGUF

## Resumen

PebbleLM-V1-80M es un modelo de lenguaje compacto de 80.239.680 parámetros, entrenado desde cero por el desarrollador independiente Brianhero23. Sigue una arquitectura estilo Llama-3 "profunda y estrecha": 20 capas con dimensión de modelo 576, atención con GQA (9 cabezas de consulta y 3 de clave/valor), FFN SwiGLU de 1536 y embeddings atados. El modelo se presenta como un asistente conversacional llamado Pebble, exclusivamente en inglés, y se distribuye como snapshot del checkpoint final de SFT convertido a GGUF.

La relevancia del modelo reside en su escala: demuestra que es posible entrenar un asistente conversacional coherente desde cero con un presupuesto de cómputo de una sola GPU (RTX PRO 6000 de 96 GB) y un pipeline de tres fases (pretraining de ~70B tokens, SFT de ~20B tokens y un refresco de ~1B tokens en matemáticas, ciencia y código). Con 2.048 tokens de contexto y un vocabulario BPE personalizado de 16.384 entradas, está pensado para ejecutarse en hardware modesto, incluyendo CPU y GPUs de gama baja.

El modelo se publica bajo licencia Apache-2.0 y compite directamente en el segmento de modelos sub-200M (Gemma 3 270M, GPT-2 124M, SmolLM2 135M), donde sus resultados son mixtos: supera a Gemma 3 270M y GPT-2 124M en la media de cinco benchmarks, pero queda por detrás de SmolLM2 135M en prácticamente todas las tareas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama-3 (20 capas, d_model 576, GQA 9Q/3KV, head_dim 64, SwiGLU 1536, RMSNorm ε=1e-5, embeddings atados) |
| Parametros totales | 80.239.680 (80,24 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (RoPE θ = 500.000) |
| Tipos de cuantizacion | FP16 (f16) y Q8_0 en GGUF; el repo safetensors permite otras conversiones |
| Idiomas soportados | inglés únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (f16 y Q8_0) y safetensors en el repo hermano `Brianhero23/PebbleLM-V1-80M-Release` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con un diseño desproporcionadamente profundo para su tamaño: 20 capas con solo 576 dimensiones de modelo, lo que concentra capacidad en la profundidad frente al ancho. Emplea Grouped-Query Attention con 9 cabezas de consulta y 3 de clave/valor (ratio 3:1), head_dim de 64, FFN SwiGLU de 1536, normalización RMSNorm con epsilon 1e-5, embeddings atados entre entrada y salida, y RoPE con theta 500.000. El vocabulario es un BPE byte-level personalizado de 16.384 entradas, orientado al inglés.

El entrenamiento se realizó desde cero en una única RTX PRO 6000 (96 GB) y consta de tres fases. La primera es un pretraining de aproximadamente 70B tokens sobre FineWeb-Edu, C4, Wikipedia, Cosmopedia, OpenWebMath, FineMath, OpenMathInstruct y CodeParrot, empaquetados en bloques de 2.048 tokens con pérdida sobre todos los tokens. La segunda es un SFT de ~20B tokens sobre SmolTalk, UltraChat, Tulu-3, OpenHermes, OpenOrca, SlimOrca, Nemotron, Alpaca, Dolly, problemas matemáticos (GSM8K, MetaMathQA, orca-math, OpenMathInstruct), aritmética sintética y fuentes de small-talk e identidad, con pérdida solo en turnos del asistente y un system prompt canónico único. La tercera fase es un refresco de ~1B tokens de matemáticas de forma cerrada ("Final answer: N"), ciencia, código y diálogo para recuperar conocimiento del mundo sin degradar la conversación. No se menciona uso de RLHF ni DPO en el checkpoint publicado (los repos de DPO permanecen privados).

## Capacidades

- Generación de texto conversacional en inglés con una persona definida (Pebble) y un system prompt canónico.
- Razonamiento aritmético básico y resolución de problemas matemáticos de forma cerrada, entrenado explícitamente aunque con fiabilidad limitada.
- Conocimiento introductorio de ciencia y código, reforzado en la fase de refresco de ~1B tokens.
- Soporte de plantilla de chat estilo Llama-3 (`<|im_start|>` / `<|im_end|>`) para conversaciones multi-turno.
- Ejecución en llama.cpp y Ollama mediante los ficheros GGUF y el Modelfile incluidos.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido (etiquetas think) según la información disponible.
- Capacidad multilingüe nula más allá del inglés: vocabulario y corpus son exclusivamente ingleses.

## Casos de uso

- Asistente conversacional ligero en local: el modelo cabe en menos de 200 MB en FP16 y ~86 MB en Q8_0, por lo que puede ejecutarse en CPU, Raspberry Pi o móviles mediante llama.cpp para diálogos de dominio acotado y sin requisitos de privacidad en la nube.
- Prototipado educativo de pipelines de entrenamiento: sirve como referencia reproducible de un ciclo completo pretraining → SFT → refresco sobre una sola GPU, útil para investigadores que quieran replicar la receta con presupuesto limitado.
- Generación de texto de relleno y small-talk: adecuado para chatbots de acompañamiento, respuestas de FAQ o generación de diálogo sintético en inglés donde la precisión factual no sea crítica.
- Filtrado y clasificación por perplejidad: al ser un modelo pequeño y rápido, puede emplearse para puntuar la fluidez de textos en inglés o como componente de un ensemble de detección de texto generado.
- Base para fine-tuning específico de dominio: con 80M parámetros y licencia Apache-2.0, es un punto de partida barato para adaptar a tareas concretas (atención al cliente de nicho, generación de descripciones) con un solo GPU consumer.
- Pruebas de integración de llama.cpp/Ollama en CI: su reducido tamaño permite incluirlo en tests automatizados de pipelines de despliegue de modelos sin coste de infraestructura significativo.
- Benchmarking de juguete y evaluación de harnesses: útil como modelo de control en experimentos de evaluación comparativa a pequeña escala.

## Benchmarks y rendimiento

Resultados zero-shot sobre splits de test completos, con scoring de log-verosimilitud de las opciones de respuesta (acc_norm donde la tarea lo define), medidos con el mismo harness para todos los modelos según la model card:

| Modelo | ARC-e | ARC-c | HellaSwag | PIQA | WinoGrande | OpenBookQA | LAMBADA | MMLU | GSM8K | avg 5 |
|---|---|---|---|---|---|---|---|---|---|---|
| PebbleLM-V1-80M | 41,5 | 25,1 | 31,4 | 61,0 | 51,6 | 29,0 | 27,1 | 25,4 | 0,3 | 42,1 |
| Gemma 3 270M | 35,4 | 22,6 | 32,9 | 57,6 | 49,7 | 27,0 | 14,4 | 23,9 | 1,1 | 39,6 |
| GPT-2 124M | 39,5 | 22,4 | 31,0 | 62,2 | 50,2 | 26,4 | 31,1 | 22,9 | 0,9 | 41,0 |
| SmolLM2 135M | 58,4 | 29,1 | 43,0 | 68,5 | 50,6 | 32,4 | 42,8 | 24,5 | 2,2 | 49,9 |

`avg 5` corresponde a la media de ARC-e, ARC-c, HellaSwag, PIQA y WinoGrande. GSM8K es generativo y se ejecuta con la plantilla de chat para este checkpoint de SFT. No se han publicado datos de latencia ni throughput en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~161 MB en FP16 y ~86 MB en Q8_0 para los pesos; el consumo real depende del contexto (2.048 tokens) y de la implementación, pero en la práctica cabe en cualquier GPU con al menos 1 GB libre.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) e incluso aceleradores integrados; no requiere A100 ni H100. El entrenamiento original se realizó en una RTX PRO 6000 de 96 GB, pero la inferencia es trivial.
- Cabe en GPU consumer y en CPU: puede ejecutarse en Raspberry Pi, portátiles sin GPU dedicada y dispositivos móviles mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido) y transformers con los pesos safetensors del repo hermano. No se menciona soporte verificado para vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera que sea de decenas a cientos de tokens por segundo en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | avg 5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PebbleLM-V1-80M | 80,24 M | 2.048 | 42,1 | Apache-2.0 | GGUF + safetensors en HF |
| SmolLM2 135M | 135 M | 8.192 (según model card pública de HuggingFace) | 49,9 | Apache-2.0 | HF, GGUF, transformers |
| Gemma 3 270M | 270 M | 32.768 (según model card pública de Google) | 39,6 | Gemma Terms of Use | HF, GGUF, Ollama |
| GPT-2 124M | 124 M | 1.024 | 41,0 | MIT (pesos originales) | HF, ampliamente soportado |

PebbleLM-V1-80M ofrece el menor número de parámetros del grupo y una licencia permisiva, pero pierde frente a SmolLM2 135M en todas las tareas individuales y en la media. Su ventaja principal es el tamaño reducido (menos de la mitad de parámetros que SmolLM2) y una licencia Apache-2.0 sin restricciones adicionales, frente a los términos de uso de Gemma 3.

## Limitaciones y advertencias

- Solo inglés: el vocabulario y todo el corpus de entrenamiento son ingleses, por lo que el rendimiento en otros idiomas es esencialmente nulo.
- Conocimiento del mundo muy limitado: con 80M parámetros y un vocabulario de 16k, ARC-c, MMLU y OpenBookQA se sitúan cerca del techo de los modelos pequeños.
- Aritmética poco fiable: aunque se entrena explícitamente, solo es fiable en operaciones simples; GSM8K zero-shot (0,3) está muy lejos de ser útil.
- Riesgo de alucinación y sesgos: la model card advierte que el texto generado puede ser incorrecto o sesgado y que no es apto para usos críticos de seguridad.
- Contexto corto: 2.048 tokens limitan conversaciones largas y el procesamiento de documentos extensos.
- Sin tool calling ni capacidades de agente: no es adecuado para pipelines que requieran invocación de funciones o razonamiento multi-paso verificado.
- Licencia Apache-2.0 permite uso comercial, pero los corpus de entrenamiento conservan sus licencias originales, lo que puede introducir obligaciones adicionales según la procedencia de los datos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni garantías de mantenimiento.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Brianhero23/PebbleLM-V1-80M-Release-GGUF
- Hugging Face (safetensors): https://huggingface.co/Brianhero23/PebbleLM-V1-80M-Release
- Repositorio de entrenamiento (base, SFT, DPO): privados, no disponibles públicamente
- Paper, blog o demo: no disponibles en la información proporcionada
