# dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2

## Resumen

El modelo `semsimula-ladder-owt-d384-gpt2-matched-w2` es un transformer tipo GPT-2 de pequeño tamaño (33,7 millones de parámetros, dimensión 384, 8 capas) entrenado por el autor independiente dimitarpg13 como referencia de control dentro de un estudio de investigación denominado "Semantic Simulation ladder". No es un modelo de propósito general pensado para producción, sino un artefacto experimental: reproduce el mismo modelo GPT-2 que el resto de la escalera, pero entrenado con el schedule exacto de los modelos "Semantic Simulation" (calentamiento-decaimiento, WSD, con pico de learning rate 1,2e-3) sobre exactamente 0,53 mil millones de tokens de OpenWebText, para que sus estados internos puedan leerse con las mismas pruebas de plantillas semánticas.

El problema que aborda es metodológico: aislar el efecto de la arquitectura "Semantic Simulation" (un modelo de lenguaje conservativo derivado de mecánica lagrangiana con potencial escalar) comparándolo contra un transformer idéntico en presupuesto de tokens y schedule de entrenamiento. Este checkpoint concreto es la referencia transformer "matched" que sirve de línea base en las pruebas de plantillas semánticas (modus ponens, modus tollens, silogismos disyuntivos y sus falacias gemelas).

Es relevante ahora dentro de su nicho de investigación en interpretabilidad y modelos informados por física, no como alternativa a modelos generativos de uso general. Su valor está en que su perplejidad de validación (48,37 en OpenWebText, bloque 512) sirve como punto de comparación reproducible para medir si las variantes "Semantic Simulation" igualan o superan a un transformer estándar bajo condiciones controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (dimensión 384, 8 capas) |
| Parametros totales | 33,7 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque 512; contexto máximo no declarado) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan GGUF ni otras) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; no se declara safetensors) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de tipo GPT-2 con dimensión de modelo 384 y 8 capas, 33,7 millones de parámetros en total. No incorpora mecanismos de atención lineal, decodificación especulativa ni componentes de estado (SSM); es un transformer clásico. Su peculiaridad no está en la arquitectura sino en el régimen de entrenamiento: se ha reentrenado con el schedule exacto de la escalera "Semantic Simulation" (calentamiento-decaimiento, WSD, con pico de learning rate 1,2e-3), verificado paso a paso contra una ejecución de la escalera (XRB-F) con coincidencia relativa de 5e-16 en los 650 pasos registrados.

El entrenamiento consumió exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), el mismo presupuesto que el resto de la escalera. La ejecución se completó en una única sesión de Colab sobre una A100-40GB en 2,7 horas, con 65 evaluaciones y una subida máxima de perplejidad entre evaluaciones de +0,009 nats (paso 15.000). No se documenta RLHF, DPO ni ajuste por instrucciones; es un modelo de preentrenamiento puro orientado a experimentación.

## Capacidades

- Generación de texto autoregresiva en inglés, a nivel de modelo pequeño (33,7M parámetros); útil como línea base, no como generador de calidad.
- Modelado de lenguaje y cálculo de perplejidad sobre OpenWebText y corpus similares.
- Lectura de estados internos (residual stream) para pruebas de plantillas semánticas: modus ponens, modus tollens, silogismos disyuntivos y sus falacias gemelas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Línea base en experimentos de interpretabilidad: sirve como transformer de referencia contra el que se comparan los modelos "Semantic Simulation" bajo idéntico presupuesto de tokens y schedule, permitiendo atribuir diferencias de perplejidad a la arquitectura y no al régimen de entrenamiento.
- Reproducción de estudios de plantillas semánticas: sus estados en el token "Therefore" pueden leerse con las mismas pruebas de pattern matching que los modelos de la escalera, para comprobar si un transformer estándar codifica las formas lógicas válidas.
- Investigación sobre razonamiento formal en modelos pequeños: permite estudiar si un modelo de 33,7M parámetros distingue modus ponens de su falacia gemela (afirmación del consecuente) a partir de la comparación entre la segunda frase y las cláusulas.
- Control en estudios de mecánica lagrangiana aplicada a LM: al compartir schedule y datos con los modelos conservativos, aísla el efecto del potencial escalar frente a un transformer convencional.
- Docencia y experimentación de bajo coste: cabe en una GPU de consumo y se entrena en horas, lo que lo hace útil para demostrar protocolos de ablación pre-registrados.
- Verificación de schedules de entrenamiento: su coincidencia paso a paso con la escalera lo convierte en referencia para validar implementaciones de WSD y presupuestos de tokens.

