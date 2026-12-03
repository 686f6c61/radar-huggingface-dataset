# jdominick05/Swift-1.5-Qwen3.8-27B-Incus-GGUF

## Resumen

Swift-1.5-Qwen3.8-27B-Incus es una cuantización GGUF del modelo denso de 27B `ukisai/Swift-1.5-Qwen3.8-27b`, un finetune de Qwen3.8 27B orientado a razonamiento y generación de texto. La publica el desarrollador independiente jdominick05 dentro de la familia "Incus", un conjunto de ficheros cuantizados generados con su propia herramienta Caminus, que asigna a cada tensor el formato que maximiza la precisión por coste de decodificación. El objetivo no es un modelo nuevo, sino un empaquetado de pesos más eficiente para GPUs AMD RDNA3 de consumo.

El fichero principal ocupa 15,84 GB y combina Q4_K para la mayoría de matrices, Q6_K para claves, valores y salidas de atención y para la cabeza de salida, IQ4_XS para las salidas de atención lineal y Q4_0 para el bloque de predicción multi-token. Está afinado y medido en una Radeon RX 7900 XT (20 GB) y una RX 7900 XTX (24 GB), aunque al ser GGUF estándar funciona en llama.cpp sobre cualquier GPU o CPU.

Su relevancia actual es doble: por un lado, demuestra que una planificación de cuantización por tensor puede superar a un Q4_K_M convencional en velocidad (42,5 frente a 37,9 tok/s en la 7900 XT) manteniendo una precisión cercana en el token más probable; por otro, es un ejemplo de despliegue de un modelo de 27B en hardware de consumo AMD con ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (finetune de Qwen3.8 27B) con atención lineal en parte de las capas |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama.cpp; contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, IQ4_XS, Q4_0, BF16, F32 (mezcla por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Swift Open License 1.0 (base Qwen bajo Apache-2.0); uso comercial gratuito solo por debajo de 1.000.000 USD de ingresos brutos |
| Formato de pesos | GGUF (fichero único de 15.837.874.464 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 27,3B parámetros derivado de Qwen3.8 27B, con atención lineal en parte de sus capas (de ahí los tensores IQ4_XS para las salidas de atención lineal). Incluye un bloque de predicción multi-token (MTP), cuantizado a Q4_0, que permite decodificación especulativa con `--draft mtp` en Caminus sin necesidad de un modelo borrador externo. Es un modelo solo de texto: no incluye proyector de visión.

El trabajo específico de esta ficha no es el entrenamiento sino la cuantización. La herramienta Caminus planifica tensor por tensor el formato que maximiza la precisión por coste de decodificación, calibrada y medida sobre RX 7900 XT y XTX. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento explícito: el modelo base está etiquetado como `reasoning` y la model card menciona etiquetas think en el flujo de razonamiento.
- Generación de código: se evalúa sobre código CPython 3.12 como referencia de precisión.
- Decodificación especulativa mediante el bloque MTP propio del modelo.
- Plantilla de chat y parámetros de muestreo incluidos en el fichero (temperatura 1.0, top_p 0.95, top_k 20).
- Compatibilidad con endpoints estándar de llama.cpp.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Visión y audio: no soportados (modelo solo de texto).

## Casos de uso

- Inferencia local en GPU AMD de consumo: cargar el GGUF con llama.cpp en una RX 7900 XT o XTX permite servir un modelo de 27B con contexto de 32K en una sola tarjeta de 20-24 GB, sin depender de CUDA.
- Razonamiento asistido en estación de trabajo: usar el modo de razonamiento del modelo base para tareas de análisis multi-paso donde la latencia de decodificación importa (42,5 tok/s en la XT facilitan respuestas largas en tiempos razonables).
- Generación de código en local: el fichero conserva buena fidelidad en código (top-1 del 96,9 % frente al BF16) y puede integrarse en editores o pipelines de revisión que corran sobre ROCm.
- Servicio conversacional autoalojado: con la plantilla de chat incluida y `--jinja`, se puede levantar un servidor compatible con la API de OpenAI para prototipos de atención al cliente o asistentes internos.
- Aceleración con decodificación especulativa: en Caminus 0.4.2 o superior, el bloque MTP permite drafting sin fichero adicional, útil para reducir latencia en cargas interactivas.
- Evaluación de cuantizaciones: sirve como referencia práctica para comparar estrategias de cuantización por tensor frente a Q4_K_M estándar en hardware RDNA3.

## Benchmarks y rendimiento

Datos medidos por el autor con Caminus (build previa a 0.4.2, batch 1, relojes altos) y con llama.cpp estándar:

| Metrica | Este fichero | Swift Q4_K_M de UkisAI |
|---|---|---|
| Tamano | 15,84 GB | ~17,4 GB (1,6 GB mayor) |
| RX 7900 XT, tok/s @512 | 42,5 | 37,9 |
| RX 7900 XTX, tok/s @512 | 50,2 | 45,2 |
| Top-1 prosa (vs BF16) | 96,5 % | 96,7 % |
| Top-1 codigo (vs BF16) | 96,9 % | 96,6 % |
| KL divergencia | 23-29 % mayor que Q4_K_M | referencia |
| llama.cpp estandar | 7-8 % mas rapido que Q4_K_M | referencia |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 16 GB para los pesos; con contexto de 32K y caché KV en Q6_K, se recomienda una GPU de 20 GB o más.
- GPU objetivo: Radeon RX 7900 XT (20 GB) y RX 7900 XTX (24 GB) con ROCm; el autor no reporta cifras para otras tarjetas.
- Cabe en GPU de consumo AMD de gama alta; en NVIDIA o CPU funciona vía llama.cpp, aunque la mezcla de cuantización está optimizada para los kernels de Caminus en RDNA3.
- Despliegue: llama.cpp (`llama-server -ngl 99 -fa on -c 32768 --jinja`) disponible hoy; Caminus desde 0.4.2 (aún sin publicar) para el máximo rendimiento y drafting MTP; otros motores que lean Q4_K, Q6_K, IQ4_XS y Q4_0.
- Latencia: 23,51 ms por paso de decodificación a 512 tokens de contexto y 24,01 ms a 4.096 en la RX 7900 XT; 19,93 ms a 512 en la XTX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del fichero | Licencia | Notas |
|---|---|---|---|---|---|
| Este fichero (Incus) | 27,3B | 32K en el ejemplo | 15,84 GB | Swift Open 1.0 | Optimizado para RX 7900 XT/XTX con Caminus |
| Swift Q4_K_M de UkisAI | 27,3B | no disponible | ~17,4 GB | Swift Open 1.0 | Referencia estándar; más lento y mayor |
| GSQ-RCO IQ3_S de UkisAI | 27,3B | no disponible | 11,77 GB | Swift Open 1.0 | Más pequeño y rápido, claramente menos preciso |

No se dispone de comparación con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La licencia Swift Open 1.0 solo permite uso comercial gratuito por debajo de 1.000.000 USD de ingresos brutos anuales; por encima se requiere licencia empresarial.
- La KL divergencia frente al BF16 es un 23-29 % mayor que la del Q4_K_M de referencia, por lo que la fidelidad distribucional es algo inferior aunque el top-1 sea similar.
- Las ganancias de velocidad están medidas con Caminus en RDNA3; en llama.cpp u otras GPU el margen frente a un Q4_K_M puede variar.
- Caminus 0.4.2 no está publicado: hoy solo se puede usar llama.cpp para explotar el fichero, y el drafting MTP queda pendiente de esa versión.
- Modelo solo de texto; no admite visión ni audio.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del modelo base y no está verificado.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.
- No se han publicado benchmarks de tareas estándar, lo que dificulta comparar su calidad frente a otros modelos de 27B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jdominick05/Swift-1.5-Qwen3.8-27B-Incus-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Licencia: https://huggingface.co/jdominick05/Swift-1.5-Qwen3.8-27B-Incus-GGUF/blob/main/LICENSE
- Caminus (GitHub): https://github.com/jdominick05/caminus
- Guía de inicio de Caminus: https://github.com/jdominick05/caminus/blob/main/docs/quickstart.md
