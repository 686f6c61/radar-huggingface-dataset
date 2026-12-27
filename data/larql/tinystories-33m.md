# larql/tinystories-33m

## Resumen

`larql/tinystories-33m` es un contenedor VINDEX3 del modelo base `roneneldan/TinyStories-33M`, publicado por el usuario larql el 24 de diciembre de 2026. No es un modelo entrenado desde cero: los pesos originales de TinyStories-33M (un GPT-Neo de 33 millones de parámetros entrenado por Ronen Eldan y Yuanzhi Li sobre historias sintéticas cortas) se han convertido del formato `.bin` de PyTorch a safetensors sin modificar ningún valor, y se han empaquetado junto con la estructura del modelo como un grafo ejecutable e inspeccionable para el framework LARQL.

La relevancia de esta ficha es de infraestructura más que de capacidad: permite ejecutar el modelo, capturar activaciones con LQL y realizar intervenciones sobre el grafo en CPU, y en Apple Silicon sobre Metal con cuantización a 16 bits. Es útil para experimentos de interpretabilidad, docencia y pruebas de pipelines LARQL con un modelo lo bastante pequeño (33 M de parámetros, 0,3 GB de repositorio) para iterar en local.

Se trata de un modelo base sin plantilla de chat: completa texto, no conversa. Requiere LARQL v0.7.0 o superior, y la ruta Metal completa (`larql run --metal`) solo está disponible desde LARQL v0.8.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo tipo GPT-Neo (heredada de `roneneldan/TinyStories-33M`) |
| Parametros totales | 33 millones (33M) |
| Parametros activos | No aplica: no es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en el contenedor sin cambios (precisión original en safetensors); redondeo a 16 bits en la ruta Metal (`metal-lowered-f16`) |
| Idiomas soportados | Ingles (historias sinteticas cortas); la model card no declara lista de idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors dentro de un contenedor VINDEX3 (grafo ejecutable e inspeccionable) |
| Libreria | larql |
| Modelo base | roneneldan/TinyStories-33M (commit `2ad0a164221b7c4d21cac7c46aec74f6f98dbfc8`) |
| Version minima de runtime | LARQL v0.7.0; ruta Metal completa desde v0.8.0 |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El contenedor no introduce cambios en la arquitectura ni en los pesos: reproduce el GPT-Neo de 33 millones de parámetros de `roneneldan/TinyStories-33M`. La aportacion tecnica de este repositorio es la serializacion: los tensores se convierten de `.bin` (PyTorch) a safetensors con todos los valores idénticos y se acompañan de la estructura del modelo como grafo, lo que permite ejecutar el modelo e inspeccionar o intervenir sus componentes mediante LQL. Los digests y la verificacion de la conversion están documentados en el fichero `PROVENANCE.md` del repositorio.

Los datos de entrenamiento, el numero de tokens y la composicion del dataset no se detallan en la informacion disponible de esta ficha; el modelo base se describe como un GPT-Neo entrenado sobre historias sinteticas cortas (TinyStories). Tampoco se documenta en la model card si hubo fases de RLHF, DPO o ajuste por instrucciones; el autor indica explicitamente que es un modelo base sin plantilla de chat. Como innovacion operativa, la ruta de ejecucion con backend `metal-lowered-f16` redondea los pesos a 16 bits y reporta un error maximo de log-probabilidad de 2,6e-2 sobre 300 tokens.

## Capacidades

- Generacion de texto: completado autoregresivo de historias cortas y frases sencillas.
- Captura e intervencion del grafo mediante LQL (el runtime LARQL soporta captura de activaciones e intervenciones).
- Ejecucion en CPU por defecto.
- Ejecucion en GPU de Apple Silicon con `larql vindex3 exec --backend metal-lowered-f16` (desde token ids) y con `larql run --metal` (desde LARQL v0.8.0).
- No dispone de plantilla de chat: no esta disenado para dialogos ni instrucciones en formato conversacional.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentos de interpretabilidad: el contenedor VINDEX3 expone el grafo como estructura inspeccionable y LQL permite capturar activaciones e intervenir componentes, de modo que se puede analizar el comportamiento de un transformer pequeno en CPU sin montar un entorno de entrenamiento.
- Docencia y formacion en mecanicas de transformers: un modelo de 33 M de parametros y 0,3 GB de repositorio permite ejecutar un transformer completo en un portatil y observar sus nodos internos durante la generacion.
- Pruebas de integracion de LARQL: sirve como modelo de referencia para validar versiones del runtime (la model card fija un minimo de v0.7.0 y documenta un cambio de comportamiento en v0.8.0 con `--metal`), sin coste de infraestructura.
- Generacion de historias sinteticas cortas en investigacion sobre datos de entrenamiento: el modelo base esta entrenado sobre TinyStories, por lo que puede usarse para prototipar corpus sinteticos de baja complejidad lexica y gramatical.
- Comparacion de precision numerica entre backends: la ruta `metal-lowered-f16` reporta un error maximo de log-probabilidad de 2,6e-2 en 300 tokens, lo que permite medir el impacto de redondear a 16 bits frente a la ruta CPU con pesos sin cambios.
- Automatizacion de pruebas de pipelines de grafos ejecutables: al incluir los digests de conversión en `PROVENANCE.md`, ayuda a verificar que una tuberia de conversion `.bin` a safetensors conserva los valores originales.
- Educacion sobre licencias abiertas: el contenedor conserva la licencia MIT del modelo base y puede distribuirse en materiales docentes con atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica numerica documentada es el error maximo de log-probabilidad de 2,6e-2 sobre 300 tokens al redondear los pesos a 16 bits en la ruta Metal; no es una comparativa de calidad de tarea.