## Benchmarks y rendimiento

| Modelo (OpenWebText, 0,53B tokens) | Perplejidad de validación (bloque 512) | Diferencia frente a este modelo |
|---|---:|---:|
| **este modelo** (GPT-2, d=384, L=8, 33,7M) | **48,37** | — |
| GPT-2 con schedule coseno (mismo modelo, pico 6e-4) | 49,81 | +3,0% |
| SR2-NP (Semantic Simulation, L=2) | 58,51 | +21,0% |
| G2 (Semantic Simulation, L=2) | 53,12 | +9,8% |
| L4 (Semantic Simulation, L=4) | 50,10 | +3,6% |

La perplejidad "settled" es la media de las evaluaciones en los pasos 31.500, 32.000 y 32.500 (48,65, 48,32 y 48,14); el mejor valor y el final es 48,14 en el paso 32.500. El decaimiento del schedule aporta 0,338 nats (de 67,79 en el paso 21.000 a 48,37), frente a 0,18-0,22 de los brazos Fock. Los resultados están declarados por el autor y no verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,7M parámetros ≈ 135 MB de pesos); en la práctica cabe en cualquier GPU.
- GPU recomendadas: entrenamiento en A100-40GB (2,7 h documentadas); inferencia en cualquier GPU, incluidas integradas.
- Cabe en GPU de consumo: sí, en cualquier RTX o incluso CPU.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no hay pesos GGUF publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 33,7M | no disponible | 48,37 | CC-BY-4.0 | Hugging Face |
| GPT-2 matched coseno | 33,7M | no disponible | 49,81 | CC-BY-4.0 | Hugging Face |
| L4 (Semantic Simulation) | no disponible | no disponible | 50,10 | no disponible | Hugging Face |
| G2 (Semantic Simulation) | no disponible | no disponible | 53,12 | no disponible | Hugging Face |
| SR2-NP (Semantic Simulation) | no disponible | no disponible | 58,51 | no disponible | Hugging Face |

Los modelos comparables pertenecen a la misma escalera de investigación del mismo autor; no se dispone de comparación con GPT-2 estándar de OpenAI ni con otros transformers pequeños bajo condiciones equivalentes.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: 33,7M parámetros e inglés únicamente; la calidad generativa es limitada.
- Riesgo alto de alucinación y de texto incoherente en generaciones largas por su tamaño reducido.
- Solo entrenado en OpenWebText; sesgos del corpus (texto web en inglés) sin mitigar, sin RLHF ni filtrado por instrucciones.
- Contexto máximo no documentado; evaluado a bloque 512, no se garantiza funcionamiento más allá.
- Resultados de benchmarks declarados por el autor y marcados como no verificados.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está diseñado ni validado para ello.
- No dispone de pesos GGUF ni cuantizaciones publicadas, lo que limita su despliegue en herramientas de inferencia ligeras.
- Las pruebas de plantillas semánticas son preliminares (fechadas 2026-11-27) y forman parte de un estudio en curso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- Colección de plantillas semánticas: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-semantic-templates-6b09ef3b455cc520d1d3be78
- GPT-2 matched coseno: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- SR2-NP (Semantic Simulation, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- G2 (Semantic Simulation, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- L4 (Semantic Simulation, L=4): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
