# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk` es un modelo de lenguaje de investigación de 77,4 millones de parámetros publicado por el autor independiente dimitarpg13 dentro del proyecto semsimula. No es un transformer al uso: pertenece a la familia de "conservative language models" basados en mecánica lagrangiana y campos de potencial escalar, con un mecanismo Fock-PARFLM de registros virtuales y sin bloque de atención convencional. Esta variante concreta es la generación 3 del "ladder study" pre-registrado del autor, con gradientes vivos en todas las rutas que aplican.

El modelo se entrena sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512), compartido con el resto de la escalera de ablaciones, lo que permite comparar de forma controlada el efecto de cada mecanismo: campo de intercambio conservativo, ruta de registros, normalización QK del enrutamiento y clipping de gradiente específico del campo. En esta versión, el campo de intercambio conservativo incorpora enrutamiento con similitud coseno y escala logit aprendida por cabeza (QK-normalizada) más un clip de gradiente propio de 0,3.

Su relevancia es principalmente metodológica: sirve como evidencia empírica sobre si los mecanismos de inspiración física (campos conservativos, registros virtuales al estilo Fock) aportan algo frente a arquitecturas más convencionales a igualdad de presupuesto de tokens. La perplejidad de validación asentada es 52,90 en el bloque 512 de OpenWebText, dentro del ruido de evaluación de sus variantes sin campo de intercambio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM no-transformer: modelo de lenguaje conservativo con potencial escalar y campo de intercambio conservativo QK-normalizado; L=2; sin bloque de atención convencional |
| Parametros totales | 77,4 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); tamano del repo 0,6 GB |

Notas adicionales de la ficha: pipeline `text-generation`, dataset de entrenamiento `Skylion007/openwebtext`, 500 descargas y 0 likes en el momento de la consulta, creado el 6 de octubre de 2026 y actualizado el 1 de enero de 2027.

## Arquitectura y entrenamiento

El modelo es un Fock-PARFLM: un modelo de lenguaje conservativo formulado con mecánica lagrangiana, donde la dinámica de representaciones se rige por un potencial escalar y un campo de intercambio conservativo en lugar de por capas de auto-atención estándar. Se emplea un espacio de Fock con registros virtuales ("virtual registers") como canal de lectura adicional, y una ruta "reverse channel" activa. La profundidad efectiva de esta variante es L=2. El enrutamiento del campo de intercambio usa puntuaciones de similitud coseno entre queries y keys normalizadas L2, multiplicadas por una escala logit por cabeza σ = min(exp λ, 100) inicializada en 1/0,07, con ocho parámetros nuevos en total (uno por cabeza). El campo tiene además su propio clip de gradiente en 0,3. Ambos interruptores (`RELAX_ATTN_QK_NORM` y `RELAX_FIELD_CLIP`) están desactivados por defecto y verificados como bit-idénticos al código base cuando están apagados.

El entrenamiento usa OpenWebText con presupuesto idéntico al resto de la escalera: 32.500 pasos × 32 × 512 = 532.480.000 tokens, mismo corpus, mismo tokenizador y mismos lotes de validación. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo de pre-entrenamiento puro para investigación. La ejecución reportada tuvo 0 watchdog, 0 picos de pérdida, 1,4% de clip-hit (9 de 650 pasos registrados, norma máxima 1,08, todos entre los pasos 19.700 y 26.000), y un coste de 1,67 s/paso en una única sesión de Colab. La monitorización de causalidad SCAF fue CLEAN en las siete auditorías (5k a 30k, 32,5k) con perturbación futura exactamente 0 y leak tax ≤ 1,9e-4 nats; en la auditoría del paso 32.500 las perplejidades se imprimieron como `nan`, pero el test de perturbación futura leyó 0. Una comprobación independiente sobre los pesos finales dio perturbación futura 0 en cinco puntos de corte, independencia de lote 0 y leak tax de prefijo de −1,4e-4 nats.

## Capacidades

