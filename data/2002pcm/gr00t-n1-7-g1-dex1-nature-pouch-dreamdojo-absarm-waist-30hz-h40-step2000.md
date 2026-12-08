# 2002pcm/gr00t-n1.7-g1-dex1-nature-pouch-dreamdojo-absarm-waist-30hz-h40-step2000

## Resumen

Este repositorio contiene un checkpoint de ajuste fino del modelo fundacional de robótica NVIDIA GR00T N1.7-3B, especializado en manipulación de bolsas con el robot humanoide Unitree G1 equipado con pinzas Dex1. El autor, 2002pcm, parte de un checkpoint previo (Nature Fliptable paso 13.000) y lo ajusta durante 2.000 pasos adicionales sobre clips del dataset Nature Pouch DreamDojo. Se trata de un modelo visión-lenguaje-acción (VLA) de 3.144.016.000 parámetros que traduce observaciones visuales y un prompt de tarea en comandos motores absolutos.

La relevancia de este checkpoint es doble: por un lado demuestra el flujo de trabajo de ajuste fino de un modelo VLA de NVIDIA sobre un embodiment concreto (G1 con cintura móvil y pinzas Dex1), y por otro documenta de forma inusualmente detallada el contrato de despliegue: cámaras, dimensiones del vector de estado, orden de las acciones, frecuencia y horizonte. El modelo resuelve la tarea "pick and place the pouch" con control de la guiñada de la cintura, algo que muchos checkpoints de manipulación dejan fijo.

El modelo se distribuye en formato safetensors, ocupa 12,6 GB en el repositorio y hereda la licencia NVIDIA Open Model License del modelo base. Al estar construido sobre Cosmos, comparte la pila de entrenamiento y el procesador de NVIDIA GR00T N1.7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) basada en NVIDIA GR00T N1.7 y Cosmos |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de acción con horizonte de 40 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors |
| Tarea | Manipulación robótica: "pick and place the pouch" |
| Embodiment | Unitree G1 con pinzas Dex1 y cintura móvil (tag `new_embodiment`) |
| Cámaras | `cam_left_high`, `cam_left_wrist`, `cam_right_wrist` |
| Vector de estado | 46 valores (incluye guiñada, alabeo y cabeceo medidos de la cintura) |
| Vector de acción | 17 objetivos absolutos: brazo izq. 7, brazo der. 7, pinzas Dex1 1+1, guiñada de cintura 1 |
| Índice de guiñada de cintura | 16 (radianes, guiñada negativa gira a la derecha) |
| Frecuencia y horizonte | 30 Hz, 40 pasos |
| Vídeo de entrenamiento | 10 Hz, cada observación se repite en tres filas de acción |
| Contrato de despliegue | `ikea_naturepouchnew` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint NVIDIA GR00T N1.7-3B, un modelo VLA que combina un codificador visual, un componente de lenguaje y un cabezal de acciones, construido sobre la pila NVIDIA Cosmos (Cosmos Reason2 aparece como referencia en la model card). El autor parte del checkpoint Nature Fliptable paso 13.000 y continúa el entrenamiento 2.000 pasos sobre clips de Nature Pouch DreamDojo, con un total de 4.380 clips de entrenamiento procedentes de 18 grabaciones fuente y 660 clips de validación de 3 grabaciones.

El detalle técnico más relevante es el tratamiento de la cintura: la acción de guiñada proviene del comando originalmente grabado, no de una inferencia derivada, y el vector de estado de 46 valores incluye guiñada, alabeo y cabeceo medidos. El vídeo se muestrea a 10 Hz mientras que las acciones se emiten a 30 Hz, de modo que cada observación se mantiene durante tres filas de acción. La pérdida de validación final fue de 0,09072. El autor reporta una evaluación offline sobre 48 ventanas de las tres grabaciones reales reservadas, con tres semillas de inferencia por ventana: el error absoluto medio en los primeros ocho pasos de salida fue de 2,06 grados para la guiñada de cintura, frente a 1,40 grados del baseline que mantiene el ángulo medido. No se documentan detalles sobre RLHF, DPO ni composición lingüística del dataset.

## Capacidades

