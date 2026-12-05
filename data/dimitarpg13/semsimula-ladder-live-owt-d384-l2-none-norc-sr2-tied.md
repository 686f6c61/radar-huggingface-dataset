# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del programa SemSimula, una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la atención transformer convencional. Este modelo concreto, denominado SR2-T, es la variante con embeddings atados (input embedding y output head comparten la misma matriz de 50.257 × 384) del núcleo conservativo SR2, que incorpora una fuerza de pares enrutada. Se entrena desde cero sobre OpenWebText con el mismo presupuesto de tokens, corpus, tokenizador y semilla que el resto de la escalera experimental.

El modelo tiene 57.273.422 parámetros, una longitud de contexto de 512 tokens y una perplejidad de validación asentada de 61,27 sobre OpenWebText. Su relevancia es fundamentalmente metodológica: forma parte de un estudio pre-registrado de ablación de mecanismos que mide la interacción entre el atado de embeddings y la fuerza de pares. El resultado principal es que ambos mecanismos son asequibles por separado pero compiten cuando se combinan, de modo que el modelo atado con fuerza de pares rinde peor que el atado sin ella (61,27 frente a 59,35), una interacción de 0,035 nats que el autor interpreta como señal de que, para despliegue, un modelo atado debe prescindir de la fuerza de pares.

No es un modelo pensado para producción ni para uso general: es una pieza de una escalera de ablación con hipótesis fijadas de antemano y resultados que en su mayoría no se cumplieron (cuatro predicciones falladas de cuatro). Su interés radica en documentar con rigor cómo interactúan decisiones arquitectónicas concretas en un régimen de presupuesto de tokens fijo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención, basado en potencial escalar y mecánica lagrangiana; integrador exacto BAOAB, fuerza de pares enrutada, embeddings atados |
| Parámetros totales | 57.273.422 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura se aparta del transformer: es un modelo conservativo sin atención, construido sobre un potencial escalar y dinámica lagrangiana, con un integrador exacto (BAOAB) y una fuerza de pares enrutada. Emplea embeddings atados, es decir, una única matriz de 50.257 × 384 que sirve tanto para situar cada token en el paisaje de potencial como para leer el siguiente token, conservando el sesgo de salida. El modelo se enmarca en la generación 3 del programa (gradientes vivos, cfc, baoab) y en la geometría riemanniana con métrica de Jacobi y geodésicas riemannianas que caracteriza a la familia.

El entrenamiento se realizó desde cero sobre OpenWebText con exactamente 532.480.000 tokens vistos (32.500 pasos × 32 × 512), el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de modelos de la tabla comparativa. Se usó lote de 16 con 2 acumulaciones, semilla idéntica a SR2, y el entrenamiento corrió en una A100 a 1,28 s por paso (pico de 20,6 GB en entrenamiento, 25,0 GB con evaluación). No se registraron pasos omitidos ni disparos de watchdog o de picos; la norma global del gradiente superó 1,0 en 52 de 650 pasos registrados (máximo 5,05 en el paso 17.300). Las predicciones del estudio se fijaron el 2026-11-22, antes de la primera evaluación del run, y eran vinculantes.

## Capacidades

- Generación de texto autorregresiva en inglés sobre vocabulario de 50.257 tokens.
- Modelado de lenguaje a nivel de token con contexto de 512 tokens.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- Capacidad multilingüe limitada al inglés.
- No incorpora modo de razonamiento, visión ni audio.
- Su función principal es servir como punto de datos en un estudio de ablación de mecanismos, no como asistente de propósito general.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como referencia reproducible para estudiar modelos conservativos sin atención con presupuesto de tokens fijo y comparación directa contra variantes controladas.
- Estudio de atado de embeddings: permite medir el coste del tie en perplejidad (aquí +4,9 % frente a la variante no atada con fuerza de pares) en un entorno con semilla y datos idénticos.
- Ablación de mecanismos pre-registrada: útil para investigadores que quieran replicar el protocolo de hipótesis fijadas antes del run y evaluar la interacción entre componentes arquitectónicos.
- Docencia sobre modelos de lenguaje: su tamaño reducido (57 M de parámetros) y su licencia permisiva lo hacen manejable para ilustrar dinámicas lagrangianas y potenciales escalares en un curso avanzado.
- Reproducción de resultados: con el mismo corpus, tokenizador y lotes de validación, permite verificar la perplejidad reportada de 61,27 y las curvas de brecha frente a SR2.
- Análisis de salud de entrenamiento: los registros de norma de gradiente y estabilidad (sin pasos omitidos, sin picos de watchdog) sirven como caso de estudio de estabilidad en modelos no-transformer.

