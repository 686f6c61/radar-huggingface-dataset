# n1jat0r/ai-terminal-gemma-ru-en

## Resumen

AI Terminal Gemma RU+EN es una adaptación del modelo google/gemma-3-270m-it realizada por el usuario n1jat0r para el proyecto AI Terminal, un programa escrito en pygame que se ejecuta en el navegador y se comunica con el modelo mediante wllama (llama.cpp compilado a WebAssembly/WebGPU). El modelo original es un transformer de la familia Gemma 3 de Google, ajustado para instrucciones y con un tamaño nominal de 270 millones de parámetros, aunque el checkpoint safetensors del repositorio declara 129,6 millones de parámetros efectivos.

La modificación principal consiste en el recorte del vocabulario: de los 262.144 tokens del modelo original se conservan 45.771, manteniendo todos los tokens cirílicos, los símbolos y los tokens latinos utilizados por un corpus en inglés, además de las piezas intermedias que el tokenizador SPM de llama.cpp necesita para reconstruirlos. El resultado es que el texto en ruso e inglés se tokeniza exactamente igual que en el modelo original y las probabilidades de salida coinciden, pero el archivo GGUF pasa de 253 MB a 100,6 MB.

Es relevante ahora porque demuestra una técnica de compresión poco habitual (poda del vocabulario y de la matriz de embeddings) orientada a despliegue en el navegador con recursos muy limitados. El modelo solo habla ruso e inglés, se distribuye bajo licencia Gemma y está pensado para inferencia local en cliente, no para servidores de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), ajustado para instrucciones |
| Parametros totales | 129.618.816 (safetensors del repo); modelo base nominal de 270M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (capas transformer); token_embd en Q8_0 |
| Idiomas soportados | Ruso (ru) e ingles (en) unicamente |
| Licencia | Gemma Terms of Use (uso comercial sujeto a dichos terminos) |
| Formato de pesos | GGUF (orientado a wllama / llama.cpp en WebAssembly y WebGPU) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 en su variante de 270M parámetros, ya ajustada para instrucciones por Google (sufijo -it). No se ha reentrenado: las capas transformer conservan los pesos originales de la cuantización Q4_K_M publicada por unsloth. La única intervención es la poda del vocabulario y de la tabla de embeddings de tokens.

El vocabulario se reduce de 262.144 a 45.771 tokens conservando todo el cirílico, los símbolos y los tokens latinos presentes en un corpus en inglés, más las piezas intermedias necesarias para el tokenizador SPM de llama.cpp. La matriz token_embd se mantiene en Q8_0 y solo conserva las filas de los tokens retenidos. Según el autor, el texto ruso e inglés se tokeniza de forma idéntica al original y las probabilidades de salida coinciden. No se documentan datos de entrenamiento adicionales, RLHF ni DPO específicos de esta adaptación.

## Capacidades

- Generación de texto conversacional en ruso e inglés, heredada del ajuste para instrucciones de Gemma 3 270M.
- Razonamiento básico y respuesta a instrucciones sencillas, limitado por el tamaño del modelo.
- Ejecución en navegador mediante wllama (llama.cpp en WebAssembly/WebGPU), sin servidor.
- Tokenización exacta en ruso e inglés equivalente al modelo original tras la poda del vocabulario.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).
- Multilingüismo restringido a ruso e inglés; el resto de idiomas no está soportado tras el recorte.

## Casos de uso

- Demo educativa de inferencia en navegador: el modelo se carga en una página web mediante wllama y responde a conversaciones sin backend, gracias a sus ~100 MB de tamaño.
- Prototipos de asistentes conversacionales en ruso o inglés: útil para validar flujos de chat multi-turno en entornos con recursos limitados antes de migrar a modelos mayores.
- Aplicaciones offline en cliente: al ejecutarse en WebAssembly, permite ofrecer un chat básico sin conexión ni coste de servidor, adecuado para kioscos o herramientas internas.
- Pruebas de integración de llama.cpp en WebGPU: sirve como banco de pruebas para medir latencia y consumo de memoria de un LLM pequeño en el navegador.
- Generación de texto corto en inglés o ruso para tareas de relleno, resúmenes breves o reformulación, donde la calidad de un modelo de 270M es suficiente.
- Investigación sobre poda de vocabulario: el repositorio documenta el procedimiento de recorte de tokens y embeddings, útil como referencia para comprimir otros modelos.
- Base para fine-tuning ligero en ruso o inglés: al ser un checkpoint pequeño y con vocabulario reducido, reduce el coste de adaptación en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 100-150 MB para el archivo GGUF Q4_K_M de 100,6 MB, más overhead del runtime.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en GPUs integradas, dado su tamaño.
- Opciones de despliegue: wllama (llama.cpp en WebAssembly/WebGPU) es el destino previsto; también es compatible con llama.cpp y con runtimes que acepten GGUF.
- Latencia y throughput estimados: no disponibles; dependerán del navegador, la GPU y la implementación WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AI Terminal Gemma RU+EN (este) | 129,6M (safetensors) / base 270M | No disponible | ru, en | Gemma | GGUF |
| google/gemma-3-270m-it | 270M | No disponible | Multilingue | Gemma | Safetensors, GGUF |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K (según model card pública) | Multilingue | Apache 2.0 | Safetensors, GGUF |
| SmolLM2-360M-Instruct | 360M | 8K (según model card pública) | Ingles principalmente | Apache 2.0 | Safetensors, GGUF |

La comparativa se limita a parámetros, contexto y licencia; no hay datos de rendimiento publicados para este modelo que permitan comparar calidad.

## Limitaciones y advertencias

- Modelo de 270M parámetros: capacidad de razonamiento, coherencia y conocimiento factual muy limitados; riesgo alto de alucinación.
- Vocabulario recortado a ruso e inglés: cualquier texto en otro idioma se tokeniza de forma degradada o no soportada.
- Solo se conservan los tokens latinos de un corpus en inglés concreto; dominios léxicos no cubiertos pueden tokenizarse de forma subóptima.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; es una versión modificada de Gemma y debe indicarse como tal.
- No se documentan evaluaciones de sesgo ni de seguridad específicas para esta adaptación.
- Sin datos publicados de benchmarks, contexto máximo ni latencia; no se recomienda para producción sin validación previa.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni de validación por terceros.
- Orientado a ejecución en navegador; el rendimiento depende de la disponibilidad de WebGPU en el cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/n1jat0r/ai-terminal-gemma-ru-en
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- wllama (llama.cpp en WebAssembly/WebGPU): https://github.com/ngxson/wllama
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
