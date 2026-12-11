# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro` es una variante experimental de investigación desarrollada por el usuario dimitarpg13 dentro de la familia "semsimula", un proyecto que explora modelos de lenguaje conservativos basados en mecánica lagrangiana en lugar de la arquitectura transformer tradicional. Se trata de un modelo de 76,6 millones de parámetros, 8 capas y anchura 384, entrenado desde cero sobre OpenWebText con un presupuesto de 532,48 millones de tokens. No es un modelo de producción, sino un brazo de un estudio de ablación pre-registrado sobre mecanismos de normalización (LayerNorm).

La particularidad de esta variante (denominada SR2-NP-L8-LN0) es que aplica la proyección LayerNorm únicamente en la capa 0 y en la cabeza de lectura final, en lugar de en cada capa como su modelo hermano SR2-NP-L8. El objetivo declarado es medir si el núcleo conservativo necesita la proyección tras cada paso y qué cambia al eliminarla. El resultado es una perplejidad de validación de 50,09 frente a 49,27 del modelo con proyección en todas las capas, es decir, un 1,7 % peor.

Es relevante para investigadores interesados en arquitecturas no-transformer, modelos basados en energía y estudios de ablación reproducibles, no para aplicaciones de generación de texto en producción. El modelo es de tipo "attention-free", usa dinámica de Fock, potencial gaussiano anisótropo, integrador BAOAB y geometría riemanniana, y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conservative language model (no-transformer, attention-free), dinámica lagrangiana con potencial escalar, 8 capas, anchura 384 |
| Parámetros totales | 76.594.057 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluación a bloque 512) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generación ("Gen 3") de la familia semsimula. No es un transformer: es un modelo de lenguaje conservativo con potencial escalar, sin atención y sin fuerza de pares ("no pair force"), que evoluciona el estado mediante mecánica lagrangiana. Incorpora múltiples innovaciones técnicas denotadas en sus etiquetas: espacio de Fock, potencial gaussiano anisótropo, integrador BAOAB (variante de dinámica molecular), gradientes "live" y geometría riemanniana con geodésicas y métrica de Jacobi. La variante concreta de este modelo aplica la proyección LayerNorm (sin ganancia ni sesgo, sobre la esfera centrada de radio √d) solo en la capa 0 y en la cabeza de lectura final, dejando la velocidad sin proyectar.

