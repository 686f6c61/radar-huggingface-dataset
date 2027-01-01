# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro de la familia SemSimula (Semantic Simulation), un marco de trabajo pre-registrado que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la arquitectura transformer con atención. El modelo corresponde al nivel «ladder» de OpenWebText con anchura d384, dos capas (l2), sin bloque de atención, sin regularización RMSNorm (norc), con 64 pozos de memoria en modo Poisson (pm64) y parámetro pmx16.

La pieza concreta que representa este checkpoint es un experimento de ablación de mecanismo: entrena el núcleo conservativo PMX (64 pozos de memoria) como un flujo de gradiente de primer orden verdadero (FO-b), sin velocidad ni inercia, frente a su gemelo de segundo orden (SR2). El resultado declarado por el autor es un empate estadístico: perplejidad de validación 54,02 frente a 54,63 del gemelo de segundo orden (−1,1 %), lo que sugiere que, con pozos de memoria activos, la dinámica de segundo orden deja de aportar una ventaja medible.

El modelo es relevante como evidencia empírica en la línea de investigación de modelos de lenguaje no transformer y basados en energía: entrena sobre 532,5 millones de tokens de OpenWebText y publica su perplejidad de validación (54,02 en bloque 512, media de las últimas tres evaluaciones cada 500 pasos). No es un modelo de producción, sino un artefacto de estudio de ablación con licencia CC-BY-4.0 y pesos en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; nucleo conservativo con potencial gaussiano anisotropo y 64 pozos de memoria en modo Poisson (PMX), integracion BAOAB, geometria riemanniana con metricas jacobi |
| Parametros totales | No disponible (anchura d384, 2 capas; el tamano del repo es de 0,3 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria declarada: pytorch); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula (Semantic Simulation), un diseno no transformer en el que se elimina por completo el bloque de atencion. En su lugar se emplea un potencial escalar gaussiano anisotropo y un conjunto de 64 pozos de memoria en modo Poisson (Poisson-mode registers) que modelan la memoria como un sistema de pozos en espacio de Fock. La integracion de la dinamica utiliza BAOAB, un esquema de integracion simpléctico propio de dinámica molecular, y se apoya en geometria riemanniana con geodesicas y metricas jacobi. El checkpoint corresponde a un flujo de gradiente de primer orden verdadero (FO-b): los pozos y los modos rigidos se relajan de forma exacta, sin ninguna variable de velocidad.

El entrenamiento se realizo sobre el split de entrenamiento de OpenWebText (`Skylion007/openwebtext`) con un presupuesto de 532,5 millones de tokens, coincidiendo con el presupuesto de token de su gemelo de segundo orden para garantizar una comparacion controlada. La arquitectura se etiqueta como nivel «ladder» con anchura d384, dos capas y sin RMSNorm. El estudio esta pre-registrado y forma parte de la coleccion «Semantic Simulation Gen 3: first vs second order», donde se comparan pares de modelos de primer y segundo orden con todo lo demas identico; no se indica el uso de RLHF ni DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles (`pipeline_tag: text-generation`).
- Modelo de investigacion para mecanismos de ablacion: flujo de gradiente de primer orden frente a segundo orden.
- Memoria a largo plazo a traves de 64 pozos de memoria en modo Poisson.
- Capacidad de aprendizaje de dinamica conservativa sin bloque de atencion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: arquitectura fisica-informativa con componentes de mecanica lagrangiana y espacio de Fock.

## Casos de uso

