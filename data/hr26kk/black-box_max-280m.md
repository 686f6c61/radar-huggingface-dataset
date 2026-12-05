# HR26kk/BLACK-BOX_max-280M

## Resumen

BLACK-BOX_max-280M es un modelo de lenguaje de tipo decoder-only desarrollado por Kunal Kumar (usuario HR26kk en Hugging Face) que constituye la segunda etapa de expansión de su predecesor BLACK-BOX_max-164M. El modelo se ha obtenido mediante técnicas de crecimiento de red neuronal (depth up-scaling y Net2Net) en lugar de entrenamiento desde cero, lo que lo convierte en un caso de estudio interesante sobre expansión progresiva de modelos pequeños. Está pensado para generación de texto en inglés y se distribuye con licencia Apache 2.0.

La arquitectura sigue el esquema de un transformer decoder-only con 28 capas, dimensión oculta de 768, atención con GQA (12 cabezas de consulta y 4 de clave/valor), normalización QK-RMSNorm y activación SwiGLU. El modelo declara 280 millones de parámetros únicos, aunque el recuento real en safetensors es de 317,8 millones, probablemente por el empaquetado de pesos y embeddings atados. El contexto nativo es de 2.048 tokens, limitado para los estándares actuales.

Su relevancia es principalmente metodológica: demuestra un flujo de "evolución morfológica" de modelos (expansión de profundidad y anchura con un breve reentrenamiento de curación de 1.000 pasos). Los resultados de benchmarks son modestos (media compuesta del 33,9 % en tareas de lm-eval con 200 muestras), lo que lo sitúa como un modelo de investigación más que como una opción de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (BlackBoxMaxForCausalLM) |
| Parametros totales | 317.765.888 (safetensors); 280.017.152 únicos declarados por el autor |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (nativo, RoPE con theta=500000.0) |
| Tipos de cuantizacion | No disponible (pesos almacenados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 28 capas, `d_model=768` y MLP SwiGLU de anchura intermedia 3.072. La atención usa GQA con proporción 3:1 (12 cabezas de consulta, 4 de clave/valor, `head_dim=64`) y aplica Pre-RMSNorm más QK-RMSNorm con `eps=1e-6`. El tokenizer es el de SmolLM2-360M (BPE a nivel de byte, vocabulario de 49.152 tokens, embeddings atados).

El entrenamiento se basa en el corpus SmolLM, con un volumen acumulado declarado de 3.761.766.400 tokens. La etapa 2 consistió en una expansión de profundidad de 20 a 28 capas duplicando las capas centrales 6–13 (depth up-scaling) y una expansión de anchura SwiGLU de 2.048 a 3.072 mediante Net2Net (preservación de función), seguida de una "curación" de 1.000 pasos con unos 262 millones de tokens adicionales, alcanzando una pérdida final de 2,2490 (perplejidad 9,48, un 22 % menos que la etapa 1). No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés (modelo base, sin ajuste de instrucciones).
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por su tamaño.
- Continuación de texto y finalización de prompts.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación sobre expansión de modelos: sirve para estudiar empíricamente el efecto de depth up-scaling y Net2Net en modelos pequeños, comparando la etapa 164M con la 280M.
- Prototipado rápido en local: su tamaño permite ejecutarlo en CPU o GPU de gama baja para experimentos de generación de texto sin coste de infraestructura.
- Educación y docencia: útil para ilustrar arquitecturas transformer con GQA y QK-Norm en cursos prácticos.
- Generación de texto de relleno o borradores: puede producir continuaciones de texto en inglés para tareas no críticas donde la calidad no sea exigente.
- Base para fine-tuning específico: al ser un modelo base con licencia Apache 2.0, puede ajustarse para dominios concretos con presupuesto reducido.
- Pruebas de pipelines de inferencia: útil para validar integraciones con `transformers` y `trust_remote_code` antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluación zero-shot con `lm-eval` (log-likelihood normalizado por longitud, `acc_norm`, 200 muestras por tarea):

| Benchmark | 164M (etapa 1) | 280M (etapa 2) | Delta |
|---|---|---|---|
| ARC-Easy | 47,00 % | 46,50 % ± 3,53 % | -0,50 % |
| ARC-Challenge | 27,00 % | 25,50 % ± 3,08 % | -1,50 % |
| HellaSwag | 35,00 % | 35,50 % ± 3,38 % | +0,50 % |
| MMLU | 28,50 % | 29,00 % ± 3,21 % | +0,50 % |
| OpenBookQA | 32,50 % | 33,00 % ± 3,32 % | +0,50 % |
| Media compuesta | 34,00 % | 33,90 % | -0,10 % |

La perplejidad final declarada es de 9,48 (pérdida 2,2490). No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,3 GB solo para pesos, más overhead de activaciones y caché KV (modesta por el contexto de 2.048 tokens).
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para uso interactivo.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para ellas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por los módulos `configuration_blackbox.py` y `modeling_blackbox.py`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BLACK-BOX_max-280M | ~280M únicos (317,8M en safetensors) | 2.048 | Apache 2.0 | Hugging Face, requiere `trust_remote_code` |
| SmolLM2-360M | 360M | 8.192 | Apache 2.0 | Hugging Face, transformers estándar |
| Qwen2.5-0.5B | 500M | 32.768 | Apache 2.0 | Hugging Face, amplio ecosistema |
| Pythia-410M | 410M | 2.048 | Apache 2.0 | Hugging Face, transformers estándar |

Frente a estos modelos, BLACK-BOX_max-280M ofrece un contexto más corto, menor rendimiento en benchmarks publicados y menor compatibilidad de ecosistema (código personalizado), pero su interés reside en el enfoque de expansión progresiva más que en la competitividad bruta.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable ni mantiene conversaciones multi-turno.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto, dado su tamaño y sus resultados en MMLU (~29 %).
- Contexto nativo de solo 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo entrenado en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar `modeling_blackbox.py` antes de usarlo en producción.
- Los benchmarks se han medido con solo 200 muestras por tarea, con intervalos de confianza de ±3 %, por lo que las diferencias respecto a la etapa 1 no son estadísticamente significativas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y la calidad limitada desaconsejan su uso en aplicaciones críticas.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HR26kk/BLACK-BOX_max-280M
- Modelo base (etapa 1): https://huggingface.co/HR26kk/BLACK-BOX_max-164M
- Perfil del autor: https://huggingface.co/HR26kk
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Tokenizer de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
