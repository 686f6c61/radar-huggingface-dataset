# Jinyan0924/flux3-agibot-looped

## Resumen

`Jinyan0924/flux3-agibot-looped` es un ajuste fino del modelo de video `Jinyan0924/flux3-agibot-videoft`, que a su vez deriva de `black-forest-labs/flux-3-action-base`. Lo desarrolla el usuario Jinyan0924 y aplica una retroadaptación del esquema Looped Diffusion Transformer (Chng et al., 2026, arXiv:2609.40305) sobre una arquitectura DiT de 7B parámetros. El objetivo es la predicción de video en el dominio robótico: dado un conjunto de fotogramas pasados de la cámara de cabeza y una descripción textual, el modelo genera 33 fotogramas futuros a 15 fps con resolución 384×512.

La innovación principal es la división de los 33 bloques conjuntos del transformer en tres grupos (12 / 9 / 12), donde el grupo central de 9 bloques se ejecuta N = 4 veces con atención con compuertas por cabeza y supervisión profunda en cada salida. Esto reduce el coste de parámetros manteniendo profundidad efectiva, un patrón relevante para quien investiga eficiencia en modelos generativos de video y su aplicación a robótica.

El modelo se entrenó sobre AgiBot World Beta, un dataset robótico con licencia CC BY-NC-SA 4.0, y se distribuye únicamente para uso no comercial bajo la FLUX Kommunity License. El repositorio es muy pesado (2033,4 GB) porque incluye pesos EMA en bf16, checkpoints completos FSDP2 con estados del optimizador y datos de métricas, lo que lo hace poco práctico para descarga casual pero útil para reproducir el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Diffusion Transformer (DiT) con 33 bloques conjuntos divididos en 12 / 9 / 12; los 9 centrales se repiten N = 4 veces con atención con compuertas por cabeza |
| Parametros totales | 7B (heredados de FLUX 3 Action 7B) |
| Parametros activos | no disponible (no es MoE; el bucle reutiliza los mismos pesos) |
| Longitud de contexto | no disponible en tokens; entrada de k fotogramas pasados de cámara de cabeza (se evaluaron k = 1 y k = 9) más un caption; salida de 33 fotogramas futuros a 15 fps, 384×512 |
| Tipos de cuantizacion | no disponible; los pesos publicados están en bf16 |
| Idiomas soportados | no disponible (la entrada textual es un caption, presumiblemente en inglés por el dataset, pero no se especifica) |
| Licencia | FLUX Kommunity License (no comercial); datos de entrenamiento CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (state dict bf16 del DiT con bucle); checkpoints FSDP2 DCP con shards de modelo y optimizador |

## Arquitectura y entrenamiento

El modelo parte de un DiT de 33 bloques. La retroadaptación Looped-DiT divide esos bloques en tres tramos de 12, 9 y 12, y el tramo central se ejecuta cuatro veces, de modo que el cómputo efectivo equivale a una red más profunda sin aumentar el número de parámetros. Cada salida del bucle se entrena con supervisión profunda y la atención incorpora compuertas por cabeza, lo que permite al modelo modular la contribución de cada iteración. La tarea es image-to-video condicionada por caption: k fotogramas pasados de la cámara de cabeza más una descripción generan 33 fotogramas futuros a 15 fps y 384×512.

El entrenamiento se realizó en dos rondas: r1 hasta el paso 2500 con LR 1e-5 y cooldown de 500 pasos, y r2 reanudando desde el paso 2500 de r1 hasta el paso 4500 con LR constante 1e-5 y sin cooldown, tras abortar el plan de 5000 pasos por fallos de infraestructura. Se usó EMA 0.999 y FSDP2. El dataset es AgiBot World Beta (CC BY-NC-SA 4.0). Los pesos publicados son los EMA. También existe una ejecución lateral con profundidad de bucle aleatoria N ∈ {1..8} por paso durante 2000 pasos. La pérdida de validación (EMA, N = 4) fue de 0,0787 con k = 1 y 0,0654 con k = 9 en r1 paso 2500; en r2 paso 4000, 0,0783 con k = 1 y 0,0651 con k = 9.

## Capacidades

- Predicción de video condicionada por imagen y texto: genera 33 fotogramas futuros a 15 fps y 384×512 a partir de k fotogramas de contexto y un caption.
- Modelado de dinámica física y de escenas robóticas, orientado a manipulación y navegación en entornos de AgiBot World.
- Profundidad de bucle configurable en inferencia (N = 1, 2, 4, 8), lo que permite intercambiar calidad por coste computacional.
- Supervisión profunda en cada salida del bucle, lo que habilita extraer representaciones intermedias.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.
- Capacidades multilingües: no disponibles; la condición textual es un caption y no se especifica cobertura de idiomas.

## Casos de uso

