# aegean-ai/picovla-d-clawgrab-bc

## Resumen

PicoVLA-D ClawGrab BC es un modelo de política visomotora (VLA, Vision-Language-Action) de la familia PicoVLA-D desarrollado por aegean-ai. Se ha entrenado mediante clonación de comportamiento (*behavioral cloning*) sobre demostraciones del operador ClawGrab, con condicionamiento FiLM activado. El repositorio contiene pesos en formato safetensors bajo licencia Apache 2.0.

El interés del modelo reside en su tamaño extremadamente reducido: los metadatos del Hub indican 915.853 parámetros en los pesos, lo que lo sitúa en la categoría de políticas ligeras para control robótico o agentes de manipulación, aptas para ejecutarse en hardware de bajos recursos o embebido. El autor reporta una pérdida final de entrenamiento de 1,2607 y un tiempo de entrenamiento de aproximadamente 106 segundos.

La información pública disponible es muy limitada: no se documentan la arquitectura interna, el número de tokens de contexto, los idiomas ni los resultados de evaluación, por lo que esta ficha refleja únicamente los datos verificables del repositorio y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLA de la familia PicoVLA-D; condicionamiento FiLM activado) |
| Parametros totales | 915.853 (según metadatos de pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PicoVLA-D de aegean-ai, orientada a políticas visomotoras de tipo Vision-Language-Action. La model card indica que el entrenamiento se realizó mediante clonación de comportamiento sobre demostraciones del operador ClawGrab y que el condicionamiento FiLM (Feature-wise Linear Modulation) está activado, lo que sugiere que la política condiciona sus representaciones internas mediante modulación afín de características, probablemente a partir de la observación visual y/o de instrucciones.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas más allá del mencionado FiLM. El autor reporta una pérdida de 1,2607122831808117 tras 105,94694018363953 segundos de entrenamiento, sin especificar hardware, número de épocas ni tamaño del conjunto de demostraciones.

## Capacidades

- Generación de acciones de control para tareas de manipulación robótica aprendidas por imitación del operador ClawGrab.
- Condicionamiento mediante FiLM sobre las representaciones de la política.
- Ejecución de políticas visomotoras de muy bajo coste computacional (menos de 1 millón de parámetros).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no documentadas; la naturaleza VLA implica entrada visual, pero no se detalla en la model card.

## Casos de uso

- Control de pinza robótica en tareas de agarre: el modelo se entrenó específicamente sobre demostraciones del operador ClawGrab, por lo que su uso más directo es replicar la política de agarre en un brazo robótico equipado con pinza, ejecutando la política en un microcontrolador o SBC por su reducido tamaño.
- Prototipado rápido de políticas de imitación: con 915.853 parámetros y un entrenamiento de ~106 segundos, sirve como base para experimentar con clonación de comportamiento y condicionamiento FiLM antes de escalar a modelos mayores.
- Investigación en VLA de bajo coste: útil en laboratorios con presupuesto reducido de GPU para estudiar el efecto de FiLM en políticas visomotoras pequeñas.
- Evaluación comparativa de políticas ligeras: puede emplearse como línea base (*baseline*) en estudios de políticas VLA compactas frente a modelos de mayor tamaño.
- Despliegue en robótica educativa: su tamaño permite integrarlo en plataformas de aprendizaje con hardware embebido (Jetson Nano, Raspberry Pi con acelerador) para demostraciones de imitación.
- Integración en pipelines de simulación: al ser safetensors y Apache 2.0, puede cargarse en entornos de simulación robótica (por ejemplo, MuJoCo o Isaac Sim) para validar la política antes de transferirla a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Loss (entrenamiento) | 1,2607122831808117 |
| Tiempo de entrenamiento (s) | 105,94694018363953 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precisión completa (915.853 parámetros × 4 bytes ≈ 3,7 MB), más el coste del codificador visual si forma parte del pipeline, que no se documenta.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe en CPU y en aceleradores embebidos.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en iGPU y CPU.
- Opciones de despliegue: carga directa con `safetensors` en PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no son formatos orientados a políticas VLA).
- Latencia y throughput estimados: no disponibles; el tamaño sugiere latencias de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría (políticas VLA de menos de 1 millón de parámetros entrenadas por clonación de comportamiento). Los datos públicos de modelos comparables como OpenVLA, Octo o Diffusion Policy no son directamente equiparables en tamaño ni en tarea, y no se han proporcionado métricas de evaluación de este modelo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PicoVLA-D ClawGrab BC | 915.853 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse por imitación de un único operador (ClawGrab), la política hereda los sesgos y estilo de ese demostrador.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de generalización pobre fuera de la distribución de las demostraciones de entrenamiento.
- Limitaciones de contexto o idioma: no se documenta ventana de contexto ni idiomas; la model card no incluye información al respecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- Caveats para producción: el repositorio tiene 54 descargas y 0 likes, con tamaño de repo de 0,0 GB y sin pipeline declarado; no hay evaluación publicada, ni dataset, ni código de inferencia documentado. El uso en producción requeriría validación propia y reconstruir el pipeline de observación (cámara, estado del robot) que el autor no detalla.
- La métrica de pérdida reportada (1,2607) no es interpretable sin conocer la función de pérdida y el conjunto de validación.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-bc
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
