# kindredbluespirit/roboeval-sol-draft-smolvla

## Resumen

RoboEval SmolVLA es una política vision-language-action (VLA) construida sobre SmolVLA-450M y adaptada por el usuario kindredbluespirit para el RoboEval Diagnostic Bimanual Challenge de CoRL 2026. El modelo sigue la configuración que Ilia Larchenko empleó para su primer puesto con π0.5 en dicha competición: condicionamiento por token de tarea con AdaRMS, token de ventaja con AdaRMS y classifier-free guidance (CFG), cabezas de valor auxiliares y una cabeza Q basada en WM-flow. Se trata de una única política multi-tarea que cubre las 8 familias de tareas del reto.

El modelo opera con tres cámaras a resolución 256x256, un vector de estado de 30 dimensiones y acciones de efector final de 14 dimensiones a 20 Hz, generando chunks de 30 pasos. El repositorio (4,0 GB) incluye tanto el bundle de la competición (`policy/`) como exportaciones `pretrained_model` en `checkpoints/step_*` y checkpoints reanudables completos con estado del optimizador.

Es relevante como referencia técnica de cómo se estructura una política VLA multi-tarea con cabezas auxiliares de valor y condicionamiento avanzado en el ecosistema LeRobot, aunque sus resultados de evaluación publicados son todavía modestos (score global de 0,082 en el mejor checkpoint).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; transformer con condicionamiento AdaRMS, CFG y cabezas de valor auxiliares |
| Parametros totales | 450M (SmolVLA-450M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica; ventana de observación por chunk de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura parte de SmolVLA-450M, un modelo vision-language-action del ecosistema LeRobot, y le añade el esquema de condicionamiento de la solución de Ilia Larchenko para π0.5 en el RoboEval Diagnostic Bimanual Challenge. En concreto: token de tarea con AdaRMS, token de ventaja con AdaRMS y CFG, cabezas de valor para éxito, completitud, cinco etapas y once horizontes to-go, más una cabeza Q con WM-flow. La política es única y multi-tarea sobre las 8 familias del reto.

La entrada consiste en tres cámaras a 256x256, un estado de 30 dimensiones y acciones de efector final de 14 dimensiones a 20 Hz, con chunks de 30 pasos. El entrenamiento se realizó a 512 px de resolución, batch 48 y modo expert-only con los valores por defecto de SmolVLA en LeRobot. Según la model card, una variante a 256 px fue descartada tras un A/B con 20 semillas (0,030 frente a 0,094 en StackTwoBlocks). No se detalla el volumen de datos ni la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de efector final de 14 dimensiones a 20 Hz en chunks de 30 pasos.
- Percepción visual multi-cámara: tres cámaras a 256x256.
- Condicionamiento por tarea mediante token de tarea y AdaRMS.
- Estimación auxiliar de valor: éxito, completitud, cinco etapas y once horizontes to-go.
- Cabeza Q basada en WM-flow para evaluación de acciones.
- Política multi-tarea única sobre 8 familias de tareas del RoboEval Diagnostic Bimanual Challenge.
- Soporte de tool calling / function calling: no disponible (modelo de robótica, no de texto).
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes de texto; la política opera por chunks.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión general o audio: no disponible.

## Casos de uso

- Investigación en manipulación bimanual: sirve como política de referencia para reproducir el esquema de condicionamiento de Ilia Larchenko sobre SmolVLA en el reto RoboEval, permitiendo comparar configuraciones (con y sin CFG, con y sin cabezas de valor).
- Evaluación de arquitecturas VLA con cabezas auxiliares: las cabezas de valor (éxito, completitud, etapas, to-go) permiten estudiar cómo el aprendizaje auxiliar afecta a la política principal en tareas de stacking.
- Benchmarking de políticas multi-tarea: al cubrir las 8 familias del reto con un único conjunto de pesos, es útil para medir degradación por interferencia entre tareas.
- Estudio de resolución de entrada en VLA: el A/B documentado entre 512 px y 256 px (0,094 frente a 0,030 en StackTwoBlocks) es un caso práctico para analizar el impacto de la resolución en políticas de manipulación.
- Base para fine-tuning en robótica de laboratorio: al estar en formato LeRobot y licencia Apache 2.0, puede adaptarse a tareas propias de manipulación con efector final de 14 dimensiones.
- Reproducción de experimentos de competición: los checkpoints exportados (`step_015000`, `step_019500`, `step_021000`) y el checkpoint reanudable con estado del optimizador permiten retomar el entrenamiento y validar resultados.

## Benchmarks y rendimiento

Resultados publicados en la model card (semillas de desarrollo 2000-2002, 3 semillas por 8 familias):

| Metrica | Valor |
|---|---|
| Mejor checkpoint | step 15000 |
| Score global (3 semillas x 8 familias) | 0,082 |
| StackTwoBlocks (3 semillas) | 0,52 |
| StackTwoBlocks (20 semillas) | 0,094 score / 0,10 success |
| Familias con score >= 0,6 | ninguna |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto en la informacion disponible; el modelo es una política de robótica y la evaluación se limita al reto RoboEval.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450M parámetros en safetensors, la inferencia en fp32 rondaría 1,8 GB de pesos, más el coste de las tres cámaras a 256x256 y las cabezas auxiliares.
- GPU recomendadas: no disponible; por tamaño, una GPU consumer de gama media-alta (por ejemplo, RTX 3090 o RTX 4090) debería ser suficiente para inferencia, aunque no se confirma en la model card.
- Cabe en GPU consumer: probable por el tamaño del modelo (450M), pero no confirmado en la documentación.
- Opciones de despliegue: librería LeRobot (`SmolVLAIliaPolicy.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; la política genera acciones a 20 Hz y chunks de 30 pasos, pero no se publican medidas de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboEval SmolVLA (este) | 450M | no disponible | Score global 0,082 en RoboEval | apache-2.0 | Hugging Face (kindredbluespirit) |
| SmolVLA-450M base | 450M | no disponible | no disponible | no disponible | LeRobot / Hugging Face |
| π0.5 (solución de Ilia Larchenko) | no disponible | no disponible | Primer puesto en el reto según la model card | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de SmolVLA base ni de π0.5 en la información proporcionada; la comparativa se limita a lo citado en la model card.

## Limitaciones y advertencias

- Rendimiento global bajo: score de 0,082 en el mejor checkpoint y ninguna familia alcanza 0,6, lo que limita su uso en producción sin entrenamiento adicional.
- Entrenamiento expert-only con valores por defecto de SmolVLA; no se documenta RLHF, DPO ni ajuste fino por preferencias.
- Resolución de entrenamiento a 512 px, aunque la entrada de inferencia descrita es 256x256; la variante a 256 px fue descartada por bajo rendimiento.
- Sin información sobre sesgos, alucinación o cobertura idiomática; al ser una política de robótica, estos riesgos se trasladan a errores de acción y no a texto.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribución específicas más allá de la licencia.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de validación externa ni de mantenimiento.
- Fecha de creación y actualización en 2026-12-13; verificar la vigencia de los artefactos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/kindredbluespirit/roboeval-sol-draft-smolvla
- Repositorio LeRobot (librería): no disponible en la información proporcionada
- Paper de SmolVLA: no disponible en la información proporcionada
- RoboEval Diagnostic Bimanual Challenge (CoRL 2026): no disponible en la información proporcionada
- Solución de Ilia Larchenko para π0.5: no disponible en la información proporcionada
