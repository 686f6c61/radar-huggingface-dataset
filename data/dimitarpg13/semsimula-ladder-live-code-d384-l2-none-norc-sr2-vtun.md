# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun` (abreviado SO-CODE-VTUN) es un modelo de lenguaje experimental de 76.572.109 parámetros desarrollado por el usuario dimitarpg13 dentro de la colección de investigación SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y mecánica lagrangiana, sin atención, con inferencia de memoria constante. Está entrenado exclusivamente sobre código Python del corpus CodeParrot clean.

El modelo pertenece a un estudio de ablación de mecanismos (denominado "ladder study") sobre canales de contexto adicionales. Concretamente, SO-CODE-VTUN es el control de uno de los dos intentos de corregir el fallo de "pozos muertos" (dead wells) detectado en la capa 2 de su banco de potenciales V_θ al añadir un sexto canal de contexto. Su resultado es negativo: la corrección aplicada (normalizar a norma unitaria la entrada al banco de pozos V_θ) cuesta un 5,8 % de perplejidad a un modelo sano, por lo que se concluye que es un parche de contingencia y no una configuración por defecto.

Es relevante ahora porque documenta de forma pre-registrada un resultado negativo reproducible en una arquitectura no-transformer, con presupuesto de tokens idéntico al de sus pares (315.392.000 tokens) y evaluaciones emparejadas paso a paso. No está pensado para uso en producción, sino como evidencia experimental en el estudio de arquitecturas alternativas a la atención.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (parFLM) con potencial gaussiano anisotrópico, dinámica lagrangiana y geometría riemanniana; no transformer y sin atención |
| Parámetros totales | 76.572.109 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (repo de 0,3 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un "conservative language model" de espacio de Fock (parFLM) que sustituye la atención por un potencial escalar V_θ con pozos gaussianos anisotrópicos sobre los que se integra una dinámica lagrangiana (etiquetas técnicas: cfc, BAOAB, fully-conservative, riemannian-geodesics, jacobi-metric). La inferencia opera con memoria constante, sin ventana de atención creciente. La variante VTUN introduce una normalización a norma unitaria de cada canal de contexto antes de que el banco de pozos V_θ lo lea; esta operación no añade parámetros, por lo que el recuento total coincide exactamente con el del modelo base SO-CODE.

El entrenamiento se realizó sobre 315.392.000 tokens de Python procedentes de `codeparrot/codeparrot-clean-train` (19.250 pasos × 32 × 512 tokens), con el calendario WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. La validación se hace sobre los primeros 2 millones de tokens de `codeparrot/codeparrot-clean-valid`, con partición a nivel de fichero. El modelo arranca desde el paso 0 con semilla 0 sobre los mismos lotes que los otros cinco modelos de la tabla comparativa, de modo que las evaluaciones están emparejadas paso a paso. La ejecución completa duró 6,1 horas en una sola sesión, con 0 activaciones del watchdog y una norma de gradiente mediana de 0,39 tras el paso 2.000 (máximo 1,09 en el calentamiento).

## Capacidades

- Generación de texto en inglés, orientada específicamente a código Python.
- Modelado de lenguaje autorregresivo con perplejidad de validación de 6,3418 en bloques de 512 tokens.
- Inferencia de memoria constante gracias a la ausencia de mecanismo de atención.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como punto de control reproducible para estudiar si los modelos conservativos basados en potencial escalar pueden igualar a transformers de tamaño similar en modelado de código, con presupuesto de tokens y lotes idénticos.
- Ablación de mecanismos en bancos de potenciales: permite reproducir el análisis de "pozos muertos" en la capa 2 del banco V_θ y verificar el coste del 5,8 % que introduce la normalización a norma unitaria de la entrada.
- Validación de protocolos pre-registrados: las predicciones VU1 a VU4 registradas antes de la ejecución (con sus aciertos y fallos documentados) sirven como caso de estudio metodológico en evaluación de hipótesis en aprendizaje profundo.
- Prototipado de inferencia de memoria constante: útil para explorar despliegues con huella de memoria fija en entornos con restricciones de VRAM, aunque sin garantías de calidad para producción.
- Estudio de la dinámica de entrenamiento: el registro de normas de gradiente, pérdidas y monitor de fuga SCAF permite analizar estabilidad en arquitecturas lagrangianas.
- Referencia negativa en comparativas: sirve para contrastar el efecto de cambios de escala de entrada en modelos conservativos frente a los controles con tasa de aprendizaje reducida (VTLR) y frente al modelo base de cinco canales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Canales de contexto | Modificación | Pozos capa 1 | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---|---|---:|---:|
| SO-CODE (base) | 5 | — | vivos | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | — | muertos | 8,55 | +42,6 % |
| screen B (fix 1) | 6 | LR de V_θ × 0,25 | vivos | 5,98 | −0,3 % |
| SO-CODE-VTLR (control del fix 1) | 5 | LR de V_θ × 0,25 | vivos | 6,09 | +1,6 % |
| screen A (fix 2) | 6 | entrada a norma unitaria en V_θ | vivos | 5,95 | −0,7 % |
| SO-CODE-VTUN (este modelo, control del fix 2) | 5 | entrada a norma unitaria en V_θ | vivos | 6,34 | +5,8 % |
| GPT-2 emparejado | — | — | — | 4,96 | — |

Métrica declarada para este modelo: perplejidad de validación de 6,3418 en bloque 512, media de las tres últimas evaluaciones de 500 pasos (pasos 18.000, 18.500 y 19.000: 6,23, 6,37 y 6,43; mejor valor 6,23 en el paso 18.000). El campo `verified` del model-index es `false`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 76,57 millones de parámetros, en precisión completa el peso rondaría los 0,3 GB, pero no se documenta el consumo real de memoria en ejecución.
- GPU recomendadas: no disponible. No se especifica hardware de entrenamiento ni de inferencia.
- Encaje en GPU de consumo: no confirmado; el tamaño del repositorio (0,3 GB) sugiere que los pesos caben en cualquier GPU de consumo actual, pero no hay datos de requisitos de ejecución.
- Opciones de despliegue: solo se indica `pytorch` como librería. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot clean) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SO-CODE-VTUN (este modelo) | 76.572.109 | no disponible | 6,34 | cc-by-4.0 | Hugging Face |
| SO-CODE (base, 5 canales) | 76.572.109 | no disponible | 6,00 | no disponible en la información | Hugging Face |
| SO-CODE-VTLR (control fix 1) | 76.572.109 | no disponible | 6,09 | no disponible en la información | Hugging Face |
| screen A (6 canales, VTUN) | no disponible | no disponible | 5,95 | no disponible en la información | Hugging Face |
| GPT-2 emparejado | no disponible | no disponible | 4,96 | no disponible en la información | no disponible |

