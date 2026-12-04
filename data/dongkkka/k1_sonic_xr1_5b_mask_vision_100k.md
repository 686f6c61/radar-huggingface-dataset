# Dongkkka/k1_sonic_xr1_5b_mask_vision_100K

## Resumen

K1 SONIC XR-1 5B con ajuste fino de visión guiado por máscaras a 100K es un modelo de visión-lenguaje-acción (VLA) derivado por ajuste fino del modelo Xiaomi Robotics 1-5B (XR-1), publicado por el usuario Dongkkka. El modelo está orientado al control del robot humanoide Robotis K1 dentro del entorno de simulación MuJoCo, y traduce una imagen de cabeza en formato RGB, 23 ángulos articulares en radianes y una instrucción en lenguaje natural en secuencias de tokens de acción que consume un decodificador SONIC específico del robot.

El proceso de adaptación consta de dos etapas. En la primera se ajustaron las dos últimas capas de lenguaje del backbone Qwen3-VL y los dos últimos bloques visuales durante 2.000 pasos utilizando máscaras de cajas y de manos. En la segunda, el VLM resultante se congeló y se entrenaron 100.000 pasos de la etapa de acción sobre el robot K1 SONIC. Ambas etapas emplearon 90 episodios de origen y reservaron 10 episodios para evaluación.

El interés de esta ficha radica en que documenta un flujo de trabajo de ajuste fino sobre un VLA de robótica de código abierto con licencia Apache 2.0, con pesos separados por etapa (visión y acción) y un cargador de inferencia incluido. Es un modelo muy especializado, con 675,5 millones de parámetros en safetensors y un repositorio de 3,6 GB, pensado para experimentación en robótica más que para uso conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Qwen3-VL con cabezal de acción SONIC para el robot K1 |
| Parametros totales | 675.547.648 (pesos safetensors del repositorio; el modelo base XR-1 5B es de mayor tamaño) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`vision.safetensors` con 46 tensores del VLM y `model.safetensors` con 419 tensores de la etapa de acción) |

## Arquitectura y entrenamiento

El modelo parte del backbone Xiaomi Robotics 1-5B (XR-1), que integra un componente de visión-lenguaje basado en Qwen3-VL. Sobre ese backbone se aplica un ajuste fino en dos fases. La primera fase, de 2.000 pasos, ajusta las dos últimas capas de lenguaje de Qwen3-VL y los dos últimos bloques visuales utilizando máscaras de cajas delimitadoras y de manos como señal de supervisión adicional. La segunda fase congela el VLM resultante y entrena durante 100.000 pasos la etapa de acción sobre el robot K1 SONIC, produciendo 419 tensores de acción ajustados.

El conjunto de datos de ambas fases consta de 90 episodios de origen, con 10 episodios reservados para evaluación. Los pesos publicados conservan los valores FP32 originales y deben combinarse con la revisión base `ee21d52` del modelo XR-1 5B y con el fork de LocoManiLab en el commit `8598def`. El cargador incluido (`xr1_inference.K1XR1`) fusiona ambos ficheros con los pesos congelados de Xiaomi y expone una función `predict` que recibe la imagen RGB de cabeza en uint8, los 23 ángulos articulares en radianes según `policy.joint_order` y una instrucción de texto, devolviendo 30 tokens SONIC sucesivos de 64 dimensiones a 50 Hz para el decodificador del robot.

## Capacidades

- Percepción visual guiada por máscaras: procesa imágenes RGB de cabeza y fue ajustado con máscaras de cajas y de manos para mejorar la localización de objetos y manos relevantes para la manipulación.
- Control de robot humanoide: genera secuencias de 30 tokens SONIC de 64 dimensiones a 50 Hz para el decodificador del Robotis K1.
- Entrada multimodal combinada: integra imagen, estado propioceptivo (23 ángulos articulares en radianes) e instrucción en lenguaje natural en una única pasada.
- Seguimiento de instrucciones en lenguaje natural para tareas de manipulación y locomoción en simulación MuJoCo.
- Razonamiento viso-espacial heredado del backbone Qwen3-VL, limitado a la tarea de acción.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades multilingües ni modos especiales como thinking o audio.

## Casos de uso