## Requisitos de hardware

- VRAM estimada: con 33 M de parametros, los pesos en fp32 ocupan aproximadamente 132 MB y en 16 bits unos 66 MB; el repositorio completo son 0,3 GB. Cabe con holgura en cualquier GPU de consumo moderna.
- GPU recomendadas: no requiere GPU; la ejecucion por defecto es en CPU. En Apple Silicon se documentan dos rutas: `larql vindex3 exec --backend metal-lowered-f16` (desde token ids) y `larql run --metal` desde LARQL v0.8.0 (LARQL v0.7.0 rechaza esa opcion para este modelo).
- Cabe en GPU de consumo: si, sin restricciones relevantes de memoria; tambien en Raspberry Pi o portatiles modestos por el tamano de los pesos.
- Opciones de despliegue: LARQL (v0.7.0 o superior) mediante `larql run hf://larql/tinystories-33m "..."`. El repositorio no documenta otras rutas (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| larql/tinystories-33m | 33 M | No disponible | MIT | Hugging Face, contenedor VINDEX3 para LARQL | safetensors + grafo VINDEX3 |
| roneneldan/TinyStories-33M | 33 M | No disponible | MIT | Hugging Face | `.bin` de PyTorch |
| roneneldan/TinyStories-8M | 8 M | No disponible | MIT | Hugging Face | `.bin` de PyTorch |

La diferencia entre el contenedor de larql y el modelo base original es operativa: mismos pesos y misma licencia, pero con safetensors, grafo inspeccionable y soporte de LQL. Frente a la variante de 8 M del mismo linaje, este contenedor mantiene la capacidad del modelo de 33 M a cambio de un repositorio de 0,3 GB. No hay datos de benchmarks publicados en la informacion disponible para comparar rendimiento.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no responde a instrucciones ni mantiene conversaciones; si se le piden tareas de tipo asistente, el resultado sera una continuacion de texto.
- Entrenado sobre historias sinteticas cortas y con vocabulario restrigido: el conocimiento de mundo, el razonamiento complejo, el codigo y las matematicas son practicamente inexistentes.
- Riesgo de alucinacion elevado en preguntas factuales: no hay fase de alineamiento documentada; por ejemplo, la consulta de ejemplo de la model card ("The capital of France is") se plantea como prueba de ejecucion, no como demostracion de conocimiento fiable.
- Idioma: la model card no declara lista de idiomas; el entrenamiento de TinyStories es en ingles y no hay garantia de comportamiento en castellano.
- Longitud de contexto no documentada: no se debe asumir una ventana amplia en produccion.
- Diferencias numericas en la ruta Metal: los pesos se redondean a 16 bits, con un error maximo de log-probabilidad de 2,6e-2 sobre 300 tokens; para resultados que deban corresponderse exactamente con el modelo base, usar la ruta CPU con los pesos sin cambios.
- Dependencia de version: `larql run --metal` falla en LARQL v0.7.0 y solo funciona desde v0.8.0.
- Licencia MIT: permite uso comercial y modificacion con atribucion; el contenedor redistribuye los pesos originales bajo esa misma licencia. No se declaran restricciones adicionales.
- Adopcion practicamente nula en el momento de la ficha: 0 descargas y 0 likes, sin pipeline declarado, por lo que no hay validacion comunitaria de la conversion fuera del `PROVENANCE.md` del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/tinystories-33m
- Modelo base: https://huggingface.co/roneneldan/TinyStories-33M
- Sitio de VINDEX3: https://vindex3.org
- Repositorio de LARQL: https://github.com/chrishayuk/larql
- Provenance y digests: https://huggingface.co/larql/tinystories-33m/blob/main/PROVENANCE.md