## Benchmarks y rendimiento

| Modelo | Fuerza de pares | Output head | Parámetros | PPL asentada | Frente a este modelo | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|---:|
| este modelo (SR2-T) | sí | atado | 57.273.422 | 61,27 | — | 1,230× |
| SR2 | sí | separado | 76.572.110 | 58,32 | +5,1 % | 1,171× |
| SR2-NP | no | separado | 76.434.307 | 58,51 | +4,7 % | 1,175× |
| SR2-NP-T | no | atado | 57.135.619 | 59,35 | +3,2 % | 1,192× |
| gpt2-matched | — | atado | no disponible | 49,81 | +23,0 % | 1,000× |

La perplejidad asentada es la media de las tres últimas evaluaciones de 500 pasos en bloque 512 (61,38, 61,31, 61,13); el mejor valor fue 59,24 en el paso 31.000, una caída de evaluación que comparten las cuatro esquinas de la cuadrícula. La interacción entre fuerza de pares y atado es de 0,035 nats (positiva), es decir, con embeddings atados la fuerza de pares empeora el modelo un 3,2 %. El modelo ve exactamente 532.480.000 tokens de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 57 M de parámetros en fp32 el peso ronda los 0,23 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: el entrenamiento se realizó en una A100 (pico de 20,6 GB en entrenamiento, 25,0 GB con evaluación); para inferencia basta una GPU consumer modesta.
- Cabe en GPU consumer: sí, con amplio margen dado el tamaño del modelo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo no-transformer en PyTorch, el despliegue requeriría el código específico del autor.
- Latencia y throughput: no disponibles para inferencia; solo se reporta 1,28 s por paso de entrenamiento en una A100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SR2-T (este modelo) | 57,3 M | 512 | 61,27 | CC BY 4.0 | Hugging Face |
| SR2 | 76,6 M | 512 | 58,32 | no disponible | Hugging Face |
| SR2-NP | 76,4 M | 512 | 58,51 | no disponible | Hugging Face |
| SR2-NP-T | 57,1 M | 512 | 59,35 | no disponible | Hugging Face |
| gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

La comparativa natural es dentro de la propia escalera SemSimula, ya que no hay modelos de propósito general de este tamaño y arquitectura directamente equiparables en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni como asistente general.
- Solo inglés; sin soporte multilingüe.
- Contexto limitado a 512 tokens, insuficiente para conversaciones largas o documentos extensos.
- Perplejidad notablemente peor que la referencia gpt2-matched (61,27 frente a 49,81, un 23 % superior).
- Riesgo de alucinación y de generación incoherente no evaluado en la información disponible.
- Sesgos del corpus OpenWebText no documentados.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para tales fines.
- Las cuatro hipótesis pre-registradas del estudio fallaron, lo que indica que el comportamiento del modelo contradijo las expectativas del autor en cuanto a recuperación de la fuerza de pares, interacción negativa, carga de velocidad y pérdida en tokens frecuentes.
- No se documentan formatos de cuantización ni herramientas de despliegue estándar, lo que complica su integración en pipelines convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied
- SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2-NP-T: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied
- gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de la etapa 3d (setup y scoring): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3d_SR2_Tied_With_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
