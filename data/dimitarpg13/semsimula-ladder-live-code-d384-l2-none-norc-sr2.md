# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-sr2` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face dimitarpg13 dentro del proyecto SemSimula. No es un transformer: se trata de un modelo energy-based informado por fisica, con dinamica de segundo orden (velocidad e inercia) derivada de mecanica lagrangiana, potencial gaussiano anisotropo y geometria riemanniana. El modelo tiene dimension oculta 384 y dos capas (d384-l2), y se ha entrenado sobre codigo Python del corpus CodeParrot con un presupuesto exacto de 315.392.000 tokens.

Su relevancia es fundamentalmente de investigacion: forma parte de un estudio pre-registrado en escalera que compara, con todo lo demas igual, un nucleo conservativo de segundo orden frente a un gemelo de primer orden. En codigo Python la variante de segundo orden obtiene una perplejidad de validacion de 6,00 frente a 6,55 del gemelo de primer orden, una mejora del 9,2%, el mayor margen observado en los tres corpus probados. Ademas, el modelo es la linea base de otros dos estudios: el de "dead wells" en el banco V_theta y el de profundidad sobre codigo.

El modelo es attention-free, con memoria de inferencia constante, y esta pensado para generar texto y codigo en ingles. Su licencia es CC-BY-4.0 y el repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, attention-free; modelo conservativo de segundo orden con potencial escalar, mecanica lagrangiana, potencial gaussiano anisotropo, geometria riemanniana (metricas de Jacobi) e integrador BAOAB |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch (libreria pytorch); no se indica safetensors ni GGUF |
| Dimension oculta | 384 |
| Numero de capas | 2 |
| Tokens de entrenamiento | 315.392.000 (19.250 pasos x 32 x 512) |
| Dataset | codeparrot/codeparrot-clean-train y codeparrot/codeparrot-clean-valid |
| Tarea | text-generation |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de modelos conservativos: en lugar de una pila de bloques de atencion, el estado se propaga mediante dinamica de segundo orden con un potencial escalar V_theta y un banco de pozos V_theta. La formulacion es completamente conservativa, con metricas riemannianas de Jacobi y geodesicas riemannianas, integradas numericamente con el esquema BAOAB (integracion tipo Langevin). La inferencia es attention-free y de memoria constante, lo que evita el coste cuadratico de la atencion. La etiqueta "d384-l2" indica dimension 384 y dos capas; "none-norc" indica ausencia de pozos ("no wells") y de un canal de contexto adicional; "sr2" corresponde a la variante de segundo orden.

El entrenamiento se realizo en una sola sesion sobre exactamente 315.392.000 tokens de codigo Python de CodeParrot, con cada nivel de indentacion de cuatro espacios convertido en un tabulador. Se uso el calendario WSD de la escalera durante 16.250 pasos y despues 3.000 pasos adicionales a la tasa de aprendizaje minima (la curva de TinyStories). El gemelo de primer orden (FO-b-CODE) parte del mismo paso 0, con la misma semilla y los mismos lotes, de modo que la comparacion es pareada paso a paso. La evaluacion se hace sobre los primeros 2 millones de tokens de los ficheros de validacion de CodeParrot, con un split a nivel de fichero. La correlacion entre las evaluaciones de ambos brazos es de 0,996 y el gemelo de primer orden es peor en el 98% de las ventanas de validacion de 512 tokens.

## Capacidades

