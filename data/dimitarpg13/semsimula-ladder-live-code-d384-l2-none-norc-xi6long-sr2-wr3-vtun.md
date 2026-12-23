# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun` (denominado XI6-CODE, pantalla A) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar V_θ, con formulación lagrangiana, integración BAOAB y geometría riemanniana (métrica de Jacobi), sin bloques de atención. Está entrenado sobre código Python de CodeParrot con un presupuesto exacto de 315.392.000 tokens y 83.690.702 parámetros.

El modelo pertenece a un estudio de ablación de mecanismos ("dead wells") sobre un banco de pozos de potencial V_θ. Su propósito concreto es evaluar una corrección —escalar a norma unitaria las entradas de los canales de contexto antes de que el banco de pozos de V_θ las lea— en un modelo con seis canales de contexto, frente a la línea base SO-CODE de cinco canales. El resultado es un "negative result" pre-registrado: la corrección mantiene vivos los pozos de la capa 1 y el modelo converge a una perplejidad de 5,95, pero el sexto canal no aporta mejora alguna sobre la línea base (6,00).

Es relevante ahora por su valor metodológico, no por su rendimiento: documenta de forma reproducible por qué un canal de contexto adicional puede degradar un modelo de este tipo (colapso de pozos de potencial) y compara dos mitigaciones con sus controles emparejados paso a paso. No está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin bloque de atención; potencial escalar V_θ con formulación lagrangiana, integración BAOAB y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 83.690.702 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluación a bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un "conservative language model" (ParFLM) que sustituye el bloque de atención por un potencial escalar V_θ con pozos anisotrópicos gaussianos y un banco de pozos conjunto. La dinámica se formula en mecánica lagrangiana y se integra con el esquema BAOAB; la geometría subyacente es riemanniana, con geodésicas definidas por la métrica de Jacobi. No hay bloque de atención ni arquitectura transformer convencional. El modelo tiene dos capas (d384-l2) y seis canales de contexto con enrutado por contenido.

El entrenamiento usa exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre `codeparrot/codeparrot-clean-train`, con un schedule WSD a lo largo de 16.250 pasos seguido de 3.000 pasos a la tasa de aprendizaje mínima. La corrección de la pantalla A consiste en escalar cada canal de contexto a norma unitaria antes de que el banco de pozos de V_θ lo lea, manteniendo V_θ a su tasa de aprendizaje completa. Esta corrección no añade parámetros: el modelo tiene exactamente los mismos 83.690.702 parámetros que la pantalla B. El experimento está pre-registrado (entrada `p-dw-screen-a-full`) y todas las variantes de la tabla parten del paso 0 con semilla 0 sobre los mismos lotes, lo que permite evaluaciones emparejadas paso a paso. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada experimentalmente a código Python.
- Modelado de lenguaje sobre código: el único punto de evaluación publicado es perplejidad en validación de CodeParrot clean (Python).
- Canales de contexto con enrutado por contenido (seis en esta variante).
- Diagnóstico de mecanismos internos: el modelo expone métricas de "pozos" (nearest-well ratio, ocupación del pozo más fuerte, coste de eliminación de acoplamiento) que permiten analizar la dinámica interna del potencial.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; solo inglés declarado.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas reproducible para estudiar modelos de lenguaje basados en energía y potenciales escalares, con evaluaciones emparejadas y pre-registradas que permiten comparar variantes sin ambigüedad estadística.
- Estudio de colapso de mecanismos ("dead wells"): permite reproducir el fallo en el que los pozos de potencial de la capa 1 se alejan de los estados y dejan de recibir gradiente, y evaluar mitigaciones como el escalado a norma unitaria o la reducción de la tasa de aprendizaje de V_θ.
- Ablación controlada de canales de contexto: con seis canales y controles de cinco canales bajo las mismas correcciones, se puede medir el coste o beneficio marginal de añadir un canal de contexto enrutado por contenido.
- Validación de pre-registro y metodología experimental: el modelo forma parte de un conjunto con predicciones registradas antes del entrenamiento (VA1, VA2, VA3) y resultados verificables, útil como ejemplo de práctica científica reproducible en ML.
- Docencia y divulgación técnica: ilustra con números concretos (5,95 frente a 8,55 sin corrección) cómo una decisión de normalización de entradas puede determinar la viabilidad de un mecanismo de aprendizaje.
- Análisis de geometría riemanniana aplicada a modelos de lenguaje: la implementación con métrica de Jacobi y geodésicas riemannianas puede reutilizarse para experimentos sobre dinámicas de optimización en variedades.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Canales de contexto | Corrección | Pozos capa 1 | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---|---|---:|---:|
| SO-CODE (línea base) | 5 | — | vivos | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | — | muertos | 8,55 | +42,6% |
| Pantalla B (fix 1) | 6 | tasa de aprendizaje de V_θ × 0,25 | vivos | 5,98 | −0,3% |
| Pantalla A (este modelo, fix 2) | 6 | entrada a norma unitaria en el banco de V_θ | vivos | 5,95 | −0,7% |
| SO-CODE-VTLR (control del fix 1) | 5 | tasa de aprendizaje de V_θ × 0,25 | vivos | 6,09 | +1,6% |
| SO-CODE-VTUN (control del fix 2) | 5 | entrada a norma unitaria en el banco de V_θ | vivos | 6,34 | +5,8% |
| GPT-2 emparejado (mismos tokens de código) | — | — | — | 4,96 | — |

