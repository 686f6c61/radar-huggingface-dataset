# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2` es un modelo de lenguaje de investigación desarrollado por `dimitarpg13` dentro del programa Semantic Simulation (SemSimula), una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana en lugar de la atención estándar de los transformers. El modelo pertenece a la generación 3 de la escalera experimental (ladder study) sobre OpenWebText y forma parte de un estudio pre-registrado que compara dinámica de segundo orden (con velocidad e inercia) frente a dinámica de primer orden, manteniendo constante todo lo demás.

La configuración concreta de esta ficha es la variante PM2-PMX16: incorpora 2 pozos de modo Poisson (Poisson-mode wells) en lugar de 64, con dinámica de segundo orden en la que los pozos y los modos rígidos de V_θ se integran exactamente como un resorte amortiguado y la velocidad se transmite de capa a capa. El modelo se entrenó sobre exactamente 532,48 millones de tokens de OpenWebText (32.500 pasos × 32 × 512), con semilla 0 y el mismo presupuesto y calendario que su gemelo de primer orden.

Su relevancia es fundamentalmente metodológica: es una ablación controlada que mide si la dinámica de segundo orden aporta ventajas frente a la de primer orden en un núcleo conservativo, y si unos pocos pozos (2) capturan la mayor parte del beneficio que aportan 64. El resultado declarado por el autor es que el gemelo de primer orden va por delante (53,81 frente a 54,71, un −1,6 % de perplejidad), y que 2 pozos ya capturan casi todo lo que aportan los pozos en segundo orden (54,71 frente a 58,32 sin pozos y 54,24 con dieciséis).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención (attention-free); modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana, con pozos de modo Poisson (PM2), integración tipo resorte amortiguado (CFC/BAOAB), geometría riemanniana y geodésicas de Jacobi; memoria constante en inferencia |
| Parametros totales | No disponible (la etiqueta `d384` sugiere dimensión de modelo 384 y `l2` dos capas, pero el recuento exacto de parámetros no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los experimentos se evalúan con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); tamaño del repositorio 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un LM conservativo de segundo orden y sin atención. En lugar de la autoatención de un transformer, utiliza un potencial escalar V_θ y dinámica lagrangiana: los pozos de modo Poisson (2 en esta variante) y los modos rígidos de V_θ se integran exactamente como un resorte amortiguado, y la velocidad se pasa de una capa a la siguiente. La etiqueta `l2` indica dos capas y `d384` una dimensión de 384. El diseño incluye geometría riemanniana con geodésicas de Jacobi, un potencial gaussiano anisotrópico y un integrador BAOAB/CFC, con la propiedad declarada de memoria constante en inferencia (frente al coste cuadrático de la atención).

El entrenamiento se realizó sobre OpenWebText (dataset `Skylion007/openwebtext`) con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), semilla 0, y el mismo calendario que su gemelo de primer orden y que el par K=16. Los runs ven los mismos lotes de entrenamiento y evaluación, de modo que las diferencias se miden emparejadas (las variaciones de evaluación paso a paso correlacionan a 0,999). El estudio está pre-registrado en el repositorio `semsimula-paper` (nota `First_vs_Second_Order_Series.md`). No se declara uso de RLHF ni DPO; el objetivo de entrenamiento es de modelado de lenguaje (perplejidad).

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo medido por perplejidad sobre OpenWebText.
- Inferencia con memoria constante gracias al diseño sin atención.
- Integración de dinámica de segundo orden con transmisión de velocidad entre capas.
- Uso como sujeto de ablación controlada (mecanismo de pozos Poisson, orden de dinámica, presupuesto de tokens emparejado).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve para reproducir y auditar la comparación de primer frente a segundo orden con presupuesto de tokens emparejado, ya que comparte lotes y calendario con su gemelo.
- Estudio de ablación de mecanismos: permite medir el efecto de reducir los pozos de modo Poisson de 64 a 2 (54,63 → 54,71 de perplejidad) manteniendo el resto de la configuración.
- Validación de modelos conservativos basados en energía: útil para investigadores que quieran comprobar empíricamente si la dinámica lagrangiana de segundo orden aporta ventajas frente a la de primer orden en un núcleo conservativo.
- Benchmark de eficiencia de memoria: al ser attention-free con memoria constante, puede emplearse para medir latencia y huella de memoria en inferencia frente a transformers de tamaño comparable.
- Reproducción de estudios pre-registrados: el repositorio y las notas permiten replicar el protocolo (semilla 0, 532,48 M tokens, evaluación a bloque 512) y verificar los resultados declarados.
- Docencia y divulgación técnica: como ejemplo didáctico de modelo de lenguaje no transformer con formulación física (potencial escalar, geodésicas, integrador BAOAB).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en la model card:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad (bloque 512, asentada: media de las tres últimas evaluaciones de 500 pasos) | 54,71 |