- Generación de acciones motoras absolutas para un robot humanoide Unitree G1 con pinzas Dex1.
- Control de guiñada de cintura además de ambos brazos y pinzas (17 dimensiones de acción).
- Condicionamiento por prompt de tarea en lenguaje natural (la tarea entrenada es "pick and place the pouch").
- Fusión de tres vistas de cámara: vista alta izquierda y muñecas izquierda y derecha.
- Consumo de estado propioceptivo de 46 valores, incluyendo orientación medida de la cintura.
- Operación a 30 Hz con horizonte de predicción de 40 pasos.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación de bolsas en entorno de laboratorio: el checkpoint ejecuta la tarea "pick and place the pouch" sobre el G1 con Dex1, adecuado para reproducir el experimento del autor con el contrato `ikea_naturepouchnew`.
- Investigación en ajuste fino de modelos VLA: sirve como punto de partida documentado (paso 13.000 de Nature Fliptable más 2.000 pasos) para estudiar el efecto del ajuste sobre un embodiment concreto.
- Estudio de control de cintura en humanoides: al incluir la guiñada como acción (índice 16) y comparar contra el baseline de mantener el ángulo medido, permite analizar si el modelo aporta valor frente a un control trivial.
- Evaluación de robustez multi-semilla: el autor reporta tres semillas de inferencia por ventana, lo que facilita replicar análisis de varianza en la predicción de acciones.
- Benchmark de políticas de manipulación bimanual: con 17 acciones absolutas y tres cámaras, es un caso de prueba para pipelines de evaluación de políticas VLA.
- Docencia y demostraciones de robótica: el desglose explícito de cámaras, estado y acciones facilita integrarlo en prácticas de laboratorio con Isaac-GR00T N1.7.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Pérdida de validación final | 0,09072 | Validación del ajuste fino |
| Error absoluto medio de guiñada de cintura (primeros 8 pasos) | 2,06 grados | 48 ventanas, 3 grabaciones reservadas, 3 semillas |
| Error del baseline (mantener ángulo medido) | 1,40 grados | Mismas ventanas |
| Clips de entrenamiento | 4.380 | 18 grabaciones fuente |
| Clips de validación | 660 | 3 grabaciones fuente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son evaluaciones offline del autor, no despliegues reales en robot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 12,6 GB en safetensors, lo que da una cota inferior orientativa para cargar los pesos en precisión nativa.
- GPU recomendadas: no disponible; por el tamaño (3,1B parámetros) y la pila NVIDIA GR00T/Cosmos, es esperable que requiera GPU con soporte CUDA, pero no se documenta.
- ¿Cabe en GPU de consumo? No disponible; no se especifica cuantización ni requisitos mínimos.
- Opciones de despliegue: el autor indica usar Isaac-GR00T N1.7 con el procesador, el mapeo de embodiment y las estadísticas de normalización proporcionados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se especifica la frecuencia de control (30 Hz) y el horizonte (40 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T N1.7 G1 Dex1 pouch) | 3,14B | 40 pasos a 30 Hz | Manipulación de bolsa en G1 | NVIDIA Open Model License | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | 3B aprox. | no disponible | Modelo VLA fundacional multi-embodiment | NVIDIA Open Model License | Hugging Face |
| nvidia/Cosmos-Reason2-2B | 2B aprox. | no disponible | Razonamiento multimodal (componente de la pila) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, tarea y licencia.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado solo para la tarea "pick and place the pouch" sobre un embodiment concreto; no es un modelo generalista.
- Evaluación exclusivamente offline: las métricas de error de guiñada (2,06 grados) proceden de ventanas de validación, no de ejecución real en robot.
- El baseline trivial (mantener el ángulo medido) obtiene mejor error (1,40 grados) en la ventana corta evaluada, lo que cuestiona la ventaja del control aprendido de cintura en ese régimen.
- Riesgo de sobreajuste al dataset: 4.380 clips de 18 grabaciones y solo 660 de validación de 3 grabaciones; la generalización a escenas nuevas no está demostrada.
- Dependencia estricta del contrato de despliegue: cámaras, orden de estado (46 valores), orden de acciones (17, guiñada en índice 16) y normalización deben respetarse exactamente.
- Sin datos sobre sesgos, alucinación en el sentido lingüístico ni comportamiento fuera de distribución; el modelo no genera texto libre relevante.
- Licencia NVIDIA Open Model License: revisar los términos para uso comercial, redistribución y responsabilidad antes de producción.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de validación por terceros.
- Idiomas soportados no documentados; el prompt de tarea está en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/2002pcm/gr00t-n1.7-g1-dex1-nature-pouch-dreamdojo-absarm-waist-30hz-h40-step2000
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Componente Cosmos Reason2: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Dataset: 2002pcm/nature_pouch_dreamdojo_augmented (referenciado en la model card)
