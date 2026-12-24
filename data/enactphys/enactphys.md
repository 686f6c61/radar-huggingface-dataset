# EnactPhys/EnactPhys

## Resumen

EnactPhys es un modelo de generacion de video con control fisico que permite guiar la sintesis mediante estados de objetos e interacciones fisicas que evolucionan a lo largo del tiempo. Lo desarrolla el equipo EnactPhys (autores anonimos en la model card), en el marco de un trabajo presentado como ICLR 2027, y se distribuye a traves de Hugging Face junto con el codigo y el conjunto de datos PhysDelta.

El modelo se construye como un fine-tuning sobre Wan2.2-TI2V-5B de Wan-AI, un modelo difusion de video texto-a-video/imagen-a-video de aproximadamente 5.000 millones de parametros. EnactPhys anade un codificador de masa basado en MLP y bloques de inyeccion en las capas 10 a 17 del transformer para condicionar la generacion con estados de objetos y parametros fisicos, en lugar de depender solo de la descripcion textual.

Es relevante porque propone un paradigma de control de video que explicita la fisica de los procesos (masas, interacciones entre objetos, evolucion temporal de estados), algo poco comun frente a los modelos texto-a-video convencionales. La model card publica ocho checkpoints, incluyendo baselines (text-only, ControlNet, Phantom) y variantes de ablacion para reproducir los experimentos del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video basado en Wan2.2-TI2V-5B (transformer) con codificador de masa MLP y bloques de inyeccion en capas 10-17 |
| Parametros totales | No disponible de forma explicita; hereda los ~5.000 millones del modelo base Wan2.2-TI2V-5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el contexto es espacial y temporal: por defecto 49 fotogramas a 768x448) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible; la model card indica que no se ha asignado una licencia especifica del proyecto y se heredan las del modelo base y terceros |
| Formato de pesos | safetensors (archivos `trainable_model.safetensors` y `physics.safetensors`; manifiesto en `weights_manifest.json`) |

## Arquitectura y entrenamiento

EnactPhys parte de Wan2.2-TI2V-5B, un modelo de difusion de video basado en transformer. Sobre ese base se incorpora un codificador de masa implemented como MLP y bloques de inyeccion que actuan en las capas 10 a 17 del transformer base, lo que permite condicionar la generacion con estados de objetos y parametros fisicos que evolucionan durante el video. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset de entrenamiento.

La informacion disponible indica que el proyecto incluye un pipeline de datos propio (PhysDelta) y utilidades para convertir clips propios, ademas de instrucciones de reproduccion. Los checkpoints distribuidos cubren el modelo principal EnactPhys, baselines como Wan text-only, Wan con ControlNet y Phantom, y variantes de ablacion: modelado de estado lineal orientado a objetos, atencion estado-tiempo todo-a-todo, sin atencion temporal y sin interaccion entre objetos. No se menciona el uso de RLHF o DPO en la model card.

## Capacidades

- Generacion de video condicionada por estados fisicos y parametros controlables.
- Generacion texto-a-video e imagen-a-video a partir del modelo base Wan2.2-TI2V-5B.
- Control de evolucion temporal de estado de objetos.
- Modelado de interaccion entre objetos.
- Configuracion por defecto de 49 fotogramas a 768x448 con 30 pasos de muestreo y CFG 1.2.
- Ejecucion de procesos fisicos evolutivos en dominios como juegos de fisica y reproduccion de escenarios Physics-IQ.
- Soporte de entrenamiento y fine-tuning sobre datos propios mediante el pipeline de datos del proyecto.
- Sin capacidades de tool calling, agentes o multilingues declaradas.

## Casos de uso

