# dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2

## Resumen

`semsimula-ladder-owt-d384-gpt2-matched-w2` es un modelo de lenguaje de tipo GPT-2 (transformer causal, 33,7 millones de parámetros, dimensión d = 384 y 8 capas) desarrollado por el autor de Hugging Face `dimitarpg13` como **referencia transformer de control** dentro del estudio "Semantic Simulation ladder". No es un modelo pensado para uso productivo, sino una línea base entrenada con el mismo presupuesto de tokens (532.480.000 tokens de OpenWebText) y el mismo calendario de aprendizaje (WSD, pico 1,2e-3) que los modelos de la escalera, de modo que sus estados internos puedan leerse con las mismas pruebas de plantillas semánticas.

Su relevancia es metodológica: permite comparar, con presupuesto y calendario idénticos, un transformer estándar frente a variantes "conservative language model" basadas en potencial escalar y mecánica lagrangiana (las ramas G2, SR2-NP y L4 de la escalera). El modelo alcanza una perplejidad de validación de 48,37 en OpenWebText (bloque 512), ligeramente mejor que el GPT-2 de referencia con calendario coseno (49,81) y mejor que las variantes físicas de la escalera.

El repositorio ocupa 0,1 GB, está etiquetado como `research` y se distribuye bajo licencia CC-BY-4.0. Su ámbito es exclusivamente el inglés y su pipeline es `text-generation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (d = 384, L = 8) |
| Parametros totales | 33,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 8 capas y dimensión de modelo 384, con 33,7 millones de parámetros, siguiendo la familia GPT-2. Se entrenó sobre OpenWebText (`Skylion007/openwebtext`) con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al de los modelos de la escalera Semantic Simulation. El calendario de aprendizaje es WSD con pico 1,2e-3; el autor verifica que el calendario coincide con el de una ejecución de la escalera en los 650 pasos registrados (frente a XRB-F, con una diferencia relativa de 5e-16).

El entrenamiento se realizó en una única sesión de Colab sobre una A100-40GB durante 2,7 horas, con 65 evaluaciones; el mayor incremento de perplejidad entre evaluaciones fue de +0,009 nats (paso 15.000). La fase de decaimiento aporta 0,338 nats de ganancia (de 67,79 en el paso 21.000 a 48,37), frente a 0,18–0,22 de las ramas Fock. La perplejidad "settled" es la media de las evaluaciones en los pasos 31.500, 32.000 y 32.500 (48,65; 48,32; 48,14), con mejor y final 48,14 en el paso 32.500.

## Capacidades

- Generacion de texto en ingles con un transformer causal estandar.
- Modelo de investigacion disenado para lectura de estados internos (residual stream: entrada de cada bloque y salida del ultimo bloque antes del LayerNorm final).
- Sirve como linea base para pruebas de plantillas semanticas (modus ponens, modus tollens, silogismos disyuntivos DS1 y DS2, y sus falacias gemelas AC y DA).
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidades de agente.
- Capacidad multilingue: no disponible (solo ingles).
- No es un modelo instruct; no hay ajuste por RLHF/DPO documentado.

## Casos de uso

- **Ablacion de mecanismos en investigacion de interpretabilidad**: el modelo permite leer el residual stream en "Therefore" y comparar si las capas han comparado la segunda oracion con las clausulas de la premisa, usando exactamente las mismas pruebas que los modelos de la escalera.
- **Linea base de control en estudios de presupuesto de tokens**: al estar entrenado con 532.480.000 tokens y calendario WSD identicos a las variantes fisicas, sirve para aislar el efecto de la arquitectura (transformer estandar frente a conservative language model) sin confundir con diferencias de datos o de schedule.
- **Validacion de pruebas de plantillas semanticas**: proporciona el estado de referencia (matcher de geometria sobre embeddings y estados por capa) frente al que se miden los modelos G2, SR2-NP y L4.
- **Reproduccion de experimentos pre-registrados**: el etiquetado `pre-registered` y la verificacion del calendario permiten replicar el protocolo de evaluacion en entornos academicos con una sola A100-40GB.
- **Estudio de la ganancia del decaimiento de learning rate**: la comparacion con el GPT-2 de calendario coseno (49,81 frente a 48,37) permite analizar el efecto de WSD frente a coseno con igual presupuesto.
- **Generacion de texto de bajo coste en ingles para prototipos**: con 33,7 M de parametros y 0,1 GB de repositorio, puede ejecutarse en CPU o en GPU consumer para pruebas de pipeline de `text-generation`, aunque su calidad es la de un modelo pequeno de investigacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Modelo (OpenWebText, 0,53B tokens) | Perplejidad settled (bloque 512) | Diferencia frente a este modelo |
|---|---:|---:|
| **Este modelo** (GPT-2, d = 384, L = 8, 33,7M) | **48,37** | — |
| GPT-2 con calendario coseno (pico 6e-4) | 49,81 | +3,0% |
| SR2-NP (Semantic Simulation, L = 2) | 58,51 | +21,0% |
| G2 (Semantic Simulation, L = 2) | 53,12 | +9,8% |
| L4 (Semantic Simulation, L = 4) | 50,10 | +3,6% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita; con 33,7 M de parametros en fp32 el peso ocupa aproximadamente 135 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- **GPU recomendadas**: el autor entrenó en una A100-40GB (2,7 h); para inferencia no se especifican requisitos.
- **Cabe en GPU consumer**: si, por tamano (0,1 GB de repositorio); no se indica compatibilidad con cuantizacion GGUF ni con llama.cpp.
- **Opciones de despliegue**: PyTorch (`library_name: pytorch`); no se documentan vLLM, TGI, Ollama ni llama.cpp.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad OWT (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GPT-2 matched W2) | 33,7 M | No disponible | 48,37 | CC-BY-4.0 | Hugging Face (`dimitarpg13`) |
| GPT-2 matched coseno | No disponible | No disponible | 49,81 | No disponible | Hugging Face (`dimitarpg13`) |
| SR2-NP (Semantic Simulation, L = 2) | No disponible | No disponible | 58,51 | No disponible | Hugging Face (`dimitarpg13`) |
| G2 (Semantic Simulation, L = 2) | No disponible | No disponible | 53,12 | No disponible | Hugging Face (`dimitarpg13`) |
| L4 (Semantic Simulation, L = 4) | No disponible | No disponible | 50,10 | No disponible | Hugging Face (`dimitarpg13`) |

## Limitaciones y advertencias

- Modelo de investigacion: no es un modelo instruct ni ha pasado por RLHF/DPO; no debe usarse como asistente en produccion.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion propio de un GPT-2 de 33,7 M de parametros entrenado con 0,53B de tokens; la perplejidad de 48,37 indica una calidad de lenguaje limitada.
- La longitud de contexto no esta documentada; las evaluaciones usan bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo esta etiquetado como `research` y su proposito es experimental.
- No se documentan sesgos especificos, pero el entrenamiento sobre OpenWebText hereda los sesgos del corpus.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- No hay soporte documentado de cuantizacion, tool calling ni despliegue en servidores de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- Coleccion Semantic Simulation Gen 3 Semantic Templates: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-semantic-templates-6b09ef3b455cc520d1d3be78
- GPT-2 de referencia con calendario coseno: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- SR2-NP (Semantic Simulation, L = 2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- G2 (Semantic Simulation, L = 2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- L4 (Semantic Simulation, L = 4): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
