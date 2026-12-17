# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto *semsimula*, un estudio de escalado ("ladder study") sobre modelos conservativos de lenguaje basados en mecánica lagrangiana y potenciales escalares. No es un transformer: se trata de un modelo sin atención (*attention-free*) con inferencia de memoria constante, entrenado sobre código Python del corpus CodeParrot con un presupuesto de 315.392.000 tokens. El modelo tiene 83.690.702 parámetros y una ventana de bloque de 512 tokens.

El modelo pertenece a la generación 3 del proyecto y responde a una pregunta experimental concreta: por qué un sexto canal de contexto degradaba el rendimiento en un 43 % respecto al modelo base SO-CODE. La hipótesis era que los pozos de potencial de la segunda capa "morían" (se alejaban de los estados y dejaban de recibir gradiente). Este checkpoint aplica una mitigación (reducir a ×0,25 la tasa de aprendizaje de V_θ) y concluye con un resultado negativo publicado como tal: la corrección funciona, pero el sexto canal no aporta nada. Su relevancia es metodológica, no de producto: es un ejemplo de estudio pre-registrado, con presupuesto de tokens emparejado y resultados negativos documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no transformer, sin atención (*attention-free*), con potencial gaussiano anisotrópico y mecánica lagrangiana; inferencia de memoria constante |
| Parametros totales | 83.690.702 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Bloque de 512 tokens (según la evaluación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería `pytorch`; tamaño del repo 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo (*conservative language model*) que sustituye la atención por un potencial escalar V_θ con pozos gaussianos anisotrópicos y dinámica lagrangiana. La model card cita explícitamente geometría riemanniana, geodésicas riemannianas, métrica de Jacobi, espacio de Fock, integrador BAOAB y formulación completamente conservativa. El identificador del checkpoint indica profundidad `d384` (dimensión de modelo), `l2` (dos capas) y seis canales de contexto (`xi6long`), con `sr2` y `wr3` como parámetros de configuración del experimento. El entrenamiento usa 315.392.000 tokens exactos (19.250 pasos × 32 × 512) sobre `codeparrot/codeparrot-clean-train`, con un esquema WSD durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. La evaluación se realiza sobre los primeros 2 millones de tokens de la validación de CodeParrot, con partición a nivel de fichero.

El elemento diferencial del checkpoint es la tasa de aprendizaje de V_θ, fijada a ×0,25 respecto al valor base. Todos los modelos de la comparativa parten del paso 0 con semilla 0 y los mismos lotes, de modo que las evaluaciones están emparejadas paso a paso. El estudio está pre-registrado en el repositorio `semsimula-paper` con cuatro predicciones (VT1 a VT4), todas confirmadas según el autor. El resultado central es que el sexto canal de contexto no mejora la perplejidad frente al modelo base de cinco canales.

## Capacidades

- Generación de texto en inglés, orientada al dominio de código Python.
- Modelado de lenguaje autoregresivo con perplejidad de validación de 5,98 en bloques de 512 tokens.
- Inferencia con memoria constante, sin coste cuadrático de atención respecto a la longitud de contexto.
- Capacidad de ablación de mecanismos: el checkpoint está diseñado para comparar configuraciones (número de canales, tasa de aprendizaje de V_θ) con presupuesto de tokens emparejado.
- No dispone de soporte documentado de *tool calling*, agentes, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües: no disponibles; el modelo está entrenado y etiquetado solo en inglés.

## Casos de uso

- Investigación sobre arquitecturas alternativas al transformer: el modelo sirve como punto de comparación reproducible para estudiar modelos conservativos sin atención con presupuesto de tokens fijo.
- Ablación de mecanismos de memoria y contexto: permite medir el efecto de añadir canales de contexto y de ajustar la tasa de aprendizaje de la función de potencial, con evaluaciones emparejadas paso a paso.
- Estudio de resultados negativos en publicaciones: documenta que una mitigación (V_θ a ×0,25) corrige un fallo de entrenamiento sin que la capacidad añadida aporte ganancia, útil como referencia metodológica.
- Validación de protocolos pre-registrados: el repositorio asociado contiene predicciones registradas antes del entrenamiento y su puntuación posterior, aplicable como plantilla en estudios de escalado.
- Experimentos de eficiencia en inferencia: su propiedad de memoria constante lo hace adecuado para probar despliegues con requisitos de memoria acotada en secuencias largas.
- Docencia y divulgación técnica: ilustra el concepto de pozos de potencial muertos y su diagnóstico mediante la relación de vecino más cercano y el coste de eliminación de acoplamiento.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`) sobre `codeparrot/codeparrot-clean-valid`, split de validación:

| Metrica | Valor |
|---|---|
| Perplejidad de validación (bloque 512, asentada) | 5,9787 |
| Media de las tres evaluaciones de 500 pasos (pasos 18.000, 18.500, 19.000) | 5,99 / 5,91 / 6,04 |
| Mejor perplejidad | 5,86 (paso 16.000) |
| Coste de eliminación de acoplamiento (capa 1) | +272 % |

Comparativa interna del estudio (misma arquitectura, mismo presupuesto de tokens):

| Modelo | Canales de contexto | LR de V_θ | Pozos capa 1 | Perplejidad asentada | Frente a SO-CODE |
| --- | ---: | ---: | --- | ---: | ---: |
| SO-CODE (base) | 5 | ×1 | vivos | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | ×1 | muertos | 8,55 | +42,6 % |
| Este modelo (screen B) | 6 | ×0,25 | vivos | 5,98 | −0,3 % |
| SO-CODE-VTLR (control) | 5 | ×0,25 | vivos | 6,09 | +1,6 % |
| Screen A (entrada norma unitaria) | 6 | ×1 | vivos | 5,95 | −0,7 % |
| SO-CODE-VTUN (control) | 5 | ×1 | vivos | 6,34 | +5,8 % |
| XI6-CODE-WR (mitigación fallida, no en el Hub) | 6 | — | — | 8,87 | — |
| GPT-2 emparejado en los mismos tokens | — | — | — | 4,96 | — |

## Requisitos de hardware

- Tamaño del repositorio: 0,3 GB, lo que sugiere pesos en precisión completa o mixta para 83,7 M de parámetros.
- VRAM estimada para inferencia: no disponible de forma explícita; con 83,7 M de parámetros en fp32 serían aproximadamente 0,33 GB de pesos más activaciones, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con más de 2 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090 o GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, por el tamaño del modelo.
- Opciones de despliegue: la librería declarada es `pytorch`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer estos motores no son aplicables sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot val, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (XI6-CODE, screen B) | 83.690.702 | 512 | 5,98 | CC-BY-4.0 | Hugging Face |
| SO-CODE (base del estudio) | ~76,6 M (inferido de +9,3 %) | 512 | 6,00 | CC-BY-4.0 | Hugging Face |
| SO-CODE-VTLR (control) | No disponible | 512 | 6,09 | CC-BY-4.0 | Hugging Face |
| Screen A (XI6-CODE, norma unitaria) | No disponible | 512 | 5,95 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado en los mismos tokens | No disponible | 512 | 4,96 | No disponible | No disponible como artefacto del estudio |

La comparativa relevante es interna al proyecto: el modelo no supera al GPT-2 emparejado en tokens (4,96 frente a 5,98) y su única ventaja medida es que la mitigación evita la degradación del 42,6 % observada con el sexto canal a velocidad completa.

## Limitaciones y advertencias

- Resultado negativo: el sexto canal de contexto no aporta mejora medible; el modelo queda a la par del base de cinco canales.
- Rendimiento inferior al de un GPT-2 emparejado en los mismos tokens (5,98 frente a 4,96 de perplejidad).
- Entrenado solo en inglés y solo sobre código Python; no hay evidencia de generalización a otros idiomas o dominios.
- Contexto limitado a bloques de 512 tokens en la evaluación; no se documenta ventana mayor.
- Riesgo de alucinación no evaluado; no hay benchmarks de tareas downstream (MMLU, HumanEval, GSM8K) en la información disponible.
- Métricas no verificadas (`verified: false`): los resultados provienen del autor y no han sido replicados de forma independiente.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad de producción.
- No es compatible con motores de inferencia estándar para transformers (vLLM, llama.cpp, Ollama, TGI) sin adaptación.
- La model card está truncada en la información disponible; faltan detalles de configuración y de salud del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Nota sobre pozos muertos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Nota de pre-registro del estudio: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Colección de pozos muertos: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Modelo base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Control SO-CODE-VTLR: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Screen A: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Control SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
