# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo

## Resumen
semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo es un modelo de lenguaje de investigacion desarrollado por el usuario dimitarpg13 dentro de la familia Semantic Simulation (semsimula). No es un transformer: carece de bloque de atencion y se formula como un modelo de lenguaje conservativo basado en potencial escalar y mecanica lagrangiana, con dinamica de primer orden y reinicio de velocidad en cada frontera de capa. Tiene 2 capas y una dimension de modelo de 384, y se ha entrenado sobre el corpus TinyStories con exactamente 315.392.000 tokens.

El modelo forma parte de un estudio pre-registrado de "escalera" (ladder study) que compara pares de modelos de primer y segundo orden con presupuesto de tokens identico. La pregunta central es si el nucleo conservativo de Semantic Simulation necesita dinamica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado de la misma forma rinde igual. En este caso, el modelo de primer orden con reinicio de velocidad por capa iguala a su gemelo de segundo orden (perplejidad 5,13 frente a 5,16, una diferencia del -0,6 %).

Su relevancia es puramente cientifica: sirve como evidencia reproducible sobre el papel de la dinamica de segundo orden en arquitecturas no-transformer basadas en energia, con ablaciones controladas (tipo Poisson wells, presupuesto de tokens igualado) y resultados pre-registrados. No esta pensado para uso en produccion, sino para investigacion sobre modelos de lenguaje fisicamente informados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo con potencial escalar y mecanica lagrangiana (SR2, primer orden, reinicio de velocidad por capa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); no se detalla formato de fichero |

## Arquitectura y entrenamiento
El modelo pertenece a la generacion 3 de la familia semsimula ("Semantic Simulation"). Se describe como un modelo de lenguaje conservativo con potencial escalar, inspirado en mecanica lagrangiana y en geometria riemanniana (geodesicas de Riemann, metrica de Jacobi), con las etiquetas de "fully-conservative", "anisotropic-gaussian-potential", "fock-space", "cfc", "baoab" y "parflm". La configuracion concreta es SR2 con d=384 y L=2, sin bloque de atencion. En esta variante ("fo", first order) la dinamica es de primer orden y la velocidad se reinicia en cada frontera de capa, conservando la rotacion de los modos rigidos dentro de cada capa.

El entrenamiento se realizo sobre TinyStories con un presupuesto exacto de 315.392.000 tokens (19.250 pasos x 32 x 512), los primeros 16.250 pasos con el esquema WSD de la escalera y los ultimos 3.000 al learning rate minimo, alargando ambos brazos del par por igual al fallar la comprobacion de convergencia. El estudio es pre-registrado en el documento `First_vs_Second_Order_Series.md` (seccion 4). No se indica el uso de RLHF ni DPO; no consta informacion sobre composicion detallada del dataset ni sobre tecnicas de decodificacion especulativa.

## Capacidades
- Generacion de texto en ingles en el dominio de TinyStories (narrativa infantil sintetica).
- Modelado de lenguaje autoregresivo evaluado por perplejidad en la validacion de TinyStories.
- Investigacion mecanistica: ablaciones controladas de dinamica de primer frente a segundo orden y de pozos de modo Poisson.
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No consta capacidad multilingue: solo ingles.
- No consta soporte de vision, audio ni modo de razonamiento explicito (thinking).
- Capacidad especial: nucleo conservativo fisicamente informado con potencial escalar, sin atencion.

