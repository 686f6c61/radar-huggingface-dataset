# Davlydav/SOLEMN-Qwen4-35B-A3B-Cyber-REAP-19B

## Resumen

SOLEMN-Qwen4-35B-A3B-Cyber-REAP-19B es un modelo derivado del Qwen4-35B-A3B-Cyber de sergiogmn, podado mediante REAP (expert pruning) para reducir el número de expertos por capa MoE de 256 a 128. Lo publica el usuario Davlydav en formato BF16 (safetensors) y está pensado exclusivamente para código, ciberseguridad y agentes con herramientas, no como asistente general.

El modelo conserva 18,92 mil millones de parámetros en el lado de texto (frente a los 35,04B del padre), más un codificador de visión de 0,45B y una cabeza MTP de 0,46B, con aproximadamente 3B de parámetros activos por token. Mantiene la tabla de n-gramas de 20,48B parámetros del padre, lo que eleva el repositorio a 80,6 GB en disco.

Su relevancia radica en ofrecer los pesos completos en BF16 antes de cuantizar, sirviendo como punto de partida para generar cuantizaciones propias (GGUF, MLX, EXL3, AWQ) o para fine-tuning, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mixture-of-experts), podada con REAP a 128 expertos enrutados por capa en 40 capas |
| Parametros totales | 18,92B texto + 0,45B visión + 0,46B MTP; 40,3B incluyendo tabla n-gramas de 20,48B |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al checkpoint BF16; el autor distribuye cuantizaciones GGUF (Q4_K_M, IQ3, IQ2) en repos separados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer MoE de Qwen4-35B-A3B con 40 capas, 256 expertos enrutados por capa en el padre, reducidos a 128 mediante REAP (expert pruning con estadísticas de enrutamiento). Los cambios respecto al padre se limitan a los expertos enrutados y sus routers en todas las capas más la cabeza MTP; la atención, los expertos compartidos, la tabla n-gramas, el codificador de visión, el tokenizador y la plantilla de chat son idénticos al modelo base. El autor indica que los tensores podados coinciden bit a bit con las filas de expertos conservados del padre en 123 tensores.

El modelo incluye ablación de rechazos (abliteration) heredada del padre y ha pasado por fine-tuning de ciberseguridad y dominio agentico en el modelo base (sergiogmn/Qwen4-35B-A3B-Cyber). Los detalles sobre dataset de entrenamiento, número de tokens y técnicas de RLHF/DPO no están disponibles en la documentación proporcionada. El autor incluye `reap_manifest.json` con la lista de expertos conservados y referencia un artículo arXiv (2510.13999).

## Capacidades

- Generación de código: escritura, corrección y revisión de código.
- Tareas de ciberseguridad: análisis de logs, investigación de incidentes y revisión de seguridad.
- Trabajo agente multi-paso con herramientas (tool calling / function calling).
- Razonamiento con presupuesto de pensamiento configurable (etiquetas think, con budget especificable en benchmarks).
- Capacidad multimodal de entrada imagen-texto según la pipeline tag y el codificador de visión heredado (aunque el autor solo testó texto).
- Conversación en inglés; el autor advierte que abandonó gran parte del conocimiento general (historia, trivia, otros idiomas) durante el ajuste.
- Abliteración que reduce rechazos: 0% de rechazos en 200 preguntas de seguridad benignas, 0% en prompts seguros de XSTest y 10% en prompts claramente dañinos.

## Casos de uso

- Generación y revisión de código en producción: el modelo escribe, corrige y revisa código con soporte de tool calling, integrándose en pipelines de CI/CD para validación automatizada de cambios.
- Análisis de logs de seguridad: procesa logs extensos y los resume o señala anomalías, aprovechando su orientación a ciberseguridad.
- Investigación de incidentes: razona sobre cadenas de eventos usando tool calling para consultar fuentes externas en un flujo agente.
- Revisión de seguridad de código: analiza parches o ficheros en busca de vulnerabilidades, con el conocimiento de dominio del fine-tuning Cyber.
- Agentes de automatización en entornos controlados: ejecuta tareas multi-paso con herramientas (debe correrse en sandbox dado el riesgo de prompt injection).
- Base para fine-tuning de dominio: al estar en BF16 completo, es el punto de partida para adaptar los pesos a tareas específicas de código o seguridad.
- Generación de cuantizaciones propias: los pesos completos permiten producir GGUF, MLX, EXL3 o AWQ a medida para despliegue en GPUs concretas.

## Benchmarks y rendimiento

El autor no evalúa directamente los pesos BF16; las puntuaciones provienen de las capas GGUF derivadas de este mismo corte:

