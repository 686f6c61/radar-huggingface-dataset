# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario dimitarpg13 dentro de la familia Semantic Simulation (SemSimula). No es un transformer: carece de bloque de atencion y se formula como un sistema fisico con potencial escalar anisotropico gaussiano, registros de modo Poisson (dos pozos, `pm2`) y metricas riemannianas. El modelo tiene dimension d = 384, dos capas (`l2`), 16 cabezas de modo (`pmx16`) y entrena como flujo de gradiente de primer orden verdadero (`fob`).

Se entrena exclusivamente con codigo Python de CodeParrot (`codeparrot-clean-train`) durante 315.392.000 tokens exactos (19.250 pasos x 32 x 512) con un schedule WSD y 3.000 pasos finales a learning rate minima. Pertenece a un estudio pre-registrado ("ladder study") de ablacion de mecanismos que compara pares de modelos de primer orden contra segundo orden con el mismo presupuesto de tokens.

Es relevante ahora por su resultado central: con dos pozos de modo Poisson, el modelo de primer orden supera en un 1,6 % a su gemelo de segundo orden (perplejidad 5,62 frente a 5,71 en validacion de CodeParrot, a bloque 512), y mejora un 14,2 % respecto a la misma arquitectura sin pozos (6,55). La idea es probar si la dinamica de segundo orden (velocidad e inercia) es realmente necesaria en la "parte conservativa" de una simulacion semantica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula conservative language model (no transformer, sin bloque de atencion), potencial escalar anisotropico gaussiano, flujo de gradiente de primer orden |
| Parametros totales | no disponible (d = 384, L = 2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | bloque de entrenamiento de 512 tokens; ventana maxima no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pytorch (no se declaran safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atencion por un potencial fisico: resorte congelado de los pozos y modos rigidos relajados de forma exacta, de modo que la evolucion es un flujo de gradiente de primer orden real sin velocidad ni inercia en ningun punto. Usa registros de modo Poisson (`pm2`, `pmx16`), espacio de Fock, metricas jacobi y geodesicas riemannianas, e integracion tipo cFC/BAOAB segun las etiquetas del repositorio. Se etiqueta como "fully-conservative" y "no-attention-block".

El entrenamiento usa exactamente 315.392.000 tokens de Python de CodeParrot (`codeparrot-clean-train`), repartidos en 19.250 pasos de batch 32 y bloque 512: 16.250 pasos con schedule WSD y 3.000 pasos al learning rate minimo. Los cuatro modelos de codigo de la serie parten del paso 0 con semilla 0 sobre los mismos lotes, por lo que sus evaluaciones estan emparejadas paso a paso (correlacion 0,987 en cambios entre este par). No se indica RLHF ni DPO; es un experimento de pre-entrenamiento puro. La evaluacion usa los primeros 2 millones de tokens de los ficheros de validacion de CodeParrot con split a nivel de fichero.

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`), orientada al dominio de codigo Python.
- Modelado autoregresivo sobre contexto de 512 tokens.
- Uso como objeto de investigacion para ablaciones de mecanismo (primer vs segundo orden, pozos vs sin pozos).
- No declara tool calling, function calling, soporte de agentes ni modo de razonamiento.
- No declara vision, audio ni capacidades multimodales.
- Capacidad multilingue: no disponible; la model card solo declara `en`.

## Casos de uso

- Investigacion en arquitecturas no transformer: replicar el experimento controlado de primer orden frente a segundo orden con el mismo presupuesto de tokens (315M), usando este modelo como brazo de primer orden con pozos.
- Estudio de mecanismos conservation laws: analizar como la inclusion de dos pozos de modo Poisson reduce la perplejidad en codigo de 6,55 a 5,62 en comparacion con su variante sin pozos.
- Comparacion justa de recetas: integrar el modelo en pipelines de evaluacion emparejada paso a paso junto a sus gemelos SO-CODE y FO-b-CODE, dado que comparten semilla y lotes.
- Benchmark de efficient pretraining: servir como linea base de 315M tokens para medir el efecto de cambios de receta sobre CodeParrot-valid.
- Desarrollo de metodos de librado por gradiente: servir de caso practico para implementar flujos de gradiente con metricas jacobi y geodesicas riemannianas.
- Docencia en modelos generativos: ilustrar un LM sin atencion con fisica conservativa y pozos de Poisson como conceptos de diseno.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`), evaluados en CodeParrot clean (Python), split validation:

| Metrica | Valor |
|---|---|
| Perplejidad de validacion a bloque 512 (media de las ultimas tres evals de 500 pasos) | 5,6209 |
| Media de evals en pasos 18.000, 18.500 y 19.000 | 5,52 / 5,63 / 5,71 (media 5,62) |
| Mejor valor | 5,52 en paso 18.000 |

Comparacion interna publicada por el autor:

| Modelo | Perplejidad | Variacion frente a gemelo de 2 orden |
|---|---:|---|
| FO-b-PM2-CODE (este modelo) | 5,62 | -1,6 % |
| PM2-CODE (2 orden) | 5,71 | referencia |
| FO-b-CODE (sin pozos) | 6,55 | +9,2 % |
| SO-CODE (sin pozos) | 6,00 | referencia |
| FO-b-PM2-PMX16 (OpenWebText) | 53,81 | -1,6 % |
| FO-b-OWT (openWebText, sin pozos) | 61,16 | +4,9 % |
| FO-b-PM2-TS (TinyStories) | 4,96 | -0,5 % |
| FO-b-TS (TinyStories, sin pozos) | 5,28 | +2,3 % |

El autor compara este modelo tambien contra un "matched GPT-2 (d = 384, L = 8)" pero el texto disponible no incluye el resultado numerico de esa comparacion; no se dispone de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM para inferencia: no disponible. Con d = 384 y L = 2 el coste es bajo, pero no se da el numero de parametros.
- GPU recomendadas: no disponibles; no se publican requisitos.
- Consumo en GPU de consumo: el tamano del repositorio es de 0,3 GB, lo que sugiere que deberia caber en cualquier GPU moderna de 8-16 GB en precision completa, pero no se confirma.
- Despliegue: no se documentan opciones vLLM, llama.cpp, Ollama ni TGI; el repositorio usa exclusivamente PyTorch y el modelo se carga con codigo propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento (CodeParrot-valid ppl) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-PM2-CODE) | SemSimula 1 orden, d=384, L=2 | 512 | 5,62 | cc-by-4.0 | 800 descargas, 0 likes |
| PM2-CODE | SemSimula 2 orden, d=384, L=2 | 512 | 5,71 | no disponible | repo publico del mismo autor |
| FO-b-CODE | SemSimula 1 orden, sin pozos | 512 | 6,55 | no disponible | repo publico del mismo autor |
| SO-CODE | SemSimula 2 orden, sin pozos | 512 | 6,00 | no disponible | repo publico del mismo autor |
| GPT-2 matched (d=384, L=8) | Transformer | no disponible | no disponible en la informacion | no disponible | no disponible |

