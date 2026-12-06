# Manprot/MP-01-100M-Chat

## Resumen

MP-01-100M-Chat es la variante conversacional de MP-01-100M, un modelo de lenguaje de 100,6 millones de parámetros entrenado desde cero por el equipo Manprot. Se trata de un transformer decoder-only autoregresivo de 18 capas y anchura 640, disenado para ejecutarse en CPU o en GPUs de consumo modestas. El modelo parte de un preentrenamiento de aproximadamente 11,36 mil millones de tokens en ingles (web, enciclopedico, educativo, matematicas y codigo) y anade dos fases de ajuste fino: una conversacional y otra conjunta que recupera puntuaciones de benchmarks y WinoGrande sin perder la capacidad de chat.

Su relevancia radica en ser un modelo de investigacion pequeno, con licencia Apache 2.0 y pesos en bf16 de apenas 201 MB, lo que permite experimentar con arquitecturas propias y despliegues en hardware muy limitado. No obstante, el propio autor advierte que es un modelo de investigacion que comete numerosos errores factuales y que no debe considerarse una alternativa a modelos de mayor escala.

La arquitectura emplea grouped-query attention con 10 cabezas de consulta y 5 de clave-valor, QK-norm, capas feed-forward SwiGLU con 1.664 unidades ocultas y embeddings atados. El vocabulario es byte-level BPE de 32.768 tokens y la ventana de contexto es de 2.048 tokens, suficiente para conversaciones cortas pero limitada para tareas de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo (18 capas, anchura 640, GQA 10/5 cabezas, QK-norm, SwiGLU, embeddings atados) |
| Parametros totales | 100.623.744 (100,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | bf16 (pesos oficiales); ejecutable en bf16 o fp32; no se documentan cuantizaciones GGUF/INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (pesos); MIT (codigo de inferencia) |
| Formato de pesos | safetensors (bf16), biblioteca propia `vbq` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 18 capas, dimension 640, atencion grouped-query con 10 cabezas de consulta y 5 de clave-valor, QK-norm para estabilidad, feed-forward SwiGLU con 1.664 unidades ocultas y embeddings atados entre entrada y salida. El vocabulario es byte-level BPE de 32.768 tokens y la ventana de contexto alcanza 2.048 tokens. No utiliza `transformers`; requiere la biblioteca propia `vbq` y el script `run.py` para inferencia.

El entrenamiento consta de varias fases. El preentrenamiento se realizo sobre unos 11,15 mil millones de tokens en ingles (web, enciclopedico, educativo, matematicas y codigo), comenzando con un modelo de 75M que posteriormente se amplio a 100M. Sobre esa base se aplico un ajuste fino conversacional de 0,18B tokens con datasets publicos de chat, seguido de una fase de expansion (4,37B tokens), un cooldown (2,10B tokens) y una actualizacion cientifica (70,4M tokens) que incluye ajuste fino de QA y un ajuste fino de ranking de opciones para benchmarks (5,7M tokens). No se documenta el uso de RLHF o DPO en la informacion disponible; el ajuste parece basado en datos supervisados de chat y benchmarks.

## Capacidades

- Generacion de texto autoregresiva en ingles, tanto en modo conversacional como en continuacion de texto libre.
- Conversacion multi-turno basica, con soporte para preguntas y respuestas simples.
- Aritmetica basica (el autor menciona explicitamente "basic arithmetic", por ejemplo sumas como 12 + 29).
- Razonamiento limitado y respuesta a preguntas factuales sencillas, con alta tasa de error segun el propio autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documenta vision, audio ni modo thinking.

## Casos de uso

- Experimentacion con arquitecturas propias: investigadores pueden estudiar el diseno de GQA con QK-norm y SwiGLU en un modelo de 100M sin necesidad de infraestructura grande, gracias a sus 201 MB de pesos en bf16.
- Prototipado de chatbots en CPU: el modelo cabe en cualquier CPU y requiere aproximadamente 1 GB de memoria en GPU, lo que permite desplegar un asistente conversacional basico en entornos sin acelerador.
- Educacion y demos de inferencia: util para ensenar conceptos de tokenizacion, atencion y generacion autoregresiva en un modelo que se ejecuta en un portatil.
- Pruebas de aritmetica basica y QA simple: adecuado para validar pipelines de evaluacion en tareas de suma y preguntas factuales de baja complejidad.
- Generacion de texto corto en ingles: continuaciones de texto de hasta 150 tokens en tareas como resumenes breves o parrafos descriptivos, dentro de la ventana de 2.048 tokens.
- Benchmarking de tecnicas de ajuste fino: su base MP-01-100M y las fases documentadas (chat, joint fine-tune) permiten reproducir experimentos de alineacion a pequena escala.
- Despliegue en entornos con restricciones de memoria: con 0,2 GB de repo y ~1 GB de VRAM, puede integrarse en dispositivos edge o contenedores ligeros, aunque sin soporte de `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona que la fase de ajuste conjunta "restored the benchmark scores and WinoGrande", pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de WinoGrande.

## Requisitos de hardware

- Pesos en bf16: aproximadamente 201 MB.
- VRAM estimada para inferencia: alrededor de 1 GB de memoria libre en GPU.
- CPU: cualquier CPU es suficiente para ejecucion en bf16 o fp32.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con ~1 GB libre (por ejemplo, GTX 1050 Ti, RTX 3050 o superiores) es suficiente. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que usa una arquitectura propia y la biblioteca `vbq`. El despliegue se realiza con `run.py` y las dependencias `torch`, `tokenizers`, `safetensors` y `huggingface_hub`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / ecosistema |
|---|---|---|---|---|---|
| MP-01-100M-Chat | 100,6M | 2.048 | Ingles | Apache 2.0 | safetensors + `vbq` (no `transformers`) |
| GPT-2 small | 124M | 1.024 | Ingles | MIT | `transformers`, GGUF, amplio ecosistema |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 | Ingles | Apache 2.0 | `transformers`, GGUF, vLLM, Ollama |
| Qwen2.5-0.5B-Instruct | 0,49B | 32.768 | Multilingue | Apache 2.0 | `transformers`, GGUF, vLLM, Ollama |

La comparativa se limita a parametros, contexto, licencia y disponibilidad; no se dispone de datos de rendimiento comparables para MP-01-100M-Chat. Frente a GPT-2 small, MP-01-100M-Chat ofrece contexto mayor y ajuste conversacional, pero carece del ecosistema de `transformers`. Frente a TinyLlama y Qwen2.5-0.5B, es mucho mas pequeno y limitado en contexto e idiomas, aunque su huella de memoria es menor.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor indica que "gets plenty of facts wrong", por lo que no es fiable para tareas factuales.
- Alto riesgo de alucinacion en preguntas abiertas y generacion de texto.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en pipelines estandar y en produccion.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Licencia Apache 2.0 permite uso comercial de los pesos, pero el codigo de inferencia es MIT; conviene revisar ambas licencias antes de desplegar.
- El ajuste fino sobre splits de entrenamiento de benchmarks (ciencia y ranking de opciones) puede inflar las puntuaciones reportadas y no refleja necesariamente capacidad de generalizacion.
- Sin datos publicos de benchmarks ni de latencia/throughput, la evaluacion en produccion requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manprot/MP-01-100M-Chat
- Modelo base MP-01-100M: https://huggingface.co/Manprot/MP-01-100M
- Version Preview: https://huggingface.co/Manprot/MP-01-100M-Preview
- Dataset: https://huggingface.co/datasets/Manprot/MP-01-Dataset
- Organizacion Manprot: https://huggingface.co/Manprot