| Modelo | Cuantización | HumanEval+ | MBPP+ | CyberMetric-500 |
|---|---|---|---|---|
| Qwen4-35B-A3B stock | Q4_K_M | 92,1% | no ejecutado | no ejecutado |
| Qwen4-35B-A3B-Cyber (padre) | Q4_K_M | 91,5% | 72,8% | 94,4% |
| SOLEMN-16G | Q4_K_M | 84,8% | 71,4% | 90,2% |
| SOLEMN-10G | IQ3 | 83,5% | 68,8% | 88,2% |
| SOLEMN-8G | IQ2-IQ3 | 84,8% | 70,6% | 86,8% |
| SOLEMN-7G | IQ2 | 78,7% | 65,9% | 87,2% |

HumanEval+ y MBPP+ evaluados con EvalPlus 0.3.1, decodificación greedy, budget de pensamiento 4096; CyberMetric-500 con temperatura 0 y pensamiento desactivado.

## Requisitos de hardware

- VRAM estimada para el checkpoint BF16: alrededor de 39,6 GB de pesos más 41,0 GB de la tabla n-gramas (que se puede mapear en memoria en CPU con llama.cpp), total ~80,6 GB en disco.
- GPUs recomendadas para BF16 en GPU: A100 80GB o H100 80GB; no cabe completo en GPU de consumo.
- En GPU de consumo: usar las capas GGUF del autor (SOLEMN-7G con 6,2 GB en GPU, SOLEMN-8G con 7,0 GB, SOLEMN-10G con 8,1 GB, SOLEMN-16G con 11,6 GB, todos en formato Q4_K_M o inferiores).
- Despliegue: transformers 5.27.1 construye Qwen4MoeForConditionalGeneration desde config.json; las capas GGUF están preparadas para llama.cpp; cuantizaciones MLX, EXL3 y AWQ son generables a partir de estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros texto | Contexto | HumanEval+ | CyberMetric-500 | Licencia |
|---|---|---|---|---|---|
| SOLEMN-Qwen4-35B-A3B-Cyber-REAP-19B | 18,92B (3B activos) | no disponible | 84,8% (vía 16G Q4_K_M) | 90,2% (vía 16G) | Apache-2.0 |
| Qwen4-35B-A3B-Cyber (padre) | 35,04B | no disponible | 91,5% | 94,4% | Apache-2.0 |
| Qwen4-35B-A3B stock | no disponible | no disponible | 92,1% | no disponible | Apache-2.0 |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (MoE podado para ciberseguridad y agentes).

## Limitaciones y advertencias

- No es un asistente general: el autor advierte explícitamente que perdió gran parte del conocimiento general (historia, trivia, otros idiomas) al podar; el grado de pérdida no se midió.
- Riesgo de alucinación: no evaluado.
- Solo inglés.
- La ablación reduce rechazos, lo que incrementa el riesgo de seguir instrucciones maliciosas incrustadas en salidas de herramientas (prompt injection). El autor recomienda ejecutar agentes en sandbox y tratar las salidas de herramientas como no fiables.
- El codificador de visión no fue probado por el autor; solo se validó el lado de texto.
- No se ha realizado una carga completa en tamaño real en transformers (requiere ~80,6 GB entre pesos y tabla n-gramas).
- Requiere `trust_remote_code=True` para el tokenizador de referencia.
- El checkpoint no incluye cuantizaciones: para GPU de consumo hay que descargar los repos GGUF SEPARADOS.

## Enlaces

- [Hugging Face: SOLEMN-Qwen4-35B-A3B-Cyber-REAP-19B](https://huggingface.co/Davlydav/SOLEMN-Qwen4-35B-A3B-Cyber-REAP-19B)
- [Modelo base: sergiogmn/Qwen4-35B-A3B-Cyber](https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber)
- [SOLEMN-16G GGUF](https://huggingface.co/Davlydav/SOLEMN-16G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF)
- [SOLEMN-10G GGUF](https://huggingface.co/Davlydav/SOLEMN-10G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF)
- [SOLEMN-8G GGUF](https://huggingface.co/Davlydav/SOLEMN-8G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF)
- [SOLEMN-7G GGUF](https://huggingface.co/Davlydav/SOLEMN-7G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF)
- [Repositorio GitHub SOLEMN](https://github.com/Deadlydav/SOLEMN)
- [Dataset SOLEMN-Points-v1](https://huggingface.co/datasets/Davlydav/SOLEMN-Points-v1)
- Artículo arXiv: 2510.13999 (referenciado en los tags)