La comparativa directa natural es con sus pares de la propia serie; frente a transformers de codigo equivalentes no se dispone de numeros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion, no de produccion: es un estudio de ablacion pre-registrado, no un modelo generalista.
- Entrenado solo con Python de CodeParrot y 315M tokens: cobertura idiomatica y de otros lenguajes muy limitada.
- Ventana de 512 tokens: insuficiente para tareas de codigo con contexto largo.
- Perplejidad de 5,62 a bloque 512: util como linea base de experimento, pero lejos de modelos de codigo actuales en calidad.
- Riesgo de alucinacion no cuantificado en la informacion; no hay evaluacion de factualidad ni de seguridad.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no hay compromisos de soporte, mantenimiento ni garantias.
- Los benchmarks son `verified: false`: declarados por el autor, sin verificacion independiente.
- Repositorio con 0 likes y 800 descargas; ecosistema muy reducido y dependiente del codigo del autor para carga e inferencia.
- Riesgo de friccion en despliegue: no hay formato GGUF ni integracion en motores estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Coleccion primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion mean-field pair force: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Gemelo de segundo orden (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante con pair force (mix): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix
- Variante sin pair force (NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob
- Gemelo sin pozos (FO-b-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Referencia sin pozos de segundo orden (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validacion: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
