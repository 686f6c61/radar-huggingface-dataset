# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6` es un modelo de lenguaje experimental de tipo "conservative language model" (modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana) desarrollado por el usuario de Hugging Face `dimitarpg13`. Forma parte de la generación 3 de la familia *semsimula* y de un estudio de ablación de mecanismos (*ladder study*) con predicciones pre-registradas. No es un transformer: es un modelo sin atención (*attention-free*), de memoria constante en inferencia, que integra sus modos rígidos como osciladores amortiguados exactos mediante un integrador BAOAB y un banco de pozos (*well bank*) de potencial gaussiano anisotrópico.

El modelo concreto evaluado aquí es el brazo K2-R6 del *well screen*: dos pozos de rango 6 (12 direcciones efectivas) en lugar de los ocho pozos de rango 4 (32 direcciones) del modelo SR2 de referencia. Tiene 52.955.336 parámetros totales, de los cuales 11.810.306 residen en el potencial V_θ. Se entrenó sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo corpus, tokenizador y lotes de validación que el resto de la escalera.

Su relevancia es fundamentalmente de investigación: sirve para medir si un banco de pozos más pequeño pero de mayor rango puede sostener el rendimiento de SR2, que era el mayor bloque de parámetros del modelo. El resultado es negativo (perplexidad de validación asentada de 65,12 frente a 58,32 de SR2, un 11,7 % peor), lo que convierte al modelo en evidencia útil sobre la contribución de los pozos al rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención (*attention-free*), modelo de lenguaje conservativo con potencial escalar y mecánica lagrangiana; integrador exacto BAOAB, banco de pozos de potencial gaussiano anisotrópico, geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 52.955.336 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; tamaño del repo 0,4 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia *semsimula* de modelos de lenguaje conservativos: en lugar de atención, el estado se propaga mediante dinámica lagrangiana derivada de un potencial escalar V_θ, con los modos rígidos integrados como osciladores amortiguados exactos (integrador BAOAB, etiquetas *cfc* y *fock-space* en la model card). La geometría subyacente es riemanniana, con geodésicas y métrica de Jacobi, y el potencial se modela con un banco de pozos gaussianos anisotrópicos. Esta variante K2-R6 sustituye los ocho pozos de rango 4 de SR2 por dos pozos de rango 6, de modo que V_θ empuja cada token en como máximo 12 direcciones en lugar de 32. Todo lo demás (capas, datos, calendario y semilla) permanece idéntico a SR2.

El entrenamiento consumió exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), con el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de la escalera. La ejecución se completó en 7,85 horas sobre una única A100 de 80 GB (0,87 s por paso), con un pico de memoria de 29,4 GB en entrenamiento y 28,8 GB en evaluación. No hubo pasos omitidos; la norma global del gradiente superó 1,0 en 7 de los 650 pasos registrados, todos en el calentamiento (pasos 300 a 700, máximo 1,45). El estudio incluye predicciones pre-registradas (KS6 a KS9 y A1) formuladas antes del entrenamiento; KS6, KS7 y KS8 fallaron y KS9 y A1 acertaron.

## Capacidades

- Generación de texto en inglés mediante un modelo de lenguaje de 52,9 M de parámetros entrenado sobre OpenWebText.
- Inferencia sin atención con memoria constante, lo que en principio permite procesar secuencias sin el crecimiento cuadrático de memoria asociado a la atención.
- Integración exacta de modos rígidos mediante osciladores amortiguados (integrador BAOAB), lo que da estabilidad numérica en la dinámica interna.
- Modelo de investigación diseñado para ablaciones de mecanismos: permite medir el efecto de eliminar pozos o direcciones del potencial V_θ sin reentrenar.
- No dispone de soporte de *tool calling*, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; la model card no declara ninguna de estas capacidades.
- Capacidad multilingüe limitada al inglés (etiqueta `en`).

## Casos de uso

- Estudio de ablación de mecanismos: el modelo permite medir, mediante lecturas de eliminación sobre el mejor checkpoint (paso 31.000) con 16 ventanas de validación, cuánto aporta cada pozo o dirección del potencial V_θ al rendimiento. Es adecuado porque el banco de pozos está aislado como bloque de parámetros y se puede perturbar sin reentrenar.
- Investigación sobre modelos de lenguaje sin atención: sirve como punto de comparación controlado frente a arquitecturas transformer con el mismo presupuesto de tokens, corpus y tokenizador, para evaluar si la dinámica conservativa escala.
- Validación de integradores numéricos: al usar un integrador BAOAB y osciladores amortiguados exactos, el modelo es un banco de pruebas para estudiar estabilidad y precisión de integradores en modelos generativos.
- Reproducción de estudios pre-registrados: las predicciones KS6-KS9 y A1 están documentadas antes del entrenamiento, lo que permite replicar el protocolo de evaluación y comprobar los resultados declarados.
- Evaluación de perplexidad en OpenWebText: con 65,12 de perplexidad asentada en bloques de 512 tokens, sirve como referencia de un modelo de 52,9 M de parámetros en la escalera *semsimula*.
- Docencia e investigación académica sobre modelos basados en energía: al ser un modelo pequeño (0,4 GB de repo) con licencia CC-BY-4.0, es viable para experimentos en entornos universitarios con una sola GPU.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplexity | 65,12 |

