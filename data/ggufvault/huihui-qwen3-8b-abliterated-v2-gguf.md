# ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF

## Resumen

Huihui-Qwen3-8B-abliterated-v2-GGUF es la version cuantizada en formato GGUF del modelo Huihui-Qwen3-8B-abliterated-v2, un derivado "abliterated" (sin censura) del Qwen3-8B de Alibaba. Lo publica el usuario ggufvault, que se limita a convertir los pesos originales a cuantizaciones estaticas K-Quant mediante llama.cpp para su uso en entornos locales como Ollama, llama.cpp, LM Studio, Jan u Open WebUI.

El modelo base tiene 8.190.735.360 parametros (8,19B) con arquitectura Qwen3ForCausalLM, una ventana de contexto de 40.960 tokens y licencia Apache 2.0. La variante "abliterated" de huihui-ai elimina (o reduce) los mecanismos de rechazo del modelo original, de modo que responde a peticiones que el Qwen3-8B estandar rechazaria. Es relevante para desarrolladores que necesitan un modelo conversacional de 8B sin filtros de contenido, ejecutable en hardware de consumo.

El repositorio ocupa 27,5 GB e incluye cuatro cuantizaciones (Q8_0, Q6_K, Q5_K_M y Q4_K_M). La model card documenta la plantilla de chat ChatML con soporte de tool calling y de modo de razonamiento (etiquetas think).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); IQ4_NL, IQ4_XS, IQ3_M en repo i1 separado |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 (clase Qwen3ForCausalLM) con 8,19B parametros. La model card no detalla la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO en el modelo original de Alibaba; esos datos corresponden al Qwen3-8B upstream y no se reproducen aqui.

La intervencion "abliterated" de huihui-ai consiste en una modificacion de pesos orientada a suprimir la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo no se niegue a responder. La cuantizacion de ggufvault es una conversion estandar K-Quant con llama.cpp usando un corpus de calibracion hibrido denominado bartowski_v6 (chat multi-turno, tool calling, chain-of-thought matematico y codigo), con 40 chunks de 512 tokens (~20.480 tokens de calibracion). La plantilla de chat ChatML (Qwen / Thinking-Ready) se copia del modelo base e incluye soporte para etiquetas think.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 40.960 tokens.
- Razonamiento en modo "thinking" mediante etiquetas think en la plantilla ChatML.
- Soporte de tool calling / function calling con formato XML `<tool_call>` y `<tools>` definido en la plantilla Jinja2.
- Razonamiento multi-paso con agentes (la plantilla gestiona cadenas de tool responses y multi-step).
- Generacion de codigo y matematicas (el corpus de calibracion incluye gsm8k y python_code_instructions_18k_alpaca).
- Respuestas sin filtros de rechazo por la modificacion abliterated.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente conversacional local sin restricciones tematicas: el modelo responde a consultas que el Qwen3-8B estandar rechazaria, con 40K tokens de contexto para conversaciones largas.
- Generacion de codigo en pipelines de desarrollo: la plantilla soporta tool calling y el modelo se integra en flujos con llama.cpp u Ollama para autocompletar y explicar codigo.
- Agentes autonomos multi-paso: la plantilla ChatML gestiona tool responses y llamadas encadenadas, adecuada para orquestacion de funciones dentro de un agente.
- Analisis de documentos largos: la ventana de 40.960 tokens permite procesar contratos, articulos o logs extensos en una sola pasada.
- Prototipado de investigacion sobre alineamiento y seguridad: util para estudiar el efecto de la ablacion de rechazo comparando respuestas frente al Qwen3-8B original.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M caben en memoria RAM de un portatil y se ejecutan con llama.cpp u Ollama.
- Generacion de contenido creativo sin censura editorial: relatos, guiones o dialogos donde se requiere libertad expresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion (bartowski_v6) y los parametros de muestreo por defecto (temperature=0.6, top_p=0.95, top_k=20), sin cifras de MMLU, HumanEval, GSM8K ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia (8,19B parametros, aproximadamente 2 bytes por peso en FP16): ~16 GB en FP16; ~9 GB en Q8_0; ~7 GB en Q6_K; ~6 GB en Q5_K_M; ~5 GB en Q4_K_M.
- GPU recomendadas: A100, H100 o L40S para produccion con contexto completo; RTX 4090 (24 GB) para Q8_0 con margen; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4070 Ti Super y similares con 12-24 GB; Q4_K_M puede ejecutarse en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-GGUF (este) | 8,19B | 40.960 | Apache 2.0 | Cuantizado GGUF, sin censura |
| Qwen/Qwen3-8B | 8,19B | 40.960 | Apache 2.0 | Original con alineamiento estandar |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19B | 40.960 | Apache 2.0 | Pesos completos sin cuantizar |
| Llama 3.1 8B Instruct | 8,03B | 128.000 | Llama 3.1 Community | Contexto mayor, licencia mas restrictiva |

La comparativa se limita a datos estructurales; no hay cifras de rendimiento publicadas para este modelo en la informacion disponible.

## Limitaciones y advertencias

- La modificacion abliterated elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido sensible, ilegal o danino; requiere filtros externos en produccion.
- Riesgo de alucinacion inherente a los modelos de 8B; no hay evaluacion publicada de fidelidad.
- Idiomas soportados no documentados en la informacion proporcionada; el Qwen3 upstream es multilingue pero no se confirma el alcance tras la ablacion.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el desplegador.
- Las cuantizaciones K-Quant introducen perdida de precision frente a los pesos FP16; Q4_K_M es la mas agresiva del conjunto.
- La model card no detalla el proceso de ablacion ni sus efectos sobre capacidades especificas (codigo, matematicas, tool calling).
- El repositorio ocupa 27,5 GB; descargar solo el archivo de la cuantizacion deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Qwen3-8B upstream: https://huggingface.co/Qwen/Qwen3-8B
- Repo iQuant separado: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
