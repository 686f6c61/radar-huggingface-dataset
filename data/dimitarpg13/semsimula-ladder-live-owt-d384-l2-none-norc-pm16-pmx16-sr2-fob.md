# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob` es un modelo de lenguaje de investigacion desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto Semantic Simulation (semsimula). No es un transformer: pertenece a la familia de "conservative language models" basados en un potencial escalar y mecanica lagrangiana, con un nucleo fisico-informado que sustituye el bloque de atencion por dinamica de gradiente sobre un potencial anisotropo gaussiano con 16 pozos de modo Poisson (PMX-K16).

El modelo se entrena como un flujo de gradiente de primer orden verdadero (FO-b), es decir, sin velocidad ni inercia, relajando exactamente el muelle congelado de los pozos y los modos rigidos. Forma parte de un estudio pre-registrado de "ladder" que compara pares de modelos entrenados con dinamica de primer y segundo orden bajo presupuesto de tokens identico (532,48 millones de tokens de OpenWebText, 32.500 pasos de 32 secuencias de 512 tokens, semilla 0).

Su relevancia es metodologica: la hipotesis del estudio es si el nucleo conservativo necesita dinamica de segundo orden. En este par concreto (16 pozos Poisson), el modelo de primer orden obtiene una perplejidad de validacion de 53,73 frente a 54,24 de su gemelo de segundo orden, es decir, va un 0,9 % por delante. El modelo es de investigacion, con dimension de modelo d384 y licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model no-transformer (sin bloque de atencion), potencial escalar con 16 pozos de modo Poisson (PMX-K16), dinamica de primer orden (flujo de gradiente), geometria riemanniana con metrica de Jacobi |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`; repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es una instancia de "Semantic Simulation" de tercera generacion (Gen 3), una arquitectura que reemplaza el transformer clasico por un sistema fisico-informado: un potencial escalar anisotropo gaussiano con registros de modo Poisson (16 pozos en esta variante), integrado mediante esquemas tipo BAOAB y formulaciones CfC, con geometria riemanniana (geodesicas riemannianas y metrica de Jacobi). La variante `fob` corresponde a un flujo de gradiente de primer orden verdadero: no hay variable de velocidad, y tanto el muelle congelado de los pozos como los modos rigidos se relajan de forma exacta. El sufijo `norc` indica ausencia de esa componente concreta del diseno y `sr2` la configuracion de la serie.

El entrenamiento usa exactamente 532.480.000 tokens de OpenWebText (32.500 pasos x 32 x 512), con el mismo calendario y presupuesto que su gemelo de segundo orden (`pm16-pmx16-sr2`), partiendo del paso 0 con semilla 0. Ambos modelos ven los mismos lotes de entrenamiento y evaluacion, de modo que la comparacion se mide por pares (las variaciones de evaluacion paso a paso correlacionan a 0,999). El estudio esta pre-registrado en el repositorio `dimitarpg13/semsimula-paper` (nota `First_vs_Second_Order_Series.md`, seccion 9), con hipotesis y umbrales fijados antes de ejecutar. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles mediante pipeline `text-generation`.
- Modelado de lenguaje autoregresivo evaluado por perplejidad sobre OpenWebText.
- Nucleo conservativo con potencial escalar y 16 pozos de modo Poisson, disenado para estudiar dinamica de primer frente a segundo orden.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en arquitecturas no-transformer: el modelo sirve como punto de comparacion controlado frente a su gemelo de segundo orden para medir el efecto de la inercia en el nucleo conservativo, con presupuesto de tokens y semilla identicos.
- Reproduccion de estudios pre-registrados: permite verificar la hipotesis MS2a/MS2b del repositorio `semsimula-paper` ejecutando la evaluacion de perplejidad por bloques de 512 tokens sobre la particion de validacion de OpenWebText.
- Ablacion de mecanismos: al variar el numero de pozos Poisson (0, 2, 16, 64) con el resto fijo, se usa como eslabon de la escalera para aislar el efecto de los registros de modo.
- Experimentos de modelado fisico-informado: util para grupos que estudian flujos de gradiente, potenciales escalares y esquemas de integracion (BAOAB, CfC) aplicados a modelado de lenguaje.
- Generacion de texto de bajo coste en prototipos: con un repo de 0,3 GB y arquitectura sin atencion, es viable ejecutarlo en entornos de investigacion modestos para pruebas de generacion en ingles.
- Docencia y formacion: ejemplo practico de modelo de lenguaje basado en energia y mecanica lagrangiana, sin bloque de atencion, para ilustrar alternativas al transformer.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplexity (bloque 512, asentado: media de las tres ultimas evaluaciones de 500 pasos) | 53,73 |

Datos adicionales de la model card:

| Metrica | Valor |
|---|---|
| Perplejidad asentada (media de 53,77, 53,81, 53,61) | 53,73 |
| Mejor perplejidad (paso 31.000) | 51,82 |
| Gemelo de segundo orden (PMX-K16) | 54,24 |
| Diferencia frente al gemelo | -0,9 % (por paso: -0,87 %, dispersion 0,14 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,3 GB, lo que sugiere que el modelo cabe holgadamente en GPU consumer, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente si, dado el tamano del repo (0,3 GB), pero no confirmado en la informacion disponible.
- Opciones de despliegue: libreria `pytorch`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Orden | Pozos Poisson | Perplejidad OpenWebText (bloque 512) | Tokens de entrenamiento | Licencia |
|---|---|---|---|---|---|
| Este modelo (FO-b-PMX-K16) | Primer orden | 16 | 53,73 | 532,5 M | cc-by-4.0 |
| PMX-K16 (gemelo segundo orden) | Segundo orden | 16 | 54,24 | 532,5 M | cc-by-4.0 |
| FO-b-PMX (64 pozos) | Primer orden | 64 | 54,02 | 532,5 M | cc-by-4.0 |
| PMX (64 pozos) | Segundo orden | 64 | 54,63 | 532,5 M | cc-by-4.0 |
| FO-b-PM2-PMX16 (2 pozos) | Primer orden | 2 | 53,81 | 532,5 M | cc-by-4.0 |
| FO-b-OWT (sin pozos) | Primer orden | 0 | 61,16 | 532,5 M | cc-by-4.0 |
| SR2-OWT (sin pozos) | Segundo orden | 0 | 58,32 | 532,5 M | cc-by-4.0 |

No se dispone de comparacion con modelos transformer de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para produccion ni para tareas generales fuera del estudio de ablacion.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion: no evaluado; no hay datos de seguridad, alineacion ni RLHF.
- La metrica de perplejidad declarada no esta verificada (`verified: false` en el model-index).
- La hipotesis pre-registrada MS2a (brecha de segundo orden entre +1 % y +4 % en K=16) fallo: el primer orden va por delante, lo que indica que el resultado es especifico de esta configuracion y no debe generalizarse sin mas experimentos.
- Longitud de contexto no documentada; la evaluacion se limita a bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo no incluye garantias ni evaluaciones de robustez.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue fuera de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Gemelo de segundo orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Coleccion first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota pre-registrada: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
