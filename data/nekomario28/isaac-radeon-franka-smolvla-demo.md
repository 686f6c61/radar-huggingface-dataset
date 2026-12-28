# nekomario28/isaac-radeon-franka-smolvla-demo

## Resumen

`nekomario28/isaac-radeon-franka-smolvla-demo` es un ajuste fino de SmolVLA (un modelo de vision-lenguaje-accion, VLA, orientado a robótica) publicado por el usuario nekomario28 y derivado de `lerobot/smolvla_base`. Resuelve una tarea concreta: el control en bucle cerrado de un brazo robot Franka para levantar un cubo, usando únicamente las cámaras RGB de muñeca y vista superior a 128x128, las posiciones articulares de 9 grados de libertad y un prompt de tarea, sin acceso a la pose privilegiada del objeto.

El modelo tiene 450.046.176 parámetros totales, de los cuales 99.880.992 pertenecen al experto de acciones entrenado durante el ajuste fino. Se publica como demostración reproducible de inferencia nativa en una AMD Radeon RX 7800 XT bajo Linux, combinando Isaac Lab v3.1 sin kit, un trazador de caminos por ray query en Vulkan, PyTorch sobre ROCm y la capa de integración `isaac-radeon-bridge`.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de referencia para validar flujos de entrenamiento e inferencia de SmolVLA en GPUs AMD/Radeon con resultados documentados (128/128 episodios de entrenamiento con éxito y 16/16 en evaluación en bucle cerrado en poses no vistas). Con 0 descargas y 0 likes, su interés es fundamentalmente técnico y de reproducción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion) con flujo de coincidencia (*flow matching*) para el experto de acciones |
| Parámetros totales | 450.046.176 |
| Parámetros activos | No aplica (no es MoE); el experto de acciones entrenado tiene 99.880.992 parámetros |
| Longitud de contexto | No disponible (no aplica en el sentido de ventana de texto; la entrada es multimodal y de horizonte corto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (el modelo no es de texto multilingüe; consume un prompt de tarea) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería `lerobot`); tamaño del repositorio 0,9 GB |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base` y aplica un ajuste fino supervisado mediante el marco LeRobot. El pipeline de SmolVLA es de tipo vision-lenguaje-accion: recibe dos flujos RGB de 128x128 (cámara `top` y cámara `wrist`), las posiciones articulares de 9 grados de libertad y un prompt de tarea, y genera bloques de acciones de 20 pasos mediante *flow matching* con salida de 8 dimensiones. No utiliza pose privilegiada del objeto, por lo que el control depende íntegramente de la percepción visual más la propia observación de estado.

Los datos de recolección consisten en 128 episodios (128/128 con levantamiento exitoso, 10.240 fotogramas, 59,72 s). El ajuste fino se realizó durante 2000 pasos con tamaño de lote 16, precisión mixta `bfloat16` y un pico de VRAM de 4,33 GB, con la pérdida descendiendo de 2,0749 a 0,0183 en 1119,48 s. La evaluación en bucle cerrado sobre poses retenidas obtiene 16/16 aciertos (100,0 %), con un levantamiento medio de +15,22 cm y 19,31 ms por paso con ocho entornos en paralelo. La ejecución se valida sobre AMD Radeon RX 7800 XT con ROCm, Vulkan Ray-Query y un trazador de caminos propio. No se documentan fases de RLHF o DPO, ni el número de tokens ni la composición del dataset más allá de los episodios citados.

## Capacidades

- Generación de trayectorias de acción robótica en bucle cerrado a partir de observaciones visuales y propioceptivas.
- Manipulación de un brazo Franka de 9 grados de libertad: específicamente la tarea de levantar un cubo.
- Consumo conjunto de dos cámaras RGB (vista superior y de muñeca) y de posiciones articulares.
- Condicionamiento por prompt de tarea en lenguaje natural (un único prompt de tarea en la demostración).
- Generación de bloques de acción de 20 pasos mediante *flow matching*, con vector de acción de 8 dimensiones.
- Inferencia paralelizada en múltiples entornos (medición documentada con 8 entornos).
- Ejecución nativa en GPUs AMD Radeon mediante ROCm, Vulkan y la capa `isaac-radeon-bridge`.
- No dispone de capacidades de razonamiento general, código, matemáticas, visión general ni *tool calling* fuera del bucle de control robótico.

## Casos de uso

- Reproducción de la demostración de levantamiento de cubo: ejecutar `./scripts/run-isaaclab-radeon.sh demo-vla all --policy smolvla --wrist-cam --save-video /tmp/smolvla-radeon.mp4` para verificar de extremo a extremo la cadena Isaac Lab + ROCm + LeRobot en una RX 7800 XT.
- Validación de portabilidad a AMD: usar este checkpoint como prueba de referencia de inferencia SmolVLA en ROCm, comparando latencia (19,31 ms por paso con 8 entornos) y VRAM (4,33 GB en entrenamiento) frente a ejecuciones en NVIDIA.
- Punto de partida para nuevos ajustes finos en LeRobot: el repositorio contiene un checkpoint de 450 M de parámetros con el experto de acciones ya entrenado, útil como inicialización para tareas de manipulación similares.
- Investigación en aprendizaje por imitación con datos escasos: el caso demuestra que 128 episodios y 2000 pasos de ajuste bastan para una tasa del 100 % en la tarea, lo que sirve como línea base para estudiar el efecto del número de demostraciones.
- Integración en bancos de pruebas de robótica con simulación sin cabeza: la ejecución con Isaac Lab v3.1 sin kit permite lanzar evaluaciones en bucle cerrado en servidores Linux sin entorno gráfico.
- Docencia y formación técnica en VLA: el repositorio expone entradas, salidas, hiperparámetros y métricas de forma explícita, lo que facilita explicar el contrato de observación y acción de SmolVLA.
- Referencia para pipelines de visión de robot: sirve para comprobar el preprocesado de dos cámaras a 128x128 y su impacto en el control, sin necesidad de reconstruir el entorno completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento documentados son de la propia tarea robótica:

| Métrica | Resultado |
|---|---|
| Éxito en recolección (entrenamiento) | 128/128 (100,0 %), 10.240 fotogramas, 59,72 s |
| Éxito en evaluación en bucle cerrado (poses retenidas) | 16/16 (100,0 %) |
| Levantamiento medio | +15,22 cm |
| Latencia por paso (8 entornos) | 19,31 ms |
| Pasos de ajuste fino | 2000 (batch 16, `bfloat16`) |
| Pérdida de ajuste | 2,0749 → 0,0183 |
| Tiempo de ajuste | 1119,48 s |
| VRAM pico en ajuste | 4,33 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ajuste fino consumió un pico de 4,33 GB, por lo que la inferencia del checkpoint de 450 M de parámetros en `bfloat16` (0,9 GB de pesos) debería situarse por debajo de esa cifra, pero es una estimación no confirmada por el autor.
- GPU utilizada en la demostración: AMD Radeon RX 7800 XT (Linux, ROCm).
- GPU recomendadas: Radeon RX 7800 XT como referencia validada; otras GPUs AMD con soporte ROCm no están verificadas en la información disponible. Para NVIDIA no se documenta nada.
- Capacidad en GPU de consumo: sí, cabe en la RX 7800 XT; no se especifican otros modelos de consumo.
- Opciones de despliegue: LeRobot para la política y `isaac-radeon-bridge` para el entorno; el ejecutable `./scripts/run-isaaclab-radeon.sh` lanza el entorno Isaac Lab v3.1 sin kit con trazador de caminos Vulkan. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a esta política.
- Latencia y rendimiento: 19,31 ms por paso con ocho entornos en paralelo en la RX 7800 XT.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nekomario28/isaac-radeon-franka-smolvla-demo` | 450.046.176 (99.880.992 en experto de acciones) | Bloques de 20 pasos, acción de 8 dimensiones | 16/16 (100 %) en evaluación en bucle cerrado; 19,31 ms por paso con 8 entornos | Apache-2.0 | Hugging Face; 0 descargas, 0 likes |
| `lerobot/smolvla_base` | No disponible en la información proporcionada | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face (modelo base declarado) |
| Otras alternativas VLA de la categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo base `lerobot/smolvla_base`, del que este checkpoint es un ajuste fino. No se dispone de datos verificados sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo está ajustado para una única tarea (levantar un cubo con un Franka) y no se ha evaluado en otras tareas ni en otros objetos o brazos.
- Entrada visual de baja resolución: las cámaras se reducen a 128x128, lo que limita la precisión de la percepción y la generalización a escenas más complejas.
- Evaluación pequeña: aunque el resultado es 100 %, la muestra de evaluación es de 16 episodios, insuficiente para estimar tasas de fallo en producción.
- Dependencia de hardware y software concretos: el flujo está probado para AMD Radeon RX 7800 XT con Linux, ROCm, Vulkan e Isaac Lab v3.1 sin kit; la portabilidad a otras GPUs AMD o a NVIDIA no está documentada.
- El entorno depende de una capa externa (`isaac-radeon-bridge`) con scripts específicos, lo que añade fragilidad de mantenimiento frente a versiones futuras de Isaac Lab, ROCm o LeRobot.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación en el sentido habitual de modelos de lenguaje; la única entrada textual es un prompt de tarea, por lo que el riesgo relevante es de fallo de control y no de generación de texto incorrecto.
- Licencia Apache-2.0, permisiva y compatible con uso comercial, sujeta a las condiciones del modelo base `lerobot/smolvla_base`, cuyos términos no se detallan en la información disponible.
- Repositorio recién creado (28 de diciembre de 2026) y sin tracción (0 descargas, 0 likes): no cuenta con soporte comunitario ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/nekomario28/isaac-radeon-franka-smolvla-demo
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio de integración: https://github.com/nekomario28/isaac-radeon-bridge
- Vídeo de la evaluación: `replay.mp4` (referenciado en la model card del repositorio)
