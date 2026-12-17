# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje de investigacion desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la serie Semantic Simulation (Gen 3). No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecanica lagrangiana, con un nucleo fisico informado que sustituye la atencion por una dinamica de gradiente sobre un potencial anisotropo de tipo gaussiano. El modelo tiene 384 dimensiones de estado oculto y dos pozos de modo Poisson (`pm2`) con 16 modos (`pmx16`), y se ha entrenado sobre TinyStories.

La variante concreta de esta ficha es la version de primer orden (`fob`, first-order gradient flow) del par PM2-TS: se entrena como un flujo de gradiente puro, sin velocidad ni inercia, relajando exactamente los modos rigidos. El objetivo del experimento es comprobar si el nucleo conservativo necesita dinamica de segundo orden o si un modelo de primer orden entrenado igual rinde de forma equivalente. El resultado declarado por el autor es que iguala a su gemelo de segundo orden (perplejidad 4,96 frente a 4,99 en TinyStories).

Su relevancia es principalmente cientifica: forma parte de un estudio pre-registrado de ablacion de mecanismos que compara orden dinamico, presencia de pozos y corpus (TinyStories, OpenWebText y codigo Python) con presupuestos de tokens emparejados. No es un modelo destinado a produccion, sino a investigar alternativas sin atencion y con memoria constante en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atencion, basado en potencial escalar y mecanica lagrangiana (flujo de gradiente de primer orden) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`); tamano del repositorio 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Semantic Simulation y se describe como un modelo de lenguaje conservativo: en lugar de la autoatencion de un transformer, emplea un potencial escalar con pozos de modo Poisson (`pm2`, dos pozos; `pmx16`, 16 modos) y una dinamica de gradiente sobre una metrica de Jacobi en geometria riemanniana. La variante `fob` (first-order) elimina la velocidad y la inercia: el resorte congelado de los pozos y los modos rigidos se relajan de forma exacta, de modo que el entrenamiento es un flujo de gradiente de primer orden puro. El modelo es ademas attention-free y se anuncia con memoria constante en inferencia.

El entrenamiento se realizo en una sola sesion sobre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) de TinyStories, con el schedule WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje minima. Tanto este modelo como su gemelo de segundo orden parten del paso 0 con semilla 0, por lo que sus evaluaciones estan emparejadas paso a paso. El autor declara que el experimento estaba pre-registrado (nota TS-K2 de la serie First vs Second Order) y que la salud del entrenamiento fue limpia: 0 disparos de watchdog, 0 capturas de picos y monitor de fugas SCAF limpio en las 4 auditorias.

## Capacidades

- Generacion de texto en ingles, orientada a narrativas cortas y simples del dominio TinyStories.
- Modelado de lenguaje autorregresivo con evaluacion por perplejidad en bloques de 512 tokens.
- Inferencia sin atencion con memoria constante, lo que en teoria permite secuencias largas sin crecimiento del coste de memoria.
- Capacidad de investigacion: sirve como brazo de ablacion para comparar dinamica de primer orden frente a segundo orden y presencia frente a ausencia de pozos.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, modo de pensamiento ni capacidades multilingues.

## Casos de uso

- Investigacion en arquitecturas alternativas al transformer: el modelo permite reproducir el par de primer y segundo orden con el mismo presupuesto de tokens y semilla para aislar el efecto del orden dinamico.
- Estudio de modelos conservativos y energy-based: su potencial escalar y su dinamica lagrangiana lo hacen adecuado para experimentos sobre flujos de gradiente, metricas riemannianas y relajacion de modos rigidos.
- Analisis de eficiencia en inferencia: al ser attention-free y de memoria constante, sirve para medir coste y latencia en secuencias largas frente a transformers equivalentes.
- Generacion de texto sintetico sencillo en ingles para validar pipelines de evaluacion de perplejidad sobre TinyStories.
- Docencia y divulgacion: ilustra de forma concreta como se entrena un modelo de lenguaje sin atencion y que compromisos de rendimiento implica.
- Ablacion de mecanismos pre-registrada: el modelo forma parte de una coleccion disenada para contrastar hipotesis declaradas antes del entrenamiento, util en metodologia de investigacion reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | TinyStories (validation) | Perplejidad, bloque 512, estabilizada (media de las tres evaluaciones de 500 pasos en el bloque 512) | 4,963 |

Datos adicionales de la model card:

| Comparacion | Corpus, tokens | Segundo orden | Primer orden (este modelo) | Diferencia |
|---|---:|---:|---:|---:|
| OpenWebText, 2 pozos Poisson | 532,5M | 54,71 | 53,81 | −1,6% |
| TinyStories, sin pozos (FO-a) | 315M | 5,16 | 5,13 | −0,6% |
| TinyStories, primer orden real (FO-b), sin pozos | 315M | 5,16 | 5,28 | +2,3% |
| TinyStories, 2 pozos Poisson | 315M | 4,99 | 4,96 | −0,5% |
| Codigo Python, FO-b sin pozos | 315M | 6,00 | 6,55 | +9,2% |
| Codigo Python, 2 pozos Poisson | 315M | 5,71 | 5,62 | −1,6% |

Notas del autor: la perplejidad estabilizada de este modelo es 4,96 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5,04, 4,92 y 4,93), con mejor valor de 4,80 en el paso 16.500. Las evaluaciones en TinyStories oscilan aproximadamente ±0,06, por lo que debe leerse la media de tres evaluaciones. Frente a un GPT-2 emparejado en tokens y schedule (perplejidad 4,47), este modelo queda un 11,0% por detras (SO-TS, un 15,4%). La prediccion pre-registrada TS2 (FO-b-PM2-TS dentro de ±2% de PM2-TS, emparejado por paso) se cumplio con −0,5% (emparejado −0,50%, dispersion 0,15%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,3 GB, lo que sugiere que la inferencia en precision completa cabe con holgura en GPU de consumo, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; por el tamano del repositorio (0,3 GB) es plausible en tarjetas de gama media, pero no hay dato publicado.
- Opciones de despliegue: no disponible. La libreria declarada es PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se declara memoria constante en inferencia como propiedad arquitectonica, sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad TinyStories | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-PM2-TS) | no disponible | no disponible (bloque 512) | 4,96 | cc-by-4.0 | Hugging Face |
| PM2-TS (gemelo de segundo orden) | no disponible | no disponible (bloque 512) | 4,99 | cc-by-4.0 | Hugging Face |
| SO-TS (sin pozos, segundo orden) | no disponible | no disponible (bloque 512) | 5,16 | cc-by-4.0 | Hugging Face |
| GPT-2 emparejado (mismos tokens y schedule) | no disponible | no disponible | 4,47 | no disponible | Hugging Face |

La comparativa se limita a los brazos de la misma escalera experimental; no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para tareas generales.
- Entrenado solo en ingles y sobre TinyStories (315M tokens), por lo que su dominio y su vocabulario son muy limitados.
- Riesgo de alucinacion y de generacion incoherente fuera del dominio narrativo simple de TinyStories.
- Queda un 11,0% por detras de un GPT-2 emparejado en perplejidad, segun el propio autor.
- En codigo Python el primer orden real empeora un 9,2% frente al segundo orden sin pozos, lo que indica que la equivalencia entre ordenes no es universal.
- Las metricas declaradas en el `model-index` figuran como no verificadas (`verified: false`).
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero no hay garantias ni soporte del autor.
- No se documentan sesgos especificos, longitud de contexto maxima, cuantizaciones ni formatos de despliegue, lo que dificulta su integracion en pipelines reales.
- La evaluacion se realiza en bloques de 512 tokens; no hay datos sobre comportamiento con contextos mas largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo de segundo orden (PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Coleccion First vs Second Order (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Nota de pre-registro (First_vs_Second_Order_Series.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
