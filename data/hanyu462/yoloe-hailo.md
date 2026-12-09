# Hanyu462/yoloe-hailo

## Resumen

yoloe-hailo es un paquete de artefactos derivado de YOLOE, la familia de detectores de objetos de Ultralytics que combina deteccion abierta de vocabulario (open-vocabulary) con segmentacion de instancias. En concreto, este repositorio contiene el checkpoint `yoloe-26s-seg` convertido al formato HEF (Hailo Executable Format) para ejecutarse sobre el acelerador Hailo-8, junto con el adaptador de texto necesario para generar los embeddings de clase a partir de prompts en lenguaje natural.

El modelo no es un entrenamiento nuevo ni un ajuste fino: es un artefacto de despliegue. El autor (Hanyu462) ha compilado el backbone, el neck y las ramas de cabeza de YOLOE para el Hailo-8 con el Hailo Dataflow Compiler (DFC) 3.34.0 en nivel de optimizacion 4, y lo publica junto con una utilidad de inferencia y otra de exportacion alojadas en GitHub. Su relevancia radica en que permite ejecutar deteccion y segmentacion open-vocabulary en hardware de borde de bajo consumo (Hailo-8) sin depender de GPU.

La ficha se elabora a partir de la model card y los metadatos del repositorio, que son escasos: no hay informacion sobre el dataset de entrenamiento original, el numero de parametros ni resultados de benchmarks. Todos los datos no presentes en esa informacion se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOE (detector de objetos y segmentacion open-vocabulary); checkpoint base `yoloe-26s-seg` de Ultralytics, compilado a HEF para Hailo-8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen 640x640x3 uint8 |
| Tipos de cuantizacion | compilacion HEF con Hailo DFC 3.34.0, nivel de optimizacion 4 (cuantizacion entera propia del flujo Hailo; precision exacta no disponible) |
| Idiomas soportados | no disponible (los prompts de texto dependen del adaptador MobileCLIP2-B, cuyo soporte linguistico no se detalla) |
| Licencia | AGPL-3.0 |
| Formato de pesos | HEF (`hef/yoloe-26s.hef`), constantes de cabeza en texto (`hef/yoloe-26s-head.txt`) y adaptador de texto en TorchScript (`text/yoloe-26s-text.ts`) |

## Arquitectura y entrenamiento

YOLOE es una arquitectura de deteccion y segmentacion de instancias con capacidad open-vocabulary: en lugar de limitarse a un conjunto fijo de clases, recibe representaciones de texto de las categorias objetivo y las utiliza para localizar y segmentar objetos. Este repositorio empaqueta el checkpoint `yoloe-26s-seg` (variante small de la familia YOLOE, con cabeza de segmentacion) compilado para el acelerador Hailo-8. El HEF incluye backbone, neck y las ramas de cabeza, con una entrada fija de 640x640x3 en uint8 y compilado con el DFC 3.34.0 en nivel de optimizacion 4.

El flujo de inferencia se divide en dos piezas: el grafo HEF ejecuta la parte visual en el Hailo-8, mientras que el adaptador de texto `yoloe-26s-text.ts` (TorchScript) transforma caracteristicas de texto de MobileCLIP2-B en embeddings de clase. Las constantes de la cabeza de clase se publican por separado en `yoloe-26s-head.txt`, con una linea por nivel en el formato `stride scale bias`. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento original ni sobre si se aplicaron tecnicas de RLHF/DPO, ya que la model card no los detalla.

## Capacidades

- Deteccion de objetos en imagenes con vocabulario abierto: las clases se definen mediante prompts de texto procesados por el adaptador MobileCLIP2-B.
- Segmentacion de instancias, gracias a la cabeza de segmentacion del checkpoint `yoloe-26s-seg`.
- Ejecucion sobre el acelerador Hailo-8, orientada a inferencia en el borde con bajo consumo energetico.
- Entrada de imagen fija de 640x640x3 en uint8, adecuada para pipelines de vision en tiempo real.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-step: no aplica.
- Capacidades multilingues: no disponible; dependen del modelo de texto subyacente (MobileCLIP2-B), sin detalle en la model card.
- Capacidades especiales: separacion entre grafo visual compilado (HEF) y adaptador de texto (TorchScript), lo que permite cambiar las clases objetivo sin recompilar el grafo visual.

## Casos de uso

