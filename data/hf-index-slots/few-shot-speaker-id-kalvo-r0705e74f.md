# hf-index-slots/few-shot-speaker-id-kalvo-r0705e74f

## Resumen

Kalvo es un sistema de identificacion de hablantes few-shot orientado a la gestion de llamadas entrantes. A partir de grabaciones de enrolamiento de cada cliente, calcula embeddings de voz con ECAPA-TDNN y decide, mediante similitud coseno, si la llamada corresponde a un cliente enrolado del equipo regional asignado o debe marcarse como hablante desconocido. El desarrollo aparece atribuido al repositorio `hf-index-slots`, que actua como espacio de indice del proyecto Kalvo.

El repositorio no contiene un modelo entrenado de extremo a extremo, sino un pipeline de inferencia que combina un codificador de voz precargado (`speechbrain/spkrec-ecapa-voxceleb`) con un frontend log-mel reimplementado en NumPy y una puntuacion coseno por cliente. El modelo no entrena con las identidades de test: la decision es completamente zero-shot respecto a las grabaciones de enrolamiento que se le pasan en tiempo de ejecucion.

Su relevancia es operativa: permite routing telefonico por hablante sin servicios en red, sin claves API y con dependencias minimas (`numpy`, `scipy`, `onnxruntime`). El codificador exportado en ONNX con cuantizacion int8 dinamica ocupa 21 MB, lo que facilita despliegue en CPU en entornos con recursos limitados. La informacion disponible no detalla parametros, contexto, licencia ni resultados de benchmarks del sistema completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de identificacion de hablantes: ECAPA-TDNN como extractor de embeddings y scoring coseno por cliente |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; las caracteristicas de cada enunciado se limitan a 420 frames (4,2 s) |
| Tipos de cuantizacion | int8 dinamica sobre el codificador ONNX (`ecapa.onnx`, 21 MB) |
| Idiomas soportados | No disponible (los idiomas del modelo no se especifican; el sistema depende del modelo base de SpeechBrain) |
| Licencia | No disponible para el repositorio; el codificador base `speechbrain/spkrec-ecapa-voxceleb` se declara Apache-2.0 |
| Formato de pesos | ONNX (opset 17) cuantizado; frontend implementado en NumPy |

## Arquitectura y entrenamiento

El sistema esta compuesto por tres etapas. La primera es un frontend de log-mel fbank que reproduce el pipeline de SpeechBrain y que, segun la model card, coincide con el original hasta una similitud coseno de 1.0. Los enunciados se recortan a un maximo de 420 frames (4,2 s) para reducir el coste computacional. La segunda etapa es un extractor ECAPA-TDNN tomado de `speechbrain/spkrec-ecapa-voxceleb`, exportado a ONNX en opset 17 y cuantizado dinamicamente a int8. La tercera etapa calcula, para cada cliente enrolado, la media de sus embeddings de enrolamiento normalizados en L2 y mide la similitud coseno con la consulta.

La decision de asignacion usa un umbral de 0,44: por debajo, la llamada se etiqueta como `unknown`. Ese umbral se eligio sobre el episodio de desarrollo facilitado y sobre episodios pseudo-construidos a partir del conjunto de entrenamiento, con enrolamiento aproximado al canal de aplicacion, consultas en canal telefonico y una proporcion de alrededor del 20 % de impostores por equipo en escenarios de 28 clientes enrolados. No se realizo entrenamiento sobre las identidades de test; no se documentan datos adicionales de entrenamiento, un numero de tokens, ni fases de RLHF, DPO o ajuste de parametros.

## Capacidades

