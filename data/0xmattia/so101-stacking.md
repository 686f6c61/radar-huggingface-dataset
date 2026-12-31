# 0xMattia/so101-stacking

## Resumen

`so101-stacking` es una política de control robótico entrenada por 0xMattia para apilar tres cubos de 25 mm con un brazo SO-101 a partir de dos cámaras RGB (vista cenital y cámara de muñeca) y el estado articular del brazo. El modelo se entrenó íntegramente en simulación (MuJoCo) mediante un esquema de aprendizaje por refuerzo con un profesor PPO seguido de DAgger para destilar una política basada en cámara, y se desplegó en el brazo real sin ajuste fino adicional.

La relevancia reside en su enfoque de sim2real sin fine-tuning: la política transfiere directamente de simulación a hardware, con un 95 % de éxito en el robot real (19 de 20 ejecuciones). El modelo tiene 7,5 millones de parámetros y se publica con licencia MIT, lo que lo hace utilizable en experimentos de manipulación de bajo coste con el brazo SO-101.

Se trata de un artefacto de investigación con un único punto de control (`best.pt`), sin idiomas ni pipeline de texto asociados: su dominio es exclusivamente la robótica de manipulación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos codificadores ResNet-18 truncados hasta la capa 3, MLP de fusión, cabeza de detección de cubos y MLP actor |
| Parametros totales | 7,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación de 2 imágenes RGB de 256 × 160 más 48 valores numéricos del brazo) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en punto flotante) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

La política procesa dos imágenes RGB de 256 × 160 píxeles (cámara cenital y cámara de muñeca) junto con 48 números que describen el estado del brazo (ángulos articulares y datos asociados). Cada flujo visual pasa por un ResNet-18 truncado hasta la capa 3; las características resultantes se combinan en un MLP de fusión, que alimenta una cabeza dedicada a la localización de cubos y un MLP actor que produce la acción. La salida son cinco componentes de movimiento de la pinza (dx, dy, dz, tilt y turn) más la apertura de la mordaza, a una frecuencia de 15 Hz.

El entrenamiento se realizó exclusivamente en simulación (MuJoCo): primero se entrenó un profesor con PPO y después se aplicó DAgger para destilar una política que consume las cámaras, lo que permite prescindir de estado privilegiado en el despliegue. No se realizó ajuste fino en el robot real. La model card no detalla el número de tokens ni la composición del dataset (no aplica a un modelo de robótica), ni menciona RLHF o DPO.

## Capacidades

- Manipulación robótica de precisión: apilamiento de tres cubos de 25 mm con el brazo SO-101.
- Percepción visual multimodal: combinación de dos vistas RGB (cenital y de muñeca) con estado articular propioceptivo.
- Control continuo de efector final: genera deltas de posición y orientación (dx, dy, dz, tilt, turn) y apertura de mordaza a 15 Hz.
- Generalización a escenas nuevas en simulación: 98,5 % de éxito en 200 escenas nuevas y 96,0 % con imágenes más difíciles que las de entrenamiento.
- Transferencia sim2real sin fine-tuning: 19 de 20 ejecuciones correctas en el brazo real, 16 de ellas al primer intento.
- No soporta tool calling, agentes de texto, razonamiento simbólico ni capacidades multilingües.

## Casos de uso

- Apilamiento de cubos en laboratorio: validación de pipelines sim2real con el brazo SO-101, usando la política directamente sobre el hardware sin reentrenamiento.
- Banco de pruebas para DAgger y PPO en robótica: la estructura profesor-alumno sirve como referencia reproducible para experimentos de destilación de políticas visuales.
- Investigación en manipulación de bajo coste: el brazo SO-101 y las dos cámaras RGB son hardware asequible, lo que permite replicar el experimento con presupuesto reducido.
- Evaluación de robustez visual: el informe de éxito con imágenes degradadas (96,0 %) permite estudiar sensibilidad a cambios de iluminación y textura.
- Generación de datos de demostración para otras políticas: las trayectorias exitosas de la política pueden servir como datos sintéticos para entrenar modelos de imitación.
- Prototipado de tareas de pick-and-place: la cabeza de detección de cubos y el actor con salidas de efector final son un punto de partida para tareas de agarre y colocación con el mismo robot.
- Docencia en robótica: el repositorio con comandos de descarga y demo en MuJoCo permite reproducir el entrenamiento y la evaluación en un curso.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Éxito en simulación (200 escenas nuevas) | 98,5 % |
| Éxito en simulación con imágenes más difíciles que en entrenamiento | 96,0 % |
| Éxito en brazo real | 19 de 20 ejecuciones (95 %) |
| Éxito al primer intento en brazo real | 16 de 20 |
| Frecuencia de control | 15 Hz |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 7,5 M de parámetros y dos ResNet-18 truncados, el modelo es muy pequeño y cabe holgadamente en cualquier GPU con unos pocos cientos de MB de memoria.
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA es suficiente para la inferencia, y el entrenamiento se realizó en simulación (MuJoCo), no se detalla el hardware empleado.
- Cabe en GPU de consumo: sí, por el tamaño reducido de la red (7,5 M de parámetros); no hay restricciones declaradas.
- Opciones de despliegue: script de demo propio del repositorio (`mjpython -m so101_stacking.demo`), con MuJoCo para la simulación; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: la política se ejecuta a 15 Hz; no se publican latencias por paso ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-stacking (0xMattia) | 7,5 M | 2 imágenes 256 × 160 + 48 valores del brazo | 98,5 % sim / 95 % real | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (políticas de manipulación para SO-101 con sim2real sin fine-tuning).

## Limitaciones y advertencias

- La política se entrenó para una única posición de cámara; en un montaje distinto requiere nueva calibración y nuevo entrenamiento.
- El entrenamiento se realizó solo en simulación: el rendimiento real puede degradarse con cambios de iluminación, fondo o características del brazo no cubiertas en el simulador (la propia model card reporta 96,0 % con imágenes más difíciles).
- Tarea muy específica (apilar tres cubos de 25 mm): no generaliza a otras tareas de manipulación sin reentrenamiento.
- No es un modelo de lenguaje: no ofrece capacidades de texto, razonamiento, tool calling ni multilingües.
- No hay datos publicados sobre sesgos, alucinación en el sentido de modelos generativos, ni sobre el tamaño de los datos de entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías de robustez en producción; el despliegue requiere validación propia en cada montaje.
- No se publican resultados de benchmarks estándar ni métricas de latencia por paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xMattia/so101-stacking
- Repositorio de código, entrenamiento y resultados: https://github.com/mattialoszach/so101-stacking
