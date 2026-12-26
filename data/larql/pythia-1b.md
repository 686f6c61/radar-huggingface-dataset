# larql/pythia-1b

## Resumen

larql/pythia-1b es un contenedor VINDEX3 publicado por larql (vindex3.org) que reempaqueta los pesos F16 sin modificar de EleutherAI/pythia-1b, el checkpoint final del modelo base de 1.000 millones de parametros de EleutherAI, y anade la estructura del modelo como un grafo ejecutable e inspeccionable para el runtime LARQL (github.com/chrishayuk/larql). El objetivo no es ser un modelo nuevo, sino hacer tractable la inspeccion mecanica e intervencion sobre las activaciones de un transformer conocido: captura e intervenciones LQL directamente sobre el grafo de la red.

Tecnicamente es un transformer decoder-only denso de 1B parametros, sin parametros activos dispersos (no es MoE), con la particularidad de que Pythia ejecuta atencion y FFN en paralelo sobre el residual de entrada a cada capa y aplica una rotacion a un cuarto de cada cabeza de atencion; LARQL ejecuta ese bloque tal y como esta declarado, reproduciendo el computo exacto. La precision reportada por el autor es de 4,4e-5 de error maximo en log-probabilidad en CPU y 3,6e-5 en GPU Apple Metal, a hasta 300 tokens, validada contra el test hf-f64-accuracy/2.

Su relevancia ahora es practica para investigacion interpretativa: permite cargar un modelo base de referencia (Pythia), capturar activaciones y aplicar intervenciones sin depender de frameworks de entrenamiento, desde CPU o Apple GPU, con una interfaz de linea de comandos (`larql run hf://larql/pythia-1b "..."`). Es un modelo base completador de texto, sin plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base EleutherAI/pythia-1b); atencion y FFN en paralelo sobre el residual entrante; rotacion de un cuarto de cada cabeza de atencion |
| Parametros totales | Aproximadamente 1.000 millones (hereda Pythia-1B; el contenedor ocupa 2,0 GB en el repo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (verificacion realizada hasta 300 tokens) |
| Tipos de cuantizacion | No disponible; pesos almacenados en F16 sin modificar; exportacion GGUF expresamente no soportada |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos originales de EleutherAI reempaquetados sin cambios) |
| Formato de pesos | Contenedor VINDEX3 con pesos F16 y grafo estructural; libreria `larql` |

## Arquitectura y entrenamiento

El modelo subyacente es Pythia-1B de EleutherAI, un transformer decoder-only denso de aproximadamente 1.000 millones de parametros. Segun la model card del contenedor, Pythia ejecuta atencion y FFN en paralelo sobre el residual que entra en cada capa, y rota un cuarto de cada cabeza de atencion; LARQL implementa y ejecuta ese bloque segun la especificacion declarada, lo que garantiza correspondencia numerica con el original.

No se proporciona informacion sobre el dataset de entrenamiento, numero de tokens, composicion del corpus ni si se aplico RLHF, DPO o SFT en este contenedor; los detalles correspondientes a Pythia-1B pertenecen a la model card del modelo base. El contenedor se genero desde el commit `EleutherAI/pythia-1b@f73d7dcc545c8bd326d8559c8ef84ffe92fea6b2`, con verificaciones y digests documentados en PROVENANCE.md. La innovacion tecnica destacable no esta en el entrenamiento sino en la representacion: los pesos se conservan en F16 sin tocar y la estructura del modelo se expone como grafo ejecutable, habilitando captura e intervenciones LQL in-situ.

## Capacidades

- Generacion de texto autoregresiva, en modo completacion: es un modelo base sin plantilla de chat.
- Captura de activaciones y ejecucion de intervenciones LQL sobre el grafo del modelo (funcionalidad del runtime LARQL, no del modelo base).
- Inspeccion estructural de la red: capas, cabezas de atencion y bloques FFN accesibles como grafo.
- Razonamiento, codigo, matematicas, vision o audio: no se documentan capacidades especificas en la informacion disponible; al tratarse de Pythia-1B, el comportamiento esperado es el de un modelo base de 1B sin ajuste de instrucciones.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (los idiomas soportados no se declaran).
- Capacidad especial del runtime: ejecucion en CPU y, desde LARQL v0.8.0, soporte de Apple GPU con `larql run --metal`.
- Exportacion GGUF y `compose INSERT`: expresamente no soportadas y rechazadas con motivo.

## Casos de uso

