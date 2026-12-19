# hammad911/qwen2.5-0.5b-urdu-cpt70

## Resumen

`qwen2.5-0.5b-urdu-cpt70` es un modelo de lenguaje base derivado de Qwen2.5-0.5B, desarrollado por el usuario hammad911 como proyecto de curso universitario (CS 417). Consiste en un ajuste mediante preentrenamiento continuado (continued pretraining, CPT) sobre un corpus compuesto al 70 % en urdu y al 30 % en inglés, con el objetivo de mejorar la competencia del modelo en urdu manteniendo un nivel razonable de inglés.

El modelo conserva la arquitectura Qwen2 original de 0,5B parámetros (494.032.768 parámetros según los metadatos del Hub) y se distribuye en formato safetensors compatible con `transformers`. Es un modelo base: completa texto y no sigue instrucciones, por lo que no debe usarse directamente como asistente conversacional sin un ajuste posterior.

Su relevancia es principalmente investigadora y educativa: demuestra el efecto de un CPT bilingüe de bajo coste en un modelo pequeño, con métricas publicadas de bits/byte y perplejidad sobre datos retenidos de urdu y de FineWeb-Edu en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, derivado de Qwen/Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas por el autor) |
| Idiomas soportados | ur, en |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only de 0,5B parámetros con atención causal estándar. Sobre esa base se aplicó un preentrenamiento continuado con un corpus de 10 millones de tokens compuesto por Express News, Wikipedia en urdu, CC-100 en urdu y FineWeb-Edu en inglés, con una proporción 70/30 urdu/inglés. No se menciona el uso de RLHF, DPO ni ajuste por instrucciones; el resultado es un modelo base de completado de texto.

El autor reporta métricas de verosimilitud sobre datos retenidos: en urdu (noticias de 2026 no vistas) los bits/byte bajan de 1,285 en el modelo base a 0,871 en este modelo, con una perplejidad de 5,15. En inglés (FineWeb-Edu) los bits/byte pasan de 0,831 a 0,855, con una perplejidad de 14,57, lo que indica una ligera degradación del inglés tras el CPT. El entrenamiento se realizó con una única semilla.

## Capacidades

- Generación de texto y completado de secuencias en urdu e inglés.
- Mejora sustancial de la modelización del urdu respecto al modelo base Qwen2.5-0.5B, según las métricas de bits/byte y perplejidad.
- Capacidad bilingüe urdu/inglés, aunque con riesgo de mezcla de idiomas.
- No es un modelo de instrucciones: no soporta de forma fiable tool calling, function calling ni razonamiento multi-paso guiado.
- No dispone de modo de razonamiento (thinking), visión, audio ni otras capacidades multimodales.
- Capacidad de conversación limitada: la etiqueta del pipeline es `text-generation` y el modelo puede completar turnos, pero sin alineación conversacional.

## Casos de uso

- Investigación sobre preentrenamiento continuado en lenguas de bajos recursos: sirve como referencia reproducible para estudiar el intercambio (trade-off) entre urdu e inglés en modelos de 0,5B con métricas de bits/byte y perplejidad.
- Experimentos académicos de modelado de lenguaje en urdu: útil para evaluar perplejidad y probabilidad de secuencias en corpus de noticias o Wikipedia en urdu.
- Punto de partida para ajuste por instrucciones en urdu: al haber mejorado la modelización del urdu, puede servir como base para un SFT posterior orientado a tareas concretas.
- Generación de texto de bajo coste en entornos con recursos limitados: al tener 0,5B parámetros, puede ejecutarse en CPU o GPU de gama baja para prototipos de completado de texto.
- Estudio de mezcla de idiomas (code-switching): permite analizar cómo un modelo pequeño entrenado con proporciones 70/30 gestiona contextos bilingües urdu-inglés.
- Docencia y prácticas de NLP: el propio autor lo plantea como proyecto de curso, por lo que encaja en asignaturas de procesamiento de lenguaje natural para ilustrar CPT y evaluación con perplejidad.
- Evaluación comparativa de tokenizadores y corpus: útil para medir cómo distintos corpus en urdu afectan a las métricas de compresión (bits/byte) de un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta métricas de verosimilitud sobre datos retenidos:

| Metrica | Base (Qwen2.5-0.5B) | Este modelo |
|---|---|---|
| Bits/byte en urdu (noticias 2026 no vistas) | 1,285 | 0,871 |
| Perplejidad en urdu | no disponible | 5,15 |
| Bits/byte en ingles (FineWeb-Edu) | 0,831 | 0,855 |
| Perplejidad en ingles | no disponible | 14,57 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,0-1,2 GB para los pesos (494M parámetros), más overhead de activaciones y KV cache; en la práctica, menos de 2 GB en fp16 para contextos moderados.
- En cuantización de 8 bits: alrededor de 0,5-0,6 GB de pesos; en 4 bits: alrededor de 0,3-0,4 GB (cuantizaciones no publicadas por el autor, pero convertibles con herramientas estándar).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU para prototipos.
- Cabe en GPU consumer de gama baja e incluso en dispositivos con poca memoria.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y conversión a GGUF para llama.cpp/Ollama si se desea (no publicada por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| hammad911/qwen2.5-0.5b-urdu-cpt70 | 494M | no disponible | ur, en | no disponible | CPT 70/30 urdu/inglés, modelo base |
| Qwen/Qwen2.5-0.5B | 494M | no disponible | multilingüe (incluye urdu e inglés) | no disponible en esta ficha | Modelo base original; peor bits/byte en urdu (1,285) |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | no disponible | multilingüe | no disponible en esta ficha | Variante ajustada por instrucciones; no comparable en métricas de CPT |
| Modelos urdu de mayor tamano (p. ej. familia Qwen2.5 1.5B/3B) | 1,5B-3B | no disponible | multilingüe | no disponible en esta ficha | Mayor capacidad pero más recursos; no evaluados en la informacion disponible |

La comparativa directa con alternativas específicas de urdu no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones; puede completar texto de forma incoherente o no detenerse.
- Entrenado con una única semilla y como proyecto de curso; los resultados pueden no ser robustos.
- Afirma hechos incorrectos con confianza (alucinación) y puede mezclar idiomas.
- No debe usarse para cuestiones médicas, legales, religiosas u otras de importancia.
- El CPT redujo ligeramente la calidad en inglés (bits/byte de 0,831 a 0,855).
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene consultar al autor antes de usarlo en producción.
- Corpus de entrenamiento no redistribuido; no se detallan posibles sesgos de las fuentes (Express News, Wikipedia, CC-100, FineWeb-Edu).
- Longitud de contexto no especificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hammad911/qwen2.5-0.5b-urdu-cpt70
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
