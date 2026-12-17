# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi` es un modelo de lenguaje de investigacion de 76,4 millones de parametros desarrollado por dimitarpg13 dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecanica lagrangiana, con dinamica integrada mediante el esquema BAOAB y geometria riemanniana (metricas de Jacobi), sin atencion ni capas de atencion clasicas.

El modelo pertenece a la "generation 3" del estudio escalonado (ladder study) del autor y corresponde a la celda VF0: un modelo entrenado desde cero sin la fuerza de pares enrutada (pair force), de modo que los tokens solo interactuan entre si a traves de cinco canales de contexto enrutados por contenido (xi). Se entrena sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens, identico al del resto de modelos de la comparativa, con el objetivo de aislar el valor de mecanismos concretos (paso de modo rigido y fuerza de pares) mediante predicciones pre-registradas.

Su relevancia es experimental: sirve como control en un diseno factorial 2x2 que compara el paso de modo rigido (split frente a flujo amortiguado exacto) y la presencia o ausencia de la fuerza de pares. Obtiene una perplejidad de validacion de 61,06 en bloques de 512 tokens, frente a 57,76 del modelo F3.1 con fuerza de pares y 49,81 de una referencia emparejada tipo GPT-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atencion (attention-free), basado en potencial escalar lagrangiano, espacio de Fock, potencial gaussiano anisotropo, integrador BAOAB y metricas de Jacobi (geodesicas riemannianas) |
| Parametros totales | 76.434.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluacion y de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); tamano del repo 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo (conservative language model) fuera de la familia transformer: no emplea self-attention ni mecanismos de atencion clasicos. La dinamica se formula como un sistema fisico con un potencial escalar y fuerzas conservativas, integrado con el esquema BAOAB (integracion de Langevin) y con una metrica de Jacobi que define geodesicas riemannianas sobre el espacio de estados. El modelo usa un espacio de Fock y un potencial gaussiano anisotropo, y en esta variante concreta se elimina la fuerza de pares enrutada (pair force): no hay red de score, ni enrutamiento top-k, ni potencial de pares. Los tokens se influyen unicamente mediante cinco canales de contexto enrutados por contenido (xi). El paso de modo rigido (stiff-mode step) es de tipo "split".

El entrenamiento se realizo desde cero sobre Skylion007/openwebtext, con el mismo corpus, tokenizador, calendario, lotes y semilla que el modelo F3.1. El presupuesto total es de 532.480.000 tokens (32.500 pasos x 32 x 512). El autor reporta un coste de 0,81 s por paso incluyendo evaluaciones en una GPU de 102 GB, con un pico de memoria de entrenamiento de 14,8 GB (18,9 GB con evaluacion). No se mencionan fases de RLHF, DPO ni ajuste por preferencias; el entrenamiento es puramente de modelado de lenguaje autoregresivo. La variante tiene 137.803 parametros menos que F3.1, correspondientes a la fuerza de pares, su cabeza de score y su escala por capa.

## Capacidades

- Generacion de texto autoregresiva en ingles, con contexto de 512 tokens.
- Modelado de lenguaje puro: no se documentan capacidades de razonamiento avanzado, matematicas ni codigo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documentan capacidades de vision, audio ni modo de pensamiento.
- Uso previsto como objeto de investigacion y control experimental (ablacion de mecanismos), no como asistente de proposito general.

## Casos de uso