- Investigación en predicción de video robótico: reproducir los resultados de PSNR, SSIM, LPIPS y FVD del repositorio de GitHub para comparar variantes de profundidad de bucle en el mismo dataset.
- Planificación basada en modelo en robótica: usar los 33 fotogramas predichos como rollout visual para que un planificador evalúe acciones candidatas antes de ejecutarlas en el robot.
- Aumento de datos sintéticos para entrenamiento de políticas: generar secuencias futuras plausibles a partir de fotogramas reales de AgiBot World para ampliar la cobertura de estados.
- Estudio de eficiencia en DiT: comparar el barrido N = 1, 2, 4, 8 para medir la relación entre profundidad efectiva, latencia y calidad, útil en publicaciones sobre arquitecturas con bucles.
- Aprendizaje por imitación con supervisión visual: emplear las predicciones como señal auxiliar para preentrenar codificadores visuales en tareas de manipulación.
- Evaluación de robustez de modelos de video en dominios de interior: probar el modelo con captions y fotogramas fuera de distribución para caracterizar su degradación antes de integrarlo en un pipeline mayor.
- Docencia y divulgación: demostrar el retrofit Looped-DiT sobre un modelo base público, con checkpoints completos y curvas de entrenamiento disponibles para inspección.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Val loss (EMA, N = 4), r1 paso 2500 | 0,0787 (k = 1) / 0,0654 (k = 9) | Menor es mejor |
| Val loss (EMA, N = 4), r2 paso 4000 | 0,0783 (k = 1) / 0,0651 (k = 9) | Último punto de validación antes del fallo que terminó el entrenamiento |

No se han publicado en la información disponible los valores de PSNR, SSIM, LPIPS ni FVD del split de test, ni el barrido de profundidad de bucle en inferencia; la model card remite a `agibot-flux3/results/RESULTS.md` del repositorio de GitHub. Tampoco hay comparación numérica con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 7B parámetros en bf16, los pesos ocupan aproximadamente 14 GB; el bucle N = 4 reutiliza los mismos pesos, por lo que el coste adicional es de activaciones, no de memoria de parámetros. Una estimación conservadora sitúa la inferencia en torno a 20-30 GB de VRAM, pero no está confirmada en la documentación.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar A100 40/80 GB, H100 o RTX 4090 (24 GB) con posibles restricciones de resolución y número de fotogramas.
- Cabe en GPU de consumo: probablemente en RTX 4090 con bf16 y lotes pequeños, aunque no está verificado; en GPUs de 16 GB requeriría cuantización, que no se distribuye.
- Opciones de despliegue: el paquete `ldvflux` del repositorio de GitHub, con `ldvflux.eval_phase4` como ruta de muestreo de referencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo esperable en un modelo de difusión de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| flux3-agibot-looped | 7B | k fotogramas + caption → 33 fotogramas, 384×512, 15 fps | FLUX Kommunity (no comercial) | Hugging Face, repo de 2033,4 GB |
| flux3-agibot-videoft | 7B (estimado, mismo base) | no disponible | no disponible | Hugging Face (referenciado como base) |
| black-forest-labs/flux-3-action-base | 7B | no disponible | FLUX Kommunity (presumible) | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada, por lo que la comparación se limita a linaje, tamaño y licencia.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: los pesos son derivados del modelo FLUX y se distribuyen bajo la FLUX Kommunity License, con atribución obligatoria en `NOTICE`. El dataset AgiBot World Beta es CC BY-NC-SA 4.0, lo que refuerza la restricción.
- Dominio muy estrecho: entrenado sobre AgiBot World Beta, con cámara de cabeza, 384×512 y 15 fps; el rendimiento fuera de ese dominio (otras cámaras, resoluciones o velocidades) no está caracterizado.
- Entrenamiento incompleto: la ronda r2 se detuvo en el paso 4500 en lugar del planificado 5000 por fallos de infraestructura, y el último punto de validación es el paso 4000; los resultados finales pueden no reflejar la convergencia prevista.
- Riesgo de alucinación visual: como modelo generativo de video, puede producir dinámicas físicamente implausibles o artefactos en escenas no vistas, algo crítico si se usa para planificación robótica.
- Sesgos: no documentados, pero el dataset AgiBot World Beta condiciona la distribución de escenas, objetos e iluminación.
- Idiomas: no se especifica cobertura lingüística de los captions; no hay garantía de funcionamiento fuera del inglés.
- Tamaño del repositorio: 2033,4 GB, con checkpoints FSDP2 completos y estados del optimizador; la descarga y el almacenamiento requieren planificación.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones de menor precisión, lo que limita el despliegue en hardware modesto.
- No se documentan salvaguardas de contenido ni filtros de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jinyan0924/flux3-agibot-looped
- Modelo base del ajuste: https://huggingface.co/Jinyan0924/flux3-agibot-videoft
- Modelo original: https://huggingface.co/black-forest-labs/flux-3-action-base
- Código, configuraciones y resultados: https://github.com/naomili0924/looped-dit-video/tree/main/agibot-flux3
- Paper Looped Diffusion Transformer: arXiv:2609.40305 (Chng et al., 2026)
- Licencia FLUX Kommunity: `LICENSE.md` en el repositorio del modelo
