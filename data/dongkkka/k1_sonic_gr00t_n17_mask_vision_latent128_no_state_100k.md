# Dongkkka/k1_sonic_gr00t_n17_mask_vision_latent128_no_state_100K

## Resumen

K1 SONIC GR00T N1.7 es un modelo visión-lenguaje-acción (VLA) especializado en control robótico, desarrollado por el usuario Dongkkka como ajuste fino del modelo base NVIDIA GR00T-N1.7-3B. El modelo traduce una imagen RGB de cámara en la cabeza del robot junto con una instrucción en lenguaje natural a una secuencia de tokens latentes SONIC que un decodificador específico del robot Robotis K1 convierte en comandos motores a 50 Hz. Resuelve el problema de dotar a un robot humanoide concreto de una política de manipulación guiada por instrucciones, partiendo de un modelo fundacional de NVIDIA entrenado sobre Cosmos.

El ajuste se realizó en dos fases: primero se afinaron las dos últimas capas de lenguaje y los dos últimos bloques visuales del VLM durante 2.000 pasos usando máscaras de caja y de mano; después se congeló el VLM y se entrenó la política de acción con RTC (Real-Time Chunking) durante 100.000 pasos. El resultado es un checkpoint de aproximadamente 3.144 millones de parámetros (12,6 GB en safetensors) que predice 30 pares de tokens SONIC de 64 dimensiones, con 20 ms de separación entre los dos tokens de cada par.

La relevancia de este modelo es acotada pero concreta: demuestra una receta de ajuste fino reproducible sobre GR00T N1.7 para un robot específico, con una modalidad de estado vacía (el decodificador nativo del K1 gestiona su propio historial de estado) y una innovación interesante como es el uso de máscaras para dirigir la atención visual durante el ajuste. No es un modelo de propósito general, sino un artefacto de investigación para un robot y una tarea concretos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de NVIDIA GR00T N1.7 (transformer multimodal con política de acción RTC) |
| Parámetros totales | 3.144.016.000 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (las instrucciones son en lenguaje natural, idioma no especificado) |
| Licencia | NVIDIA Open Model License (etiquetada como "other" en el repo) |
| Formato de pesos | safetensors (tres shards más índice) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T N1.7, un sistema visión-lenguaje-acción construido sobre NVIDIA Cosmos que combina un backbone VLM con un cabezal de política de acción. En este ajuste concreto, la política de acción emplea RTC (Real-Time Chunking) en tiempo de entrenamiento. La entrada es una única imagen RGB de la cabeza del robot más una instrucción en lenguaje natural; la modalidad de estado de GR00T se deja vacía, de modo que el decodificador nativo del K1 SONIC utiliza su propio historial de estado del robot. La salida son 30 pares de tokens SONIC de 64 dimensiones, con los dos tokens de cada par separados 20 ms, consumidos por el decodificador a 50 Hz.

El entrenamiento se dividió en dos etapas. En la primera, de 2.000 pasos, se afinaron las dos últimas capas de lenguaje y los dos últimos bloques visuales del VLM utilizando máscaras de caja y de mano para guiar la atención visual. En la segunda, el VLM resultante se congeló y se entrenó la política de acción RTC durante 100.000 pasos. El split de entrenamiento de acción contiene 90 demostraciones, mientras que el ajuste visual con máscaras usó las 100 episodios fuente, incluidos los 10 reservados para evaluación de la política de acción; esos 10 episodios se mantienen fuera de la supervisión de acción. El manifiesto de entrenamiento (`experiment_cfg/tt_rtc_training_manifest.json`) documenta el esquema de modalidades y el rango de retardo entrenado.

## Capacidades

- Generación de acciones robóticas: predice secuencias de tokens latentes SONIC a partir de una imagen y una instrucción.
- Comprensión de instrucciones en lenguaje natural para guiar la manipulación.
- Percepción visual guiada por máscaras: el ajuste con máscaras de caja y de mano sesga la atención hacia regiones relevantes.
- Control a 50 Hz mediante el decodificador nativo del robot K1 SONIC.
- Política de acción con RTC (Real-Time Chunking) entrenada explícitamente.
- Modalidad de estado vacía: delega el historial de estado al decodificador del robot.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo es una política reactiva de un solo paso por inferencia.
- Capacidades multilingües: no disponible.
- Capacidades especiales: predicción de 30 pares de tokens de 64 dimensiones con separación temporal de 20 ms.

## Casos de uso