No se dispone de comparativas con modelos de código de uso general (por ejemplo, CodeGen o StarCoder) en la información proporcionada.

## Limitaciones y advertencias

- Resultado negativo explícito: la normalización a norma unitaria de la entrada a V_θ degrada la perplejidad un 5,8 % respecto al modelo base, por lo que no debe adoptarse como configuración por defecto.
- El modelo está entrenado únicamente en Python (CodeParrot clean); su comportamiento en otros lenguajes de programación o en texto natural no está documentado.
- El contexto de evaluación es de 512 tokens; no se documenta capacidad para secuencias más largas.
- La perplejidad declarada (6,3418) es peor que la del GPT-2 emparejado (4,96) con el mismo presupuesto de tokens, lo que indica una brecha de calidad frente a arquitecturas transformer.
- Las métricas del model-index están marcadas como no verificadas (`verified: false`).
- Tres de las cuatro predicciones pre-registradas (VU1, VU2 y VU3) fallaron; solo VU4 acertó. Esto debe tenerse en cuenta al interpretar el comportamiento del mecanismo de pozos.
- Es un artefacto de investigación con 389 descargas y 0 likes; no hay evidencia de uso en producción ni de validación independiente.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se documentan garantías, soporte ni evaluaciones de seguridad.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- No se documenta soporte de cuantización, lo que limita las opciones de despliegue eficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Modelo base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Screen A (fix 2 con sexto canal): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Screen B (fix 1 con sexto canal): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Control VTLR (fix 1): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Colección "Semantic Simulation Gen 3: Dead Wells in the V Bank": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota sobre pozos muertos en el banco V_θ: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Nota de pre-registro Code Dead Wells and Screens: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Celdas de diagnóstico del ladder: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
