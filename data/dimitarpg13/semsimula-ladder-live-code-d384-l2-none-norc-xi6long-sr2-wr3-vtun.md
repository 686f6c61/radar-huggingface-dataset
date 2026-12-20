# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun` es un modelo de lenguaje de investigacion desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia **semsimula**, una linea de modelos de lenguaje "conservativos" (energy-based, physics-informed) que abandonan la arquitectura transformer y la atencion clasica en favor de un potencial escalar y mecanica lagrangiana. Este checkpoint concreto pertenece a un estudio de ablacion de mecanismos ("ladder study") pre-registrado, y su proposito no es ser un modelo de produccion sino responder a una pregunta cientifica: por que un sexto canal de contexto degradaba el rendimiento en el modelo base SO-CODE.

El modelo tiene **83.690.702 parametros**, una ventana de contexto de bloque de **512 tokens** y fue entrenado sobre **exactamente 315.392.000 tokens** de Python procedente del dataset CodeParrot clean. Su resultado principal es una perplejidad de validacion de **5,95** (media de las ultimas tres evaluaciones cada 500 pasos), lo que iguala al baseline SO-CODE (6,00) y demuestra que la correccion aplicada (normalizar a norma unidad la entrada al banco de pozos de potencial V_θ) repara los "pozos muertos" de la capa 1 sin que el sexto canal aporte ganancia adicional.

Es relevante ahora porque documenta un **resultado negativo honesto y pre-registrado** en investigacion de arquitecturas alternativas a la atencion, con presupuesto de tokens emparejado y evaluaciones pareadas paso a paso frente a sus controles. La licencia es **CC-BY-4.0** y los pesos estan en formato PyTorch (repo de 0,3 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, attention-free; modelo de lenguaje conservativo con potencial escalar V_θ, mecanica lagrangiana, banco de pozos anisotropicos gaussianos (anisotropic gaussian potential), integrador BAOAB/CFC, geometria riemanniana (jacobi metric, geodesicas) |
| Parametros totales | 83.690.702 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento/evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`; repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un **LM conservativo** (conservative language model) de la generacion 3 de la familia semsimula. En lugar de self-attention, utiliza un **potencial escalar V_θ** que actua como banco de pozos de potencial gaussianos anisotropicos sobre el espacio de estados; la dinamica se integra con el esquema **BAOAB** y el formalismo **CFC**, con geometria riemanniana (metrica de Jacobi y geodesicas). La inferencia es de **memoria constante** por construccion (attention-free). Esta variante concreta anade un **sexto canal de contexto enrutado por contenido** ("XI6") sobre la configuracion base de 5 canales SO-CODE, y aplica la correccion "screen A": **cada canal de contexto se escala a norma unidad antes de que el banco de pozos V_θ lo lea**, manteniendo V_θ a su tasa de aprendizaje completa.

El entrenamiento cubre **315.392.000 tokens** exactos (19.250 pasos x 32 x 512) sobre `codeparrot/codeparrot-clean-train`, con el schedule WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje minima. Todos los modelos de la tabla comparativa parten del paso 0 con semilla 0 sobre los mismos lotes, de modo que las evaluaciones son pareadas paso a paso. Se incluye una penalizacion de "alcance" (reach penalty) heredada de un intento previo de mitigacion (WR) para que la lectura de alcance sea comparable; al final del run, ningun token de capa 1 y el 0,2% de los tokens de capa 0 quedan por encima del umbral. El estudio estaba **pre-registrado** (entrada `p-dw-screen-a-full` en `Code_Dead_Wells_and_Screens.md`) antes del run completo.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada al dominio de codigo Python.
- Modelado de lenguaje sobre codigo (perplejidad de validacion 5,95 en CodeParrot clean).
- Inferencia con memoria constante (attention-free), sin coste cuadratico en la longitud.
- Canales de contexto enrutados por contenido (6 canales en esta variante).
- Capacidades de razonamiento general, matematicas, vision, tool calling, function calling, agentes o modo "thinking": **no disponibles** en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: modelo de investigacion para ablacion de mecanismos y diagnostico de "pozos muertos" en el banco V_θ (lecturas de nearest-well ratio, ocupacion del pozo mas fuerte y coste de eliminacion de acoplamiento).

## Casos de uso

- **Investigacion de arquitecturas sin atencion**: el modelo sirve como punto de datos controlado para estudiar si los modelos conservativos con potencial escalar escalan en codigo; su valor esta en la comparacion pareada con SO-CODE y los controles, no en el despliegue.
- **Ablacion de mecanismos reproducible**: con presupuesto de tokens fijo (315,4 M) y semilla 0, permite replicar el efecto de anadir un sexto canal de contexto y de las dos correcciones (unit-norm y tasa de aprendizaje reducida de V_θ) sobre la perplejidad.
- **Diagnostico de "pozos muertos" en modelos de energia**: sus metricas de ocupacion y nearest-well ratio sirven para validar tecnicas de monitorizacion de colapso de potenciales en modelos physics-informed.
- **Evaluacion de perplejidad en codigo Python**: util como referencia de linea base para modelos no transformer en `codeparrot-clean-valid` con bloque de 512 tokens.
- **Estudio de memoria constante en inferencia**: al ser attention-free, es adecuado para experimentos sobre coste de memoria en secuencias largas dentro de su ventana de 512 tokens.
- **Docencia y divulgacion de resultados negativos**: el checkpoint ilustra metodologia de pre-registro, controles y reporte honesto de resultados nulos en publicaciones de IA.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`) en el `model-index` de la model card:

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplejidad de validacion (bloque 512, asentada; media de las ultimas tres evaluaciones cada 500 pasos) | CodeParrot clean (Python) | validation | 5,9548 |

