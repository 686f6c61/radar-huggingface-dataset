# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia "Semantic Simulation" (generación 3) de modelos conservativos basados en energía. No es un transformer: carece de bloque de atención y se formula como un sistema dinámico lagrangiano con un potencial escalar, integrado mediante un esquema BAOAB (dinámica de Langevin) y geometría riemanniana con métrica de Jacobi. La variante concreta incorpora dos "pozos de modo Poisson" (PM2) y un mecanismo de registros de modo PMX16, con dimensión de modelo de 384 y 2 capas.

El modelo se entrenó sobre OpenWebText con un presupuesto exacto de 532,5 millones de tokens (32.500 pasos × 32 × 512), alineado con el resto de la escalera experimental Gen 3. Su propósito no es la producción, sino la ablación de mecanismos: forma parte de un estudio pre-registrado que compara dinámica de segundo orden frente a primer orden con todo lo demás idéntico. En ese contexto, el modelo alcanza una perplejidad de validación de 54,71 en bloques de 512 tokens, frente a 53,81 de su gemelo de primer orden, lo que sugiere que la dinámica de segundo orden no aporta ventaja en esta configuración.

Su relevancia es metodológica: ofrece un punto de datos reproducible y emparejado por paso para evaluar si la inercia y la velocidad en modelos conservativos mejoran el modelado del lenguaje, y demuestra que dos pozos de modo Poisson capturan la mayor parte del beneficio observado con dieciséis o sesenta y cuatro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo basado en potencial escalar con dinamica lagrangiana de segundo orden, integracion BAOAB y metricas riemannianas (metrica de Jacobi) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | pesos PyTorch (libreria pytorch); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atención por un núcleo conservativo: un potencial escalar `V_θ` del que se derivan las fuerzas, con los pozos de modo Poisson y los modos rígidos de `V_θ` integrados exactamente como un muelle amortiguado. La variante es de segundo orden, de modo que la velocidad se transmite de capa a capa, y emplea registros de modo PMX16 junto con dos pozos de modo Poisson (PM2). La integración sigue el esquema BAOAB, propio de la dinámica de Langevin, y el formalismo geométrico se apoya en geodésicas riemannianas con métrica de Jacobi.

El entrenamiento usó exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), con el mismo calendario y presupuesto que el resto de la escalera Gen 3, partiendo del paso 0 con semilla 0. El estudio está pre-registrado y los pares se entrenan con los mismos lotes de entrenamiento y evaluación, de modo que las diferencias se miden emparejadas (las evaluaciones paso a paso correlacionan a 0,999). No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto en inglés mediante modelado autorregresivo de siguiente token.
- Modelado de lenguaje a nivel de token con perplejidad medida sobre OpenWebText.
- Participación en experimentos de ablación de mecanismos (pozos de modo Poisson, orden de la dinámica, registros PMX).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe no documentada: el modelo declara únicamente inglés.

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo sirve como punto de comparación controlado para estudiar si la dinámica de segundo orden aporta ventaja frente a la de primer orden en modelos conservativos, gracias a que su gemelo de primer orden comparte presupuesto, semilla y lotes.
- Ablación de mecanismos de potencial: permite aislar el efecto de reducir los pozos de modo Poisson de 64 a 2 o a 0, con resultados emparejados por paso y perplejidades directamente comparables.
- Reproducción de estudios pre-registrados: al estar el protocolo pre-registrado y el presupuesto de tokens fijado, es adecuado para replicar resultados y verificar afirmaciones sobre geometría riemanniana en modelos de lenguaje.
- Evaluación de integradores físicos: el uso de BAOAB y de métricas de Jacobi lo hace útil para probar la estabilidad y el coste de integradores de Langevin aplicados a redes neuronales.
- Docencia y divulgación: sirve como ejemplo concreto de modelo de lenguaje formulado como sistema físico conservativo, sin atención, para explicar energía, potencial y dinámica en el contexto de IA.
- Generación de texto exploratoria en inglés: puede usarse para muestrear texto y observar cualitativamente el comportamiento de un modelo de 384 dimensiones entrenado con 532,5 millones de tokens, aunque sin garantías de calidad para producción.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplejidad (bloque 512, estabilizada) | OpenWebText | validation | 54,71 |

La perplejidad de 54,71 es la media de las tres últimas evaluaciones cada 500 pasos en bloque 512 (54,64; 54,87; 54,61); el mejor valor registrado es 52,77 en el paso 31.000. En la comparativa del propio estudio, su gemelo de primer orden `FO-b-PM2-PMX16` obtiene 53,81 (−1,6 % frente a este modelo, −1,63 % emparejado por paso). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,3 GB, lo que sugiere que el modelo cabe holgadamente en GPU de consumo, pero no se documenta el número de parámetros ni el pico de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño del repositorio, pero no confirmada en la información disponible.
- Opciones de despliegue: no disponible; la librería declarada es PyTorch y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Orden | Pozos de modo Poisson | Perplejidad (OpenWebText, bloque 512) | Licencia |
|---|---|---:|---:|---|
| `semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2` (este) | Segundo | 2 | 54,71 | CC BY 4.0 |
| `FO-b-PM2-PMX16` | Primero | 2 | 53,81 | CC BY 4.0 |
| `PMX-K16` | Segundo | 16 | 54,24 | CC BY 4.0 |
| `PMX` | Segundo | 64 | 54,63 | CC BY 4.0 |
| `SR2` (sin pozos) | Segundo | 0 | 58,32 | CC BY 4.0 |

Todos los modelos comparados pertenecen a la misma escalera experimental Gen 3 del mismo autor, con idéntico presupuesto de 532,5 millones de tokens sobre OpenWebText. No se dispone de comparación con modelos transformer de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas de usuario final.
- Solo inglés: no hay soporte multilingüe documentado.
- Perplejidad elevada (54,71) para los estándares actuales, coherente con un modelo pequeño y un presupuesto de entrenamiento limitado.
- Riesgo de alucinación no evaluado; no se han publicado métricas de fidelidad, sesgo ni seguridad.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero el modelo no incluye garantías ni documentación de seguridad.
- Longitud de contexto no especificada; las evaluaciones se realizan en bloques de 512 tokens, por lo que el comportamiento en contextos más largos es desconocido.
- Sin soporte documentado de tool calling, agentes ni instrucciones; no debe asumirse comportamiento de chat.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el `model-index`.
- La propia model card concluye que su gemelo de primer orden rinde mejor, por lo que este modelo no es la mejor opción ni siquiera dentro de su familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante con 64 pozos (PMX): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Variante con 16 pozos (PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante sin pozos (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del estudio (repositorio): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