- Educacion y demostraciones de fisica: generar videos de procesos fisicos (colisiones, masas, movimiento de objetos) con parametros controlados para ilustrar conceptos en clases o entornos interactivos.
- Investigacion en modelos generativos: evaluar el efecto del condicionamiento por estado fisico usando las variantes de ablacion y los benchmarks Physics-IQ y MORPHEUS incluidos en el repositorio.
- Simulacion y pre-visualizacion cinematografica: producir clips que respeten reglas fisicas de masa e interaccion antes de pasar a un render final, reduciendo iteraciones de VFX.
- Generacion de datos sinteticos para entrenamiento: crear videos etiquetados con estados fisicos controlados para entrenar modelos de vision por computador o detectores de eventos.
- Diseno en robotica y simulacion de manipulacion de objetos: generar video de referencia de interacciones fisicas controladas para documentar o comunicar comportamientos esperados.
- Reproduccion de resultados y desarrollo de nuevos controles fisicos: usar el pipeline `scripts/generate_physdelta.py` con las trayectorias `real/parameter_control` y checkpoints publicados para validar configuraciones antes de entrenar modelos propios.
- Generacion creativa controlada: producir secuencias de video con restricciones de masa y velocidad para proyectos artisticos o publicitarios donde se necesita un resultado fisicamente coherente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a documentacion de evaluacion en el repositorio (PhysDelta-Real parameter control, Physics-IQ, MORPHEUS scoring y screening, calidad de video y verosimilitud fisica, mediciones registradas), pero no incluye cifras numericas en el texto disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El repositorio de pesos ocupa 6,7 GB en safetensors; por el tamano del modelo base (~5.000 millones de parametros), se espera que la inferencia en precision completa requiera del orden de decenas de GB de VRAM, coherente con un modelo de difusion de video de ese tamano.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el modelo base, se puede asumir que GPUs de datacenter (A100, H100) son las mas adecuadas, sin que el autor lo confirme.
- Consumer GPU: no disponible confirmacion. Las cuantizaciones no estan documentadas en la model card.
- Despliegue: scripts de Python del repositorio (`scripts/generate_physdelta.py`) sobre PyTorch; no se listan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la configuracion por defecto usa 30 pasos de muestreo con CFG 1.2 para 49 fotogramas a 768x448.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnactPhys | ~5.000 millones (base Wan2.2-TI2V-5B) | 49 fotogramas, 768x448 por defecto | Estados de objetos e interacciones fisicas | No disponible (heredada del base) | Hugging Face (EnactPhys/EnactPhys) |
| Wan2.2-TI2V-5B (base) | ~5.000 millones | Configurable | Texto/imagen | Segun el modelo base de Wan-AI | Hugging Face |
| Wan ControlNet (baseline incluido) | ~5.000 millones | Configurable | ControlNet | Segun base | Checkpoint en el mismo repo |
| Phantom (baseline incluido) | ~5.000 millones | Configurable | Control fisico | Segun base | Checkpoint `phantom/physics.safetensors` |

La comparativa se limita a los modelos que la model card menciona como base o baselines; no se aportan datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Licencia no asignada: la model card indica explicitamente que no se ha asignado una licencia especifica del proyecto; el uso comercial queda sujeto a la licencia del modelo base Wan2.2-TI2V-5B y de terceros, que no se detalla en la informacion disponible.
- Idiomas: el modelo esta etiquetado solo para ingles; no se declara soporte multilingue.
- Autoria anonima: la model card identifica a "Anonymous Authors", lo que suele indicar una publicacion en revision; la revision por pares o la estabilidad del proyecto no estan confirmadas.
- Riesgo de alucinacion: al ser un modelo de difusion de video, puede generar contenido fisicamente incoherente o no fiel a la condicion fisica; no se proporcionan tasas de error ni evaluaciones cuantitativas en el texto disponible.
- Sesgos: no se documentan en la model card; hereda los sesgos de los datos de entrenamiento del modelo base y del dataset PhysDelta.
- Requisitos de computo: no se publican guias de cuantizacion ni limites de VRAM, lo que dificulta la planificacion de despliegue en produccion.
- Contexto y duracion: la configuracion por defecto limita la salida a 49 fotogramas a 768x448; no se documentan capacidades para videos mas largos.
- Dependencias: requiere descargar el modelo base Wan2.2-TI2V-5B y el checkpoints adicional, ademas de seguir el guide de reproduccion del repositorio; la integridad de la reproducion depende de las versiones de las dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EnactPhys/EnactPhys
- Web del proyecto: https://enactphys.github.io/
- Codigo: https://github.com/EnactPhys/EnactPhys
- Dataset PhysDelta: https://huggingface.co/datasets/EnactPhys/PhysDelta
- Guia de reproduccion: https://github.com/EnactPhys/EnactPhys/blob/main/docs/reproduction.md
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
