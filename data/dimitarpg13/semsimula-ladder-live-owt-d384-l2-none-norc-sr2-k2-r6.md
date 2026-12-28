# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6

## Resumen

Este modelo es el brazo K2-R6 del estudio "well screen" de la generación 3 de la familia semsimula, desarrollada por el autor dimitarpg13. Se trata de un modelo de lenguaje experimental de 52,9 millones de parámetros que sustituye el bloque de atención estándar de un transformer por una formulación de mecánica lagrangiana conservativa: el modelo es un sistema hamiltoniano con un potencial escalar V_θ que empuja cada token a lo largo de un banco de pozos (wells) de rango limitado. En concreto, utiliza dos pozos de rango 6 (12 direcciones) en lugar de los ocho pozos de rango 4 (32 direcciones) de la variante SR2 completa, lo que reduce los parámetros del banco de potencial a 11.810.306 frente a los 35.427.080 de SR2.

Entrenado sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos, batch 32, bloque 512), el modelo alcanza una perplejidad de validación asentada de 65,12 frente a los 58,32 de SR2, lo que representa un empeoramiento del 11,7%. Es relevante porque forma parte de una ablación pre-registrada y pública (con llamadas KS6-KS9 y A1 registradas antes del entrenamiento) que investiga cuántos pozos y de qué rango necesita el banco de potencial para sostener el rendimiento. Su resultado es un "miss" en las predicciones KS6 y KS7 y un "hit" en KS9 y A1, lo que documenta que una sola capa necesita solo un pozo pero que la reducción de pozos de rango superior degrada la perplejidad de forma sostenida en todas las fases del entrenamiento.

No es un modelo de producción: es un artefacto de investigación sobre arquitecturas no-transformer, con licencia CC-BY-4.0, entrenado solo en inglés y sin capacidades de instrucción ni tool calling demostradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo de lenguaje conservativo lagrangiano con potencial escalar V_θ y banco de pozos (2 pozos de rango 6, 12 direcciones); integrador exacto de osciladores amortiguados (BAOAB); geometría riemanniana con métricas de Jacobi |
| Parametros totales | 52.955.336 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repositorio de 0,4 GB); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia semsimula y sigue su formulación "conservative language model": en lugar de un bloque de autoatención transformer, usa un potencial escalar V_θ que genera una dinámica de gradiente sobre un espacio de estados, integrada mediante un esquema BAOAB (método de integración de dinámica de Langevin/oscıladores amortiguados) con gradientes "live" durante el entrenamiento. Las componentes rígidas del sistema se integran como osciladores amortiguados exactos, lo que evita la inestabilidad numérica típica de los integradores explícitos en sistemas con modos de alta frecuencia. La etiqueta "parflm" indica formulación tipo Fock-space, y "anisotropic-gaussian-potential" describe la forma del potencial. En esta variante K2-R6, el banco de pozos contiene 2 pozos de rango 6 (12 direcciones totales) frente a los 8 pozos de rango 4 (32 direcciones) de SR2; el resto de parámetros fuera del banco es idéntico a SR2. Los parámetros de V_θ son 11.810.306, 23.616.774 menos que en SR2.

El entrenamiento usa el mismo corpus (OpenWebText, split de validación Skylion007/openwebtext), tokenizador, semilla y calendario que el resto de la escalera. Son 32.500 pasos con batch 32 y bloque de 512, totalizando exactamente 532.480.000 tokens. El entrenamiento consumió 7,85 horas en una A100 80 GB (0,87 s/paso), con pico de memoria de 29,4 GB en entrenamiento y 28,8 GB en evaluación. La salud del entrenamiento se reporta como limpia: ningún paso omitido, y la norma global del gradiente superó 1,0 en 7 de los 650 pasos registrados, todos durante el warm-up (pasos 300-700, máximo 1,45). No se indica uso de RLHF/DPO; es un entrenamiento de next-token prediction con el régimen de 11 fases de calentamiento/estable/decaimiento descrito en la escalera.

## Capacidades