Detalle adicional declarado: las tres últimas evaluaciones fueron 54,64, 54,87 y 54,61; el mejor valor fue 52,77 en el paso 31.000. Comparación emparejada con su gemelo de primer orden (FO-b-PM2-PMX16): 53,81 frente a 54,71 (−1,6 %; −1,63 % emparejado por paso). En la misma escalera, sin pozos la perplejidad es 58,32 y con dieciséis pozos 54,24.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, lo que sugiere que los pesos en precisión de entrenamiento caben holgadamente en GPU de consumo.
- GPU recomendadas: no disponible; por tamaño (0,3 GB de repo) es previsible que quepa en GPU de consumo (por ejemplo, RTX 4090), pero el autor no lo declara.
- Cabe en GPU de consumo: probable por el tamaño del repositorio, aunque no confirmado en la información disponible.
- Opciones de despliegue: no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería indicada es `pytorch`, por lo que el despliegue sería mediante código PyTorch propio.
- Latencia y throughput estimados: no disponibles; la arquitectura declara memoria constante en inferencia, pero no se publican cifras.

## Comparativa con modelos similares

La comparación más directa es con los pares de la propia escalera SemSimula (mismo presupuesto de 532,48 M tokens y misma evaluación):

| Modelo | Orden | Pozos Poisson | Perplejidad (OWT, bloque 512) | Licencia |
|---|---|---:|---:|---|
| Este modelo (PM2-PMX16, SR2) | Segundo | 2 | 54,71 | CC-BY-4.0 |
| FO-b-PM2-PMX16 | Primero | 2 | 53,81 | CC-BY-4.0 |
| PMX-K16 (SR2) | Segundo | 16 | 54,24 | CC-BY-4.0 |
| PMX (SR2) | Segundo | 64 | 54,63 | CC-BY-4.0 |
| SR2 sin pozos | Segundo | 0 | 58,32 | CC-BY-4.0 |

Frente a modelos de propósito general de tamaño comparable (por ejemplo, GPT-2 small o Pythia de gama baja), no hay datos de comparación en la información disponible; el modelo es de investigación y no se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está pensado para uso en producción ni para tareas de usuario final.
- Solo inglés; no se declara soporte multilingüe.
- Perplejidad relativamente alta (54,71 en OpenWebText): el rendimiento es inferior al de su gemelo de primer orden y al de transformers convencionales de tamaño similar.
- Riesgo de alucinación no evaluado; no hay benchmarks de fidelidad ni de razonamiento.
- No se declara soporte de tool calling, agentes ni contexto largo; la evaluación se limita a bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está validado para ello.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- No se documentan sesgos conocidos ni composición del dataset más allá de OpenWebText.
- La arquitectura no estándar (sin atención, con integrador físico) implica que las herramientas habituales de despliegue (vLLM, llama.cpp) probablemente no lo soporten sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante con 64 pozos (PMX): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Variante con 16 pozos (PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Base sin pozos (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper y notas pre-registradas: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
