# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto SemSimula, una línea de trabajo sobre modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares. No es un transformer ni utiliza bloques de atención: el modelo se define por una arquitectura de potencial conservativo con canales de contexto, entrenada sobre código Python de CodeParrot.

Este checkpoint concreto (denominado "screen A" dentro de un estudio de ablación preregistrado en escalera) investiga por qué un sexto canal de contexto degradaba una configuración previa: los pozos de potencial de la segunda capa "morían" al alejarse de los estados, dejando de recibir gradiente. La corrección aplicada consiste en normalizar a norma unitaria cada canal de contexto antes de que el banco de pozos V_θ lo lea, manteniendo la tasa de aprendizaje de V_θ a velocidad completa.

El resultado es negativo pero informativo: la corrección restaura la perplejidad hasta 5,95 (frente a 8,55 sin corrección y 6,00 de la línea base SO-CODE), pero el sexto canal no aporta ninguna mejora adicional. Es relevante como evidencia reproducible en un estudio de mecanismos preregistrado con presupuesto de tokens emparejado (315.392.000 tokens), no como un modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no transformer, sin bloques de atencion), con potencial escalar V_θ, mecanica lagrangiana y geometria riemanniana; integrador BAOAB y espacio de Fock |
| Parametros totales | 83.690.702 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluacion y entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pytorch (repositorio de 0,3 GB en la libreria pytorch) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de "modelos de lenguaje conservativos": en lugar de atención, modela la dinámica mediante un potencial escalar V_θ y mecánica lagrangiana, con un banco de pozos anisótropos gaussianos y un esquema de espacio de Fock. Emplea un integrador BAOAB y una formulación completamente conservativa sobre geodésicas riemannianas con métrica de Jacobi. La configuración concreta es de dimensión 384, 2 capas ("l2"), sin bloque de atención ("none"), sin normalización de RoPE ("norc"), con sexto canal de contexto ("xi6long"), ponderación "sr2", penalización de alcance "wr3" y normalización unitaria de entrada al banco V_θ ("vtun").

El entrenamiento se realizó sobre `codeparrot/codeparrot-clean-train` (Python) con exactamente 315.392.000 tokens: 19.250 pasos × 32 × 512, usando un schedule WSD durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. Todos los modelos de la escalera parten del paso 0 con semilla 0 y los mismos lotes, de modo que las evaluaciones están emparejadas paso a paso. La innovación de este checkpoint es la corrección aplicada: cada canal de contexto se escala a norma unitaria antes de entrar al banco de pozos de V_θ, lo que mantiene vivos los pozos de la capa 1 (ratio de pozo más cercano 0,68; ocupación del pozo más fuerte 0,29; coste de eliminación +136%). No se reporta RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresivo sobre codigo Python (pipeline `text-generation`).
- Modelado de lenguaje de codigo a nivel de token con ventana de 512 tokens.
- Capacidad de investigacion: sirve como punto de dato reproducible en una ablacion de mecanismos preregistrada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles (y, en la practica, solo codigo Python).
- No dispone de modo de razonamiento, vision ni audio.
- No es un transformer y no incorpora bloque de atencion.

## Casos de uso

- Estudio de mecanismos en modelos de lenguaje: replicar la ablación de pozos muertos comparando este checkpoint (screen A, normalización unitaria) con screen B (tasa de aprendizaje de V_θ × 0,25) y con la línea base SO-CODE, todos con evaluaciones emparejadas paso a paso.
- Investigación sobre modelos conservativos no transformer: analizar cómo se comporta un potencial escalar con banco de pozos frente a una arquitectura basada en atención en una tarea de modelado de código.
- Validación de correcciones de entrenamiento: usar el contraste 8,55 (sin corrección) frente a 5,95 (con normalización unitaria) para evaluar si una técnica de normalización de entradas estabiliza el entrenamiento de modelos energy-based.
- Reproducción de resultados negativos: documentar que añadir un sexto canal de contexto, incluso tras corregir los pozos muertos, no mejora la perplejidad respecto a cinco canales (5,95 frente a 6,00), lo que es útil para evitar repetir esa línea de diseño.
- Análisis de diagnosticos de pozos: emplear las métricas reportadas (ratio de pozo más cercano, ocupación del pozo más fuerte, coste de eliminación) como referencia para diseñar nuevos diagnósticos en modelos con potenciales.
- Docencia e investigación sobre mecánica lagrangiana aplicada al aprendizaje profundo: ilustrar con un caso concreto (83,7 M de parámetros, 315 M de tokens) cómo se integra un integrador BAOAB y una métrica de Jacobi en un modelo de lenguaje.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Perplejidad de validacion (settled) | 5,9548 | Media de las tres evaluaciones de 500 pasos en bloque 512 (pasos 18.000, 18.500 y 19.000: 5,96, 5,88, 6,03) |
| Perplejidad de validacion (mejor) | 5,85 | Paso 16.000 |
| Dataset de evaluacion | codeparrot/codeparrot-clean-valid | Primeros 2M de tokens, split a nivel de fichero |
| Verificado | no | `verified: false` en el model-index |

