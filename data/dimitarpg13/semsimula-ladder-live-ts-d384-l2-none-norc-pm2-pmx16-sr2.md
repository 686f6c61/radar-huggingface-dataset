# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2` es un modelo de lenguaje de investigacion desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto Semantic Simulation (SemSimula). No es un transformer: pertenece a la familia de "conservative language models", modelos basados en energia con un potencial escalar y dinamica lagrangiana de segundo orden, entrenados con un integrador BAOAB y geometria riemanniana (metrica de Jacobi). El modelo tiene 384 dimensiones de estado (d384), 2 capas (l2) y dos "pozos" de modo Poisson (PM2-PMX16), y se entrena sobre TinyStories.

La relevancia de esta ficha es fundamentalmente metodologica: forma parte de un estudio pre-registrado ("first vs second order") que compara, con presupuesto de tokens identico y misma semilla, si la dinamica de segundo orden (con velocidad e inercia) aporta ventajas frente a un gemelo de primer orden. En TinyStories, el modelo alcanza una perplejidad de validacion asentada de 4,99 (bloque 512), frente a 5,16 de la variante sin pozos y 4,96 de su gemelo de primer orden; un GPT-2 emparejado en tokens y schedule llega a 4,47.

Se trata, por tanto, de un artefacto de investigacion reproducible, no de un modelo de produccion: su utilidad esta en estudiar mecanismos de arquitectura sin atencion, no en tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo basado en energia (potencial escalar, dinamica lagrangiana de segundo orden, integrador BAOAB, geometria riemanniana con metrica de Jacobi) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`; tamano del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atencion por un nucleo conservativo: un potencial escalar anisotropo de tipo gaussiano con dos pozos de modo Poisson (PM2-PMX16), integrado con el esquema BAOAB sobre una variedad riemanniana definida por la metrica de Jacobi. La variante de esta ficha emplea dinamica de segundo orden (con variable de velocidad), a diferencia de su gemelo de primer orden `FO-b-PM2-TS`. La dimension de estado es 384 y la profundidad es de 2 capas (d384-l2), sin conexiones residuales aparentes indicadas en el identificador (`norc`).

El entrenamiento se realizo en una sola sesion sobre exactamente 315.392.000 tokens de TinyStories (19.250 pasos x 32 x 512), con el schedule WSD de la escalera del proyecto durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje minima. El gemelo de primer orden parte del mismo paso 0 y semilla 0, de modo que las evaluaciones estan emparejadas paso a paso (correlacion de cambios paso a paso de 1,000). El estudio estaba pre-registrado (documento `First_vs_Second_Order_Series.md`, llamadas TS-K2 confirmadas antes de entrenar el primer brazo): TS4 (PM2-TS mas de un 1 % por debajo de SO-TS) se cumplio con -3,4 % asentado, y TS2 (gemelo de primer orden dentro de +/-2 %) se cumplio con -0,5 %. El registro de salud del run indica 0 activaciones de watchdog, 0 capturas de spikes y monitor SCAF limpio en las 4 auditorias.

## Capacidades

- Generacion de texto autoregresiva en ingles, evaluada en el dominio de TinyStories (relatos cortos e infantiles).
- Modelado de lenguaje de bloque fijo de 512 tokens; la perplejidad se mide en ese bloque.
- Capacidad de investigacion: sirve como brazo experimental para aislar el efecto de la dinamica de segundo orden y de los pozos de modo Poisson frente a variantes de primer orden y sin pozos.
- No dispone de tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso.
- Soporte multilingue: solo ingles.
- No dispone de vision, audio ni modo de razonamiento extendido.
- No dispone de decodificacion especulativa ni optimizaciones de inferencia documentadas.

## Casos de uso

- Estudio de ablacion de mecanismos: comparar este modelo con su gemelo de primer orden (`FO-b-PM2-TS`) y con la variante sin pozos (`SO-TS`) bajo el mismo presupuesto de tokens permite medir el efecto aislado de los pozos de modo Poisson y del orden de la dinamica. Es el uso principal declarado del artefacto.
- Reproduccion de resultados pre-registrados: el modelo sirve para verificar las llamadas TS4 y TS2 del estudio `First_vs_Second_Order_Series.md`, ya que el entrenamiento esta fijado a 315.392.000 tokens y semilla 0.
- Investigacion en modelos de lenguaje sin atencion: permite estudiar alternativas al bloque transformer (dinamica lagrangiana, potenciales escalares, integradores BAOAB) en un entorno controlado y de bajo coste (repo de 0,3 GB).
- Generacion de relatos cortos en ingles dentro del dominio TinyStories: el modelo produce texto coherente a nivel de cuento infantil con perplejidad de validacion 4,99 en bloque 512, adecuado para demos cualitativas de la familia SemSimula.
- Docencia y divulgacion sobre modelos basados en energia: su tamano reducido y su formulacion fisica (potencial, inercia, geodesicas riemannianas) lo hacen util para explicar conceptos de mecanica lagrangiana aplicados al modelado de lenguaje.
- Linea base para experimentos de escalado: la serie "ladder" del proyecto usa variantes d384-l2 como punto de partida para comparar profundidades, corpora (OpenWebText, TinyStories, codigo Python) y configuraciones de pozos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados por un tercero):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion (bloque 512, asentada, media de las tres ultimas evaluaciones de 500 pasos) | TinyStories, split validation | 4,987 |

Contexto adicional de la model card (mismo autor, mismo protocolo):

| Modelo | Corpus, tokens | Perplejidad |
|---|---|---|
| PM2-TS (este modelo, segundo orden, 2 pozos) | TinyStories, 315M | 4,99 asentada (mejor 4,82 en paso 16.500) |
| FO-b-PM2-TS (primer orden, 2 pozos) | TinyStories, 315M | 4,96 (-0,5 % frente al segundo orden) |
| SO-TS (segundo orden, sin pozos) | TinyStories, 315M | 5,16 |
| FO-b-TS (primer orden, sin pozos) | TinyStories, 315M | 5,28 (+2,3 %) |
| GPT-2 emparejado en tokens y schedule | TinyStories, 315M | 4,47 (este modelo +11,6 % por detras) |

La model card indica que las evaluaciones en TinyStories oscilan aproximadamente +/-0,06 entre evaluaciones consecutivas, por lo que la media de tres evaluaciones es la cifra de referencia. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 0,3 GB, lo que sugiere que los pesos caben holgadamente en cualquier GPU consumer, pero no se documenta el numero de parametros ni el pico de memoria en ejecucion.
- GPU recomendadas: no disponible. Por el tamano del repo (0,3 GB), cualquier GPU con al menos unos pocos GB de VRAM deberia ser suficiente, incluidas RTX 3060, RTX 4090, A100 o H100; el autor no publica recomendaciones.
- Cabe en GPU consumer: si, segun el tamano del repositorio (0,3 GB), aunque no hay mediciones publicadas.
- Opciones de despliegue: la model card declara `library_name: pytorch`, por lo que el despliegue seria mediante codigo PyTorch del proyecto SemSimula. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no hay pesos GGUF ni integracion con esos motores).
- Latencia y throughput estimados: no disponible. Al no usar atencion y emplear un integrador BAOAB de segundo orden, la latencia no es comparable a la de un transformer y el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Perplejidad TinyStories (315M tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PM2-TS (este modelo) | Conservativa, 2.o orden, 2 pozos, d384-l2 | 512 | 4,99 asentada | CC-BY-4.0 | Hugging Face, PyTorch |
| FO-b-PM2-TS | Conservativa, 1.er orden, 2 pozos, d384-l2 | 512 | 4,96 | CC-BY-4.0 | Hugging Face, PyTorch |
| SO-TS | Conservativa, 2.o orden, sin pozos, d384-l2 | 512 | 5,16 | CC-BY-4.0 | Hugging Face, PyTorch |
| GPT-2 emparejado | Transformer GPT-2, mismos tokens y schedule | no disponible | 4,47 | no disponible | Hugging Face, PyTorch |

Los tres primeros son brazos del mismo estudio y comparten arquitectura base, datos y presupuesto de tokens, por lo que la comparacion es directa. Frente al GPT-2 emparejado, el modelo conservativo queda un 11,6 % por detras en perplejidad asentada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con TinyStories (relatos infantiles en ingles); no se espera un rendimiento util fuera de ese registro.
- Solo ingles; no hay soporte multilingue.
- Contexto de 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion no evaluado; no hay datos de fidelidad ni de seguridad.
- Sesgos conocidos: no documentados por el autor; al entrenar sobre TinyStories, el vocabulario y las estructuras narrativas estan sesgados hacia cuentos infantiles.
- Es un artefacto de investigacion: la model card no documenta uso en produccion, ni cuantizacion, ni motores de inferencia optimizados; no se recomienda su despliegue fuera de entornos experimentales.
- La metrica principal (perplejidad 4,987) esta marcada como `verified: false` en el `model-index`: son resultados declarados por el autor y no verificados por terceros.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo no ha sido evaluado para aplicaciones comerciales ni de seguridad.
- El estudio esta pre-registrado y las llamadas TS2/TS4 se cumplieron, pero la diferencia frente al gemelo de primer orden (-0,5 %) esta dentro del ruido de evaluacion (+/-0,06 por evaluacion), por lo que no debe interpretarse como superioridad de la dinamica de segundo orden en este corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Variante segundo orden sin pozos (SO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Gemelo de primer orden (FO-b-PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante en OpenWebText (PM2-PMX16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Variante en codigo Python (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Coleccion "first vs second order": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas pre-registradas del estudio: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
