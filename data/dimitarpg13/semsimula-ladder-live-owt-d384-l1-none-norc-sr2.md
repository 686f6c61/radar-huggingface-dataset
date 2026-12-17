# dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l1-none-norc-sr2` es un modelo de lenguaje de investigacion desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia SemSimula, un programa de estudio de modelos de lenguaje conservativos (energy-based) inspirados en mecanica lagrangiana. No es un transformer: se define como un modelo "attention-free" y "non-transformer" con potencial escalar, integrador exacto y memoria constante durante la inferencia. El modelo es el brazo de una capa (L = 1) de un estudio en escalera ("ladder study") pre-registrado que compara profundidades con el mismo presupuesto de tokens.

La relevancia de esta ficha es metodologica: el modelo existe para medir cuanto aporta la segunda capa del modelo conservativo SR2 (L = 2) y cuanto gana una arquitectura de una sola capa en la fase de decaimiento del learning rate (WSD). Se entreno sobre OpenWebText con 532.480.000 tokens exactos, 76.545.484 parametros, y reporta una perplejidad de validacion de 69,15 en bloques de 512 tokens, frente a 58,32 de SR2 y 49,81 de un brazo GPT-2 emparejado.

No es un modelo para produccion: es un artefacto de investigacion con licencia CC-BY-4.0, solo en ingles y sin capacidades conversacionales ni de tool calling documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, attention-free, modelo de lenguaje conservativo (energy-based) con potencial escalar, integrador exacto (BAOAB) y metricas riemannianas (Jacobi) |
| Parametros totales | 76.545.484 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (libreria pytorch; tamano del repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la generacion 3 de SemSimula, una linea de modelos de lenguaje "conservativos" que sustituyen la atencion por una formulacion de mecanica lagrangiana con un potencial escalar V-theta. Los modos rigidos se integran como osciladores amortiguados exactos mediante un integrador BAOAB, y el modelo se describe como "fully conservative", con geometria riemanniana y geodesicas de Jacobi. La inferencia es de memoria constante por construccion (sin cache de atencion). El brazo L = 1 cubre el mismo tiempo de integracion T = 8 con un unico paso (Delta t = 8), frente a los dos pasos de 4 del modelo SR2 de dos capas.

El entrenamiento usa OpenWebText (split de validacion para evaluacion) con un presupuesto identico al resto de la escalera: 32.500 pasos x 32 x 512 = 532.480.000 tokens, mismo corpus, tokenizador y lotes de validacion. El schedule es WSD (warm-up, fase estable larga y decaimiento hasta el suelo). El banco de pozos de V-theta concentra 35.425.160 parametros, que una sola capa usa donde SR2 los comparte entre dos. El run se completo sin pasos saltados y con un pico de memoria de 19,2 GB en entrenamiento y 20,7 GB en evaluacion sobre una A100, a 0,63 s por paso (5,65 h totales).

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Modelado de lenguaje y evaluacion de perplejidad sobre OpenWebText.
- Inferencia con memoria constante, sin cache de atencion.
- Integracion exacta de modos rigidos mediante BAOAB, orientada a estabilidad numerica.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: solo ingles.
- No se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Estudio de ablacion de profundidad en investigacion: el modelo sirve como brazo L = 1 de una escalera pre-registrada para medir el valor marginal de la segunda capa (18,6 % de perplejidad en este caso) con el mismo presupuesto de tokens y semilla.
- Validacion de arquitecturas energy-based no transformer: permite reproducir la curva de perplejidad de un modelo conservativo con integrador BAOAB y compararla con un brazo GPT-2 emparejado.
- Investigacion sobre schedules WSD: el modelo aisla la ganancia del decaimiento del learning rate en una sola capa (0,142 nats frente a 0,193 de SR2), util para estudiar la relacion entre ruido de gradiente y ganancia de decaimiento.
- Experimentos de memoria constante en inferencia: al no requerir cache de atencion, es un banco de pruebas para medir huella de memoria y latencia en secuencias largas sin crecimiento de estado.
- Reproducibilidad de estudios pre-registrados: el repositorio incluye predicciones registradas antes del run (L1a, L1b, L1c) con su resultado, util como caso de estudio de metodologia cientifica en ML.
- Docencia y formacion en modelos generativos alternativos: sirve para ilustrar mecanica lagrangiana, potenciales escalares y geometria riemanniana aplicadas a modelado de lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Dataset | Valor | Notas |
|---|---|---|---|
| Perplejidad de validacion | OpenWebText (validation) | 69,15 | Bloque 512, "settled" (media de las tres ultimas evaluaciones de 500 pasos) |

Comparativa interna de la escalera, segun la model card:

| Modelo | Perplejidad settled | Diferencia frente a este modelo | Frente a GPT-2 emparejado |
|---|---:|---:|---:|
| Este modelo (SR2-L1, L = 1) | 69,15 | — | 1,388x |
| SR2 (L = 2, Gen 3) | 58,32 | +18,6 % | 1,171x |
| Brazo gpt2-matched | 49,81 | +38,8 % | 1,000x |

Otros datos reportados: mejor perplejidad 67,77 en el paso 31.000; las tres ultimas evaluaciones fueron 68,96, 68,71 y 69,78; antes del decaimiento (media de pasos 19.000 a 21.000) el modelo leia 79,67 frente a 70,73 de SR2 (+12,6 %). La ganancia del decaimiento del learning rate es de 0,142 nats (SR2: 0,193). La brecha frente a SR2 crece con el entrenamiento: -2,0 % en pasos 500-1.500, +6,6 % en 10.500-15.000 y +18,9 % en 30.500-32.500. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 0,6 GB en PyTorch, lo que sugiere que el modelo cabe holgadamente en GPU de consumo, aunque no se documenta la cuantizacion.
- Memoria medida en entrenamiento: 19,2 GB de pico; 20,7 GB durante la evaluacion.
- GPU recomendada segun el autor: una A100, con 0,63 s por paso y 5,65 h para 32.500 pasos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible, pero el tamano del repo (0,6 GB) lo hace plausible en GPUs de 8-16 GB.
- Opciones de despliegue: solo se declara PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta el tiempo por paso de entrenamiento en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (SR2-L1) | 76.545.484 | no disponible | 69,15 (settled) | CC-BY-4.0 | Hugging Face |
| SR2 (L = 2, Gen 3) | 76.571.110 (26.626 mas) | no disponible | 58,32 (settled) | no disponible en la informacion | Hugging Face |
| Brazo gpt2-matched | no disponible | no disponible | 49,81 | no disponible en la informacion | Hugging Face |

Los tres modelos comparten presupuesto de tokens (532.480.000), corpus, tokenizador y lotes de validacion, por lo que la comparativa es directamente valida dentro de la escalera. No se dispone de comparativas con modelos externos de la misma categoria (no transformers, energy-based) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para aplicaciones de usuario final.
- Solo ingles; no hay soporte multilingue documentado.
- Perplejidad alta frente a un GPT-2 emparejado (1,388x), lo que indica una calidad de generacion inferior en tareas estandar.
- Riesgo de alucinacion no evaluado: no se han publicado benchmarks de fidelidad, QA ni generacion controlada.
- Sesgos conocidos: no documentados; el corpus OpenWebText hereda los sesgos tipicos de texto web en ingles.
- Longitud de contexto no especificada; las evaluaciones se limitan a bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo no ofrece garantias de calidad para ese fin.
- No se documenta cuantizacion ni formatos GGUF, lo que limita el despliegue en herramientas de inferencia habituales.
- Los resultados de benchmarks estan marcados como no verificados por el autor.
- La model card incluye predicciones pre-registradas marcadas como "unconfirmed" (no confirmadas antes del decaimiento), por lo que su interpretacion estadistica debe tomarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2
- Modelo SR2 (L = 2, Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota SR2-L1 y ruido de decaimiento (repositorio del paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR2_L1_and_Decay_Noise.md#sr2-l1-setup
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