- Deteccion en el borde con clases configurables: desplegar el HEF en un dispositivo con Hailo-8 y definir las categorias a detectar mediante prompts de texto, util en entornos donde no se quiere reentrenar el modelo para cada nueva clase.
- Segmentacion de instancias en tiempo real sobre video: la entrada fija de 640x640 y la ejecucion en un acelerador dedicado permiten procesar flujos de camara con bajo consumo, por ejemplo en inspeccion visual en linea de produccion.
- Vigilancia y monitorizacion con vocabulario abierto: detectar objetos o personas definidos por texto en camaras IP, aprovechando que el grafo visual no necesita recompilarse al cambiar las clases.
- Robotica y sistemas embebidos: integracion del HEF en plataformas con Hailo-8 para tareas de percepcion (localizacion y mascara de objetos) con restricciones severas de energia.
- Analisis de imagenes en retail o logistica: conteo y segmentacion de productos o paquetes definidos mediante prompts, sin entrenamiento especifico por categoria.
- Prototipado rapido de pipelines de vision: usar los scripts de `yoloe-hailo-inference` y `yoloe-hailo-export` para validar el flujo completo (exportacion, compilacion e inferencia) antes de pasar a produccion.
- Investigacion en deteccion open-vocabulary en hardware dedicado: comparar el comportamiento del modelo compilado frente a la ejecucion en GPU con el checkpoint original de Ultralytics.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador objetivo: Hailo-8 (el HEF esta compilado especificamente para este dispositivo con DFC 3.34.0).
- VRAM estimada para inferencia: no aplica en el dispositivo Hailo-8; para ejecutar el adaptador de texto TorchScript y el preprocesado se requiere un host con CPU (y GPU opcional para el adaptador).
- GPU recomendadas: no aplica para el grafo HEF; para el adaptador de texto y tareas auxiliares, cualquier GPU compatible con PyTorch es suficiente (no se especifica modelo concreto).
- Compatibilidad con GPU de consumo: el HEF no se ejecuta en GPU; el checkpoint original `yoloe-26s-seg` de Ultralytics podria ejecutarse en GPU de consumo, pero no se aportan requisitos en la model card.
- Opciones de despliegue: runtime de Hailo con el HEF, mas el adaptador TorchScript; el autor proporciona el repositorio `yoloe-hailo-inference`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yoloe-hailo (este repo) | YOLOE compilado a HEF para Hailo-8 | no disponible | imagen 640x640x3 uint8 | AGPL-3.0 | Hugging Face (repo de artefactos) |
| YOLOE `yoloe-26s-seg` (Ultralytics) | Detector y segmentacion open-vocabulary | no disponible | imagen (resolucion configurable) | AGPL-3.0 (segun el proyecto Ultralytics) | Checkpoint original en Ultralytics |
| YOLOv8-seg (Ultralytics) | Deteccion y segmentacion cerrada | no disponible | imagen | AGPL-3.0 | Amplia disponibilidad |
| Grounding DINO | Deteccion open-vocabulary | no disponible | imagen + texto | no disponible | Hugging Face / GitHub |

La comparativa se limita a la categoria funcional, ya que la model card no aporta parametros ni metricas que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La informacion disponible es muy escasa: no hay datos de parametros, dataset de entrenamiento, metricas ni sesgos documentados.
- El HEF esta compilado exclusivamente para Hailo-8; no es portable a otras GPU o aceleradores sin recompilar con el flujo de exportacion del autor.
- La entrada esta fija a 640x640x3 uint8, lo que limita la adaptacion a resoluciones u orientaciones distintas sin preprocesado.
- La calidad de la deteccion depende del adaptador de texto MobileCLIP2-B y de la formulacion de los prompts; no se documenta el soporte linguistico ni el comportamiento con clases ambiguas.
- Riesgo de alucinacion: en deteccion open-vocabulary puede producir falsos positivos ante prompts poco especificos; no hay evaluacion publicada en este repositorio.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo bajo los terminos de la AGPL; conviene revisarlo antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB reportado, lo que sugiere que los artefactos pueden no estar completamente subidos o que el repositorio es muy reciente; verificar la integridad de los ficheros antes de usarlo.
- No se detallan requisitos de version del runtime de Hailo ni del SDK, salvo el DFC 3.34.0 usado en la compilacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hanyu462/yoloe-hailo
- Repositorio de inferencia: https://github.com/hanyu462/yoloe-hailo-inference
- Repositorio de exportacion: https://github.com/hanyu462/yoloe-hailo-export
- Proyecto Ultralytics (checkpoint base `yoloe-26s-seg`): https://github.com/ultralytics/ultralytics
