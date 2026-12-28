# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2` (denominado PM2-PMX16 o PM2-CODE en la model card) es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face dimitarpg13 dentro de la colección Semantic Simulation (generación 3). No es un transformer: pertenece a la familia de modelos de lenguaje conservativos ("conservative language model") basados en mecánica lagrangiana y potenciales escalares, con dinámica de segundo orden y dos "pozos" en modo Poisson (Poisson-mode registers). El modelo está entrenado exclusivamente sobre código Python de CodeParrot y se enmarca en un estudio de ablación ("ladder study") pre-registrado que compara pares de modelos de primer y segundo orden con presupuesto de tokens idéntico.

El problema que aborda es de investigación básica: determinar si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado de la misma forma obtiene resultados equivalentes. Este ejemplar concreto responde a esa pregunta en el dominio de código: los pozos de modo Poisson mejoran la perplejidad un 4,7 % respecto a la variante sin pozos (5,71 frente a 6,00) y, con ellos, el gemelo de primer orden pasa a liderar (5,62, un 1,6 % mejor). Tiene 315,4 millones de tokens de entrenamiento, 38 evaluaciones emparejadas y una ventana de bloques de 512 tokens; la dimensión declarada en el nombre es d = 384 y la profundidad L = 2.

Es relevante ahora porque documenta de forma pre-registrada los límites de una arquitectura alternativa sin bloques de atención, con resultados negativos explícitos frente a un GPT-2 emparejado (15,1 % peor en perplejidad), lo que lo convierte en material útil para quienes investigan arquitecturas no-transformer y mecanismos de energía. El repositorio ocupa 0,3 GB y acumula 780 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo de lenguaje conservativo (parflm) con potencial escalar, mecánica lagrangiana, geometría riemanniana (métrica de Jacobi) y dinámica de segundo orden; sin bloque de atención |
| Parametros totales | No disponible (la model card no declara el recuento; d = 384, L = 2 y 2 registros de modo Poisson PMX16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (tamaño de bloque usado en entrenamiento y evaluación); no se declara una ventana mayor |
| Tipos de cuantizacion | No disponible (pesos PyTorch sin cuantizaciones publicadas) |
| Idiomas soportados | Inglés (código Python; etiqueta `en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repositorio de 0,3 GB en la librería `pytorch`); no se declara GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo sigue la línea "semsimula": un núcleo conservativo donde la generación se interpreta como una dinámica gobernada por un potencial escalar, con dinámica de segundo orden (presencia de velocidad e inercia), integración mediante BAOAB (esquema tipo Langevin) y potencial gaussiano anisotrópico. Los "pozos" PM2 son registros en modo Poisson que actúan como atractores adicionales; el sufijo `pmx16` indica la configuración de esos registros, y `l2` la profundidad. No hay bloques de atención en ninguna capa. Las etiquetas del repositorio declaran explícitamente `fully-conservative`, `non-transformer` y `no-attention-block`, así como un componente de espacio de Fock (fock-space).

El entrenamiento usa exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una sola sesión sobre `codeparrot/codeparrot-clean-train`, con el calendario WSD ("warmup-stable-decay") de la escalera de modelos durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo. Los cuatro modelos de código de la serie parten del paso 0 con semilla 0 y los mismos lotes, de modo que sus evaluaciones están emparejadas paso a paso (correlación de 0,987 entre los cambios de este par). La evaluación se hace sobre los primeros 2 millones de tokens de la partición de validación de CodeParrot, con partición a nivel de fichero. El estudio está pre-registrado en el fichero `Code_Set_First_vs_Second_Order.md` del repositorio `semsimula-paper`; la predicción CODE3 (el gemelo de primer orden dentro de ±2 % del segundo, emparejado por paso) se declaró antes de entrenar y se cumplió (−1,6 %).

## Capacidades

- Generación de texto autorregresiva en bloques de hasta 512 tokens.
- Modelado de lenguaje sobre código Python (perplejidad de validación como métrica principal).
- Representación de dinámica física de segundo orden (velocidad e inercia) sobre un potencial escalar aprendido, con integración BAOAB.
- Uso de dos registros de modo Poisson como pozos atractores que mejoran el ajuste al corpus de código.
- Capacidad experimental doble en el colectivo: existe un gemelo de primer orden (`FO-b-PM2-CODE`) entrenado con los mismos datos y lotes para comparación emparejada.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, modo "thinking" ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: replica la ablación primer orden frente a segundo orden con código Python y el mismo presupuesto de tokens (315,4 M), permitiendo comparar curvas de perplejidad emparejadas paso a paso sin sesgo de calendario de entrenamiento.
- Estudios de modelos de energía e informáticos de física: sirve como referencia reproducible de una arquitectura conservativa con potencial gaussiano anisotrópico y métrica de Jacobi, útil para reproducir o contrastar hipótesis sobre integración BAOAB y pozos de modo Poisson.
- Evaluación de perplejidad sobre código: con la partición de validación de CodeParrot (2 M de tokens, partición a nivel de fichero) se puede medir la perplejidad en bloques de 512 como métrica extrema y comparar contra el gemelo de primer orden o el GPT-2 emparejado.
- Docencia e investigación metodológica: el pre-registro y la declaración explícita de resultados negativos (15,1 % peor que GPT-2 emparejado) lo convierten en ejemplo de estudio pre-registrado con resultados negativos publicados en el Hub.
- Referencia de componentes: los pozos PM2 (registros en modo Poisson, pmx16) pueden estudiarse aisladamente para entender por qué reducen la perplejidad un 4,7 % en segundo orden y cerca de tres veces más en primer orden (0,153 nats frente a 0,049 en log-ratio).
- Base para extensiones de dominios: la misma receta (d = 384, L = 2, 315,4 M de tokens, sin pozos o con PM2) existe para OpenWebText y TinyStories, lo que permite transferir hallazgos de código a lenguaje natural dentro de la escalera.

## Benchmarks y rendimiento

Datos declarados por el autor (estado `verified: false` en el model-index). Todos los valores son perplejidad de validación a bloque de 512 en CodeParrot clean (Python), salvo donde se indica.

| Modelo | Corpus y tokens | Orden | Pozos | Perplejidad |
|---|---|---|---|---|
| PM2-PMX16 (este modelo) | Python, 315,4 M | Segundo | 2 PM | **5,71** (asentado; mejor 5,60 en paso 18.000) |
| FO-b-PM2-CODE | Python, 315,4 M | Primero | 2 PM | 5,62 (−1,6 % frente a este) |
| SO-CODE | Python, 315,4 M | Segundo | Ninguno | 6,00 (+4,7 % peor) |
| FO-b-CODE | Python, 315,4 M | Primero | Ninguno | 6,55 (+9,2 % peor) |
| GPT-2 emparejado (d = 384, L = 8) | Python, mismos tokens y calendario | Transformer | No aplica | 4,96 (+15,1 % mejor que este modelo) |

Otras referencias de la tabla publicada en la model card: OpenWebText sin pozos SR2 58,32 frente a FO-b-OWT 61,16 (+4,9 %); OpenWebText con PM2 PMX16 54,71 frente a FO-b 53,81 (−1,6 %); TinyStories sin pozos SO-TS 5,16 frente a FO-b-TS 5,28 (+2,3 %); TinyStories con PM2 4,99 frente a FO-b 4,96 (−0,5 %).

El valor asentado de 5,71 es la media de las evaluaciones en los pasos 18.000 (5,60), 18.500 (5,73) y 19.000 (5,80).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con repositorio de 0,3 GB en pesos PyTorch de precisión completa o media, la inferencia en fp32 rondaría los 0,6 GB de pesos y en fp16/bf16 unos 0,3 GB, más activaciones y estados de la dinámica; el recuento exacto de parámetros no está publicado.
- GPU recomendadas: no disponible. No se publican configuraciones de referencia (A100, H100, RTX 4090) ni mediciones de latencia.
- GPU de consumo: por el tamaño del repositorio (0,3 GB), cualquier GPU de consumo con al menos 2 GB de VRAM podría cargar los pesos; no hay confirmación del autor ni curva de rendimiento.
- Opciones de despliegue: el repositorio declara `library_name: pytorch` y pipeline `text-generation`. No se publican versiones GGUF; los motores estándar (vLLM, TGI, llama.cpp, Ollama) no soportan esta arquitectura no-transformer, por lo que el despliegue requiere el código de inferencia del estudio Semantic Simulation.
- Latencia y throughput: no disponibles. La dinámica de segundo orden con integración BAOAB implica múltiples evaluaciones del potencial por paso de generación, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Familia | Parámetros | Contexto | Perplejidad (Python, 512) | Orden | Licencia |
|---|---|---|---|---|---|---|
| PM2-PMX16 (este modelo) | Conservativo no-transformer, con 2 pozos | No disponible (d = 384, L = 2) | 512 | 5,71 | Segundo | CC-BY-4.0 |
| FO-b-PM2-CODE | Conservativo no-transformer, con 2 pozos | Misma configuración | 512 | 5,62 | Primero | CC-BY-4.0 |
| SO-CODE | Conservativo no-transformer, sin pozos | Misma configuración | 512 | 6,00 | Segundo | CC-BY-4.0 |
| GPT-2 emparejado (d = 384, L = 8) | Transformer | No disponible | No disponible (mismos bloques de 512) | 4,96 | No aplica | No disponible (no publicado en el Hub) |

Frente a los modelos de su misma familia, los pozos PM2 reducen la perplejidad un 4,7 % en segundo orden y aproximadamente un 14,2 % en el gemelo de primer orden (6,55 → 5,62). Frente al transformer emparejado en datos y calendario, PM2-PMX16 queda 15,1 % por detrás (SO-CODE, 20,9 % por detrás).

## Limitaciones y advertencias

- Resultados negativos publicados: el modelo es un 15,1 % peor en perplejidad que un GPT-2 emparejado (d = 384, L = 8) entrenado con los mismos tokens y calendario. No supera a un transformer de tamaño comparable.
- Sin verificación externa: la única métrica del model-index tiene `verified: false`; todos los números provienen del autor.
- Contexto muy corto: 512 tokens, con entrenamiento y evaluación limitados a bloques de 512; no hay evidencia de extrapolación a contextos mayores.
- Dominio restringido: entrenado solo con 315,4 M de tokens de código Python; no es un modelo multilingüe ni de propósito general. El inglés es la única etiqueta de idioma.
- Sin capacidades de agente: no hay soporte declarado de tool calling, function calling ni razonamiento multi-paso.
- Riesgo de alucinación: no se han publicado evaluaciones de exactitud de código ni de seguridad; la única métrica es perplejidad, que no mide corrección sintáctica ni semántica.
- Sesgos: no se documentan análisis de sesgo, contaminación de datos ni filtrado del conjunto CodeParrot.
- Licencia: CC-BY-4.0 permite uso comercial con atribución y conservación de la licencia, pero no se detalla la licencia de los datos de entrenamiento (CodeParrot) ni posibles obligaciones derivadas.
- Viabilidad en producción: arquitectura no-transformer sin integración en vLLM, TGI, llama.cpp ni Ollama; la puesta en marcha requiere código específico del autor y no hay medicinales de latencia ni de estabilidad de generación.
- Etiquetas `generation-3` y `mechanism-ablation` indican que el modelo es un artefacto de un estudio en curso; el propio autor describe la colección como investigación, no como un modelo listo para producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden (FO-b-PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- SO-CODE (sin pozos, segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- FO-b-CODE (sin pozos, primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Colección "first vs second order": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Pre-registro del estudio de código (`Code_Set_First_vs_Second_Order.md`): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Referencias de la misma serie en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2 y https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Referencias de la misma serie en TinyStories: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2 y https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Conjunto de datos de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
- Resultado de búsqueda web no relacionado con el modelo (comparativa de frameworks cross-chain): https://www.coinlive.com/news/comparison-of-cross-chain-token-frameworks
