# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun

## Resumen

SO-CODE-VTUN (`semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun`) es un modelo de lenguaje de investigación de 76,57 millones de parámetros desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de su línea de trabajo "semsimula". No es un transformer: se trata de un modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana, sin bloques de atención, entrenado sobre código Python del corpus CodeParrot clean. Su propósito no es competir en calidad con modelos de producción, sino servir como punto de control en un estudio de ablación de mecanismos ("ladder study") pre-registrado sobre por qué un sexto canal de contexto degrada el rendimiento de la arquitectura base SO-CODE.

El modelo es el control de uno de los dos arreglos propuestos para el fallo de "pozos muertos" (dead wells) en el banco de potenciales V_θ. Concretamente, aplica normalización a norma unitaria de todas las entradas de los canales de contexto antes de que el banco de pozos de V_θ las lea, manteniendo cinco canales de contexto (no seis). El resultado, declarado por el autor, es una perplejidad de validación de 6,34 frente a los 6,00 de la línea base SO-CODE, es decir, un coste del 5,8 %: la normalización unitaria es un parche útil solo cuando los pozos están muertos, no una mejora por defecto.

Su relevancia es metodológica: documenta un resultado negativo con protocolo pre-registrado, presupuesto de tokens emparejado (315.392.000 tokens en los seis modelos de la tabla) y evaluaciones emparejadas paso a paso, lo que lo convierte en material de referencia para quien investigue arquitecturas no-transformer y modelos basados en energía aplicados a lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo con potencial escalar (energy-based, lagrangiano), sin bloque de atención; integrador BAOAB con potencial gaussiano anisotrópico y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 76.572.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (entrenado sobre código Python) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); tamaño del repositorio 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia "SO-CODE" de semsimula, descrita por el autor como un modelo de lenguaje conservativo con potencial escalar V_θ y dinámica lagrangiana, integrada mediante el esquema BAOAB sobre un potencial gaussiano anisotrópico y con formulación en geometría riemanniana (geodésicas riemannianas, métrica de Jacobi). No emplea bloques de atención ni arquitectura transformer. La variante VTUN ("unit-norm input to V_θ's bank") añade una única operación: escalar cada canal de contexto a norma unitaria antes de que el banco de pozos de V_θ lo lea. Esta operación no añade parámetros, por lo que el recuento (76.572.109) coincide exactamente con el de SO-CODE.

El entrenamiento se realizó sobre `codeparrot/codeparrot-clean-train` con un presupuesto exacto de 315.392.000 tokens (19.250 pasos × 32 × 512), siguiendo el schedule WSD de la escalera de profundidad durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. Los seis modelos de la comparativa parten del paso 0, semilla 0 y los mismos lotes, de modo que las evaluaciones son emparejadas paso a paso. La ejecución completa duró 6,1 horas en una sola sesión, con 0 activaciones del watchdog, un incremento máximo de pérdida entre pasos registrados de 0,075 (paso 13.050) y una norma de gradiente con mediana 0,39 tras el paso 2.000 y máximo 1,09 en el warmup. El monitor de fuga SCAF se declaró limpio en las cuatro auditorías. No se menciona RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación de texto autorregresiva en inglés, orientada al dominio de código Python.
- Modelado de lenguaje de código: el modelo se evalúa con perplejidad sobre archivos de validación de CodeParrot clean.
- Estudio de mecanismos internos: los pozos de potencial de la capa 1 permanecen "vivos" (ocupación del pozo más fuerte por encima de 0,05 y coste de eliminación de acoplamiento de +83 %).
- No dispone de soporte declarado de tool calling ni function calling.
- No dispone de soporte declarado de agentes ni de razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible; el campo `language` declara únicamente `en`.

## Casos de uso

- Investigación reproducible en arquitecturas no-transformer: el modelo sirve como control en un estudio de ablación pre-registrado, con presupuesto de tokens emparejado y evaluaciones alineadas por paso, lo que permite replicar la comparación frente a SO-CODE y frente a los dos arreglos del fallo de pozos muertos.
- Análisis de fallos de entrenamiento en modelos basados en energía: al conservar pozos vivos en la capa 1 con un coste del 5,8 % en perplejidad, permite estudiar experimentalmente el compromiso entre estabilidad del banco de potenciales y calidad del modelado.
- Docencia y divulgación sobre modelos lagrangianos aplicados a lenguaje: con 76,57 M de parámetros y un repositorio de 0,3 GB, es viable ejecutarlo en un portátil con GPU de gama media para ilustrar dinámicas de potencial escalar en lugar de atención.
- Evaluación comparativa de perplejidad en código Python: puede utilizarse como referencia de línea base en experimentos que midan perplejidad sobre el split de validación de CodeParrot clean con bloque de 512 tokens.
- Estudio de normalización de entradas en bancos de potenciales: el modelo cuantifica el coste de la normalización unitaria (6,34 frente a 6,00) en un modelo sano, dato directamente aplicable al diseño de variantes con canales de contexto adicionales.
- Reproducción de protocolos pre-registrados: las predicciones VU1–VU4 del autor (tres fallos y un acierto) permiten auditar la calibración de hipótesis en investigación de arquitecturas, comparando lo declarado antes de la ejecución con lo observado.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Canales de contexto | Intervención | Pozos capa 1 | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---|---|---:|---:|
| SO-CODE (línea base) | 5 | — | vivos | 6,00 | — |
| XI6-CODE (no publicado en el Hub) | 6 | — | muertos | 8,55 | +42,6 % |
| screen B (arreglo 1) | 6 | lr de V_θ × 0,25 | vivos | 5,98 | −0,3 % |
| SO-CODE-VTLR (control del arreglo 1) | 5 | lr de V_θ × 0,25 | vivos | 6,09 | +1,6 % |
| screen A (arreglo 2) | 6 | entrada con norma unitaria a V_θ | vivos | 5,95 | −0,7 % |
| SO-CODE-VTUN (este modelo, control del arreglo 2) | 5 | entrada con norma unitaria a V_θ | vivos | 6,34 | +5,8 % |

