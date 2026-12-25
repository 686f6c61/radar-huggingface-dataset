# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix es un modelo de lenguaje conservativo de tipo energy-based desarrollado por el autor dimitarpg13 dentro de la familia de experimentos semsimula. No es un transformer: carece de bloques de atención y modela la generación como una dinámica lagrangiana sobre un potencial escalar, con integración tipo BAOAB y métrica de Jacobi de geometría riemanniana. Tiene 76.585.590 parámetros y está entrenado sobre OpenWebText en inglés.

La variante vfmix introduce una fuerza de pares "sin router" (router-free mixture pair force): en lugar de seleccionar 16 tokens previos mediante un score head, aplica una mezcla de tres términos gaussianos sobre todos los tokens anteriores, calculados mediante 256 características aleatorias fijas (random Fourier features) en tiempo lineal. Con 532.480.000 tokens de entrenamiento, alcanza una perplejidad de validación de 58,08 en bloques de 512, un 0,41 % por debajo de SR2 con routing y un 0,73 % por debajo de SR2-NP sin fuerza de pares.

Es relevante como pieza de un estudio de ablación de mecanismos pre-registrado (ladder study) que compara arquitecturas no-transformer de presupuesto de tokens igualado frente a un transformer GPT-2 equiparado. Su valor es principalmente de investigación: sirve para medir cuánto aporta cada componente de la fuerza de pares en modelos conservativos, no como alternativa generalista de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo (energy-based), potencial escalar, mecanica lagrangiana, dinamica BAOAB, metricas riemannianas (Jacobi) |
| Parametros totales | 76.585.590 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; las evaluaciones se realizan en bloques de 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (checkpoints .pt/.bin; repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generación (Gen 3) de la serie semsimula y sustituye el bloque de atención por un formalismo físico: la secuencia se describe como un sistema con potencial escalar y fuerzas conservativas, integrado mediante el esquema BAOAB para ecuaciones de Langevin. La fuerza de pares se define, por cabeza, como el producto de los códigos de tipo de dos tokens multiplicado por una mezcla de tres términos gaussianos en la distancia entre sus posiciones de tipo y entre sus normalizaciones de capa. Esa mezcla se evalúa sobre todos los tokens anteriores mediante 256 características aleatorias fijas (random Fourier features), lo que evita el coste cuadrático sin recurrir a routing top-k. La distancia se proyecta con una matriz de 32 × 384, con una matriz de 17 × 17 por cabeza y 36 parámetros de anchos de banda y pesos de los términos.

El entrenamiento cubre exactamente 532.480.000 tokens (32.500 pasos × 32 × 512) con el calendario WSD de la serie, en dos sesiones que se reanudaron desde el checkpoint del paso 22.500 restaurando modelo, optimizador y muestreador de lotes. El dataset es OpenWebText (Skylion007). No se indica uso de RLHF ni DPO. Respecto a SR2, añade 13.480 parámetros; el score head del router y la red de distancias de las cabezas permanecen en el modelo pero no se emplean. En una A100 el coste mediano es de 0,71 s por paso en la primera sesión y 0,77 s en la segunda (A100 40 GB), con un pico de memoria de 18,4 GB.

## Capacidades

- Generación de texto en inglés mediante dinámica conservativa (pipeline text-generation).
- Razonamiento sobre secuencias de 512 tokens como unidad de evaluación; el contexto máximo efectivo no está documentado.
- Modelado de lenguaje con fuerza de pares de campo medio sobre todo el historial anterior del bloque.
- No dispone de atención clásica, tool calling, function calling ni modo de pensamiento (thinking mode).
- No hay capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés, único idioma declarado.

## Casos de uso

- Investigación comparativa de arquitecturas: como arm del ladder study pre-registrado, permite aislar el efecto de la estrategia de fuerza de pares (routing top-16 frente a mezcla de RFF frente a ninguna) con presupuesto de tokens, datos y semilla igualados.
- Validación de hipótesis pre-registradas: el modelo está asociado a una predicción formal (SM1) cuyo resultado se mide con perplejidad en validación, útil como ejemplo reproducible de metodología científica en ML.
- Experimentos de modelos basados en energía: sirve como punto de partida para estudiar dinámicas conservativas, integración BAOAB y geometría riemanniana aplicada a lenguaje, dado que la librería es pytorch puro.
- Reproducción con recursos modestos: con 76,6 M de parámetros y checkpoints de 0,6 GB, se puede reproducir el cálculo de perplejidad en OpenWebText en una GPU disponible con 18 GB de VRAM o mediante serialización de pesos.
- Benchmarking de eficiencia de fuerzas de pares en tiempo lineal: las random Fourier features reducen de cuadrático a lineal el coste de atender a todos los tokens previos, lo que permite medir su escalado frente a routing.
- Base para extensiones de investigación sobre métricas de Jacobi: el modelo conserva explícitamente los conceptos de distancia entre representaciones, útil para experimentos de interpretabilidad geométrica en modelos de lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`).

| Modelo | Fuerza de pares | Parametros | Perplejidad (validacion, bloque 512) | Diferencia |
|---|---|---:|---:|---:|
| Este modelo (vfmix) | mezcla sobre todos los tokens anteriores | 76.585.590 | 58,08 | — |
| SR2 | routing top-16 mediante score head | 76.572.110 | 58,32 | −0,41 % |
| SR2-NP | ninguna | 76.434.307 | 58,51 | −0,73 % |
| gpt2-matched | transformer, L = 8 | no disponible | 49,81 | +16,60 % |

Notas adicionales: la perplejidad "settled" es la media de las tres últimas evaluaciones (58,08, 58,08, 58,09) en los pasos 31.500, 32.000 y 32.500; el mejor valor registrado es 56,23 en el paso 31.000. La evaluación se realiza sobre el split validation de Skylion007/openwebtext.

## Requisitos de hardware

- VRAM estimada en inferencia: entre 600 MB y 1 GB para pesos en FP32 (76,6 M de parámetros, ~0,3 GB) con overhead; el pico durante el entrenamiento registrado es de 18,4 GB.
- GPU recomendadas: entrenamiento en A100 (medido 0,71–0,77 s/paso, A100 40 GB). Inferencia viable en cualquier GPU consumer con ≥1 GB de VRAM.
- Cabe en GPU consumer: sí, incluyendo tarjetas con 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4060 o superior).
- Opciones de despliegue: PyTorch directamente (librería declarada). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que la arquitectura no es transformer.
- Latencia y throughput estimados: no disponible para inferencia (solo se reporta el tiempo por paso de entrenamiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (vfmix) | 76,59 M | no disponible (eval. 512) | 58,08 | CC-BY-4.0 | HF |
| semsimula SR2 | 76,57 M | no disponible (eval. 512) | 58,32 | CC-BY-4.0 | HF |
| semsimula SR2-NP | 76,43 M | no disponible (eval. 512) | 58,51 | CC-BY-4.0 | HF |
| semsimula gpt2-matched | no disponible | no disponible | 49,81 | no disponible | HF |

Frente al arm transformer gpt2-matched, el modelo conservativo queda un 16,60 % por encima en perplejidad con el mismo presupuesto de tokens, lo que refleja la tendencia general del ladder study: las arquitecturas no-transformer conservativas aún no igualan a los transformers en calidad.

## Limitaciones y advertencias

- Sesgos: no declarados; el entrenamiento sobre OpenWebText hereda los sesgos conocidos de ese corpus.
- Riesgo de alucinación: presente como en todo modelo de lenguaje, agravado por la falta de benchmarks de tareas generativas (HumanEval, GSM8K, MMLU) que caractericen su fidelidad factual.
- Limitaciones de idioma: solo inglés; sin soporte multilingüe.
- Limitaciones de contexto: el contexto máximo no está documentado; las evaluaciones se limitan a 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución; sin embargo el modelo se describe como investigación.
- Fiabilidad de los datos: un solo seed por ejecución; márgenes de 0,4 % y 0,7 % que el propio autor reconoce por debajo de la resolución de una semilla; las métricas no están verificadas.
- Caveats para producción: ausencia de tool calling, agentes, thinking mode y de soporte en servidores de inferencia (vLLM, TGI, llama.cpp) imposibilita integraciones estándar; la arquitectura conservativa sin atención hace impredecible su comportamiento fuera del régimen de bloques de 512 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix
- Colección Gen 3 (mean-field pair force): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Nota de acompañamiento del arm (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/mean_field/The_Mixture_Pair_Force_Arm.md
- Modelo base SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Variante sin fuerza de pares SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Arm transformer comparativo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
