# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25` (SO-CODE-VTLR) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia SemSimula, una línea de trabajo que explora modelos de lenguaje "conservadores" basados en potenciales escalares y mecánica lagrangiana en lugar de la arquitectura transformer con atención. El modelo se entrena sobre código Python de CodeParrot y actúa como control experimental en un estudio de ablación de mecanismos (la "escalera" de profundidad y canales de contexto del proyecto).

Concretamente, SO-CODE-VTLR es el control de cinco canales de contexto que reduce la tasa de aprendizaje del banco de potenciales V_θ a un cuarto (×0.25) respecto al modelo base SO-CODE. Su propósito es aislar si la mejora observada al añadir un sexto canal de contexto con esa misma reducción de tasa de aprendizaje proviene del canal adicional o simplemente del ajuste del optimizador. El resultado declarado por el autor es que la reducción de la tasa de aprendizaje es una corrección, no una ganancia general: el modelo settlea en perplejidad 6.09 frente a 6.00 del baseline, mientras que la variante con seis canales queda en 5.98, lo que indica que el sexto canal no aporta nada en código.

El modelo tiene 76.572.109 parámetros, se entrenó exactamente con 315.392.000 tokens y no emplea bloques de atención. Su relevancia es exclusivamente de investigación: documenta un fallo concreto ("dead wells") en el banco de potenciales y evalúa dos mitigaciones con predicciones pre-registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservador con potencial escalar y mecanica lagrangiana (familia SemSimula / PARFLM) |
| Parametros totales | 76.572.109 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,3 GB; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura pertenece a la familia SemSimula de modelos de lenguaje conservadores: en lugar de atención, el modelo modela la dinámica de tokens mediante un potencial escalar V_θ y mecánica lagrangiana, con integración tipo BAOAB, potencial gaussiano anisotrópico, geometría riemanniana con geodésicas y métrica de Jacobi, y un espacio de Fock para los canales de contexto. El modelo concreto tiene cinco canales de contexto y dos capas (d384-l2 en el identificador). La única diferencia respecto al baseline SO-CODE es el optimizador: la tasa de aprendizaje de V_θ se multiplica por 0.25, sin cambiar el número de parámetros.

El entrenamiento usó exactamente 315.392.000 tokens de `codeparrot/codeparrot-clean-train` (19.250 pasos × 32 × 512), con el schedule WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. Todos los modelos de la comparativa parten del paso 0 con semilla 0 y los mismos batches, de modo que las evaluaciones son emparejadas paso a paso. La ejecución completa duró 5,98 horas en una sola sesión, sin disparos del watchdog, con un ascenso máximo de 0,074 entre pérdidas de entrenamiento registradas y una norma de gradiente mediana de 0,49. Las cuatro predicciones del experimento estaban pre-registradas antes del entrenamiento y se cumplieron (VT1 acierto con +1,6 %; VT2 acierto con −12,7 % en el paso 3.000; VT3 acierto con ratio de pozo más cercano ≤ 1,03 en siete checkpoints; VT4 acierto con −1,8 % entre screen B y este modelo).

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a código Python.
- Modelado de lenguaje sobre código: el único uso evaluado es la predicción de tokens en CodeParrot clean.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: el modelo está etiquetado únicamente como inglés.
- No se documenta modo de razonamiento (thinking), visión, audio ni otras modalidades.
- Capacidad experimental: el banco de potenciales V_θ permite analizar la "vida" de los pozos (wells) y el coste de eliminación de acoplamientos, una propiedad de interpretabilidad específica de esta arquitectura.

## Casos de uso

- Estudio de ablación de mecanismos: replicar el experimento comparando SO-CODE-VTLR con SO-CODE, screen A, screen B y SO-CODE-VTUN para verificar que la reducción de la tasa de aprendizaje de V_θ no mejora el rendimiento en código. Es el uso principal declarado.
- Investigación sobre fallos de optimización en modelos basados en energía: el modelo sirve como evidencia de que los "dead wells" del banco de potenciales se deben a un desajuste de tasa de aprendizaje y no al número de canales de contexto.
- Análisis de interpretabilidad de pozos de potencial: con los checkpoints publicados se puede medir el ratio de pozo más cercano y el coste de eliminación de acoplamiento (+272 % declarado) para estudiar cómo se organiza la representación de tokens en el potencial.
- Reproducción de experimentos pre-registrados: el modelo permite comprobar las predicciones VT1–VT4 declaradas por el autor con los mismos batches y semilla.
- Línea base para arquitecturas sin atención: útil como referencia de perplejidad (6.09) para comparar futuras variantes de modelos conservadores sobre Python.
- Evaluación comparativa frente a transformers: el autor reporta un GPT-2 emparejado en los mismos tokens que settlea en 4.96, por lo que este modelo sirve para cuantificar la brecha de la familia conservadora frente a la arquitectura estándar.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados por un tercero):