- Identificacion de hablante few-shot a partir de una o varias grabaciones de enrolamiento por cliente.
- Decision binaria por llamada: devuelve el identificador del cliente o `unknown` si la similitud coseno cae por debajo del umbral 0,44.
- Gestion por equipo regional: el script recorre la estructura `<dir>/episodes/<team>/enrol/<customer>/*.wav` y `<dir>/episodes/<team>/query/*.wav`, por lo que cada llamada se contrasta contra los clientes enrolados del equipo correspondiente.
- Salida en JSONL con un objeto `{"id": ..., "speaker": ...}` por llamada.
- Extraccion de embeddings normalizados L2 y comparacion mediante similitud coseno.
- Inferencia local sin red, sin claves API y con solo `numpy`, `scipy` y `onnxruntime`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Enrutamiento telefonico en centralita: el sistema recibe la grabacion de la llamada y el identificador resultante permite asignarla al cliente o al equipo correspondiente sin necesidad de menu interactivo.
- Atencion al cliente por telefono: con un catalogo de clientes enrolados por equipo, se reconoce al llamante y se carga su historial antes de que intervenga un agente humano o un bot.
- Deteccion de impostores en banca telefonica: la proporcion de impostores considerada en el diseno (alrededor del 20 % por equipo) hace del umbral 0,44 un mecanismo directo para marcar como `unknown` voces no enroladas.
- Auditoria de llamadas multiequipo: el script procesa un directorio completo de episodios y genera un JSONL trazable con el emparejamiento llamada-hablante, util para revision posterior.
- Despliegue en el borde o en entornos sin red: el ONNX int8 de 21 MB y la ausencia de dependencias en linea permiten ejecutar la identificacion en CPU en instalaciones aisladas.
- Prototipado de evaluacion de biometria de voz: la estructura de episodios permite reemplazar conjuntos de desarrollo para comparar umbrales y configuraciones sin reentrenar.
- Filtrado previo en grabaciones de contact centers: antes de aplicar tareas mas costosas (transcripcion, analisis semantico), se descartan o se agrupan las llamadas segun el cliente reconocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo documenta una verificacion de equivalencia del frontend (similitud coseno 1.0 frente al pipeline original de SpeechBrain), el umbral de decision 0,44 y las condiciones de construccion de los episodios de desarrollo (28 clientes enrolados, aproximadamente un 20 % de impostores por equipo).

## Requisitos de hardware

- El codificador ONNX cuantizado a int8 pesa 21 MB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo y puede ejecutarse en CPU.
- No se indican GPU recomendadas ni requisitos de VRAM especificos; la inferencia con `onnxruntime` sobre un ECAPA-TDNN de este tamano no exige GPU.
- El frontend en NumPy y el scoring coseno son operaciones ligeras; el coste principal es la extraccion de embeddings para cada grabacion.
- Latencia y throughput no disponibles en la informacion proporcionada.
- Opciones de despliegue documentadas: ejecucion directa mediante `python predict.py --input <dir> --output <file.jsonl>` con `numpy`, `scipy` y `onnxruntime`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.

## Comparativa con modelos similares

| Modelo | Tipo | Dependencias | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kalvo few-shot speaker identification | Pipeline ECAPA-TDNN ONNX int8 con scoring coseno | numpy, scipy, onnxruntime | No disponible para el repositorio; SpeechBrain ECAPA Apache-2.0 | Repositorio `hf-index-slots/few-shot-speaker-id-kalvo-r0705e74f` (0 descargas, 0 likes) |
| `speechbrain/spkrec-ecapa-voxceleb` | Codificador ECAPA-TDNN | PyTorch, SpeechBrain | Apache-2.0 | Hugging Face |
| Alternativas de verificacion de hablante basadas en x-vector | Codificador de embeddings | Depende de la implementacion | No disponible en la informacion proporcionada | No disponible |

No se dispone de resultados de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia del repositorio no esta declarada; aunque el codificador base sea Apache-2.0, el uso comercial del pipeline completo requiere confirmar los terminos del repositorio.
- Las identidades de test no se usan para entrenar; el rendimiento depende por completo de la calidad y cantidad de las grabaciones de enrolamiento facilitadas en tiempo de ejecucion.
- Los enunciados se recortan a 420 frames (4,2 s): llamadas con habla escasa o con fragmentos utiles fuera de esa ventana pueden degradar la similitud coseno.
- El umbral 0,44 se calibro en un escenario concreto (enrolamiento en canal de aplicacion, consultas en canal telefonico, 28 clientes por equipo, aproximadamente 20 % de impostores); cambiar la composicion, el canal o el numero de clientes puede requerir recalibracion.
- La diferencia de canal entre enrolamiento y consulta es un factor de riesgo reconocido en el diseno del umbral.
- No hay informacion sobre sesgos por genero, edad o acento, ni sobre tasas de falsos positivos y falsos negativos en produccion.
- No se especifican idiomas soportados; el comportamiento fuera del dominio de voces del corpus VoxCeleb es desconocido.
- El repositorio aparece con 0 descargas y 0 likes en la informacion proporcionada, por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-index-slots/few-shot-speaker-id-kalvo-r0705e74f
- Modelo base ECAPA-TDNN referenciado en la model card: `speechbrain/spkrec-ecapa-voxceleb` (SpeechBrain, Apache-2.0)
