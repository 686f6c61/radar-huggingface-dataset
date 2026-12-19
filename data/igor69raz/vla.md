# igor69raz/VLA

## Resumen

VLA es un checkpoint de robótica de tipo vision-language-action (VLA) publicado por el usuario igor69raz, obtenido mediante fine-tuning del modelo base NVIDIA GR00T-N1.5-3B. Está orientado a controlar el brazo robótico SO-101 en el simulador Isaac Sim y se distribuye en formato LeRobot, con pesos en safetensors y un tamaño de repositorio de 5,4 GB.

El modelo resuelve una tarea concreta de manipulación: recibe dos fotogramas RGB (redimensionados a 224×224), las seis posiciones articulares del brazo y una instrucción textual en inglés ("Pick up the purple cube and place it on the white napkin.") y devuelve una secuencia de 16 comandos para seis canales de acción. El fine-tuning se realizó sobre 906 episodios de simulación durante 3000 pasos.

Su relevancia es limitada pero clara: demuestra el flujo de adaptación de un modelo fundacional de robótica (GR00T N1.5) a un robot concreto de bajo coste como el SO-101, con una mejora medible de error de acción (MAE 7,93 frente a 36,02 del modelo base en 32 fragmentos retenidos). No hay descargas ni valoraciones registradas, lo que indica que es un experimento personal más que un artefacto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de NVIDIA GR00T-N1.5-3B; detalles internos de la arquitectura base no disponibles en la información proporcionada |
| Parámetros totales | No disponible explícitamente; el modelo base se denomina GR00T-N1.5-3B (3B por nombre) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (entrada multimodal: 2 imágenes RGB 224×224, 6 posiciones articulares y una instrucción textual) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (la instrucción de ejemplo está en inglés) |
| Licencia | NVIDIA License (license: other, license_name: nvidia-license) |
| Formato de pesos | safetensors (repositorio LeRobot, 5,4 GB) |

## Arquitectura y entrenamiento

El checkpoint es un fine-tuning de NVIDIA GR00T-N1.5-3B, un modelo fundacional de robótica que combina percepción visual, comprensión de instrucciones en lenguaje natural y generación de acciones motoras. La información proporcionada no detalla la arquitectura interna del modelo base (tipo de backbone, mecanismo de atención, número de capas), por lo que no es posible describirla con rigor.

El entrenamiento consistió en 3000 pasos sobre 906 episodios de simulación del robot SO-101 en Isaac Sim, para una única tarea de pick-and-place. El checkpoint incluye los procesadores guardados y las estadísticas de normalización calculadas sobre el conjunto de entrenamiento. El entorno verificado fue LeRobot 0.5.1, Transformers 5.3.0 y PyTorch 2.7.1 con CUDA, en Windows, usando SDPA y parches locales de compatibilidad entre LeRobot y Transformers 5. Para reproducir la carga hay que descargar la revisión fijada del modelo base (869830fc749c35f34771aa5209f923ac57e4564e) y pasarla como `base_model_path`. El SHA-256 de `model.safetensors` es `1162af8df0e6454715228800fdb5449af55ddda0f49f018bbc69d7e92dd2733f`.

## Capacidades

- Control robótico vision-language-action: genera secuencias de 16 comandos sobre 6 canales de acción a partir de dos imágenes RGB y el estado articular.
- Condicionamiento por instrucción textual en lenguaje natural (la instrucción de ejemplo está en inglés).
- Entrada multimodal: 2 fotogramas RGB a 224×224, 6 posiciones de articulación y texto.
- Integración con el ecosistema LeRobot (carga mediante el loader de LeRobot y el modelo base de NVIDIA).
- Normalización incluida: el checkpoint guarda estadísticas de normalización de la muestra de entrenamiento.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Pick-and-place en simulación con SO-101: el caso de uso directo para el que fue entrenado; el modelo ejecuta la instrucción "Pick up the purple cube and place it on the white napkin." en Isaac Sim devolviendo 16 comandos por paso.
- Evaluación de pipelines de fine-tuning VLA: sirve como referencia reproducible para medir cuánto mejora un modelo fundacional de robótica tras 3000 pasos de adaptación a un robot concreto (MAE 7,93 frente a 36,02 del base).
- Prototipado de control por lenguaje en robótica de bajo coste: permite experimentar con instrucciones textuales sobre un brazo SO-101 sin entrenar desde cero.
- Generación de datos sintéticos y aumento de dataset: al estar entrenado en Isaac Sim, puede usarse para comparar trayectorias simuladas frente a las de referencia en 32 fragmentos retenidos.
- Integración en flujos LeRobot: el checkpoint se carga con el loader de LeRobot y puede incorporarse a scripts de evaluación o despliegue existentes en ese ecosistema.
- Estudio de transferencia sim-a-real: como punto de partida para analizar la brecha entre el error de acción en simulación y el éxito real de agarre, que el autor declara no medido.

## Benchmarks y rendimiento

| Métrica | VLA (fine-tuned) | GR00T-N1.5-3B (base) |
|---|---|---|
| MAE de acciones (32 fragmentos retenidos) | 7,93 (unidades originales del dataset) | 36,02 |
| Tasa de agarres completados en simulación | No medida | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 5,4 GB en safetensors y el modelo base se denomina GR00T-N1.5-3B, por lo que se espera un requisito de VRAM en el orden de varios GB, sin cifra confirmada.
- GPU recomendadas: no disponible; el entorno verificado usó PyTorch 2.7.1 con CUDA y SDPA en Windows, sin GPU concreta indicada.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: LeRobot 0.5.1 con Transformers 5.3.0 y PyTorch 2.7.1 (CUDA); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLA (igor69raz) | Base 3B (nombre GR00T-N1.5-3B) | No disponible | MAE 7,93 en 32 fragmentos retenidos | NVIDIA License | Hugging Face, 0 descargas |
| NVIDIA GR00T-N1.5-3B | 3B (según nombre) | No disponible | MAE 36,02 en los mismos fragmentos | NVIDIA License | Modelo base en Hugging Face |
| Otros modelos VLA de robótica | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al modelo base del que deriva; no se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para una única tarea y un único robot (SO-101 en Isaac Sim); no hay evidencia de generalización a otras instrucciones, objetos o entornos.
- La tasa de éxito de agarre en simulación no se ha medido, por lo que el MAE bajo no garantiza ejecución correcta de la tarea.
- No hay validación en robot real documentada; la transferencia sim-a-real es una incógnita.
- El modelo base y el checkpoint están bajo NVIDIA License, con restricciones que deben revisarse antes de cualquier uso comercial.
- El autor indica que en su entorno fueron necesarios parches locales de compatibilidad entre LeRobot y Transformers 5, lo que puede afectar a la reproducibilidad.
- Riesgo de alucinación en la interpretación de instrucciones no entrenadas: no hay datos sobre comportamiento fuera de distribución.
- Sesgos conocidos: no disponibles.
- Idiomas: solo se documenta una instrucción de ejemplo en inglés; no hay información sobre otros idiomas.
- Repositorio sin descargas ni valoraciones; es un artefacto experimental, no un modelo validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/igor69raz/VLA
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.5-3B (revisión 869830fc749c35f34771aa5209f923ac57e4564e)
- Licencia NVIDIA: archivo LICENSE incluido en el repositorio