Comparación declarada por el autor en la model card (perplejidad settled, mismo presupuesto de tokens):

| Modelo | Canales de contexto | Correccion | Pozos capa 1 | Perplejidad | Frente a SO-CODE |
|---|---:|---|---|---:|---:|
| SO-CODE (linea base) | 5 | — | vivos | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | — | muertos | 8,55 | +42,6% |
| Screen B (fix 1) | 6 | lr de V_θ × 0,25 | vivos | 5,98 | −0,3% |
| Screen A (este modelo, fix 2) | 6 | norma unitaria en entrada a V_θ | vivos | 5,95 | −0,7% |
| SO-CODE-VTLR (control fix 1) | 5 | lr de V_θ × 0,25 | vivos | 6,09 | +1,6% |
| SO-CODE-VTUN (control fix 2) | 5 | norma unitaria en entrada a V_θ | vivos | 6,34 | +5,8% |
| GPT-2 emparejado (mismos tokens) | — | — | — | 4,96 | — |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 83,7 M de parametros en precision completa (fp32) el peso ronda los 0,33 GB; en fp16 unos 0,17 GB, aunque estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si por tamano de pesos, pero el autor no lo confirma ni especifica modelo de GPU.
- Opciones de despliegue: la libreria declarada es `pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer sin bloque de atencion no se garantiza compatibilidad con esos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot valid, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (screen A) | 83.690.702 | 512 | 5,95 | CC-BY-4.0 | Hugging Face |
| Screen B (fix 1) | 83.690.702 | 512 | 5,98 | no disponible | Hugging Face |
| SO-CODE (linea base) | no disponible | 512 | 6,00 | no disponible | Hugging Face |
| GPT-2 emparejado (mismos tokens) | no disponible | no disponible | 4,96 | no disponible | no disponible |

## Limitaciones y advertencias

- Resultado negativo: el sexto canal de contexto no aporta mejora frente a cinco canales; la correccion solo evita el deterioro.
- La perplejidad declarada (5,9548) figura con `verified: false` en el model-index; es un dato aportado por el autor.
- La arquitectura no es un transformer y carece de bloque de atencion, por lo que las herramientas y expectativas habituales del ecosistema (vLLM, llama.cpp, TGI) pueden no aplicarse.
- Ventana de contexto de solo 512 tokens, muy limitada para aplicaciones reales.
- Entrenado unicamente en codigo Python e idioma ingles; el rendimiento en otros idiomas o dominios no esta documentado.
- No se han documentado sesgos especificos, pero el sesgo del corpus CodeParrot y el riesgo de alucinacion en generacion de codigo son aplicables por defecto.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el autor no proporciona garantias ni soporte.
- Modelo de investigacion con 384 descargas y 0 likes; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Nota companion sobre pozos muertos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Documento de preregistro de screens: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminacion de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Celdas de diagnostico del cuaderno de escalera: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Repositorio del proyecto: https://github.com/dimitarpg13/semsimula-paper
- Coleccion "dead wells": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Modelo SO-CODE (linea base): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Modelo screen B (fix 1): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Modelo SO-CODE-VTLR (control fix 1): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Modelo SO-CODE-VTUN (control fix 2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validacion: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