La métrica corresponde a la perplexidad de validación en bloque de 512, asentada (media de las tres últimas evaluaciones de 500 pasos en bloque 512: 65,09, 65,12 y 65,16). El mejor valor fue 63,07 en el paso 31.000.

Comparación declarada por el autor dentro de la escalera *semsimula* (misma configuración de datos y evaluación):

| Modelo | Pozos × rango | Direcciones | Parámetros V_θ | PPL asentada | Frente a SR2 | Frente a GPT-2 |
|---|---:|---:|---:|---:|---:|---:|
| Este modelo (K2-R6) | 2 × 6 | 12 | 11.810.306 | 65,12 | +11,7 % | 1,307× |
| SR2 (Gen 3) | 8 × 4 | 32 | 35.427.080 | 58,32 | — | 1,171× |
| K4-R6 (otro brazo del screen) | 4 × 6 | 24 | 23.616.772 | 59,61 | +9,2 % | 1,197× |
| SR2-L1 (una capa) | 8 × 4 | 32 | 35.425.160 | 69,15 | −5,8 % | 1,388× |
| Brazo gpt2-matched | — | — | — | 49,81 | +30,7 % | 1,000× |

Evolución de la perplexidad de validación frente a SR2 en los mismos pasos:

| Paso | Fase | SR2 | K4-R6 | Este modelo |
|---:|---|---:|---:|---:|
| 2.000 | estable | 152,73 | 152,90 | 157,81 |
| 5.000 | estable | 108,36 | 107,17 | 113,86 |
| 10.000 | estable | 85,96 | 82,84 | 92,23 |
| 21.000 | inicio de decaimiento | 70,94 | 71,44 | 77,99 |
| 28.000 | decaimiento | 60,72 | 61,73 | 67,40 |
| Asentado (31.500–32.500) | — | 58,32 | 59,61 | 65,12 |

La brecha frente a SR2 se abrió pronto y creció en todas las fases: +0,0037 nats por cada 1.000 pasos entre los pasos 2.000 y 10.000, +0,0021 entre 10.000 y 21.000 y +0,0016 en el decaimiento. La ganancia en decaimiento de este modelo es de 0,176 nats, similar a la de K4-R6 (0,175) y por debajo de la de SR2 (0,193).

## Requisitos de hardware

- Memoria en entrenamiento: pico de 29,4 GB en una A100 de 80 GB; pico de 28,8 GB durante la evaluación.
- GPU recomendadas: el autor entrenó en una A100 de 80 GB a 0,87 s por paso (32.500 pasos en 7,85 h). No se han publicado requisitos de inferencia.
- Cabe en GPU de consumo: no disponible (no se especifican requisitos de VRAM para inferencia ni cuantizaciones; el repo pesa 0,4 GB en pesos PyTorch, lo que sugiere que la inferencia en precisión nativa podría caber en GPUs de consumo, pero no está confirmado).
- Opciones de despliegue: no disponible; la model card solo declara la librería PyTorch y no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText val.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (K2-R6) | 52.955.336 | No disponible | 65,12 | CC-BY-4.0 | Hugging Face |
| SR2 (Gen 3) | 76.572.110 (52,9 M + 23,6 M en el banco) | No disponible | 58,32 | CC-BY-4.0 | Hugging Face |
| K4-R6 (Gen 3) | 52,9 M + 23,6 M en V_θ | No disponible | 59,61 | CC-BY-4.0 | Hugging Face |
| SR2-L1 (una capa) | No disponible | No disponible | 69,15 | CC-BY-4.0 | Hugging Face |
| gpt2-matched | No disponible | No disponible | 49,81 | No disponible | Hugging Face |

Los modelos comparables pertenecen todos a la misma escalera *semsimula* del mismo autor, por lo que la comparación es interna al estudio. Frente a GPT-2, el autor declara una ratio de 1,307× en perplexidad.

## Limitaciones y advertencias

- Rendimiento inferior al de SR2: la perplexidad asentada es un 11,7 % peor (65,12 frente a 58,32), y la brecha se abrió desde los primeros pasos y creció en todas las fases del entrenamiento.
- Predicciones pre-registradas falladas: KS6 (asentarse en +5 % de SR2), KS7 (+10 %) y KS8 (brecha ≤ +0,01 nats en la fase estable) no se cumplieron.
- Modelo de investigación: no está orientado a producción; no se declaran soporte de *tool calling*, agentes, visión ni otras capacidades.
- Solo inglés: la etiqueta de idioma es `en` y el entrenamiento se hizo exclusivamente sobre OpenWebText.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 52,9 M de parámetros entrenado con 532 M de tokens, la calidad de generación es limitada.
- Sesgos: no se documentan sesgos conocidos, pero el corpus OpenWebText hereda los sesgos del contenido web.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; no se declaran restricciones adicionales.
- Caveat de evaluación: las lecturas de eliminación de pozos o direcciones sin reentrenar sobreestiman lo que perdería un modelo entrenado con el banco más pequeño; el autor lo advierte explícitamente.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6
- SR2 (modelo de referencia): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- K4-R6 (otro brazo del screen): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- SR2-L1 (una capa): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota del well screen: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Well_Screen_and_Precision.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