Detalle del resultado de este modelo: perplejidad asentada de 5,9548 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5,96, 5,88 y 6,03); mejor valor de 5,85 en el paso 16.000. Evaluación a bloque 512 sobre los primeros 2M de tokens de los ficheros de validación de CodeParrot (split a nivel de fichero). Predicciones pre-registradas: VA1 (asentarse dentro de ±2% de SO-CODE) acertada con −0,7%; VA2 (capa 1 viva en el mejor checkpoint: nearest-well ratio 0,68, ocupación del pozo más fuerte 0,29, coste de eliminación +136%) acertada. Al final del entrenamiento, ningún token de la capa 1 y el 0,2% de los tokens de la capa 0 quedan más allá del umbral de la penalización de alcance.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 83,7 M de parámetros y repo de 0,3 GB, la inferencia en fp32 requiere del orden de 0,35 GB de pesos, y en fp16/bf16 aproximadamente 0,17 GB, más memoria para estados y buffers de la integración BAOAB.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada en memoria. No se documentan requisitos específicos de cómputo para el integrador BAOAB.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: la librería declarada es PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura no-transformer sin atención, el soporte en esos motores es improbable sin implementación propia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot valid) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (pantalla A) | 83.690.702 | no disponible | 5,95 | CC-BY-4.0 | Hugging Face (pytorch) |
| SO-CODE (línea base, 5 canales) | no disponible | no disponible | 6,00 | no disponible | Hugging Face |
| Pantalla B (fix 1, 6 canales) | 83.690.702 | no disponible | 5,98 | no disponible | Hugging Face |
| GPT-2 emparejado (mismos tokens) | no disponible | no disponible | 4,96 | no disponible | no disponible |

La comparativa relevante es interna al estudio: las tres variantes de 6 canales con corrección (pantallas A y B) quedan dentro del ±1% de la línea base de 5 canales, mientras que sin corrección el modelo degrada un 42,6%. El GPT-2 emparejado en los mismos tokens de código obtiene 4,96, es decir, mejor perplejidad que todas las variantes de este estudio.

## Limitaciones y advertencias

- Resultado negativo declarado: el sexto canal de contexto no aporta mejora; la ganancia de −0,7% frente a SO-CODE está dentro del ruido experimental y el propio autor la califica como "no more" que compensar el coste del canal.
- La corrección de norma unitaria no es un ajuste por defecto: en el control de cinco canales (SO-CODE-VTUN) empeora la perplejidad un 5,8% (6,34 frente a 6,00).
- El modelo no supera a un GPT-2 emparejado en tokens (4,96 frente a 5,95), por lo que no es competitivo como modelo de generación de código.
- Arquitectura experimental sin soporte en motores de inferencia estándar; no hay cuantizaciones publicadas ni formatos GGUF.
- Solo inglés declarado y entrenamiento exclusivamente sobre código Python de CodeParrot; el dominio fuera de código no está evaluado.
- Riesgo de alucinación no medido: no hay evaluaciones de generación, solo perplejidad.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es material de investigación sin garantías de calidad para producción.
- Métricas declaradas por el autor con `verified: false`.
- Sin datos de sesgos, seguridad ni comportamiento multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Línea base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Pantalla B (fix 1): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Control SO-CODE-VTLR: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Control SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Colección "dead wells": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota sobre pozos muertos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Pre-registro y pantallas: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Celdas de diagnóstico del notebook: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
