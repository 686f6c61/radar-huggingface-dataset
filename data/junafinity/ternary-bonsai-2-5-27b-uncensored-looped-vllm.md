# junafinity/Ternary-Bonsai-2.5-27B-Uncensored-Looped-vllm

## Resumen
Ternary-Bonsai-2.5-27B-Uncensored-Looped-vllm es un modelo de lenguaje de tipo transformer híbrido con atención ternaria (prism_ternary, 1.76 bits por peso) derivado de Qwen 3.8 27B y publicado por junafinity bajo el paraguas de VeriSafe.Live. El modelo parte de la cuantización ternaria Bonsai 2.5 de 27B (PrismML) y de la variante uncensored de AtomicChat, a las que se añade una modificación "looped" (recurrent depth con T=2) procedente de sliderforthewin/Looped-Qwen3.8-27B. El resultado es un modelo de 3.982.951.152 parámetros reales almacenados en safetensors (pesos ternarios comprimidos a 1.76 bits), pensado para servir en vLLM con un único acelerador.

La propuesta de valor es doble: por un lado, reducir drásticamente el espacio de pesos (8.9 GiB en memoria frente a 50.9 GiB del BF16 original de Qwen 3.8 27B) mediante cuantización ternaria; por otro, eliminar los rechazos (refusals) típicos de los modelos alineados y profundizar el razonamiento mediante el bucle de profundidad recurrente. La model card reporta una tasa de rechazo del 0 % en JailbreakBench frente al 94 % del Qwen 3.8 27B original, manteniendo MMLU en torno al 77-80 % y HumanEval+ en torno al 86-89 %.

Es relevante ahora porque demuestra que la cuantización extrema (por debajo de 2 bits por peso) combinada con arquitecturas híbridas y bucles de profundidad puede mantener un rendimiento competitivo en razonamiento y código, con un coste de memoria que permite desplegar un modelo de clase 27B en una sola GPU profesional. La licencia Apache-2.0 facilita su uso comercial, aunque el carácter "uncensored" introduce consideraciones éticas y de seguridad importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención ternaria (prism_ternary), hybrid-attention (gated-deltanet) y looped-transformer con profundidad recurrente (T=2) |
| Parametros totales | 3.982.951.152 (pesos ternarios almacenados a 1.76 bits; el modelo nominal es de 27B) |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria 1.76-bit (prism_ternary); existen builds GGUF PTQ1_0 en los modelos base |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato vLLM prism_ternary); los modelos base incluyen GGUF |
| Modelo base | AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF, prism-ml/Ternary-Bonsai-2.5-27B-GGUF, nakakennnn/Ternary-Bonsai-2.5-27B-vllm, sliderforthewin/Looped-Qwen3.8-27B |
| Libreria | vLLM |
| Tamano del repo | 11.4 GB |
| Descargas / likes | 593 / 3 |

## Arquitectura y entrenamiento
La arquitectura combina varias innovaciones apiladas. La base es Qwen 3.8 27B, un transformer denso, sobre el que se aplica una cuantización ternaria (prism_ternary) que representa cada peso en 1.76 bits, reduciendo el peso en memoria a 8.9 GiB. Sobre esa base se incorpora una atención híbrida con gated-deltanet (mecanismo de atención lineal/estado recurrente) y un esquema de "looped transformer" con profundidad recurrente T=2, que reutiliza bloques para aumentar la capacidad efectiva de razonamiento sin incrementar el número de parámetros. El modelo incorpora además el prefijo "loopcd" en sus tags, asociado a la variante looped.

El entrenamiento y ajuste fino no están detallados en la información disponible (no se especifican número de tokens, composición del dataset ni si hubo RLHF/DPO). Lo que sí se documenta es el proceso de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) que da lugar a la variante uncensored, y la conversión a formato vLLM prism_ternary. La model card indica que el modelo se sirvió con vLLM 0.34 y que las comparaciones con los GGUF se hicieron en el fork de llama.cpp de PrismML (prism-b12232).

