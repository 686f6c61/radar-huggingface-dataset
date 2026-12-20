# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6` es un modelo de lenguaje de investigación desarrollado por el autor `dimitarpg13` dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo (energy-based) construido sobre mecánica lagrangiana, con un potencial escalar `V_θ` parametrizado mediante un banco de pozos (wells) y métrica de Jacobi sobre geometría riemanniana. Su inferencia es libre de atención y de memoria constante, lo que lo convierte en una alternativa arquitectónica a los transformers clásicos.

Esta variante concreta, denominada K4-R6 y perteneciente a la generación 3 del proyecto, sustituye el banco de pozos de SR2 (8 pozos de rango 4, 32 direcciones) por 4 pozos de rango 6 (24 direcciones), reduciendo el bloque de parámetros `V_θ` en unos 11,8 millones de parámetros hasta un total de 64.761.802. Se entrenó sobre OpenWebText con un presupuesto de 532.480.000 tokens y alcanza una perplejidad de validación de 59,61 (bloque 512), un 2,2 % peor que SR2 y 1,197× la de GPT-2.

Su relevancia es fundamentalmente científica: forma parte de un estudio de ablación de mecanismos pre-registrado (well screen) con predicciones y resultados publicados, y sirve para evaluar si un banco más pequeño de pozos de mayor rango puede sostener el rendimiento del modelo. No está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, libre de atención, basado en mecánica lagrangiana con potencial escalar y métrica de Jacobi (geodésicas riemannianas); integrador exacto de osciladores amortiguados (BAOAB) |
| Parametros totales | 64.761.802 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería pytorch); formato exacto de fichero no disponible |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de modelos de lenguaje conservativos. En lugar de atención por producto escalar, la dinámica del token se rige por un potencial escalar `V_θ` que empuja al token a lo largo de un conjunto limitado de direcciones (24 en esta variante, frente a 32 en SR2), con los modos rígidos integrados como osciladores amortiguados exactos mediante el esquema BAOAB. La inferencia es de memoria constante y no requiere caché KV. El banco de pozos (well bank) es el mayor bloque de parámetros del modelo: en K4-R6 son 4 pozos de rango 6 con 23.616.772 parámetros en `V_θ`, frente a los 35.427.080 de SR2.

El entrenamiento se realizó sobre el corpus OpenWebText (dataset `Skylion007/openwebtext`), con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo corpus, tokenizador y lotes de validación que el resto de modelos de la escalera. La ejecución duró 9,95 horas en una A100 de 40 GB (1,10 s por paso), con memoria pico de 31,2 GB en entrenamiento y 30,6 GB en evaluación, sin pasos omitidos y con norma de gradiente global superior a 1,0 en 1 de 650 pasos registrados (paso 300, 1,04, durante el warm-up). El estudio de ablación (well screen) fue pre-registrado el 2026-11-15 con cinco predicciones (KS1–KS5), de las cuales cuatro se cumplieron y una falló por 0,12 puntos de perplejidad.

## Capacidades

- Generación de texto en inglés mediante pipeline `text-generation`.
- Modelado de lenguaje autorregresivo con perplejidad de validación de 59,61 en OpenWebText (bloque 512).
- Inferencia libre de atención con memoria constante, independiente de la longitud de la secuencia.
- Integración exacta de modos rígidos mediante osciladores amortiguados (BAOAB).
- Capacidad de ablación mecanística: el banco de pozos permite lecturas de eliminación de pozos y direcciones sin reentrenamiento.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio, matemáticas avanzadas ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas para estudiar dinámicas lagrangianas y potenciales escalares en modelado de lenguaje, con métricas reproducibles y presupuesto de tokens comparable al resto de la escalera.
- Estudios de ablación de mecanismos: las lecturas de eliminación de pozos (por ejemplo, conservar los 3 pozos más fuertes de la capa 0 cuesta +29,5 % de perplejidad) permiten analizar qué componentes del banco sostienen el rendimiento, algo útil para diseñar arquitecturas más eficientes.
- Validación de integradores numéricos: al usar BAOAB con integración exacta de modos rígidos, el modelo es adecuado para comparar esquemas de integración en sistemas dinámicos aplicados a texto.
- Experimentos de memoria constante en inferencia: su naturaleza libre de atención y de memoria constante lo hace útil para estudiar el escalado a secuencias largas sin caché KV, aunque la longitud de contexto no está documentada.
- Reproducción de estudios pre-registrados: el modelo incluye predicciones y resultados publicados (KS1–KS5), lo que facilita replicar el protocolo de evaluación y contraste de hipótesis.
- Docencia e investigación académica sobre modelos basados en energía: sirve para ilustrar la diferencia entre modelos conservativos y transformers en tareas de modelado de lenguaje con presupuesto de cómputo acotado.

