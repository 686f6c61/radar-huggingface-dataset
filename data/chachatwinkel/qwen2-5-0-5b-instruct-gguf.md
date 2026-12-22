# chachatwinkel/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen2.5-0.5B-Instruct, publicada por el usuario chachatwinkel. Se trata de un trabajo de clase (2º DAM, Fundamentos de IA Generativa) que convierte el modelo original de Alibaba Qwen a formatos Q8_0 y Q4_K_M para su uso con llama.cpp y LM Studio. El modelo base es un transformer decoder-only de 0,5B parámetros (494.032.768 pesos según los metadatos del Hub), con licencia Apache 2.0.

El paquete incluye dos ficheros GGUF: Q8_0 (531 MB, 506,5 MiB, 8,50 bits por peso) y Q4_K_M (398 MB, 379,4 MiB, 6,35 bits por peso). La plantilla de chat ChatML va incluida en el GGUF, por lo que no requiere configuración adicional. El repo ocupa 0,9 GB en total.

Su relevancia radica en ofrecer una opción de inferencia local muy ligera (menos de 1 GB de RAM añadida) para pruebas, prototipado y entornos con recursos limitados, con soporte para español e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parámetros totales | 494.032.768 (0,5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q8_0 (8,50 bits/peso), Q4_K_M (6,35 bits/peso) |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only de 0,5B parámetros desarrollado por Alibaba Qwen. La dimensión oculta del modelo es 896, dato que el autor destaca porque no es múltiplo de 256, lo que afecta a la cuantización K-quants: 144 de los 290 tensores no admiten K-quants y llama.cpp usa tipos de reserva (Q5_0 y Q8_0), dejando solo 12 tensores realmente en Q4_K. Por eso el fichero Q4_K_M sale a 6,35 bits por peso en lugar de los ~4,9 teóricos.

El proceso de cuantización se realizó con `convert_hf_to_gguf.py` (llama.cpp, commit 7a4bee930) para obtener F16 y después `llama-quantize` (llama.cpp 1.2.0-dev) para generar Q8_0 y Q4_K_M, en Python 3.15.0 sobre Windows 11. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO en el modelo base a partir de la información proporcionada.

## Capacidades

- Generación de texto conversacional en español e inglés.
- Razonamiento básico y respuesta a preguntas, con limitaciones notables en operaciones aritméticas sencillas.
- Soporte de plantilla de chat ChatML incluida en el GGUF.
- Compatible con endpoints (tag `endpoints_compatible`).
- Ejecución local en CPU o GPU mediante llama.cpp, LM Studio y herramientas compatibles con GGUF.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, visión, audio o modo thinking en la información proporcionada.

## Casos de uso

- Pruebas y prototipado local de pipelines de generación de texto: el modelo cabe en menos de 1 GB de RAM y se ejecuta en CPU, lo que permite validar integraciones con llama.cpp o LM Studio sin inversión en hardware.
- Educación y trabajos académicos: el propio repo es un trabajo de clase, por lo que sirve como ejemplo reproducible de cuantización GGUF con comandos documentados.
- Asistentes conversacionales ligeros en español para entornos sin GPU: la plantilla ChatML incluida simplifica la integración en aplicaciones de chat multi-turno.
- Generación de texto en dispositivos con recursos muy limitados (Raspberry Pi, portátiles antiguos): el fichero Q4_K_M de 398 MB es adecuado para entornos con poca RAM.
- Clasificación o etiquetado simple de texto en inglés y español en pipelines offline, aprovechando la latencia baja en CPU (30,5 tokens/s en Q4_K_M sobre Ryzen 7 250).
- Evaluación comparativa de cuantizaciones: el repo documenta el impacto de Q8_0 frente a Q4_K_M en velocidad y precisión, útil para decidir qué cuantización desplegar.

## Benchmarks y rendimiento

El autor publica una validación propia en LM Studio 0.4.26 (motor llama.cpp-win-x86_64-nvidia-cuda12-avx2 2.89.0) sobre AMD Ryzen 7 250 (8 núcleos, 16 hilos), 15,3 GB de RAM, Windows 11, solo CPU (GPU Offload a 0). Batería de 8 preguntas con temperatura 0, 3 ejecuciones por versión:

| Versión | Aciertos | Tokens/s (CPU) | RAM añadida por el modelo |
|---|---|---|---|
| Q8_0 | 6/8 | 24,7 | ~700 MB |
| Q4_K_M | 6/8 | 30,5 | ~740 MB |

Ambas versiones fallan las mismas preguntas (una suma sencilla y el significado de RGPD). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~700 MB (Q8_0) y ~740 MB (Q4_K_M) en CPU, según la validación del autor.
- GPU recomendadas: no se especifican; el autor probó solo CPU con GPU Offload a 0.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU sin GPU, dado su tamaño inferior a 1 GB.
- Opciones de despliegue: llama.cpp, LM Studio (probado en 0.4.26), y cualquier herramienta compatible con GGUF (Ollama, entre otras).
- Latencia y throughput estimados: 24,7 tokens/s (Q8_0) y 30,5 tokens/s (Q4_K_M) en CPU AMD Ryzen 7 250.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-GGUF (este) | 0,5B | No disponible | Apache 2.0 | GGUF (Q8_0, Q4_K_M) | Cuantización de Qwen2.5-0.5B-Instruct |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Otros modelos de ~0,5B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo muy pequeño (0,5B): en las pruebas del autor confundió multiplicar con dividir en una operación sencilla, tanto en Q8_0 como en Q4_K_M.
- Falló una suma sencilla (17 + 25) y no dio el nombre correcto del RGPD en ninguna de las dos versiones.
- Pensado para uso local y pruebas, no para decisiones críticas.
- La cuantización Q4_K_M no alcanza los ~4,9 bits/peso teóricos por la dimensión oculta 896 (no múltiplo de 256), quedando en 6,35 bits/peso con tipos de reserva Q5_0 y Q8_0.
- Riesgo de alucinación inherente a un modelo de 0,5B; no se dispone de datos sobre sesgos específicos.
- Licencia Apache 2.0 heredada del modelo original: permite uso comercial, pero el autor no ofrece garantías.
- No se dispone de información sobre longitud de contexto, tool calling ni capacidades de agente.

## Enlaces

- Hugging Face: https://huggingface.co/chachatwinkel/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