- Investigacion en interpretabilidad mecanica: cargar el modelo con LARQL, capturar activaciones intermedios por capa y cabeza, y correlacionarlos con patrones de entrada; el contenedor esta disenado exactamente para eso.
- Intervenciones sobre activaciones: aplicar ediciones LQL en rutas concretas del grafo para medir el efecto causal de una direccion o neurona sobre la siguiente token, sin reentrenar.
- Reproducibilidad de experimentos academicos: usar el contenedor y su PROVENANCE.md con digests para verificar que los pesos son identicos al checkpoint de EleutherAI fijado por commit.
- Comparacion controlada de arquitecturas: ejecutar el mismo prompt y las mismas sondas LQL sobre Pythia y sobre otros modelos base para validar diferencias de computo (por ejemplo, el bloque en paralelo de Pythia frente a bloques secuenciales).
- Prototipado en CPU de pipelines de analisis de redes: la ejecucion en CPU permite experimentar en portatiles o maquinas sin GPU durante desarrollo y depuracion.
- Validacion de herramientas de analisis: el test hf-f64-accuracy/2 y el error maximo de log-probabilidad (4,4e-5 en CPU, 3,6e-5 en Metal hasta 300 tokens) sirven como referencia de regresion al desarrollar nuevas versiones de LARQL o de herramientas compatibles.
- Educacion y demostracion: inspeccionar el grafo de un transformer real de 1B para mostrar atencion, FFN y conexiones residuales con un modelo de tamano manejable (repo de 2,0 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es de fidelidad numerica frente al modelo original, no de calidad de tarea:

| Metrica | Valor |
|---|---|
| Error maximo de log-probabilidad en CPU (hasta 300 tokens) | 4,4e-5 |
| Error maximo de log-probabilidad en Apple Metal (hasta 300 tokens) | 3,6e-5 |
| Test de precision del registro LARQL | hf-f64-accuracy/2, superado en CPU |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible como cifra oficial; con pesos F16 y aproximadamente 1.000 millones de parametros, el peso puro ronda los 2 GB, por lo que el requisito de memoria es bajo (unos pocos GB incluyendo overhead; el repo ocupa 2,0 GB).
- El contenedor esta disenado para ejecucion en CPU, con soporte adicional de Apple GPU (Metal) desde LARQL v0.8.0.
- GPU NVIDIA: no se documenta soporte CUDA en la informacion disponible.
- Cabe en hardware de consumo, incluido Apple Silicon con GPU integrada; no se especifican modelos de GPU concretos.
- Opciones de despliegue: runtime LARQL (v0.7.0 o posterior obligatorio), con CLI `larql run hf://larql/pythia-1b "..."` y atajo `larql pull pythia-1b` desde v0.8.0. vLLM, llama.cpp, Ollama y TGI no se documentan como soportados; GGUF no es exportable.
- Latencia y throughput: no disponibles; la unica referencia temporal es que la precision se midio en secuencias de hasta 300 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| larql/pythia-1b | ~1B | No disponible | Contenedor VINDEX3 con pesos F16 y grafo ejecutable | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| EleutherAI/pythia-1b | ~1B | No disponible en esta ficha | Pesos originales del modelo base | Apache-2.0 | Hugging Face (modelo base) |
| Otros modelos de 1B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa estricta es con EleutherAI/pythia-1b, del que este contenedor se deriva: mismos pesos y misma arquitectura, con la diferencia de que larql/pythia-1b anade el grafo inspeccionable y la ejecucion en LARQL. El rendimiento de calidad de tarea es, por tanto, identico al del modelo base en tanto no se apliquen intervenciones.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser un reempaquetado de Pythia-1B, hereda los sesgos del entrenamiento original de EleutherAI.
- Riesgo de alucinacion: al ser un modelo base completador sin ajuste de instrucciones, no es adecuado para tareas factuales abiertas; las completaciones pueden ser incoherentes o facticamente incorrectas.
- Sin plantilla de chat: el autor indica explicitamente que se necesita un prompt de completacion, no un formato de conversacion.
- Compatibilidad de runtime: requiere LARQL v0.7.0 o posterior; versiones anteriores no pueden ejecutar el contenedor.
- Funcionalidades ausentes: exportacion GGUF y `compose INSERT` no estan soportadas y se rechazan con motivo; no se documenta soporte CUDA.
- Idiomas y contexto: no declarados; no se garantiza comportamiento multilingue ni ventanas largas.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el uso de investigacion con intervenciones sobre activaciones puede introducir efectos no validados fuera del test de precision; cualquier resultado derivado de intervenciones debe contrastarse contra la referencia sin intervenir.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-23) sin validacion comunitaria.

## Enlaces

- Contenedor en Hugging Face: https://huggingface.co/larql/pythia-1b
- Modelo base: https://huggingface.co/EleutherAI/pythia-1b
- Proyecto VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- PROVENANCE.md: https://huggingface.co/larql/pythia-1b/blob/main/PROVENANCE.md
- Licencia: https://huggingface.co/larql/pythia-1b/blob/main/LICENSE