- Generación de texto autoregresiva en inglés sobre bloques de hasta 512 tokens, con perplejidad de validación asentada de 65,12 en OpenWebText.
- Investigación en arquitecturas no-transformer: es un modelo aislado para ablaciones mecanísticas del banco de pozos, no para tareas de instrucción.
- Integración de gradientes "live" durante el entrenamiento (pre-registered live gradients), relevante para reproducibilidad y estudio de la dinámica lagrangiana.
- No hay evidencia de soporte de tool calling, function calling, agentes ni razonamiento multi-step; el modelo no fue entrenado con instrucciones ni con datos de diálogo.
- Capacidades multilingües limitadas al inglés declarado en las etiquetas.
- Modo de "thinking" o razonamiento explícito: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Reproducción de ablaciones de banco de pozos: cargar el modelo junto a SR2 y K4-R6 para replicar la comparativa K2-R6 vs SR2 sobre el mismo split de validación de OpenWebText, verificando que la perplejidad asentada reproduce los 65,12 declarados y que la brecha de 0,1106 nats en las últimas siete evaluaciones aparece. Es el uso principal y el diseño experimental del propio autor.
- Estudio de degradación por reducción de direcciones: utilizar el modelo como "piso" de la pantalla de pozos para medir cuánto pierde una arquitectura conservativa al pasar de 32 a 12 direcciones; comparar cuervas de perplejidad por fase (estable vs decaimiento) con los datos de la tabla del model card, que muestran que la pérdida se abre desde el paso 2.000 y se ensancha en cada fase.
- Investigación académica sobre modelos energéticos bayesianos y hamiltonianos: como referencia práctica de un LM conservativo entrenado a presupuesto de tokens fijo (0,53B), para contrastar formulaciones de V_θ y de integrador BAOAB en un entorno reproducible con semilla fija.
- Benchmark de perplejidad a contexto 512 en GPUs consumer: con 52,9M de parámetros y pesos PyTorch de 0,4 GB, cabe en tarjetas de 8-16 GB y sirve para evaluar el efecto de la formulación física sin requerir hardware de datacenter, si se dispone de la implementación del integrador.
- Análisis de intervención (removal readings): sobre el checkpoint del paso 31.000, reproducir las lecturas de eliminar pozos o direcciones sin reentrenar (reportadas en el model card: eliminar el pozo más fuerte en capa 0 da +495%, en capa 1 +0,0%), útil para investigar qué componentes del banco concentran la función.
- Educación y divulgación de arquitecturas no-transformer: ilustrar los conceptos de potencial escalar, pozos de rango y métricas riemannianas con un modelo entrenado de inspeccionable tamaño (52,9M parámetros) y resultados publicados de ablación.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, perplejidad en OpenWebText/validación, bloque 512, valor asentado = media de las últimas tres evaluaciones de 500 pasos):

| Modelo | Pozos × rango | Direcciones | Params V_θ | Perplejidad asentada | vs SR2 | vs GPT-2 |
|---|---:|---:|---:|---:|---:|---:|
| **Este modelo (K2-R6)** | 2 × 6 | 12 | 11.810.306 | **65,12** | +11,7% | 1,307× |
| SR2 (Gen 3) | 8 × 4 | 32 | 35.427.080 | 58,32 | referencia | 1,171× |
| K4-R6 (Gen 3) | 4 × 6 | 24 | 23.616.772 | 59,61 | +9,2% | 1,197× |
| SR2-L1 (Gen 3) | 8 × 4 | 32 | 35.425.160 | 69,15 | -5,8% | 1,388× |
| gpt2-matched | — | — | — | 49,81 | +30,7% | 1,000× |

Notas del autor: mejor checkpoint de este modelo, 63,07 en el paso 31.000; SR2 alcanzó 56,49 en el mismo paso. Se reporta una brecha de 0,1106 nats (SD 0,0009) en las últimas siete evaluaciones frente a SR2. Las llamadas pre-registradas del estudio fueron: KS6 miss (65,12 vs 64,15), KS7 miss, KS8 miss (+0,0750 nats en fase estable frente al límite +0,01), KS9 hit (+0,0%) y A1 hit (65,12 < 69,15). No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada en entrenamiento: 29,4 GB de pico en una A100 80 GB con batch 32 y bloque 512; 28,8 GB durante la evaluación.
- VRAM estimada en inferencia: no disponible de forma explícita. Con 52,9M de parámetros, los pesos en FP32 ocupan aproximadamente 212 MB y en FP16 unos 106 MB, por lo que el consumo dominante será el estado del integrador BAOAB y el activaciones a contexto 512; no se reportan cifras de inferencia.
- GPU recomendadas por el autor: A100 80 GB para el régimen de entrenamiento reportado (0,87 s por paso). Para inferencia no hay recomendación publicada.
- Cabe en GPU consumer: por tamaño de pesos sí; no se indica requisito de cómputo del integrador ni soporte numérico (FP16/BF16). El autor solo reporta ejecución en A100 80 GB.
- Opciones de despliegue: solo se declara `library_name: pytorch`; no hay integración anunciada con vLLM, llama.cpp, Ollama ni TGI, y el formato GGUF no está disponible. Cualquier despliegue requeriría la implementación propia del integrador y del potencial V_θ.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento, 0,87 s por paso (batch 32 × bloque 512 = 16.384 tokens por paso) en A100 80 GB.