- Manipulación guiada por instrucciones en el robot Robotis K1: el modelo recibe la imagen de la cámara de cabeza y una orden como "coge la caja" y emite los tokens SONIC que el decodificador del K1 traduce en movimiento a 50 Hz. Es adecuado porque fue ajustado específicamente sobre demostraciones de ese robot.
- Investigación en políticas VLA: sirve como checkpoint de referencia para estudiar el efecto del ajuste con máscaras visuales frente al ajuste estándar, ya que la receta de dos fases está documentada en la model card.
- Evaluación de RTC en robótica: al haberse entrenado la política con Real-Time Chunking, permite medir latencia y estabilidad de ejecución en tareas de manipulación con el K1.
- Replicación de recetas de ajuste fino: el manifiesto de entrenamiento y la estructura de pesos permiten reproducir el pipeline sobre GR00T N1.7 con otros robots o tareas.
- Simulación en MuJoCo: la etiqueta mujoco sugiere que el modelo se ha validado o se puede validar en un entorno simulado antes de desplegarlo en hardware.
- Generación de datos sintéticos de trayectorias: las predicciones de tokens SONIC pueden usarse para aumentar el conjunto de demostraciones de un robot K1 en investigación.
- Benchmarking de modelos fundacionales de robótica: comparar este ajuste con el GR00T N1.7 base en las mismas 10 tareas reservadas permite cuantificar la ganancia del ajuste específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona 10 episodios reservados para evaluación de la política de acción, pero no reporta métricas numéricas sobre ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 12,6 GB solo para los pesos en safetensors; con overhead de activaciones y del runtime Isaac-GR00T N1.7, se recomienda un mínimo de 24 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en precisión original; GPUs con menos de 24 GB requerirían cuantización, no publicada.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en precisión original; en GPUs de 16 GB no está garantizado sin cuantización.
- Opciones de despliegue: runtime Isaac-GR00T N1.7 (requerido según la model card, con soporte para modalidad de estado vacía y los dos campos de acción SONIC absolutos); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no están orientados a políticas VLA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K1 SONIC GR00T N1.7 (este) | 3.144 M | no disponible | VLA ajustado a robot K1 | NVIDIA Open Model License | Hugging Face, 24 descargas |
| NVIDIA GR00T-N1.7-3B | ~3.000 M (según nombre) | no disponible | VLA fundacional | NVIDIA Open Model License | Hugging Face (modelo base) |
| Otros VLA de tamaño similar (p. ej. OpenVLA, RT-2) | no disponible en la información | no disponible | VLA | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. El único punto de referencia directo es el modelo base NVIDIA GR00T-N1.7-3B, del que este checkpoint es un ajuste fino.

## Limitaciones y advertencias

- Especialización extrema: solo funciona con el robot Robotis K1 y su decodificador SONIC; no es reutilizable en otros robots sin reentrenamiento.
- Dependencia del runtime Isaac-GR00T N1.7: requiere una versión concreta del framework con soporte para modalidad de estado vacía y los dos campos de acción SONIC absolutos.
- Conjunto de entrenamiento muy pequeño: 90 demostraciones para la política de acción, lo que limita la generalización a condiciones no vistas.
- Fuga potencial en la evaluación visual: el ajuste con máscaras usó los 10 episodios reservados para evaluación de la política, aunque no para supervisión de acción; conviene interpretar con cautela cualquier resultado sobre esos episodios.
- Riesgo de alucinación motora: como política reactiva, puede generar trayectorias no válidas ante instrucciones fuera de distribución o imágenes atípicas.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas: no se especifica qué idioma o idiomas aceptan las instrucciones.
- Licencia: NVIDIA Open Model License, con posibles restricciones para uso comercial; debe revisarse el archivo LICENSE del repositorio antes de un despliegue en producción.
- Sin cuantizaciones publicadas: el despliegue en hardware de menos de 24 GB de VRAM no está soportado de forma documentada.
- Madurez: 24 descargas y 0 likes indican un artefacto de investigación reciente, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dongkkka/k1_sonic_gr00t_n17_mask_vision_latent128_no_state_100K
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: incluida en el archivo LICENSE del repositorio
- Manifiesto de entrenamiento: `experiment_cfg/tt_rtc_training_manifest.json` dentro del repositorio
- Repositorio Isaac-GR00T: no disponible en la información proporcionada
- Paper o blog de GR00T N1.7: no disponible en la información proporcionada