- Estudio de ablacion controlada: el modelo sirve como celda VF0 del diseno factorial 2x2 del autor, permitiendo medir el valor aislado de la fuerza de pares y del paso de modo rigido con presupuesto de tokens identico al resto de variantes.
- Reproduccion de experimentos pre-registrados: las predicciones VF-a, VN1 y VN2 se registraron antes del entrenamiento, de modo que el modelo permite verificar hipotesis cuantitativas sobre el impacto de eliminar la fuerza de pares (valor observado de 0,056 nats frente a una dependencia de 0,282 nats en el modelo entrenado con ella).
- Investigacion en modelos de lenguaje fisicamente informados: sirve de referencia para comparar alternativas no-transformer basadas en mecanica lagrangiana, integradores BAOAB y metricas riemannianas frente a arquitecturas de atencion.
- Evaluacion de perplejidad en OpenWebText: con 61,06 de perplejidad en bloques de 512 tokens, es util como linea base para medir el efecto de cambios arquitectonicos en el mismo corpus y tokenizador.
- Analisis de eficiencia de entrenamiento: el registro de 0,81 s por paso y 14,8 GB de pico en una GPU de 102 GB permite estudiar el coste de esquemas de integracion fisica frente a transformers de tamano comparable.
- Docencia y divulgacion tecnica: como ejemplo reproducible de modelo generativo sin atencion que aplica conceptos de fisica clasica (potenciales, fuerzas conservativas, geodesicas) al modelado de lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Modelo | Paso de modo rigido | Fuerza de pares | Parametros | Perplejidad asentada | Diferencia frente a este modelo | Frente a GPT-2 emparejado |
|---|---|---|---:|---:|---:|---:|
| Este modelo (VF0) | split | ninguna | 76.434.307 | 61,06 | - | 1,226x |
| F3.1 | split | entrenada con ella | 76.572.110 | 57,76 | +5,7% | 1,160x |
| SR2 | flujo amortiguado exacto | entrenada con ella | 76.572.110 | 58,32 | +4,7% | 1,171x |
| SR2-NP | flujo amortiguado exacto | ninguna | 76.434.307 | 58,51 | +4,4% | 1,175x |
| GPT-2 emparejado | - | - | no disponible | 49,81 | +22,6% | 1,000x |

Detalles adicionales reportados: la perplejidad asentada es la media de las tres ultimas evaluaciones (61,01, 61,10 y 61,08); el mejor valor fue 59,23 en el paso 31.000, descrito por el autor como una evaluacion aislada baja. La metrica se mide en el split de validacion de OpenWebText, en bloques de 512 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 0,9 GB, lo que sugiere que los pesos en precision completa o media caben holgadamente en GPU de consumo.
- GPU recomendadas: el entrenamiento se ejecuto en una GPU de 102 GB con un pico de 14,8 GB (18,9 GB con evaluacion); para inferencia no se indica GPU concreta.
- Cabe en GPU de consumo: altamente probable dado el tamano de 76,4 millones de parametros y el repositorio de 0,9 GB, pero el autor no lo confirma ni especifica modelos.
- Opciones de despliegue: el modelo se publica con libreria `pytorch`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer la compatibilidad con esos motores no esta garantizada.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se reportan 0,81 s por paso incluyendo evaluaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (VF0) | 76.434.307 | 512 | 61,06 | CC-BY-4.0 | Hugging Face, PyTorch |
| SemSimula F3.1 | 76.572.110 | 512 | 57,76 | no disponible en la informacion | Hugging Face |
| SemSimula SR2 | 76.572.110 | 512 | 58,32 | no disponible en la informacion | Hugging Face |
| SemSimula SR2-NP | 76.434.307 | 512 | 58,51 | no disponible en la informacion | Hugging Face |
| GPT-2 emparejado (arm) | no disponible | no disponible | 49,81 | no disponible en la informacion | Hugging Face |

La comparativa se limita a las variantes del propio estudio SemSimula y a la referencia GPT-2 emparejada del autor; no se dispone de datos de benchmarks de modelos externos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo se entrena sobre OpenWebText, por lo que hereda los sesgos de ese corpus.
- Riesgo de alucinacion: no evaluado en la model card; al ser un modelo de investigacion de 76 millones de parametros, la calidad de generacion es limitada.
- Limitaciones de contexto e idioma: ventana de 512 tokens y soporte exclusivo de ingles.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: es un modelo de investigacion pre-registrado, no un modelo de proposito general; el autor concluye que, sin la fuerza de pares, el diseno de flujo amortiguado exacto (SR2-NP) domina a esta variante en un 4,4%. Los resultados provienen de una unica semilla por celda, y las metricas estan marcadas como no verificadas.
- Compatibilidad: al no ser un transformer, no se garantiza el soporte en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi
- Modelo F3.1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Modelo SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Referencia GPT-2 emparejada: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota VF0 (repositorio): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/VF0_F31_Without_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