- Generacion de texto y codigo en ingles, entrenado especificamente sobre codigo Python.
- Modelado de identificadores y dependencias a larga distancia dentro de una ventana de 512 tokens; segun la model card, el gemelo de primer orden pierde especialmente en identificadores cuanto mas lejos queda su aparicion anterior.
- Inferencia attention-free con memoria constante, sin coste cuadratico en funcion de la longitud.
- Capacidad de investigacion: sirve como linea base reproducible para estudios de ablacion de mecanismo (primer vs segundo orden, dead wells, profundidad).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigacion sobre arquitecturas alternativas al transformer: el modelo permite reproducir la comparacion pareada entre dinamica de primer y segundo orden con el mismo presupuesto de tokens, semilla y lotes, algo util para validar hipotesis sobre inercia y velocidad en modelos generativos.
- Estudios de ablacion de mecanismos: al ser la linea base de las colecciones "dead wells" y "depth on code", se usa para medir el efecto de anadir pozos de Poisson o de aumentar la profundidad (L4, L8) sin cambiar otros factores.
- Prototipado de modelos energy-based para codigo: con 0,3 GB de repositorio y memoria de inferencia constante, es adecuado para experimentos academicos en entornos con recursos limitados.
- Evaluacion de perplejidad en corpus de codigo: sirve como referencia de perplejidad (6,00 en bloque 512 sobre CodeParrot clean) para comparar otras variantes de la familia SemSimula.
- Docencia y divulgacion de fisica computacional aplicada a IA: ilustra el uso de mecanica lagrangiana, integradores BAOAB y metricas riemannianas en un modelo de lenguaje funcional.
- Generacion de codigo Python de baja latencia en entornos de investigacion: al no requerir atencion, el coste por token es constante y predecible, lo que facilita pruebas de despliegue en CPU o GPU modestas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Perplejidad de validacion, bloque 512, settled (media de las tres ultimas evaluaciones de 500 pasos) | 5,9951 |
| Perplejidad en los pasos 18.000 / 18.500 / 19.000 | 5,87 / 6,02 / 6,10 |
| Mejor perplejidad | 5,87 (paso 18.000) |
| Dataset de evaluacion | CodeParrot clean (Python), split validation, primeros 2M de tokens |

Comparacion pareada declarada por el autor:

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText, sin pozos | 532,5M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9% |
| TinyStories, primer orden real (FO-b), sin pozos | 315M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3% |
| Python code, primer orden real (FO-b), sin pozos | 315M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2% |
| Python code, con 2 pozos de modo Poisson | 315M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | -1,6% |

Otros resultados declarados: la variante L4-CODE (cuatro capas) obtiene 5,48 (-8,5%) y L8-CODE (ocho capas) 5,35 (-10,7%). La variante XI6-CODE (sexto canal de contexto) pierde sus pozos de capa 1 y queda en 8,55 (+43%); con la tasa de aprendizaje de V_theta multiplicada por 0,25 se mantiene en 5,98, y con entrada de norma unitaria en 5,95.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB, por lo que los pesos en precision completa caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano del repositorio, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier RTX o equivalente; no se detallan modelos concretos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es PyTorch, por lo que el despliegue seria mediante codigo PyTorch propio.
- Latencia y throughput estimados: no disponibles; la arquitectura attention-free implica memoria constante en inferencia, pero no se publican cifras.

## Comparativa con modelos similares

No hay modelos de terceros comparables en la informacion disponible; las alternativas son variantes del mismo proyecto SemSimula.

| Modelo | Orden | Corpus | Perplejidad | Licencia |
|---|---|---|---|---|
| semsimula-ladder-live-code-d384-l2-none-norc-sr2 (este) | Segundo orden | Python code, 315M | 6,00 | CC-BY-4.0 |
| FO-b-CODE | Primer orden | Python code, 315M | 6,55 | no disponible |
| PM2-CODE | Segundo orden, 2 pozos Poisson | Python code, 315M | 5,71 | no disponible |
| L4-CODE | Segundo orden, 4 capas | Python code, 315M | 5,48 | no disponible |
| L8-CODE | Segundo orden, 8 capas | Python code, 315M | 5,35 | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion: los resultados son declarados por el autor y estan marcados como no verificados (`verified: false`).
- Solo ingles y solo codigo Python; no se documenta soporte multilingue ni de otros lenguajes de programacion.
- Ventana de evaluacion de 512 tokens; la longitud de contexto maxima no esta especificada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, seguridad ni tasas de alucinacion.
- Sesgos conocidos: no se documentan analisis de sesgo; el entrenamiento con CodeParrot puede heredar sesgos del corpus de codigo.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se ofrecen garantias ni soporte.
- No se documentan cuantizaciones ni formatos GGUF, por lo que el despliegue en herramientas estandar (llama.cpp, Ollama) no esta soportado de forma nativa.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento, lo que limita su uso en produccion fuera de tareas de generacion de codigo.
- El modelo pierde frente a su gemelo de primer orden cuando se anaden dos pozos de modo Poisson en codigo (-1,6%), lo que indica que las conclusiones sobre la ventaja del segundo orden dependen de la configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Gemelo de primer orden FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Variante L4-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Variante L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Variante PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo FO-b-PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- SR2 en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- FO-b-OWT: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- SO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- FO-b-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Coleccion first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion dead-wells: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Coleccion depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Nota companion sobre dead wells: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset CodeParrot clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train y https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