- Generación de texto autoregresiva en inglés a nivel de bloque de 512 tokens, orientada a investigación y ablaciones controladas más que a uso de producción.
- Modelado de lenguaje puro: no hay evidencia de soporte de instrucciones, chat ni RLHF.
- Ruta conservativa de lectura mediante registros virtuales Fock (canal de registros), combinable con el campo de intercambio conservativo.
- Enrutamiento QK-normalizado por cabeza en el campo de intercambio, con escala logit aprendida y clipping de gradiente dedicado.
- Monitorización de causalidad verificada (SCAF): sin filtración de futuro medible en los puntos de corte auditados.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes, multi-step reasoning, visión, audio o modo de razonamiento explícito: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Estudios de ablación de mecanismos: el modelo forma parte de una escalera pre-registrada con presupuesto de tokens idéntico, por lo que es adecuado para medir el efecto aislado del campo de intercambio QK-normalizado frente a la variante sin endurecer y a la variante sin campo, con perplejidad comparable en OpenWebText validation (52,90 frente a 54,21 y 53,12).
- Investigación en arquitecturas alternativas al transformer: sirve como punto de referencia para evaluar si los campos conservativos y los registros virtuales al estilo Fock aportan ventajas medibles frente a baselines emparejados.
- Validación de causalidad en modelos no-transformer: la implementación del monitor SCAF y los tests de perturbación futura pueden reutilizarse como metodología para auditar que otras arquitecturas recurrentes o de estado no filtren información futura.
- Análisis de sustitución entre mecanismos: comparando esta variante con la versión `-norc` (sin lectura de registros, 54,27 PPL), se puede estudiar la interdependencia entre el campo de intercambio y la ruta de registros, que en los datos del autor se sustituyen en buena medida.
- Docencia y experimentación reproducible en entornos con pocos recursos: con 77,4 millones de parámetros y un repositorio de 0,6 GB, cabe en GPU de consumo y se puede reentrenar parcialmente en entornos como Colab (1,67 s/paso reportado).
- Referencia para modelos de física informada en NLP: base para desarrollos posteriores que apliquen formalismos lagrangianas o campos de potencial escalar a tareas de lenguaje, partiendo del código y las variantes públicas de la colección Gen 3.
- Evaluación de perplejidad a bloque 512 en corpus web como OpenWebText dentro de pipelines de comparación de arquitecturas con presupuesto fijo de tokens.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index; `verified: false`). La métrica principal es perplejidad de validación en OpenWebText, bloque 512, "settled" (media de las últimas tres evaluaciones de 500 pasos).

| Modelo | PPL settled | vs. este modelo | vs. GPT-2 | Parametros |
|---|---:|---:|---:|---:|
| **Este modelo** (L=2, rfqk) | **52,90** | — | 1,062× | 77,4M |
| Sin campo de intercambio, Fock activo, gradientes vivos, L=4 | 50,10 | +5,6% | 1,006× | 76,8M |
| Sin campo de intercambio, Fock activo, gradientes vivos, L=2 | 53,12 | −0,4% | 1,066× | 76,8M |
| attention_potential, todo vivo, L=2 (sin el endurecimiento) | 54,21 | −2,4% | 1,088× | 77,4M |
| Conservative-only, gradientes vivos, L=2 (sin canal reverso) | 57,76 | −8,4% | 1,160× | 76,6M |
| Brazo gpt2-matched (L=8) | 49,81 | +6,2% | 1,000× | 33,7M |
| Conservative-only con este campo y sin lectura de registros (`-norc`) | 54,27 | −2,5% inverso (6,0% mejor que conservative-only) | no disponible | no disponible |

Detalles de la evaluación reportados por el autor:

- "Settled" = media de las últimas tres evaluaciones: 52,83, 53,05 y 52,81. Mejor valor 50,97 en el paso 31.000; final 52,81. Las evaluaciones consecutivas al final difieren en ±2 PPL.
- En el paso 3.000: 113,52 frente a 118,14 de la variante sin endurecer (−3,9%) y 123,59 del modelo L=2 sin campo de intercambio en el mismo paso.
- Pre-registro (dos predicciones congeladas antes de la ejecución): PPL settled ≤ 52,1 (probabilidad declarada 50%), incumplida (real 52,90); gradiente del campo de intercambio plano dentro de ±25% de su valor en el paso 5.000 durante la fase estable (probabilidad 70%), incumplida (subió ~90%, de 0,43 a 0,82, impulsado por la proyección de valor W_v, que la normalización QK no toca).
- Salud de la ejecución: 0 watchdog, 0 picos, 1,4% clip-hit (9 de 650 pasos registrados, norma máxima 1,08, todos entre pasos 19.700 y 26.000); norma global de gradiente subió de 0,44 a 0,87 en la fase de learning rate constante y bajó a 0,71 en la fase de decaimiento; 1,67 s/paso en una sesión de Colab.

## Requisitos de hardware