## Casos de uso
- Investigacion academica sobre arquitecturas no-transformer: el modelo permite reproducir la comparacion de primer frente a segundo orden con presupuesto de tokens identico (315M) y comprobar el efecto del reinicio de velocidad por capa.
- Estudios de ablacion de mecanismos: su emparejamiento con FO-b-TS y con los modelos de pozos Poisson (PM2-TS) facilita aislar el efecto de la rotacion de modos rigidos y del termino an armonico.
- Evaluacion de perplejidad controlada en TinyStories: sirve como linea base reproducible (perplejidad 5,13 en bloque 512) para comparar configuraciones de la escalera de profundidad.
- Pruebas de replicabilidad de estudios pre-registrados: los resultados declarados (5,13 frente a 5,16) permiten contrastar predicciones registradas con el rendimiento observado.
- Experimentos de fisica computacional aplicada a LLMs: la formulacion lagrangiana con integradores CF C/BAOAB e energia tipo potencial anisotropo gaussiano puede reutilizarse para probar esquemas numericos alternativos.
- Docencia y divulgacion: ejemplo compacto (2 capas, d=384) para ilustrar modelos basados en energia y sin atencion frente a transformers convencionales.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo | TinyStories (validation) | Perplejidad (bloque 512, estabilizada) | 5,13 |
| SO-TS (segundo orden) | TinyStories (validation) | Perplejidad (bloque 512) | 5,16 |
| FO-b-TS (primer orden, sin rotacion) | TinyStories (validation) | Perplejidad (bloque 512) | 5,28 |
| PM2-TS (pozos Poisson) | TinyStories (validation) | Perplejidad (bloque 512) | 4,99 |

El valor 5,13 es la media de las ultimas tres evaluaciones de 500 pasos en bloque 512 (5,10, 5,13, 5,17); el mejor valor fue 5,10 en el paso 18.000. Diferencia frente a SO-TS: -0,6 % (dentro del +-3 % pre-registrado, anuncio acierto). Frente a FO-b-TS (primer orden puro), este modelo mejora en 0,15 puntos de perplejidad. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 0,6 GB, lo que sugiere que la inferencia en precision completa puede caber holgadamente en GPU consumer de 8-12 GB; no obstante, el numero de parametros no se declara.
- GPU recomendadas: no disponible; por tamano de repo, las GPU consumer modernas (por ejemplo, RTX 3060/4070 o superiores) serian suficientes para cargar los pesos.
- GPU consumer: si cabe previsiblemente, aunque no hay confirmacion del autor sobre VRAM pico ni sobre el coste del integrador temporal (CF C/BAOAB).
- Opciones de despliegue: la libreria declarada es PyTorch. No consta soporte en vLLM, llama.cpp, Ollama ni TGI, ni conversion a GGUF; la arquitectura no-transformer y sin atencion suele impedir su uso directo en pilas estandar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad TinyStories | Orden dinamico | Licencia |
|---|---|---|---|---|---|
| semsimula SR2 FO-TS (este modelo) | no disponible | no disponible | 5,13 | Primer orden, reinicio por capa | cc-by-4.0 |
| semsimula SR2 SO-TS | no disponible | no disponible | 5,16 | Segundo orden | no disponible |
| semsimula SR2 FO-b-TS | no disponible | no disponible | 5,28 | Primer orden puro | no disponible |
| semsimula SR2 PM2-TS | no disponible | no disponible | 4,99 | Segundo orden con pozos Poisson | no disponible |

No se dispone de comparativas con transformers convencionales de la misma escala entrenados en TinyStories en la informacion suministrada, por lo que no se presentan cifras al respecto.

## Limitaciones y advertencias
- Dominio muy restringido: entrenado solo con TinyStories (ingles, narrativa infantil); no se recomienda su uso fuera de ese formato.
- Solo ingles; no consta soporte multilingue.
- Modelo de investigacion sin verificacion externa: el resultado de perplejidad esta marcado como no verificado en el model-index.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el uso generativo fuera de TinyStories es impredecible.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero no hay garantias ni soporte y el autor lo presenta como marco de investigacion, no como producto.
- La arquitectura no-transformer sin atencion limita su integracion con ecosistemas estandar (vLLM, llama.cpp, Ollama) y puede requerir codigo propio del autor para la inferencia.
- Los numeros de parametros, contexto y cuantizacion no estan declarados, lo que dificulta el dimensionamiento en produccion.
- Los resultados dependen de un pre-registro particular (WSD, reinicio por capa, presupuesto igualado) que no necesariamente se reproduce fuera de la escalera.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Gemelo segundo orden SO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Gemelo primer orden puro FO-b-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Coleccion first vs second order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de pre-registro (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
