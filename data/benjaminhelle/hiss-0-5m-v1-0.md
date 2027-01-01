# BenjaminHelle/HISS-0.5M-V1.0

## Resumen
HISS-0.5M-V1.0 es un modelo de lenguaje causal de tipo base (pretrained), desarrollado por Benjamin Helle, que forma parte de la familia HISS (High Intelligence Small Size). Con 502.475 parámetros (aproximadamente 0,5 millones), es un modelo extremadamente compacto entrenado desde cero para experimentación con modelos de lenguaje por debajo del millón de parámetros. No está ajustado a instrucciones: su función es continuar texto, no mantener conversaciones.

El modelo utiliza una arquitectura transformer decoder-only personalizada con bloques en bucle ("looped"), atención multi-query (MQA) con QK-Norm y RoPE, SwiGLU, RMSNorm y embeddings de entrada y salida compartidos. Tiene una longitud de contexto de 512 tokens y un vocabulario de 1.984 tokens BPE a nivel de bytes. Se entrenó sobre 399.769.600 tokens con un corpus que combina DCLM-Baseline, Cosmopedia-v2, FineWeb-Edu-Dedup y datos curados de Wikipedia y razonamiento sintético.

Su relevancia radica en ser un caso de estudio reproducible de entrenamiento desde cero en hardware de consumo (una única AMD RX 7600), y en su utilidad como punto de partida para fine-tuning o despliegue en dispositivos muy limitados, como microcontroladores. Por su tamaño, su rendimiento en tareas de conocimiento es muy bajo (media de 38,17% en los benchmarks publicados), por lo que debe entenderse como una herramienta de experimentación, no como un modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con arquitectura personalizada y bloques en bucle (looped); 12 capas efectivas (2 de preludio + 4×2 de núcleo en bucle + 2 de coda; 8 bloques únicos) |
| Parametros totales | 502.475 (~0,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos exportados en float32; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (float32) |

Otros datos técnicos proporcionados: tamaño oculto de 64, 2 cabezas de consulta y 1 de clave-valor (MQA, dimensión de cabeza 32), tamaño de feed-forward 176, vocabulario de 1.984 tokens BPE a nivel de bytes con dígitos aislados, checkpoint en el paso 12.200 con pérdida de validación de 3,1506, y embeddings de entrada y salida compartidos.

## Arquitectura y entrenamiento
HISS-0.5M-V1.0 emplea un transformer decoder-only con una arquitectura personalizada de bloques en bucle: 12 capas efectivas compuestas por 2 capas de preludio, un núcleo de 4 bloques que se ejecuta dos veces (4×2) y 2 capas de coda, lo que da 8 bloques únicos. Incorpora atención multi-query (MQA) con 2 cabezas de consulta y 1 de clave-valor (dimensión de cabeza 32), QK-Norm y RoPE, SwiGLU en el feed-forward (tamaño 176) y RMSNorm. Además, usa un kernel de mezcla causal depthwise y embeddings de entrada y salida compartidos. La dimensión oculta es de 64.

El entrenamiento se realizó desde cero en una única GPU AMD RX 7600 con un pipeline personalizado en PyTorch: 12.200 pasos, optimizador AdamW, tasa de aprendizaje coseno (de 4e-3 a 2e-4), precisión bfloat16 y una fase final de annealing del 15% de los pasos sobre un split de 70M tokens (50% web educativa limpia y 50% texto curado de razonamiento/QA/lecciones). El corpus total consta de 399.769.600 tokens: 35% de DCLM-Baseline (140M), 25% de Cosmopedia-v2 (100M), 20% de FineWeb-Edu-Dedup (80M) y 20% de Wikipedia curada más razonamiento/QA/lecciones sintéticos (80M). No se documenta RLHF ni DPO; es un modelo base sin ajuste por alineamiento. La implementación exportada de código remoto se verificó frente al modelo de entrenamiento para garantizar paridad exacta en el forward pass.

## Capacidades
- Generación de texto por continuación: completa frases, párrafos o texto educativo y científico corto.
- Razonamiento básico y respuestas de estilo QA, con prompts en formato `Q: ...\nA:` o `Q: ...\nReasoning:`.
- Finalización de texto tipo lección o artículo a partir de un título o una frase inicial.
- Capacidad multilingüe: solo inglés; no se documenta soporte para otros idiomas.
- No soporta tool calling ni function calling.
- No soporta comportamiento de agentes ni razonamiento multi-paso estructurado.
- No dispone de modo de razonamiento explícito (thinking mode), visión ni audio.
- No es un modelo ajustado a instrucciones: no sigue órdenes de estilo chat.

## Casos de uso
- Experimentación local con modelos sub-1M: permite probar arquitecturas personalizadas de transformer muy pequeñas en un entorno controlado, con una sola GPU de consumo o incluso CPU, para estudiar dinámicas de entrenamiento a escala reducida.
- Fine-tuning didáctico y prototipado: al ser un base model con licencia Apache 2.0 y pesos en safetensors, sirve como punto de partida para ajustes en tareas concretas de dominio (clasificación de texto corto, completado de plantillas educativas) en entornos académicos.
- Despliegue en dispositivos muy limitados: con 0,5M parámetros y 512 tokens de contexto, el modelo está pensado para ejecutarse en hardware embebido como ESP32, donde un modelo de varios miles de millones de parámetros sería inviable.
- Generación de texto educativo corto: a partir de prompts tipo `Q: ...\nA:` o títulos de lección, puede producir continuaciones breves de textos didácticos o científicos, siempre con supervisión humana por su alta tasa de error.
- Evaluación de pipelines de inferencia personalizados: su código remoto y su formato float32 permiten validar flujos de carga con `trust_remote_code=True`, exportación de safetensors y verificación de paridad de forward pass.
- Investigación sobre tokenizadores a nivel de bytes: el vocabulario de 1.984 tokens BPE con dígitos aislados puede emplearse para estudiar efectos de tokenización en modelos muy pequeños, comparando con frameworks estándar de LM.

## Benchmarks y rendimiento
Evaluación zero-shot con `acc_norm` sobre los splits completos usando `lm-eval` 0.4.13, tal y como publica el autor:

| Benchmark | HISS-0.5M-V1.0 |
|---|---:|
| ARC-Easy | 28,79% |
| ARC-Challenge | 21,93% |
| HellaSwag | 27,57% |
| PIQA | 53,16% |
| SciQ | 59,40% |
| Media | **38,17%** |

No se han publicado resultados de benchmarks frente a modelos comparables en la información disponible; las cifras anteriores son las únicas reportadas por el autor. El modelo registra una pérdida de validación de 3,1506 en el paso 12.200.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 502.475 parámetros en float32 el peso de los pesos es de aproximadamente 2 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: cualquier GPU; el autor indica que "funciona en cualquier cosa, incluida una CPU".
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo, y también en CPU. El caso de uso destacado es ESP32, es decir, microcontroladores.
- Opciones de despliegue: el modelo se distribuye en safetensors y requiere `trust_remote_code=True` en Transformers por su arquitectura personalizada. No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone en la información proporcionada de resultados comparativos con alternativas de la misma categoría. La model card únicamente menciona que el corpus de entrenamiento es idéntico al de HISS-1M-V1.0, otro modelo de la misma familia con mayor tamaño:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HISS-0.5M-V1.0 | 502.475 | 512 tokens | Apache 2.0 | Hugging Face (`BenjaminHelle/HISS-0.5M-V1.0`) |
| HISS-1M-V1.0 | ~1M (según nombre) | no disponible | no disponible en esta ficha | Misma familia, mencionado por el autor |
| Otros modelos sub-1M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Capacidad muy limitada: con ~0,5M parámetros es esperable obtener respuestas erróneas, repeticiones y continuaciones incoherentes.
- Es un modelo base, no ajustado a instrucciones: no responde a peticiones en formato chat; debe usarse como continuación de texto.
- Ventana de contexto de solo 512 tokens: no es apto para tareas de contexto largo.
- No utilizable para búsqueda factual ni para tareas donde la exactitud sea crítica.
- Solo inglés: no hay soporte documentado para castellano u otros idiomas.
- Riesgo de alucinación elevado por el tamaño y el tipo de entrenamiento (corpus web y sintético).
- Los datos de entrenamiento (DCLM-Baseline, Cosmopedia-v2, FineWeb-Edu-Dedup, Wikipedia y texto sintético) pueden contener errores, sesgos, contenido inseguro o material con derechos de autor heredados de las fuentes.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia (incluir avisos y la licencia), pero el modelo no ofrece garantías de calidad para producción.
- Requiere ejecución de código remoto (`trust_remote_code=True`), lo que implica auditar el código personalizado antes de desplegarlo en entornos sensibles.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento estructurado.

## Enlaces
- Hugging Face: https://huggingface.co/BenjaminHelle/HISS-0.5M-V1.0
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