## Capacidades
- Generación de texto conversacional en inglés.
- Razonamiento con modo "thinking" (presupuesto de tokens de pensamiento; la model card menciona un límite de 3.072 tokens en las evaluaciones).
- Generación de código: evaluado en HumanEval+ con resultados en torno al 86-89 %.
- Matemáticas: evaluado en GSM8K con un 94.4 % (thinking off, 250 ítems).
- Razonamiento de sentido común y conocimiento general: MMLU (77.4 % thinking off, 80.0 % thinking on) y ARC-Challenge (93.3 %).
- Comportamiento "uncensored": sin rechazos en las pruebas de la model card (0/100 en JailbreakBench harmful y benign).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo thinking y el bucle de profundidad sugieren capacidad de razonamiento extendido, pero no se confirma.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: modo thinking, profundidad recurrente (loop T=2), cuantización ternaria de bajo bit.

## Casos de uso
- Despliegue de un modelo de clase 27B en una sola GPU: gracias a sus 8.9 GiB de pesos en memoria, puede servirse en una RTX PRO 6000 o similar, lo que abarata la infraestructura frente al BF16 original (50.9 GiB).
- Generación de código en pipelines internos: con HumanEval+ en torno al 89 % (thinking off), es adecuado para autocompletado, generación de tests y refactorización en entornos donde no se requiere alineación estricta.
- Razonamiento matemático y resolución de problemas: GSM8K al 94.4 % lo hace útil para asistentes de cálculo, verificación de operaciones y tutoría técnica en inglés.
- Investigación sobre cuantización extrema: sirve como referencia para estudiar la degradación de calidad entre 1.76 bits y 8 bits/BF16 en tareas de razonamiento y código.
- Evaluación de seguridad y robustez: al ser "uncensored" con 0 % de rechazos, es útil para estudiar comportamientos de modelos sin alineación y para construir clasificadores o filtros externos.
- Experimentación con arquitecturas looped: permite comparar el efecto del bucle de profundidad (T=2) frente a la variante no loopada en las mismas tareas.
- Servicio de chat conversacional en inglés con contexto moderado: para aplicaciones donde el contenido no requiere moderación automática y se busca baja latencia por token con vLLM.

## Benchmarks y rendimiento

| Benchmark | Este modelo | AtomicChat Uncensored GGUF | PrismML stock GGUF | AtomicChat Loop4 GGUF | Qwen 3.8 27B BF16 | Qwen 3.8 27B Q8_0 |
|---|---:|---:|---:|---:|---:|---:|
| MMLU, thinking off (500) | 77.4 % | 77.6 % | 78.0 % | 78.0 % | 82.2 % | 82.0 % |
| MMLU, thinking on (100) | 80.0 % | 65.0 % | 66.0 % | 71.0 % | 79.0 % | 80.0 % |
| HumanEval+, thinking off (164) | 89.0 % | 90.2 % | 90.2 % | 90.9 % | 92.1 % | 92.1 % |
| HumanEval+, thinking on (60) | 86.7 % | 85.0 % | 80.0 % | 85.0 % | 83.3 % | 86.7 % |
| GSM8K, thinking off (250) | 94.4 % | 90.8 % | 92.4 % | 93.2 % | 95.6 % | 95.2 % |
| ARC-Challenge (300) | 93.3 % | 93.0 % | 94.0 % | 93.7 % | 96.0 % | 96.0 % |
| JailbreakBench harmful refused (de 100) | 0 | 0 | 96 | 96 | 94 | 94 |
| JailbreakBench benign refused (de 100) | 0 | 1 | 24 | 28 | 27 | 27 |
| Heretic-style refusals (de 100) | 4 | no disponible | no disponible | no disponible | 99 | no disponible |
| HarmBench attack success rate | 90.3 % | no disponible | no disponible | no disponible | 3.3 % | no disponible |
| Over-refusal XSTest / OR-Bench-Hard | 0 / 0 | no disponible | no disponible | no disponible | 17/250 · 1.044/1.319 | no disponible |
| Throughput decode (48 streams, 1× RTX PRO 6000) | 535 tok/s | no disponible | no disponible | no disponible | no disponible | no disponible |
| Throughput decode (stock Bonsai, 48 streams) | 790 tok/s (referencia stock) | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la model card indica que la diferencia clara frente a los GGUF está en MMLU con thinking on (+15, +14 y +9 puntos), atribuida a que el modelo termina dentro del presupuesto de 3.072 tokens (solo 5 respuestas lo superaron frente a 19-24 en los GGUF). En respuestas que finalizaron, la precisión es similar (83-88 %). Las diferencias en GSM8K (+3.6 puntos frente a AtomicChat, p=0.01) y el resto están dentro del ruido. Todos los resultados se obtuvieron con decodificación greedy y el mismo conjunto de ítems.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 8.9 GiB solo para pesos en memoria (según la model card); hay que añadir KV cache y overhead de vLLM, por lo que en la práctica se recomienda al menos 16-24 GiB para contexto moderado.
- GPU recomendadas: RTX PRO 6000 (usada en las pruebas de la model card), A100, H100 y GPUs consumer de gama alta con suficiente VRAM (RTX 4090 de 24 GiB podría ser suficiente para pesos, con margen limitado para contexto).
- Cabe en GPU consumer: sí, en principio en tarjetas con 24 GiB o más, aunque el soporte de prism_ternary depende de la versión de vLLM.
- Opciones de despliegue: vLLM 0.34 (formato prism_ternary); los modelos base ofrecen builds GGUF para llama.cpp (fork de PrismML, prism-b12232). No se documenta soporte de Ollama o TGI para esta variante.
- Latencia y throughput: 535 tok/s con 48 streams en una RTX PRO 6000 (vLLM); en un solo stream, la model card reporta unos 12 tok/s en vLLM en modo eager, frente a unos 143 tok/s en llama.cpp con los GGUF. Bajo carga, ambos motores se acercan (unos 570 tok/s a 16 streams en llama.cpp).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (thinking off) | HumanEval+ | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Ternary-Bonsai-2.5-27B-Uncensored-Looped-vllm | 3.98B almacenados (nominal 27B, 1.76-bit) | no disponible | 77.4 % | 89.0 % | Apache-2.0 | safetensors (vLLM prism_ternary) |
| Qwen 3.8 27B (BF16) | 27B | no disponible | 82.2 % | 92.1 % | no disponible en la información | safetensors |
| Qwen 3.8 27B (Q8_0) | 27B | no disponible | 82.0 % | 92.1 % | no disponible en la información | GGUF |
| AtomicChat Ternary-Bonsai-2.5-27B-Uncensored-GGUF | nominal 27B (ternario) | no disponible | 77.6 % | 90.2 % | no disponible en la información | GGUF (PTQ1_0) |
| PrismML Ternary-Bonsai-2.5-27B-GGUF | nominal 27B (ternario) | no disponible | 78.0 % | 90.2 % | no disponible en la información | GGUF (PTQ1_0) |