## Comparativa con modelos similares

| Modelo | Params totales | Contexto | Perplejidad OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (K2-R6) | 52.955.336 | 512 | 65,12 (asentada) | CC-BY-4.0 | Hugging Face, PyTorch |
| SR2 (Gen 3) | aproximadamente 76,57M (52.955.336 + 23.616.774) | 512 | 58,32 | CC-BY-4.0 | Hugging Face, PyTorch |
| K4-R6 (Gen 3) | aproximadamente 64,74M | 512 | 59,61 | CC-BY-4.0 | Hugging Face, PyTorch |
| SR2-L1 (Gen 3) | no disponible | 512 | 69,15 | CC-BY-4.0 | Hugging Face, PyTorch |
| gpt2-matched | no disponible | 512 | 49,81 | no disponible (se infiere entrenamiento tipo GPT-2 propio del estudio) | Hugging Face, PyTorch |

Los modelos comparables son los demás brazos de la misma escalera semsimula Gen 3 (SR2, K4-R6, SR2-L1 y gpt2-matched), entrenados con el mismo presupuesto de 532.480.000 tokens y el mismo split de validación. No hay comparación publicada con transformers estándar de tamaño similar (GPT-2 124M, Pythia-70M, etc.) más allá del gpt2-matched del propio estudio, que es una referencia de presupuesto emparejado.

## Limitaciones y advertencias

- El propio autor declara que el modelo no cumple las predicciones KS6 ni KS7: pierde 11,7% de perplejidad frente a SR2 y la brecha se abre desde el paso 2.000, sin que el decaimiento explique la pérdida.
- Rendimiento inferior a las alternativas del mismo estudio (SR2, K4-R6, gpt2-matched) en todos los puntos de control publicados; no es el mejor modelo de la familia.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero es una licencia de contenido, no un acuerdo de exención de responsabilidad; el autor no ofrece garantías ni soporte.
- Modelo de investigación (tags `research`, `pre-registered`): no hay historial de evaluación en tareas de instrucción, seguridad, sesgos o generación controlada; no se han publicado evaluaciones de daño, sesgo o alucinación.
- Solo inglés; no hay datos sobre cobertura de otros idiomas ni sobre calidad en dominios especializados.
- Contexto fijo de 512 tokens; no se ha demostrado extrapolación a contextos mayores ni eficacia de atención lineal más allá del bloque entrenado.
- El estado del integrador BAOAB y del potencial V_θ forma parte del forward pass: cualquier reimplementación debe reproducir exactamente el integrador; el model card advierte que las lecturas de eliminación sin reentrenar sobreestiman la pérdida que sufriría un modelo entrenado con el banco pequeño.
- No hay cuantizaciones, formatos GGUF ni integraciones con frameworks de inferencia estándar; el despliegue en producción exigiría trabajo de ingeniería no documentado.
- Riesgo de alucinación no cuantificado; los datos de perplejidad no permiten inferir fiabilidad factual del modelo.
- La model card no reporta el número de tokens evaluados por tarea ni resultados de benchmarks de razonamiento, código o matemáticas; cualquier uso fuera de la investigación en arquitecturas es una extrapolación no validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6
- SR2 (Gen 3), referencia principal: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- K4-R6 (Gen 3), otro brazo de la pantalla: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- SR2-L1 (Gen 3), una capa con el banco de SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (CFC/BAOAB, gradientes live): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota metodológica "Well Screen and Precision" (repositorio de paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Well_Screen_and_Precision.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
- Repositorio general del paper: https://github.com/dimitarpg13/semsimula-paper
