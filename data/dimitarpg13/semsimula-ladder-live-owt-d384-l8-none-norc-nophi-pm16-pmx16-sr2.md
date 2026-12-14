# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2` es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro del proyecto SemSimula. Se trata de un modelo de generación de texto en inglés que abandona la arquitectura transformer convencional en favor de un enfoque de "modelo de lenguaje conservativo" basado en mecánica lagrangiana y potenciales escalares, con integración exacta de un flujo amortiguado. Con 76,6 millones de parámetros y ocho capas, está entrenado sobre OpenWebText con un presupuesto de 532,48 millones de tokens.

El modelo forma parte de un "estudio de escalera" (ladder study) pre-registrado en el que se comparan variantes con y sin pozos de potencial (Poisson-mode wells) a distintas profundidades, manteniendo constantes datos, semilla, horario y tamaño de lote. La variante que nos ocupa integra 16 pozos de modo Poisson en el flujo amortiguado sobre el núcleo conservativo de ocho capas, y constituye la "Generación 3" del proyecto.

Su relevancia es fundamentalmente investigadora: explora si la física de segundo orden y las geometrías riemannianas (métricas de Jacobi, geodésicas) pueden ofrecer alternativas viables a la atención, midiendo el efecto de cada mecanismo con comparaciones emparejadas por paso. No está pensado para uso en producción, sino como evidencia empírica sobre arquitecturas no-transformer y modelos basados en energía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no-transformer, sin atención), basado en mecánica lagrangiana, potencial escalar y flujo amortiguado con integrador exacto (BAOAB); registros de modo Poisson |
| Parámetros totales | 76.600.361 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el bloque de entrenamiento y evaluación es de 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (librería pytorch; repositorio de 1,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo conservativo de segundo orden sin atención ni fuerza de par enrutada ("no-pair-force"), con un flujo de modo rígido amortiguado exacto ("exact damped stiff-mode flow"). Sobre este núcleo de ocho capas se integran exactamente 16 pozos de modo Poisson ("Poisson-mode wells"), compartidos entre capas, con profundidad configurada por capa. El modelo emplea mecánica lagrangiana con potencial gaussiano anisotrópico, integración BAOAB y geometría riemanniana (geodésicas y métrica de Jacobi). Los 6.304 parámetros adicionales respecto al núcleo sin pozos corresponden a los centros de los 16 modos (6.144), una profundidad por modo y capa (128) y una anchura y semivida por modo (32).

El entrenamiento usa OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico en corpus, tokenizador, horario, lotes, tasa de aprendizaje y semilla que el resto de la escalera, lo que permite comparaciones emparejadas por paso. No se menciona RLHF ni DPO; el objetivo es modelado de lenguaje autorregresivo medido por perplejidad. El registro de salud de la ejecución indica ausencia de pasos omitidos y de disparos de watchdog o picos; la norma global del gradiente superó 1,0 en 4 de 662 pasos registrados (máximo 1,81 en el paso 18.800, recuperado de inmediato), con dos reanudaciones desde checkpoints con estado del optimizador y muestreador de lotes restaurados.

## Capacidades

- Generación de texto autorregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje medido por perplejidad sobre OpenWebText.
- Investigación de mecanismos: ablación emparejada de pozos de potencial y profundidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Capacidades especiales: modo de física conservativa de segundo orden, integrador exacto, geometría riemanniana; sin atención.
- Capacidades de visión, audio o "thinking mode": no disponible.

## Casos de uso

- Investigación en arquitecturas no-transformer: sirve como punto de comparación controlado para estudiar si los mecanismos de física conservativa pueden sustituir a la atención en modelado de lenguaje, gracias a su presupuesto de tokens y configuración idénticos a los del resto de la escalera.
- Ablación de mecanismos: permite aislar el efecto de los pozos de potencial (16 modos) frente al núcleo sin pozos, comparando curvas de perplejidad emparejadas por paso.
- Estudio de escalado en profundidad: al existir variantes de 2 y 8 capas con y sin pozos, se usa para medir cómo interactúan profundidad y mecanismos de potencial a presupuesto de tokens fijo.
- Reproducibilidad de experimentos pre-registrados: su configuración fija (semilla, horario, lotes) lo hace adecuado como referencia para replicar resultados de la Generación 3.
- Enseñanza de modelos basados en energía: ilustra de forma concreta la implementación de un modelo de lenguaje lagrangiano con integrador BAOAB y potencial gaussiano anisotrópico.
- Evaluación de perplejidad en inglés sobre OpenWebText: útil para comparar familias de modelos pequeños (~76 M de parámetros) en la misma partición de validación y con los mismos lotes.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Capas | Pozos | Parámetros | PPL asentada (OpenWebText val., bloque 512) |
|---|---:|---:|---:|---:|
| **Este modelo (L8-PMX-K16-NP)** | 8 | 16 | 76.600.361 | **48,55** |
| SR2-NP-L8 | 8 | 0 | 76.594.057 | 49,27 |
| PMX-K16-NP | 2 | 16 | 76.440.514 | 54,21 |
| SR2-NP | 2 | 0 | 76.434.307 | 58,51 |
| GPT-2 FF14 emparejado | 8 | — | 76.614.144 | 44,07 |
| GPT-2 W2 emparejado (mismo horario y LR) | 8 | — | 33.691.776 | 48,37 |
| GPT-2 emparejado (cosine propio a 6e-4) | 8 | — | 33.691.776 | 49,81 |

Comparación por pasos frente a SR2-NP-L8 (mismos lotes de evaluación):

| Paso | Fase | SR2-NP-L8 | Este modelo | Brecha (nats) | Ratio |
|---|---:|---:|---:|---:|---:|
| 500 | warm-up | 501,33 | 494,87 | −0,013 | 0,987 |
| 1.500 | warm-up | 193,10 | 182,47 | −0,057 | 0,945 |
| 3.500 | estable | 112,99 | 112,16 | −0,007 | 0,993 |
| 5.000 | estable | 94,44 | 94,78 | +0,004 | 1,004 |
| 10.000 | estable | 70,30 | 70,33 | +0,000 | 1,000 |
| 20.000 | estable | 58,76 | 57,57 | −0,021 | 0,980 |
| 25.000 | decay | 55,06 | 54,24 | −0,015 | 0,985 |
| 30.000 | decay | 49,34 | 48,52 | −0,017 | 0,983 |
| Asentada (31.500–32.500) | — | 49,27 | 48,55 | −0,015 | 0,985 |

Notas del autor: la PPL asentada es la media de las últimas tres evaluaciones (48,57; 48,69; 48,39); la mejor fue 46,75 en el paso 31.000. Los pozos reducen la perplejidad un 7,35% a dos capas y un 1,46% a ocho; la profundidad la reduce un 15,8% sin pozos y un 10,4% con ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~76,6 M de parámetros en fp32 el peso ocupa unos 0,3 GB, y en fp16/bf16 unos 0,15 GB, más estados del integrador y activaciones.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería alojar los pesos en memoria.
- Cabe en GPU consumer: sí, por tamaño de parámetros; sin datos de latencia oficiales.
- Opciones de despliegue: la model card solo declara `pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no-transformer es improbable que esos motores la soporten sin trabajo específico.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText val.) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (L8-PMX-K16-NP) | 76,6 M | bloque 512 | 48,55 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8 (misma familia, sin pozos) | 76,6 M | bloque 512 | 49,27 | CC-BY-4.0 | Hugging Face |
| GPT-2 FF14 emparejado (misma anchura y profundidad) | 76,6 M | bloque 512 | 44,07 | no disponible | Hugging Face |
| GPT-2 W2 emparejado (mismo horario y LR) | 33,7 M | bloque 512 | 48,37 | no disponible | Hugging Face |

Comparación con modelos de propósito general de tamaño similar: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: no hay evidencia de uso en aplicaciones reales ni de robustez fuera de la distribución de OpenWebText.
- Solo inglés; sin capacidades multilingües declaradas.
- Longitud de contexto no especificada; el entrenamiento y la evaluación usan bloques de 512 tokens.
- Riesgo de alucinación: no evaluado; al ser un modelo de 76 M de parámetros y 0,53 B de tokens, su calidad de generación es limitada.
- Sesgos: no documentados; OpenWebText hereda los sesgos del contenido web filtrado por enlaces de Reddit.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones del dataset de origen.
- Resultados de benchmarks declarados por el autor y marcados como no verificados.
- Sin soporte documentado en motores de inferencia estándar (vLLM, llama.cpp, TGI) por su arquitectura no-transformer.
- El autor indica que a ocho capas los pozos aportan poco (1,46% frente a 7,3% a dos capas); no debe interpretarse como una mejora generalizable a mayor profundidad o mayor presupuesto de tokens.
- No hay modelo con estos pozos entrenado más allá de 0,53 B de tokens; la comparación a 2,13 B solo existe para la variante sin pozos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2
- Núcleo sin pozos SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Variante de dos capas con pozos PMX-K16-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- Variante de dos capas sin pozos SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2-NP-L8-2B (2,13 B tokens, sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- GPT-2 emparejado (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Generación 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