Comparativa interna declarada por el autor en la model card (perplejidad asentada, mismo presupuesto de tokens):

| Modelo | Canales de contexto | Correccion | Pozos capa 1 | Perplejidad | Frente a SO-CODE |
|---|---:|---|---|---:|---:|
| SO-CODE (baseline) | 5 | — | vivos | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | — | muertos | 8,55 | +42,6% |
| screen B (fix 1) | 6 | tasa de aprendizaje de V_θ x 0,25 | vivos | 5,98 | −0,3% |
| **screen A (este modelo, fix 2)** | 6 | entrada unit-norm al banco V_θ | vivos | **5,95** | −0,7% |
| SO-CODE-VTLR (control fix 1) | 5 | tasa de aprendizaje de V_θ x 0,25 | vivos | 6,09 | +1,6% |
| SO-CODE-VTUN (control fix 2) | 5 | entrada unit-norm al banco V_θ | vivos | 6,34 | +5,8% |

Otros datos declarados: mejor perplejidad 5,85 en el paso 16.000; evaluaciones asentadas en los pasos 18.000, 18.500 y 19.000 (5,96; 5,88; 6,03). El GPT-2 emparejado en los mismos tokens de codigo asienta en 4,96. Predicciones pre-registradas: VA1 (dentro de ±2% de SO-CODE, llamado 55%): acierto, −0,7%; VA2 (capa 1 viva en el mejor checkpoint: nearest-well ratio < 1 y ocupacion del pozo mas fuerte > 0,05, llamado 60%): acierto, 0,68 y 0,29, coste de eliminacion +136%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 83,7 M de parametros, en fp32 serian aproximadamente 0,33 GB de pesos, y en fp16/bf16 unos 0,17 GB, mas estado de inferencia y overhead del runtime (estimacion propia, no declarada por el autor).
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo RTX 3060/4060 o superiores) deberia ser suficiente, aunque el autor no publica requisitos.
- Cabe en GPU consumer: si, por tamano de parametros (no confirmado por el autor).
- Opciones de despliegue: no disponible; la model card solo declara `library_name: pytorch` y `pipeline_tag: text-generation`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer es improbable que funcionen sin adaptacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot clean, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este modelo (screen A)** | 83,69 M | 512 | 5,95 | CC-BY-4.0 | Hugging Face (repo 0,3 GB) |
| SO-CODE (baseline, 5 canales) | no disponible (misma familia) | 512 | 6,00 | no disponible | Hugging Face |
| screen B (fix 1) | 83,69 M (identico a este) | 512 | 5,98 | no disponible | Hugging Face |
| GPT-2 emparejado (mismos tokens de codigo) | no disponible en la informacion | no disponible | 4,96 | no disponible | no disponible |

El autor senala que el GPT-2 emparejado en los mismos tokens de codigo obtiene 4,96, por debajo de los 5,95 de este modelo; no se aportan mas datos de arquitectura ni de licencia de ese baseline.

## Limitaciones y advertencias

- Modelo de investigacion con resultado negativo: el sexto canal de contexto "no anade nada" frente al baseline de 5 canales; no debe interpretarse como una mejora.
- Ventana de contexto limitada a 512 tokens, insuficiente para la mayoria de aplicaciones de produccion.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Entrenado exclusivamente sobre codigo Python de CodeParrot; el dominio fuera de codigo no esta evaluado.
- Perplejidad de validacion declarada por el autor con `verified: false`; no hay verificacion independiente.
- La correccion unit-norm es "un arreglo, no un valor por defecto": en el control de 5 canales (SO-CODE-VTUN) empeora la perplejidad un 5,8%.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo no esta pensado ni validado para produccion.
- La arquitectura no transformer implica que las herramientas estandar de despliegue (vLLM, llama.cpp, Ollama, TGI) probablemente no sean compatibles sin adaptacion; no hay documentacion al respecto.
- La model card cita un intento previo de mitigacion (penalizacion WR) que fracaso (8,87), lo que indica fragilidad del mecanismo de pozos de potencial ante cambios de configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Baseline SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Screen B (fix 1): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Control SO-CODE-VTLR: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Control SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Coleccion "dead wells": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota companion sobre pozos muertos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Nota de pre-registro de screens: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminacion de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Celdas de diagnostico del cuaderno de la escalera: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validacion: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
