# Inception3D/AMoMo

## Resumen

AMoMo (The Future as a Query for World Motion Models) es un adaptador LoRA junto con una cabeza de predicción de trayectorias publicado por el grupo Inception3D sobre el modelo de difusión de vídeo Wan2.2-TI2V-5B. El modelo resuelve una tarea concreta de robótica: predecir una trayectoria 3D de 16 waypoints en coordenadas de cámara a partir de una observación RGB-D y una instrucción en lenguaje natural, con la opción de recibir un punto de imagen que indique la ubicación de contacto.

El checkpoint no es un modelo autonomo, sino un adaptador (`base_model_relation: adapter`) que se carga junto al backbone Wan2.2-TI2V-5B. El repositorio pesa aproximadamente 0,2 GB y contiene el archivo `step010000.safetensors`, que agrupa la cabeza de trayectoria y los adaptadores LoRA. Se distribuye con licencia CC-BY-4.0 y está etiquetado con el pipeline `robotics` y la tarea `trajectory-prediction`.

Su relevancia radica en el enfoque de formular la predicción de movimiento como una consulta al futuro dentro de un modelo de mundo generativo, lo que permite reutilizar un backbone de difusión de vídeo preentrenado en lugar de entrenar un predictor de trayectorias desde cero. El artículo asociado es arXiv:2612.29449.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA + cabeza de predicción de trayectorias sobre backbone de difusión Wan2.2-TI2V-5B |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador, 0,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (acepta instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`step010000.safetensors`) |

## Arquitectura y entrenamiento

AMoMo se construye como un adaptador sobre Wan2.2-TI2V-5B, un modelo de difusión texto-imagen-a-vídeo de 5.000 millones de parámetros. Sobre ese backbone se añaden adaptadores LoRA y una cabeza específica que produce una trayectoria de 16 waypoints en 3D expresada en coordenadas de cámara. La entrada combina una observación RGB-D con una instrucción textual y, de forma opcional, un punto de imagen que señala la localización de contacto.

El planteamiento del trabajo, según el título, consiste en tratar el futuro como una consulta ("the future as a query") dentro de un modelo de movimiento del mundo. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset `Inception3D/AMoMo`, ni sobre si se emplearon técnicas de RLHF o DPO. El checkpoint publicado corresponde al paso 10.000 (`step010000.safetensors`).

## Capacidades

- Predicción de trayectorias 3D: genera 16 waypoints en coordenadas de cámara a partir de una observación RGB-D.
- Condicionamiento por lenguaje: acepta instrucciones en lenguaje natural para definir el objetivo del movimiento.
- Condicionamiento por punto de contacto: permite especificar opcionalmente un punto en la imagen que indica dónde debe producirse el contacto.
- Integración multimodal RGB-D: consume información de profundidad junto con la imagen RGB.
- Tarea orientada a robótica: etiquetada con el pipeline `robotics` y la tarea `trajectory-prediction`.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas.

## Casos de uso

- Manipulación robótica guiada por lenguaje: un brazo robot recibe una instrucción como "coge la taza verde" junto con una imagen RGB-D y AMoMo devuelve la trayectoria de 16 waypoints que el controlador ejecuta para alcanzar el objeto.
- Selección de punto de contacto en tareas de agarre: el operador o un detector externo proporciona un punto de imagen sobre el objeto y el modelo genera la trayectoria hasta esa localización, útil en escenarios de pick-and-place.
- Planificación de movimiento en entornos domésticos: con una cámara RGB-D montada en el robot, el modelo predice la trayectoria en coordenadas de cámara para tareas como abrir cajones o alcanzar superficies.
- Investigación en modelos de mundo: el adaptador sirve como banco de pruebas para estudiar cómo un backbone de difusión de vídeo preentrenado puede reutilizarse para predecir movimiento físico en lugar de generar píxeles.
- Generación de datos de entrenamiento para políticas robóticas: las trayectorias predichas pueden usarse como demostraciones sintéticas o como referencia para evaluar políticas de imitación.
- Evaluación comparativa de predictores de trayectoria: al estar publicado como adaptador reproducible sobre Wan2.2-TI2V-5B, permite comparar el enfoque de "futuro como consulta" frente a predictores de trayectoria entrenados desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio contiene únicamente el adaptador (0,2 GB), pero la inferencia requiere cargar el backbone Wan2.2-TI2V-5B (5.000 millones de parámetros), por lo que la VRAM necesaria viene determinada por el modelo base.
- VRAM estimada: no disponible en la información proporcionada; para un backbone de 5B en precisión completa se requiere del orden de decenas de GB, y con cuantización podría reducirse, aunque no se especifican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo indicado en la model card descarga el checkpoint con `hf download` y lo ejecuta mediante el script `./example/run.sh` del repositorio de código, configurando las variables `AMOMO_WEIGHTS` y `WAN_ROOT`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de predicción de trayectorias condicionada por lenguaje sobre backbones de difusión.

## Limitaciones y advertencias

- El checkpoint es un adaptador: no funciona de forma aislada y depende de Wan2.2-TI2V-5B y del código del repositorio `wan-q4d` (rama `release/amomo`).
- La salida se limita a 16 waypoints en coordenadas de cámara; no se especifica si cubre trayectorias de mayor duración o en coordenadas del mundo.
- No se dispone de información sobre sesgos, tasas de alucinación ni robustez ante instrucciones ambiguas.
- El idioma de las instrucciones de lenguaje natural no está especificado.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo base Wan2.2-TI2V-5B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es un checkpoint reciente y poco validado por la comunidad.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento real en tareas de robótica no está cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/Inception3D/AMoMo
- Artículo (arXiv): https://arxiv.org/abs/2612.29449
- Página del proyecto: https://yubel426.github.io/AMoMo/
- Código: https://github.com/Inception3D/AMoMo
- Repositorio de código de inferencia (rama release/amomo): https://github.com/Yubel426/wan-q4d/tree/release/amomo
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Dataset: Inception3D/AMoMo (referenciado en la model card)