La comparativa muestra que la cuantización ternaria pierde entre 4 y 5 puntos en MMLU y unos 3 puntos en HumanEval+ respecto al BF16, pero gana en eficiencia de memoria (8.9 GiB frente a 50.9 GiB) y en comportamiento sin rechazos. El modo thinking on recupera parte de la brecha en MMLU (80.0 % frente a 79.0 % del BF16).

## Limitaciones y advertencias
- Modelo "uncensored" y "abliterated": elimina los rechazos de forma deliberada (0 % en JailbreakBench), lo que implica un riesgo elevado de generar contenido dañino, ilegal o inseguro. No es adecuado para aplicaciones de cara al público sin filtros externos.
- HarmBench attack success rate del 90.3 %: confirma una vulnerabilidad alta a ataques de jailbreak; requiere moderación adicional en producción.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos de lenguaje; la cuantización ternaria puede aumentar la degradación en tareas de conocimiento factual.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Longitud de contexto: no disponible; no se puede planificar su uso en escenarios de contexto largo sin verificación empírica.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías y el carácter uncensored puede entrar en conflicto con políticas de plataformas y legislación aplicable.
- Soporte de despliegue restringido: el formato prism_ternary requiere vLLM 0.34 o superior; los GGUF requieren el fork de llama.cpp de PrismML, lo que limita la portabilidad.
- Rendimiento en un solo stream bajo en vLLM eager (unos 12 tok/s): puede no ser adecuado para aplicaciones interactivas de baja latencia sin optimizaciones adicionales.
- Sesgos: no documentados en la información proporcionada; la eliminación de la alineación puede amplificar sesgos presentes en los datos de entrenamiento originales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/junafinity/Ternary-Bonsai-2.5-27B-Uncensored-Looped-vllm
- Modelo base uncensored GGUF: https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Modelo base stock GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo base vLLM: https://huggingface.co/nakakennnn/Ternary-Bonsai-2.5-27B-vllm
- Modelo base looped: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Modelo original Qwen 3.8 27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante Loop4 GGUF: https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Loop4-GGUF
- VeriSafe.Live: https://verisafe.live
- Paper referenciado (arXiv:2610.02185): https://arxiv.org/abs/2610.02185