- VRAM estimada para inferencia: con 77,4 millones de parámetros en precisión completa (fp32) el modelo ocupa ~310 MB de pesos; en fp16/bf16 ~155 MB. A estos hay que sumar el coste de activaciones para contexto de 512 tokens, que la model card no detalla. El repositorio ocupa 0,6 GB, coherente con pesos y artefactos de PyTorch.
- GPU recomendadas: cualquier GPU con ≥ 2 GB de VRAM es suficiente en fp16 para inferencia de un solo ejemplo; no se publican requisitos específicos para entrenamiento (el autor reportó 1,67 s/paso en Colab).
- GPU de consumo: cabe con holgura en RTX 3060, RTX 4060, RTX 4090, etc. También en Mac con Metal/CPU, ya que el modelo es pequeño.
- Opciones de despliegue: pesos PyTorch nativos (`library_name: pytorch`), servibles con PyTorch estándar y pipelines de `transformers` si el código del modelo está integrado en el repo (la model card no lo especifica). No hay mención de soporte en vLLM, llama.cpp, Ollama ni TGI, y no se publican formatos GGUF.
- Latencia y throughput: no disponibles más allá del coste de entrenamiento reportado (1,67 s/paso para lotes de 32 × 512 tokens).

## Comparativa con modelos similares

La comparación natural es con las otras variantes de la escalera del propio autor, que comparten corpus, tokenizador, presupuesto de tokens y lotes de validación.

| Modelo | Parametros | Contexto | PPL (OpenWebText val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (L=2, attention_potential, rfqk, live) | 77,4M | 512 | 52,90 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-attention-potential (sin endurecer) | 77,4M | 512 | 54,21 | no disponible en esta ficha | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none (sin campo de intercambio) | 76,8M | 512 | 53,12 | no disponible en esta ficha | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none-norc (solo conservativo) | 76,6M | 512 | 57,76 | no disponible en esta ficha | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched (L=8) | 33,7M | 512 | 49,81 | no disponible en esta ficha | Hugging Face |
| semsimula-ladder-live-owt-d384-l4-none (Fock, L=4) | 76,8M | 512 | 50,10 | no disponible en esta ficha | Hugging Face |

Como referencia externa, el autor expresa los resultados como múltiplo de la PPL de GPT-2 en la misma configuración de evaluación ("vs. GPT-2"): este modelo queda en 1,062×, el brazo gpt2-matched en 1,000×. No se dispone de resultados comparativos frente a otros modelos open source fuera de la escalera del autor.

## Limitaciones y advertencias

- Es un modelo de investigación, no un asistente: no hay evidencia de instrucciones, RLHF/DPO ni uso conversacional.
- Sesgos conocidos: no disponibles; no se ha documentado análisis de sesgo. El corpus es OpenWebText (inglés, texto web), por lo que es previsible el sesgo habitual de corpus web, pero el autor no lo audita en la ficha.
- Riesgo de alucinación: alto por tratarse de un modelo de lenguaje puro de 77,4 millones de parámetros entrenado en ~532 millones de tokens; no se recomienda su uso fuera de investigación.
- Limitación fuerte de contexto: la ventana efectiva es de 512 tokens (bloque de entrenamiento y evaluación); no se ha validado para secuencias más largas.
- Solo inglés; no hay cobertura multilingüe declarada.
- Restricción de licencia: CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del corpus OpenWebText y de los pesos separadamente; el código de inferencia puede requerir la implementación exacta del Fock-PARFLM, no disponible en la ficha.
- El campo de intercambio endurecido no aporta una mejora estadísticamente distinguible frente a la variante sin campo a igualdad de mecanismos (0,4%, dentro del ruido de ±2 PPL); no se debe interpretar como ganancia real de rendimiento.
- La predicción pre-registrada de estabilidad del gradiente del campo falló: el gradiente creció ~90% en la fase estable por la proyección W_v, lo que indica que la normalización QK no controla todas las vías de crecimiento.
- La auditoría de causalidad en el paso 32.500 imprimió `nan` en las perplejidades honesta y estándar, aunque la perturbación futura fue exactamente 0; este artefacto debe tenerse en cuenta si se reproducen los números.
- Uso en producción: no recomendado dadas la ausencia de benchmarks estándar (MMLU, HumanEval, GSM8K), la ausencia de cuantizaciones publicadas y la falta de formatos de despliegue optimizados (GGUF, vLLM, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Variante anterior sin endurecer (L=2, attention_potential): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Variante sin campo de intercambio (L=2, Fock activo): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Variante sin campo de intercambio (L=4, Fock activo): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Variante conservative-only sin canal reverso (L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Brazo gpt2-matched (L=8): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 del author: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