El entrenamiento se realizó desde cero sobre el dataset Skylion007/openwebtext, con un presupuesto total de 532.480.000 tokens (32.500 pasos × 32 de batch × 512 de longitud de bloque). La configuración de datos, schedule, batches, tasa de aprendizaje, semilla y fricción (γ = 0,1) es idéntica a la del modelo SR2-NP-L8, lo que permite una comparación controlada paso a paso. Según la model card, el entrenamiento transcurrió sin pasos omitidos ni disparadores de watchdog o picos, con norma de gradiente global por debajo de 0,65 en los 650 pasos registrados. No se menciona RLHF ni DPO; es un modelo puramente pre-entrenado para investigación.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`), orientada a investigación más que a uso práctico.
- Modelado de lenguaje autoregresivo evaluado mediante perplejidad sobre OpenWebText.
- Capacidad de razonamiento y código: no documentada ni evaluada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modelo basado en energía con dinámica conservativa; sirve como banco de pruebas para estudiar el efecto de la normalización en arquitecturas no-transformer.

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como referencia reproducible para estudiar si las proyecciones de normalización son necesarias en cada capa de un núcleo conservativo, comparando directamente con SR2-NP-L8 bajo idéntico presupuesto de tokens.
- Estudios de ablación controlados: al compartir datos, schedule, semilla y batches con el modelo hermano, permite aislar el efecto de un único cambio (la LayerNorm por capa) en la perplejidad.
- Reproducción de experimentos pre-registrados: útil para investigadores que quieran replicar el protocolo "ladder study" de la familia semsimula y validar sus conclusiones.
- Análisis de estabilidad dinámica: la métrica de norma del estado fuera de la esfera por capa permite estudiar cómo evoluciona el estado interno en modelos basados en energía sin normalización por capa.
- Docencia y divulgación: ejemplo didáctico de modelo de lenguaje construido sobre mecánica lagrangiana, integradores BAOAB y geometría riemanniana, con trazabilidad de resultados paso a paso.
- Base para la pantalla de profundidad ("depth-knob screen"): la model card lo identifica como base de la colección de profundidad variable, por lo que sirve como punto de partida para experimentos que varían el número de capas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre OpenWebText, split de validación, perplejidad a bloque 512:

| Modelo | Capas | Parámetros | PPL asentada |
|---|---:|---:|---:|
| Este modelo (SR2-NP-L8-LN0) | 8 | 76.594.057 | 50,09 |
| SR2-NP-L8 (proyección en cada capa) | 8 | 76.594.057 | 49,27 |
| SR2-NP | 2 | 76.434.307 | 58,51 |
| GPT-2 FF14 emparejado | 8 | 76.614.144 | 44,07 |

La perplejidad "asentada" es la media de las tres últimas evaluaciones de 500 pasos (50,06, 50,23, 49,98). El mejor valor puntual fue 48,23 en el paso 31.000. Frente a SR2-NP-L8, la diferencia es de +1,7 % (0,017 nats de media, desviación estándar 0,005 sobre 61 evaluaciones desde el paso 2.500). Frente al GPT-2 emparejado en parámetros, este modelo queda un 13,7 % por detrás. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,6 millones de parámetros, en FP32 ocuparía aproximadamente 0,3 GB de pesos, y en FP16 unos 0,15 GB, aunque el formato de pesos y las opciones de cuantización no se documentan.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en cualquier GPU consumer moderna (RTX 3060 en adelante), pero al ser un modelo de investigación en PyTorch puro, no se garantiza compatibilidad con runtimes optimizados.
- Cabe en GPU consumer: sí, por tamaño de parámetros, aunque no hay guía oficial de despliegue.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | PPL (OpenWebText) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| Este modelo (SR2-NP-L8-LN0) | 76,6 M | 8 | No disponible | 50,09 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8 | 76,6 M | 8 | No disponible | 49,27 | CC-BY-4.0 (según familia) | Hugging Face |
| SR2-NP | 76,4 M | 2 | No disponible | 58,51 | CC-BY-4.0 (según familia) | Hugging Face |
| GPT-2 FF14 emparejado | 76,6 M | 8 | No disponible | 44,07 | No disponible | Hugging Face |

La comparación más directa es con SR2-NP-L8, del que se diferencia únicamente en la ubicación de la proyección LayerNorm. Frente al GPT-2 emparejado en parámetros, el modelo conservativo queda por detrás en perplejidad, lo que sugiere que la arquitectura no-transformer aún no iguala a un transformer de tamaño equivalente en esta tarea.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final.
- Solo entrenado y evaluado en inglés; no hay capacidades multilingües.
- Perplejidad superior a la de su modelo hermano SR2-NP-L8 (+1,7 %) y muy superior a la de un GPT-2 emparejado (+13,7 %), lo que limita su calidad de generación.
- Riesgo de alucinación y de generación incoherente: no se documentan evaluaciones de calidad cualitativa, solo perplejidad.
- Sin datos sobre sesgos; al entrenarse sobre OpenWebText, hereda los sesgos de ese corpus web.
- No se documentan mecanismos de seguridad, alineación ni filtrado.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un modelo experimental no se recomienda su uso comercial.
- No hay soporte documentado para cuantización ni para runtimes de inferencia optimizados, lo que dificulta su despliegue.
- El estado interno se aleja de la esfera en las capas profundas (norma relativa de hasta 1,35 en la capa 7), lo que puede afectar a la estabilidad en contextos más largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- Modelo hermano SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Modelo SR2-NP (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 variable-depth: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
