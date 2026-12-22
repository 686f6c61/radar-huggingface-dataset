# kavya5cloud/GujjuGPT

## Resumen

GujjuGPT es un modelo de lenguaje de tipo GPT entrenado desde cero para guyaratí por el usuario kavya5cloud. Con 13,8 millones de parámetros, 6 capas, 6 cabezas de atención y una anchura de 384, se trata de un modelo de investigación y aprendizaje de tamano muy reducido, disenado para demostrar que es posible entrenar un LM funcional en guyaratí con hardware de consumo (un Apple M-series con MPS en 2 horas y 43 minutos).

El modelo emplea su propio tokenizador BPE a nivel de bytes de 8.000 tokens (aproximadamente 1,5 caracteres guyaratíes por token) y fue entrenado sobre 27,1 millones de tokens de la Wikipedia en guyaratí (`wikimedia/wikipedia`, version `20231101.gu`) durante 20.000 pasos de 8.192 tokens, unas 6 épocas con AdamW y schedule coseno. Su contexto es de solo 256 tokens, lo que limita enormemente su aplicabilidad práctica.

Es relevante como ejemplo reproducible de entrenamiento from-scratch en un idioma de bajos recursos, con código abierto (MIT) y pesos publicados bajo CC BY-SA 4.0. No es un asistente ni un modelo apto para producción: reproduce el estilo enciclopédico de Wikipedia con hechos frecuentemente inventados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only) |
| Parametros totales | 13,8 M (6 capas, 6 cabezas, 384 de anchura) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | guyaratí (gu) |
| Licencia | CC BY-SA 4.0 (pesos); codigo de entrenamiento MIT |
| Formato de pesos | PyTorch (`ckpt.pt`) y tokenizador `tokenizer.json` |

## Arquitectura y entrenamiento

Modelo transformer decoder-only de estilo GPT con 6 capas, 6 cabezas de atención y dimensión de modelo de 384, para un total de 13,8 millones de parámetros. Usa un tokenizador BPE a nivel de bytes propio de 8.000 tokens, con una ratio de aproximadamente 1,5 caracteres guyaratíes por token. No se mencionan innovaciones como decodificación especulativa, atención lineal ni arquitecturas híbridas.

El entrenamiento se realizó desde cero sobre 27,1 millones de tokens de la Wikipedia en guyaratí (`wikimedia/wikipedia`, `20231101.gu`), durante 20.000 pasos de 8.192 tokens (unas 6 épocas), con optimizador AdamW y schedule coseno, en una GPU Apple M-series (MPS) en 2 horas y 43 minutos. No se indica uso de RLHF, DPO ni ajuste por instrucciones. El resultado reportado es una pérdida de validación de 1,503 y una perplejidad de 4,5 sobre artículos de Wikipedia reservados para validación.

## Capacidades

- Generación de texto en guyaratí con estilo enciclopédico, imitando el formato de artículos de Wikipedia.
- Continuación de prompts cortos (hasta 256 tokens de contexto).
- Tokenizador propio para guyaratí a nivel de bytes.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Capacidad multilingüe limitada exclusivamente al guyaratí.

## Casos de uso

- Experimentación académica en entrenamiento from-scratch: sirve como referencia reproducible para estudiar el pipeline completo (tokenizador, dataset, entrenamiento, evaluación) en un idioma de bajos recursos con hardware de consumo.
- Generación de texto sintético de estilo Wikipedia en guyaratí: útil para aumentar datos de entrenamiento de modelos mayores en ese idioma, siempre que se filtre y verifique el contenido.
- Pruebas de tokenizadores BPE para guyaratí: el tokenizador de 8.000 tokens y su ratio de 1,5 caracteres por token permiten comparar estrategias de tokenización en lenguas índicas.
- Demostraciones educativas de modelos de lenguaje: por su tamano (13,8 M de parámetros) y su inferencia ligera, es adecuado para talleres y cursos sobre fundamentos de transformers.
- Evaluación de técnicas de regularización y schedules de aprendizaje: la pérdida de validación (1,503) y la perplejidad (4,5) ofrecen una línea base medible para comparar experimentos.
- Prototipado de completado de texto enciclopédico en guyaratí con contexto corto: para tareas de autocompletado de frases en dominios muy acotados y sin requisitos de veracidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos reportados por el autor son:

| Metrica | Valor |
|---|---|
| Pérdida de validación | 1,503 |
| Perplejidad (validación, Wikipedia) | 4,5 |
| Tokens de entrenamiento | 27,1 M |
| Pasos de entrenamiento | 20.000 (8.192 tokens/paso, ~6 épocas) |
| Tiempo de entrenamiento | 2 h 43 min en Apple M-series (MPS) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (13,8 M de parámetros, ~55 MB en FP32); el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el autor entrenó e infiere en Apple M-series con MPS.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: el repositorio oficial usa PyTorch (`gujlm.py sample`) con MPS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Por tamano y propósito (LM from-scratch para un idioma índico de bajos recursos), podría compararse con otros modelos pequeños de investigación, pero no hay cifras verificables en la información suministrada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GujjuGPT | 13,8 M | 256 | CC BY-SA 4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación y aprendizaje, no un asistente: no está ajustado por instrucciones ni alineado.
- Alto riesgo de alucinación: el propio autor advierte que los hechos son frecuentemente inventados (el ejemplo de la model card confunde la posición geográfica de Surat respecto a Ahmedabad). No debe usarse su salida como información.
- Sesgos derivados de Wikipedia: refleja la cobertura, el estilo enciclopédico y los sesgos de la Wikipedia en guyaratí.
- Contexto muy limitado (256 tokens), insuficiente para conversaciones multi-turno o documentos largos.
- Puede entrar en bucles de repetición de palabras a temperaturas bajas.
- Licencia CC BY-SA 4.0 en los pesos (heredada del texto de Wikipedia): impone obligaciones de atribución y share-alike que deben revisarse antes de cualquier uso comercial o derivado.
- Monolingüe en guyaratí; no soporta otros idiomas.
- Sin soporte documentado de cuantización, tool calling ni despliegue en servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/kavya5cloud/GujjuGPT
- Repositorio de código: https://github.com/kavya5cloud/GujjuGPT
- Dataset: `wikimedia/wikipedia` (configuración `20231101.gu`)