| Modelo | Canales de contexto | LR de V_θ | Pozos capa 1 | Perplejidad settled | Frente a SO-CODE |
|---|---:|---:|---|---:|---:|
| SO-CODE (baseline) | 5 | × 1 | vivos | 6.00 | — |
| XI6-CODE (no en el Hub) | 6 | × 1 | muertos | 8.55 | +42.6 % |
| screen B | 6 | × 0.25 | vivos | 5.98 | −0.3 % |
| SO-CODE-VTLR (este modelo) | 5 | × 0.25 | vivos | 6.09 | +1.6 % |
| screen A | 6 | × 1 | vivos | 5.95 | −0.7 % |
| SO-CODE-VTUN | 5 | × 1 | vivos | 6.34 | +5.8 % |
| GPT-2 emparejado | — | — | — | 4.96 | — |

Métrica principal: perplejidad de validación en bloque de 512 sobre los primeros 2 millones de tokens de los ficheros de validación de CodeParrot clean (split a nivel de fichero). El valor settled de este modelo es 6.0882, media de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5.96, 6.11 y 6.20); el mejor valor fue 5.96 en el paso 18.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 76,6 millones de parámetros, en FP32 los pesos ocupan aproximadamente 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer; esta estimación es derivada del tamaño del repo y no está declarada por el autor.
- GPU recomendadas: no disponible. El entrenamiento completo (19.250 pasos) se ejecutó en 5,98 horas en una sola sesión, pero no se especifica el hardware empleado.
- Cabe en GPU consumer: sí, por tamaño de parámetros (76,6 M), aunque no hay confirmación del autor sobre requisitos de memoria del integrador BAOAB ni de los canales de contexto.
- Opciones de despliegue: el repo es PyTorch (`library_name: pytorch`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura no transformer sin atención, el soporte en esos motores es improbable sin implementación propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot valid) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-CODE-VTLR (este) | 76.572.109 | No disponible | 6.09 | CC-BY-4.0 | Hugging Face |
| SO-CODE (baseline) | 76.572.109 | No disponible | 6.00 | No disponible | Hugging Face |
| screen B (XI6 + LR × 0.25) | No disponible | No disponible | 5.98 | No disponible | Hugging Face |
| screen A (XI6 + unit-norm) | No disponible | No disponible | 5.95 | No disponible | Hugging Face |
| SO-CODE-VTUN | No disponible | No disponible | 6.34 | No disponible | Hugging Face |
| GPT-2 emparejado | No disponible | No disponible | 4.96 | No disponible | No disponible |

Las alternativas comparables son todas de la misma familia SemSimula y del mismo estudio; no se dispone de comparativas con modelos de código de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción; su propósito es una ablación de mecanismos con predicciones pre-registradas.
- Rendimiento inferior al transformer emparejado: 6.09 frente a 4.96 de perplejidad de un GPT-2 entrenado con los mismos tokens.
- Solo inglés y solo código Python (CodeParrot clean); no hay evidencia de generalización a otros idiomas o dominios.
- Longitud de contexto no documentada; las evaluaciones se hicieron con bloques de 512 tokens.
- Riesgo de alucinación no evaluado: no se han publicado evaluaciones de generación, fidelidad ni seguridad.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se documentan términos adicionales ni avisos del autor.
- Sin soporte documentado en motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI) debido a la arquitectura no transformer.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El modelo depende de código de la familia SemSimula para cargarse; no se documenta un script de inferencia en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Baseline SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Screen B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Screen A: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Colección "dead wells" (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota sobre pozos muertos en el banco V_θ: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Nota de pre-registro del experimento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
