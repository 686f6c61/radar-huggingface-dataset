# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia "Semantic Simulation" (Gen 3) y entrenado sobre OpenWebText. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar con mecánica lagrangiana y dinámica de segundo orden, sin mecanismo de atención, lo que le permite una inferencia con memoria constante. La variante concreta combina 16 "pozos" de modo Poisson (PMX-K16) con integración de segundo orden y un presupuesto de entrenamiento de 532,48 millones de tokens.

El modelo forma parte de un estudio pre-registrado ("ladder study") que compara pares de modelos de primer y segundo orden entrenados con exactamente los mismos lotes, para aislar el efecto de la dinámica de segundo orden. Su relevancia es fundamentalmente científica: explora si el núcleo conservativo de un modelo de lenguaje necesita velocidad e inercia o si una dinámica de primer orden rinde igual. En este caso, el gemelo de primer orden (`FO-b-PMX-K16`) obtiene una perplejidad de 53,73 frente a 54,24 de este modelo, es decir, una mejora del 0,9 %.

Con 16 pozos Poisson alcanza prácticamente la misma perplejidad (54,24) que la variante con 64 pozos (54,63), lo que sugiere que el número de pozos no es el factor limitante en este régimen. El repositorio ocupa 0,3 GB y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención, basado en potencial escalar lagrangiano con dinámica de segundo orden (integración BAOAB, métrica de Jacobi, geometría riemanniana) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch`, librería declarada); formato de archivo concreto no disponible |

## Arquitectura y entrenamiento

El modelo sustituye el bloque transformer estándar por un núcleo conservativo derivado de un potencial escalar `V_θ`. En esta variante de segundo orden, los pozos de modo Poisson y los modos rígidos de `V_θ` se integran exactamente como un muelle amortiguado, y la velocidad se propaga de capa a capa. La integración utiliza el esquema BAOAB (dinámica molecular), con una métrica de Jacobi que define una geometría riemanniana sobre el espacio de estados; las etiquetas del repositorio mencionan geodesias riemannianas, potencial gaussiano anisotrópico, espacio de Fock y "parflm" como componentes del diseño. Al prescindir de atención, la inferencia opera con memoria constante respecto a la longitud de secuencia.

El entrenamiento se realizó sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), siguiendo el calendario de la escalera Gen 3 y partiendo del paso 0 con semilla 0, idéntico a su gemelo de primer orden. Ambos modelos ven los mismos lotes de entrenamiento y evaluación, de modo que la comparación es emparejada (las variaciones de evaluación paso a paso correlacionan a 0,999). La perplejidad de validación asentada es 54,24 (media de las tres últimas evaluaciones cada 500 pasos: 54,17, 54,37 y 54,17), con un mejor valor de 52,28 en el paso 31.000. El estudio está pre-registrado en el repositorio `semsimula-paper`.

## Capacidades

- Generación de texto en inglés mediante un pipeline `text-generation`.
- Modelado de lenguaje autorregresivo evaluado por perplejidad sobre OpenWebText.
- Inferencia con memoria constante gracias a la ausencia de atención.
- Integración de dinámica de segundo orden con propagación de velocidad entre capas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado frente a su gemelo de primer orden para estudiar el papel de la inercia en modelos de lenguaje conservativos.
- Estudio de ablación de mecanismos: al variar el número de pozos Poisson (2, 16, 64) con el mismo presupuesto de tokens, permite aislar el efecto de cada componente del potencial.
- Experimentos de eficiencia de memoria: su inferencia con memoria constante lo hace adecuado para probar generación de secuencias largas en entornos con VRAM limitada, aunque la calidad no está optimizada para producción.
- Reproducción de resultados pre-registrados: el entrenamiento determinista con semilla 0 y presupuesto fijo facilita replicar el experimento y verificar la perplejidad declarada.
- Docencia y divulgación: ilustra cómo se aplican conceptos de mecánica lagrangiana, integradores BAOAB y geometría riemanniana al modelado de lenguaje.
- Base para investigación en modelos basados en energía: el potencial escalar `V_θ` puede reutilizarse como componente en estudios de energía libre o muestreo tipo Langevin.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Orden | Pozos Poisson | Perplejidad (OpenWebText, bloque 512) |
|---|---|---:|---:|
| Este modelo (PMX-K16, SR2) | Segundo | 16 | 54,24 (asentada); mejor 52,28 en paso 31.000 |
| FO-b-PMX-K16 (gemelo) | Primero | 16 | 53,73 |
| PMX (SR2) | Segundo | 64 | 54,63 |
| FO-b-PMX | Primero | 64 | 54,02 |
| PM2-PMX16 (SR2) | Segundo | 2 | 54,71 |
| FO-b-PM2-PMX16 | Primero | 2 | 53,81 |
| SR2 (sin pozos) | Segundo | 0 | 58,32 |
| FO-b-OWT (sin pozos) | Primero | 0 | 61,16 |

La comparación emparejada indica que el gemelo de primer orden supera a este modelo en un 0,9 % (53,73 frente a 54,24), con una precisión de medición de aproximadamente 0,1 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB, lo que sugiere que el modelo cabe holgadamente en GPU de consumo, pero no se especifica el número de parámetros ni la VRAM exacta.
- GPU recomendadas: no disponible.
- GPU de consumo: probablemente compatible con cualquier GPU con al menos unos pocos GB de VRAM, dado el tamaño del repositorio; no confirmado por el autor.
- Opciones de despliegue: no disponible; la librería declarada es PyTorch, sin integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (PMX-K16, SR2) | no disponible | no disponible | 54,24 | CC-BY-4.0 | Hugging Face |
| FO-b-PMX-K16 | no disponible | no disponible | 53,73 | no disponible | Hugging Face |
| PMX (64 pozos, SR2) | no disponible | no disponible | 54,63 | no disponible | Hugging Face |
| SR2 (sin pozos) | no disponible | no disponible | 58,32 | no disponible | Hugging Face |

Todas las alternativas pertenecen a la misma familia de estudio del autor, por lo que la comparación es interna al proyecto. No se dispone de comparación con modelos transformer de referencia en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados; el entrenamiento con OpenWebText hereda los sesgos del corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para aplicaciones reales.
- Perplejidad superior a la de su gemelo de primer orden, lo que cuestiona la ventaja de la dinámica de segundo orden en este régimen.
- Longitud de contexto no especificada; las evaluaciones se realizan con bloques de 512 tokens.
- Sin soporte documentado de cuantización, tool calling ni despliegue en servidores de inferencia estándar.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Gemelo de primer orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Variante con 64 pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Variante con 2 pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