## Benchmarks y rendimiento

| Modelo | Pozos × rango | Direcciones | Parámetros `V_θ` | PPL asentada (OpenWebText, bloque 512) | Frente a SR2 | Frente a GPT-2 |
|---|---:|---:|---:|---:|---:|---:|
| **K4-R6 (este modelo)** | 4 × 6 | 24 | 23.616.772 | **59,61** | +2,2 % | 1,197× |
| SR2 (Gen 3) | 8 × 4 | 32 | 35.427.080 | 58,32 | — | 1,171× |
| K2-R6 (Gen 3) | 2 × 6 | 12 | 11.810.306 | 65,12 | −8,5 % | 1,307× |
| Arm gpt2-matched | — | — | — | 49,81 | +19,7 % | 1,000× |

La perplejidad asentada es la media de las tres últimas evaluaciones (59,52, 59,68, 59,65); el mejor valor fue 57,71 en el paso 31.000 (SR2: 56,49, también en el paso 31.000). La brecha frente a SR2 en las últimas siete evaluaciones es de +0,0219 nats con desviación estándar de 0,0007. Este modelo lidera en la fase estable (−0,017 nats de media entre los pasos 5.000 y 21.000) y SR2 lo supera a partir del paso 10.000 aproximadamente. La ganancia en la fase de decay es de 0,175 nats frente a los 0,193 de SR2.

## Requisitos de hardware

- Memoria pico en entrenamiento: 31,2 GB; en evaluación: 30,6 GB, medidos en una A100 de 40 GB.
- GPU recomendada para entrenamiento: A100 40 GB (9,95 h para 32.500 pasos, 1,10 s por paso).
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,5 GB, por lo que la inferencia en precisión nativa debería caber en GPU de consumo, aunque no se documenta.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo se distribuye como pesos PyTorch y requiere el código del proyecto SemSimula para ejecutarse.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **K4-R6 (este modelo)** | 64.761.802 | No disponible | 59,61 | CC-BY-4.0 | Hugging Face |
| SR2 (Gen 3) | 76.572.110 (64.761.802 + 11.810.308) | No disponible | 58,32 | CC-BY-4.0 | Hugging Face |
| K2-R6 (Gen 3) | No disponible | No disponible | 65,12 | CC-BY-4.0 | Hugging Face |
| Arm gpt2-matched | No disponible | No disponible | 49,81 | No disponible | Hugging Face |

Los tres modelos comparables pertenecen al mismo proyecto y comparten corpus, tokenizador, presupuesto de tokens y lotes de validación, por lo que la comparación es directa. SR2 y K2-R6 son las otras dos variantes del well screen; el arm gpt2-matched es la referencia con presupuesto de parámetros igualado a GPT-2.

## Limitaciones y advertencias

- Modelo de investigación: no está destinado a producción ni a aplicaciones de usuario final.
- Solo inglés; no se documenta soporte multilingüe.
- Perplejidad un 19,7 % peor que la referencia gpt2-matched (59,61 frente a 49,81) con el mismo presupuesto de tokens.
- La longitud de contexto no está documentada; las evaluaciones se realizan con bloques de 512 tokens.
- Las lecturas de eliminación de pozos o direcciones sin reentrenamiento sobrestiman lo que perdería un modelo entrenado con el banco más pequeño, según advierte el propio autor.
- Riesgo de alucinación no evaluado; no hay datos de sesgos ni de seguridad.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es experimental y no se ha validado su robustez.
- Requiere el código del proyecto SemSimula para la inferencia; no hay integración documentada con servidores de inferencia estándar.
- La métrica de perplejidad declarada en el model-index está marcada como no verificada (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- SR2 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- K2-R6 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6
- Arm gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota del well screen: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Well_Screen_and_Precision.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
