# EmbodiedCity/WAP

## Resumen

World-as-Prompt (WAP) es un modelo generativo de imagen a imagen desarrollado por EmbodiedCity que sintetiza la observación RGB que vera una politica robotica congelada. Dada una descripcion textual de la escena, una imagen de referencia de apariencia limpia y el mapa de profundidad actual, WAP renderiza una version limpia de la escena actual. El objetivo es reescribir observaciones de robot potencialmente ruidosas o degradadas en observaciones de alta calidad que mejoren la ejecucion de politicas de control preentrenadas.

El modelo emplea la arquitectura UNIS de Xiaomi-Robotics-U0 con decodificacion FlashAR y cuenta con 37.508.999.810 parametros en BF16, distribuidos en 16 archivos safetensors que forman un unico checkpoint. El repositorio ocupa 75 GB. La relevancia actual radica en su enfoque de "mundo como prompt": en lugar de reentrenar la politica, se mejora la entrada visual, logrando un incremento de 15,60 puntos porcentuales en la tasa de exito sobre el benchmark RoboTwin 2.0 con la politica π0.5.

La licencia es Apache 2.0 y el checkpoint liberado corresponde a la exportacion del paso 2000 del entrenamiento. El modelo opera en el espacio de tokens visuales: genera una rejilla de 15 × 60 tokens que se decodifican en un lienzo RGB de 960 × 240 pixeles mediante un tokenizador de vision externo (Emu3.5-VisionTokenizer de BAAI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNIS (Xiaomi-Robotics-U0) con decodificacion FlashAR |
| Parametros totales | 37.508.999.810 (BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 archivos, indice con 758 tensores) |

## Arquitectura y entrenamiento

WAP se basa en la arquitectura UNIS de Xiaomi-Robotics-U0, un modelo generativo que opera sobre tokens visuales discretos. Durante el entrenamiento, el modulo FlashAR aprende a predecir tokens RGB limpios a partir de tres entradas: un prompt textual estructurado, una imagen RGB de referencia y el mapa de profundidad actual. En inferencia, un decodificador visual congelado (el tokenizador IBQ de Emu3.5) transforma los tokens predichos en una observacion RGB.

El checkpoint liberado corresponde al paso 2000 de entrenamiento y contiene unicamente los pesos de inferencia, la configuracion del modelo y el tokenizador de texto UNIS. La continuacion exacta del entrenamiento requeriria el optimizador original, el estado maestro en FP32 y los datos de RNG, que no estan disponibles. No se especifica en la informacion proporcionada el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se referencia el dataset EmbodiedCity/WAP. El modelo usa un esquema de tres vistas (camara superior, muneca izquierda y muneca derecha) concatenadas horizontalmente en un lienzo de 960 × 240.

## Capacidades

- Generacion condicionada por profundidad: sintetiza RGB a partir de mapas de profundidad metricos codificados en escala de grises de 8 bits.
- Generacion condicionada por referencia: utiliza una imagen de apariencia limpia para fijar colores, texturas e iluminacion.
- Generacion condicionada por texto: acepta un prompt estructurado con marcadores de posicion para las entradas visuales y la salida.
- Salida multi-vista: produce un unico lienzo de 960 × 240 con las tres vistas de camara alineadas.
- Integracion con politicas roboticas: la observacion generada se pasa a politicas congeladas (evaluado con π0.5) sin reentrenamiento.
- Generacion de tokens visuales: emite una rejilla de 15 × 60 tokens decodificables por el tokenizador IBQ.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues segun la informacion disponible.

## Casos de uso

- Mejora de politicas roboticas existentes: se puede insertar WAP como preprocesador de observaciones para una politica congelada, reescribiendo la imagen actual con apariencia limpia antes de cada consulta, como se hizo en RoboTwin 2.0 con π0.5.
- Simulacion con condiciones de iluminacion controladas: dado un prompt que describa espacio de trabajo, fondo e iluminacion, WAP genera observaciones consistentes con esas condiciones, util para aumentar la robustez de politicas frente a variaciones visuales.
- Generacion de datos sinteticos de entrenamiento: a partir de mapas de profundidad y referencias limpias se pueden producir pares RGB-depth para aumentar datasets de robotica sin capturas reales adicionales.
- Evaluacion de robustez de politicas: al reescribir observaciones con distintas referencias o descripciones, se puede medir la sensibilidad de una politica a cambios de apariencia.
- Reconstruccion de escenas multi-camara: el modelo alinea las vistas superior y de ambas munecas en un solo lienzo, util para sistemas de teleoperacion o visualizacion.
- Investigacion en generacion condicionada por profundidad: sirve como banco de pruebas para modelos image-to-image con control geometrico explicito en entornos roboticos.
- Prototipado de pipelines de robotica en simulacion: el ejemplo de inferencia de una sola imagen permite validar el flujo completo (tokenizador, FlashAR, decodificador) antes de desplegar en lazo cerrado.

## Benchmarks y rendimiento

| Benchmark | Politica | Observaciones baseline | Observaciones WAP | Delta |
|---|---|---|---|---|
| RoboTwin 2.0 (50 tareas, 100 episodios/tarea) | π0.5 | 2.298/5.000 (45,96 %) | 3.078/5.000 (61,56 %) | +15,60 pp |

La evaluacion usa los resultados baseline oficiales para las mismas semillas. El resultado principal emplea una referencia limpia del conjunto de entrenamiento emparejada por tarea. La tasa de exito disminuyo en 10 de las 50 tareas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el despliegue original presupuesta 88 GiB para FlashAR y 16 GiB para el tokenizador de vision IBQ, en dos GPUs separadas.
- GPUs recomendadas: se requieren al menos dos GPUs; la configuracion de referencia usa CUDA_VISIBLE_DEVICES=0,1. Por el presupuesto de memoria, se necesitan GPUs de clase A100 80 GB o H100 para el modulo FlashAR.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en BF16 con el checkpoint completo de 37,5 mil millones de parametros.
- Opciones de despliegue: el repositorio de inferencia incluye un parche para vLLM y un runner especifico (tools/infer_robotwin38b_image.py). No se mencionan llama.cpp, Ollama ni TGI.
- Entorno: Linux, Python 3.12, driver compatible con CUDA 12.8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAP (EmbodiedCity) | 37,5 B | no disponible | Image-to-image condicionado por profundidad para robotica | Apache 2.0 | Pesos en HF |
| Emu3.5-VisionTokenizer (BAAI) | no disponible | no disponible | Tokenizador de vision (componente auxiliar) | no disponible | Pesos en HF (revision fijada) |
| Xiaomi-Robotics-U0 (UNIS) | no disponible | no disponible | Arquitectura base generativa | no disponible | Referenciado como upstream |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la informacion proporcionada. La comparativa se limita a la relacion de dependencia arquitectonica: WAP reutiliza UNIS como base y Emu3.5-VisionTokenizer como decodificador visual.

## Limitaciones y advertencias

- El checkpoint corresponde al paso 2000; no se puede continuar el entrenamiento exacto por falta de optimizador, estado maestro FP32 y RNG.
- Las observaciones se renderizan de forma independiente en cada consulta, por lo que pueden producirse parpadeos (flicker) entre fotogramas sucesivos en lazo cerrado.
- La profundidad por si sola no determina el color; la evaluacion suministro una descripcion por episodio con informacion de espacio de trabajo, fondo e iluminacion. Sin ese texto, el rendimiento puede degradarse.
- La eleccion de la referencia limpia afecta a los resultados; el resultado principal usa referencias del conjunto de entrenamiento emparejadas por tarea.
- La tasa de exito disminuyo en 10 de las 50 tareas evaluadas, lo que indica que la mejora no es universal.
- Los resultados son de simulacion (RoboTwin 2.0); no se reportan validaciones en robot real.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de un tokenizador externo (Emu3.5-VisionTokenizer) cuya licencia no se detalla en la informacion disponible.
- El despliegue requiere dos GPUs y un parche de vLLM, lo que anade complejidad operativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmbodiedCity/WAP
- Dataset: https://huggingface.co/datasets/EmbodiedCity/WAP
- Paper (arXiv): https://arxiv.org/abs/2612.03472v2
- Pagina del proyecto: https://embodiedcity.github.io/WAP/
- Resultados de evaluacion: https://embodiedcity.github.io/WAP/#results
- Codigo en GitHub: https://github.com/EmbodiedCity/WAP.code
- Tokenizador de vision (BAAI): https://huggingface.co/BAAI/Emu3.5-VisionTokenizer/tree/a5c45bdb8084763048e094ae124778bfeca7d5ee