- Investigación en manipulación robótica: el modelo permite reproducir el pipeline completo de un VLA sobre el robot K1 en MuJoCo, sirviendo como línea base para comparar variantes de ajuste fino con y sin máscaras visuales.
- Evaluación de percepción guiada por máscaras: al haberse entrenado con máscaras de cajas y manos, es adecuado para estudiar cómo la supervisión visual adicional afecta a la tasa de éxito en tareas de agarre y alcance.
- Control por instrucciones en lenguaje natural en simulación: un investigador puede enviar instrucciones textuales junto con la imagen de cabeza y el estado articular para generar trayectorias de 30 tokens a 50 Hz y medir la fidelidad del seguimiento.
- Desarrollo de decodificadores SONIC: los 30 tokens de 64 dimensiones a 50 Hz constituyen una interfaz concreta que permite entrenar o validar decodificadores de acción alternativos sin reentrenar el VLM.
- Reproducción de experimentos de ajuste fino en dos etapas: los pesos separados por etapa (`vision.safetensors` y `model.safetensors`) permiten aislar el efecto del ajuste visual frente al de la etapa de acción.
- Docencia y divulgación en robótica: el cargador incluido y la licencia Apache 2.0 facilitan su uso en cursos y talleres sobre VLA, siempre que se disponga de la revisión base y del fork de LocoManiLab.
- Pruebas de integración en pipelines de simulación: puede incorporarse a entornos MuJoCo con el robot K1 para validar protocolos de comunicación entre percepción, política y decodificador antes de trasladar el sistema a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 3,6 GB en FP32, por lo que la inferencia requiere al menos varios GB de VRAM, además de los pesos congelados del modelo base XR-1 5B que deben cargarse en paralelo.
- GPU recomendadas: no disponible. El autor exige un entorno CUDA con PyTorch, Transformers 4.57.1 y FlashAttention 2, lo que implica GPU NVIDIA compatible con FlashAttention 2.
- GPU de consumo: no se confirma que quepa en GPU de consumo; la necesidad de cargar el modelo base XR-1 5B junto con los pesos ajustados sugiere requisitos superiores a los de un modelo de 675 millones de parámetros aislado.
- Opciones de despliegue: el autor proporciona un cargador propio (`xr1_inference.K1XR1`) que requiere el fork de LocoManiLab, con `PYTHONPATH` apuntando a los directorios `xr1` y `xr1/tools`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la salida se genera a 50 Hz (30 tokens por llamada), pero no se publican medidas de latencia ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K1 SONIC XR-1 5B mask vision 100K | 675,5 M en safetensors (base XR-1 5B aparte) | no disponible | VLA para robot K1 en MuJoCo | Apache 2.0 | Hugging Face |
| Xiaomi Robotics 1-5B (XR-1) | 5 B (según denominación) | no disponible | VLA base de robótica | no disponible en la información | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo altamente especializado: solo genera tokens de acción para el robot K1 SONIC en MuJoCo; no es un modelo de propósito general ni un chatbot.
- Dependencia estricta de versiones: requiere Transformers 4.57.1, FlashAttention 2, la revisión base `ee21d52` del XR-1 5B y el fork de LocoManiLab en el commit `8598def`; cualquier desviación puede romper la carga de pesos.
- Procesador Qwen3-VL: es necesario cachear la revisión del procesador registrada en `config.json`, lo que añade un paso de configuración adicional.
- Conjunto de datos reducido: el ajuste se realizó sobre 90 episodios, con solo 10 para evaluación, lo que limita la generalización a escenarios no vistos.
- Riesgo de sobreajuste a la simulación: no se documenta validación en hardware real del Robotis K1, por lo que el comportamiento en el robot físico es incierto.
- Idiomas: no se especifican los idiomas soportados en las instrucciones de texto.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación; en un modelo de acción, el fallo se manifiesta como trayectorias incorrectas más que como texto erróneo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base XR-1 5B y el fork de LocoManiLab pueden tener condiciones propias que deben verificarse por separado.
- Repositorio con pocas descargas y sin likes: no hay evidencia de validación por parte de la comunidad ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dongkkka/k1_sonic_xr1_5b_mask_vision_100K
- Modelo base Xiaomi Robotics 1-5B (revisión `ee21d52`): https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-1-5B/tree/ee21d524b5c52ac961d941e1bc7d6d92836c3d5e
- Fork de LocoManiLab XR-1 (commit `8598def`): https://github.com/LocoManiLab/Xiaomi-Robotics-1/tree/8598deffcc560c4ca8aad616c82f925b248de8c1
