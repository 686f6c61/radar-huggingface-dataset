# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia "Semantic Simulation" (Gen 3). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana y potenciales escalares, sin mecanismo de atención, con inferencia de memoria constante. El modelo tiene 384 dimensiones de modelo y 2 capas, y se entrenó desde cero sobre OpenWebText con un presupuesto exacto de 532,48 millones de tokens.

Su relevancia es metodológica más que de producto: forma parte de un estudio escalonado ("ladder study") pre-registrado que compara dinámicas de segundo orden (con velocidad e inercia) frente a dinámicas de primer orden bajo condiciones idénticas de datos, semilla y lotes de evaluación. Este ejemplar concreto incorpora 2 "pozos de modo de Poisson" (PM2) con PMX16 y alcanza una perplejidad de validación de 54,71 en bloques de 512 tokens, frente a 58,32 sin pozos y 54,24 con dieciséis pozos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo con potencial escalar, dinámica de segundo orden (BAOAB / CFC), geometría riemanniana (métrica de Jacobi) y registros de modo de Poisson |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch`), repositorio de 0,3 GB |

## Arquitectura y entrenamiento

El modelo sustituye el bloque transformer por un núcleo conservativo derivado de mecánica lagrangiana: un potencial escalar aprendido \(V_\theta\) define la dinámica, y la integración se realiza con un esquema BAOAB (dinámica de Langevin) y formulación CFC, con gradientes "vivos" durante el entrenamiento. La variante PM2-PMX16 añade 2 pozos de modo de Poisson que se integran exactamente junto con los modos rígidos de \(V_\theta\) como un muelle amortiguado único, transmitiendo la velocidad de capa en capa (de ahí "segundo orden"). La geometría riemanniana con métrica de Jacobi y geodésicas riemannianas aparece en el etiquetado del autor como parte del marco. El resultado práctico es un modelo sin atención con memoria constante en inferencia.

El entrenamiento usó exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), con el mismo presupuesto y calendario que el resto de la escalera Gen 3, desde el paso 0 y semilla 0, de modo que las comparaciones con su gemelo de primer orden son emparejadas (correlación de 0,999 entre cambios de evaluación paso a paso). El estudio está pre-registrado en el repositorio `semsimula-paper` del autor. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a investigación y evaluación de perplejidad.
- Modelado de lenguaje a nivel de token sobre corpus de texto web (OpenWebText).
- Inferencia con memoria constante, al no emplear atención sobre la secuencia.
- Integración de dinámica de segundo orden con pozos de modo de Poisson (2 pozos en esta variante).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para medir si la dinámica de segundo orden aporta ventajas frente a la de primer orden en igualdad de datos y semilla.
- Estudios de ablación de mecanismos: la serie permite aislar el efecto del número de pozos de modo de Poisson (0, 2, 16, 64) sobre la perplejidad, con presupuesto de tokens fijo.
- Evaluación de modelos energy-based y physics-informed: útil para reproducir y auditar resultados de perplejidad en OpenWebText con bloques de 512 tokens.
- Prototipado de inferencia de memoria constante: escenarios donde el coste de memoria no debe crecer con la longitud de la secuencia, aunque el modelo no está validado para producción.
- Docencia y divulgación técnica: ejemplo reproducible de modelo de lenguaje no transformer con mecánica lagrangiana, licencia CC-BY-4.0 y pesos públicos.
- Línea base en benchmarks de perplejidad: referencia numérica (54,71 asentado; mejor 52,77 en el paso 31.000) para comparar futuras variantes de la familia.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad en bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos) | 54,71 |

Comparaciones declaradas por el autor dentro de la serie (perplejidad de validación, bloque 512, OpenWebText, 532,5M tokens):

| Variante | Segundo orden | Primer orden (gemelo) | Diferencia |
|---|---:|---:|---:|
| Sin pozos (SR2) | 58,32 | 61,16 | +4,9% |
| 64 pozos (PMX) | 54,63 | 54,02 | −1,1% |
| 16 pozos (PMX-K16) | 54,24 | 53,73 | −0,9% |
| 2 pozos (PM2-PMX16, este modelo) | 54,71 | 53,81 | −1,6% |

El autor indica que el gemelo de primer orden de este modelo va por delante (−1,6%; −1,63% emparejado por paso). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,3 GB en pesos PyTorch, lo que sugiere que la inferencia cabe holgadamente en GPU de consumo, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. Por tamaño del repositorio, cualquier GPU con al menos unos pocos GB de VRAM debería poder cargarlo.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio; no confirmado por el autor.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (PM2-PMX16, SR2) | no disponible | no disponible | 54,71 | CC-BY-4.0 | Segundo orden, 2 pozos |
| FO-b-PM2-PMX16 (gemelo) | no disponible | no disponible | 53,81 | CC-BY-4.0 | Primer orden, mismo presupuesto |
| PMX-K16 (SR2) | no disponible | no disponible | 54,24 | CC-BY-4.0 | Segundo orden, 16 pozos |
| PMX (SR2) | no disponible | no disponible | 54,63 | CC-BY-4.0 | Segundo orden, 64 pozos |
| SR2 sin pozos | no disponible | no disponible | 58,32 | CC-BY-4.0 | Segundo orden, sin pozos |

No se dispone de comparación con modelos transformer de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado por instrucciones ni alineado; no debe usarse como asistente en producción.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Perplejidad de validación de 54,71, muy por encima de lo que ofrecen modelos transformer modernos de tamaño comparable; no es competitivo como generador de texto general.
- Riesgo de alucinación y de texto incoherente: no hay datos de evaluación cualitativa ni de seguridad.
- El propio autor concluye que su gemelo de primer orden rinde mejor (−1,6%), por lo que la dinámica de segundo orden no está justificada en esta configuración.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación sin garantías, su uso en producción es desaconsejado.
- No se documentan tipos de cuantización ni formatos GGUF, lo que limita el despliegue en herramientas estándar.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante PMX (64 pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Variante PMX-K16 (16 pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante SR2 sin pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (OpenWebText ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper y notas de pre-registro: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_lad
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