- Investigacion academica en modelos de lenguaje no transformer: el checkpoint sirve como punto de comparacion controlado para medir el efecto de la dinamica de primer orden frente a la de segundo orden en un nucleo conservativo.
- Estudios de ablacion de mecanismos de memoria: los 64 pozos Poisson permiten analizar como se almacena y recupera informacion sin atencion, y se pueden comparar directamente con los checkpoints PMX-K16, PM2-PMX16 y FO-b-PM2-PMX16.
- Reproduccion de experimentos pre-registrados: la model card documenta el protocolo y los resultados del estudio, lo que permite reproducir la comparativa con el gemelo SR2 y verificar la conclusion del empate estadistico.
- Validacion de arquitecturas fisica-informativas: investiga si la inercia (velocidad) es necesaria cuando existen pozos de memoria, o si un flujo de gradiente de primer orden es suficiente.
- Generacion de texto en dominios de validacion limitados: en aplicaciones de language modeling en ingles con contexto de hasta 512 tokens, el modelo produce texto con una perplejidad de 54,02 sobre OpenWebText.
- Benchmarking de eficiencia computacional: al eliminar el bloque de atencion y las dependencias cuadraticas, puede usarse para explorar alternativas de bajo coste en el despliegue de modelos de lenguaje de investigacion.

## Benchmarks y rendimiento

| Modelo | Orden | Perplejidad validacion (OpenWebText, bloque 512) | Diferencia relativa |
|---|---|---|---|
| semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob (este modelo) | Primer orden | 54,02 | −1,1 % |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2 | Segundo orden | 54,63 | — |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob | Primer orden | 53,73 | −0,9 % |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2 | Segundo orden | 54,24 | — |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob | Primer orden | 53,81 | −1,6 % |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2 | Segundo orden | 54,71 | — |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob | Primer orden (sin pozos) | 61,16 | +4,9 % |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2 | Segundo orden (sin pozos) | 58,32 | — |

La metrica principal declarada es la perplejidad de validacion en bloque 512, establecida como la media de las ultimas tres evaluaciones cada 500 pasos («settled»). El autor senala que con pozos de memoria activos el gemelo de primer orden esta nivelado con el de segundo orden, mientras que sin pozos el segundo orden supone una ventaja del 4,9 %. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras tareas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; el tamano del repo es de 0,3 GB, lo que sugiere que el checkpoint cabe en una GPU consumer (por ejemplo, RTX 3060 o superiores) en precision completa.
- GPU recomendadas: no disponibles; al ser un modelo de investigacion con arquitectura no transformer, se recomienda una GPU con soporte PyTorch CUDA.
- Compatibilidad con GPU consumer: previsiblemente si, dado el tamano de 0,3 GB, aunque no hay datos de requisitos de memoria especificos.
- Opciones de despliegue: PyTorch (libreria declarada). No se indican soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de una arquitectura no transformer.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad validacion (OWT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob | No disponible (d384, l2; repo 0,3 GB) | No disponible (bloques de 512) | 54,02 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2 | No disponible (misma arquitectura) | No disponible | 54,63 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob | No disponible (sin pozos) | No disponible | 61,16 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2 | No disponible (sin pozos) | No disponible | 58,32 | CC-BY-4.0 | Hugging Face |

Los modelos comparables más directos son los propios gemelos de la familia SemSimula (segundo orden con los mismos pozos, y versiones sin pozos) y los modelos de la misma serie en TinyStories y Python code. No se dispone de comparativa con modelos transformer de la misma escala en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado para produccion ni se han publicado resultados en tareas estandar como MMLU, HumanEval o GSM8K.
- Unicamente soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La longitud de contexto no esta documentada; la evaluacion se limita a bloques de 512 tokens.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo no incluye garantias de calidad ni soporte.
- La arquitectura no transformer y sin atencion implica que las herramientas de despliegue habituales (vLLM, TGI, llama.cpp) pueden no ser compatibles.
- Los resultados son auto-declarados por el autor y la metrica de perplejidad no esta verificada (`verified: false`).
- El modelo forma parte de un estudio pre-registrado con un presupuesto de tokens fijo (532,5M), por lo que su rendimiento no es representativo de modelos entrenados a mayor escala.
- Sesgos conocidos no documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob
- Gemelo de segundo orden (PMX): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Coleccion «First vs second order»: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion «Gen 3 CFC BAOAB live gradients»: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
