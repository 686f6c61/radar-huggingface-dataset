# aegean-ai/picovla-d-clawgrab-ppo-60it-seed1

## Resumen

PicoVLA-D ClawGrab PPO 60it Seed 1 es un modelo de política visomotora (VLA, vision-language-action) de escala muy reducida publicado por aegean-ai en Hugging Face. Se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) de la política PicoVLA-D, partiendo de una política inicial entrenada por clonación de comportamiento (behavioral cloning). El objetivo declarado es optimizar una recompensa dispersa de entrega ("sparse delivery reward") en la tarea denominada ClawGrab.

El modelo ocupa apenas 915.853 parámetros según los metadatos del Hub y el repositorio pesa 0,0 GB, lo que lo sitúa en la categoría de políticas embebidas o de investigación para robótica de bajo coste. Su relevancia es metodológica más que de producto: documenta un experimento reproducible de RL (PPO, 60 iteraciones, semilla 1, variante "baseline") sobre una política VLA mínima. La información pública disponible es muy escasa: no hay pipeline declarado, no se especifican idiomas ni se publican resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política VLA (vision-language-action) de escala mínima; detalles internos no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un ajuste fino de PicoVLA-D mediante PPO contra una recompensa dispersa de entrega, en la variante "baseline" y con la segunda semilla ("seed 1"). El punto de partida es una política entrenada por clonación de comportamiento, sobre la que se aplican 60 iteraciones de PPO. No se detallan la arquitectura interna (backbone visual, codificador de lenguaje, cabeza de acción), el tamaño de la ventana de observación ni la composición del dataset de entrenamiento.

La única métrica publicada en la tarjeta es un campo `history` descrito como "list of 7 values", sin valores numéricos visibles en la información proporcionada. No se indican innovaciones técnicas adicionales como decodificación especulativa, atención lineal o mecanismos híbridos.

## Capacidades

- Generación de acciones para tareas robóticas de tipo pick-and-place o agarre ("ClawGrab"), condicionadas por observaciones visuales y posiblemente instrucciones en lenguaje natural (naturaleza VLA).
- Política entrenada por refuerzo (PPO) con recompensa dispersa orientada a la entrega de objetos.
- Punto de partida por clonación de comportamiento: imita una política de referencia antes del ajuste RL.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el nombre sugiere entrada visual, pero no se documenta.

## Casos de uso

- Investigación en RL para robótica: reproducir el experimento de PPO con recompensa dispersa sobre una política VLA mínima y comparar la semilla 1 con otras semillas y variantes.
- Control de pinzas o garras en simulación: usar la política como controlador de bajo nivel en entornos simulados de agarre y entrega de objetos, dado su tamaño inferior a un millón de parámetros.
- Despliegue en hardware embebido: el modelo cabe en microcontroladores o SoC de bajo consumo, lo que permite prototipos de brazos robóticos educativos sin GPU.
- Línea base en estudios de ablación: servir como referencia "baseline" frente a variantes con recompensas densas, más iteraciones o arquitecturas mayores.
- Docencia y formación: ejemplo compacto y reproducible de un pipeline BC + PPO para enseñar ajuste por refuerzo en políticas visomotoras.
- Pruebas de integración en pipelines de simulación: validar el formato safetensors y la carga del modelo en frameworks de RL antes de escalar a políticas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye un campo `history` con "list of 7 values" sin cifras visibles.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en pesos (915.853 parámetros en fp32 ≈ 3,7 MB; en fp16 ≈ 1,8 MB), más el coste de los codificadores visuales y de lenguaje si existen, que no se documentan.
- GPU recomendadas: no se requiere GPU; el modelo es viable en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en dispositivos embebidos como Raspberry Pi o Jetson Nano.
- Opciones de despliegue: carga directa con `safetensors` en PyTorch; no hay indicios de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia PicoVLA-D ni de políticas VLA de escala similar con datos públicos.

## Limitaciones y advertencias

- Información muy escasa: no hay pipeline, idiomas, arquitectura ni métricas numéricas publicadas.
- Sesgos conocidos: no disponibles; al ser una política entrenada por RL con recompensa dispersa, es probable que esté sobreajustada a la tarea y al entorno de entrenamiento concretos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no documentadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no obstante, el modelo es un artefacto de investigación sin garantías de robustez.
- Caveat para producción: no se recomienda su uso en sistemas críticos sin evaluación exhaustiva en el entorno objetivo; el tamaño mínimo y la falta de documentación limitan su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-seed1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