| Metrica | Valor |
|---|---|
| Perplejidad de validación (bloque 512, asentada) | 6,3418 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 6,23, 6,37 y 6,43) |
| Mejor perplejidad | 6,23 en el paso 18.000 |
| Conjunto de evaluación | primeros 2 M de tokens de los archivos de validación de CodeParrot clean (split a nivel de archivo) |
| Referencia GPT-2 emparejado (mismos tokens de código) | 4,96 |

Predicciones pre-registradas del autor (entrada `p-so-code-vtun`, declaradas antes de la ejecución): VU1 (asentarse dentro de ±2 % de SO-CODE, confianza 65 %): fallo, +5,8 %; VU2 (brecha emparejada por debajo de +0,015 nats, confianza 55 %): fallo, +0,056; VU3 (pozos vivos con ocupación > 0,05 y coste de eliminación > +100 %, confianza 85 %): fallo en el coste de eliminación, con 0,25 y +83 %; VU4 (Cell 6b-7, Gate 3 en N = 3 por encima de 0,45 nats, confianza 75 %): acierto, 0,473.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el repositorio ocupa 0,3 GB, lo que sugiere que los pesos en precisión nativa caben holgadamente en cualquier GPU con 4 GB o más, aunque el autor no publica mediciones.
- GPU recomendadas: no disponible. No se documentan pruebas en A100, H100, RTX 4090 ni otras.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay confirmación del autor ni requisitos de memoria del integrador BAOAB.
- Opciones de despliegue: la model card declara `pytorch` como librería; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer con atención estándar es improbable que funcione en los runners habituales sin adaptación.
- Latencia y throughput: no disponible.
- Coste de entrenamiento declarado: 19.250 pasos en 6,1 horas en una sola sesión, sin especificar el hardware utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot clean, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-CODE-VTUN (este modelo) | 76,57 M | no disponible | 6,34 | CC-BY-4.0 | Hugging Face |
| SO-CODE | 76,57 M | no disponible | 6,00 | no disponible en esta ficha | Hugging Face |
| screen A (SO-CODE-XI6-VTUN) | 76,57 M (no confirmado) | no disponible | 5,95 | no disponible en esta ficha | Hugging Face |
| GPT-2 emparejado (mismos tokens de código) | no disponible | no disponible | 4,96 | no disponible en esta ficha | no disponible |

No se dispone de comparativas con modelos de la misma categoría (modelos de lenguaje conservativos o basados en energía) fuera de la propia colección del autor.

## Limitaciones y advertencias

- Resultado negativo por diseño: el modelo rinde un 5,8 % peor que su línea base, por lo que no debe emplearse como modelo de generación de código en producción.
- La perplejidad de 6,34 es muy superior a la de un GPT-2 emparejado (4,96), lo que sitúa al modelo lejos de la calidad de un transformer del mismo presupuesto de tokens.
- Sesgos conocidos: no disponibles. El entrenamiento se limita a código Python de CodeParrot clean, con los sesgos de licencia y estilo de ese corpus.
- Riesgo de alucinación: no evaluado por el autor; no hay métricas de exactitud funcional, HumanEval ni Pass@k.
- Limitación de idioma: solo inglés y solo dominio de código; no hay evidencia de generalización a texto natural ni a otros lenguajes de programación.
- Longitud de contexto: no se documenta; las evaluaciones usan bloques de 512 tokens, y no hay datos sobre estabilidad más allá de esa longitud.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de idoneidad.
- Caveats para producción: la arquitectura requiere el integrador BAOAB y el potencial gaussiano anisotrópico, por lo que no es compatible con los motores de inferencia estándar; no hay cuantizaciones publicadas ni soporte de tool calling.
- Las métricas del `model-index` están marcadas como no verificadas (`verified: false`); las predicciones VU1–VU4 no han sido confirmadas por el autor y se puntúan literalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Línea base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- screen A (arreglo 2, seis canales): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- screen B (arreglo 1, seis canales): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- SO-CODE-VTLR (control del arreglo 1): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Colección "dead wells": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota de análisis "Dead_Wells_in_the_Joint_V_theta_Bank.md": https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Pre-registro "Code_Dead_Wells_and_Screens.md": https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Celdas de diagnóstico de la escalera: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Experimentos de refinamiento y gates: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
