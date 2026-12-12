# arno-mni/g07_smolvla_so101_pickplace_v1_10k

## Resumen

SmolVLA SO-101 pick and place v1 (checkpoint intermedio en el paso 10.000) es un modelo de politica visuomotora para robótica, desarrollado por el usuario arno-mni y publicado bajo el ecosistema LeRobot. Se trata de un ajuste fino continuado sobre `tigrouboom/g07_smolvla_so101_pickplace_v1`, que a su vez deriva de `lerobot/smolvla_base`. El modelo está especializado en una única tarea de manipulación: coger un cubo y colocarlo en una caja con el brazo robótico SO-101.

El modelo resuelve el problema de mapear observaciones visuales (dos cámaras: frontal y de muñeca) e instrucciones en lenguaje natural a comandos de acción de un robot de bajo coste. Con 450 millones de parámetros, es lo bastante pequeño para entrenarse en una GPU de portátil (RTX 3070 con 8 GB) y desplegarse en tiempo real a 30 fps, lo que lo hace relevante para laboratorios y aficionados que trabajan con hardware asequible.

Este checkpoint concreto corresponde al paso 10.000 de un entrenamiento planificado de 20.000 pasos, por lo que es un artefacto intermedio sin evaluación en robot real. Su interés es principalmente como referencia de reproducibilidad y como punto de partida para ajustes posteriores sobre el dataset `so101_pickplace_v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, basada en transformer con experto de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instruccion de tarea en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,9 GB |
| Libreria | LeRobot 0.7.0 |
| Pipeline | robotics |
| Modelo base | tigrouboom/g07_smolvla_so101_pickplace_v1 |
| Dataset de entrenamiento | tigrouboom/so101_pickplace_v1 (revision 7d8ac042) |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura vision-language-action que combina un codificador visual (congelado durante este ajuste) con un experto de acciones y una proyección de estado, siguiendo el paradigma de los modelos VLA compactos de LeRobot. En este ajuste fino solo se entrenan el experto de acciones y la proyección de estado; el codificador visual permanece congelado para reducir coste computacional y preservar las representaciones visuales preentrenadas.

El entrenamiento parte de `tigrouboom/g07_smolvla_so101_pickplace_v1` (a su vez ajustado desde `lerobot/smolvla_base` durante 2.500 pasos) y continúa sobre el dataset `so101_pickplace_v1`, compuesto por 20 episodios y 10.732 fotogramas a 30 fps. Se usó AdamW con tasa de aprendizaje máxima de 1e-4, decaimiento coseno sobre 20.000 pasos y 1.000 pasos de calentamiento, con tamaño de lote 8. En el paso 10.000 esto equivale a unas 7,5 épocas sobre el dataset. El mapeo de cámaras es `front` → `camera1` y `wrist` → `camera2`. La GPU empleada fue una NVIDIA RTX 3070 Laptop de 8 GB.

## Capacidades

- Generación de acciones motrices para el brazo SO-101 a partir de observaciones visuales de dos cámaras (frontal y de muñeca).
- Ejecución de una tarea de manipulación concreta: coger un cubo y colocarlo en una caja, guiada por la instrucción en lenguaje natural "Pick the cube and place it in the box".
- Condicionamiento por instrucción de tarea en inglés (soporte multilingüe no documentado).
- Integración con el stack LeRobot para rollout episódico en robot real mediante `lerobot-rollout`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento simbólico, visión general, audio ni modo de pensamiento.

## Casos de uso

- Manipulación pick-and-place con SO-101: el modelo traduce directamente las imágenes de las cámaras frontal y de muñeca en comandos de articulación para coger un cubo y depositarlo en una caja, adecuado para demostraciones de laboratorio con hardware de bajo coste.
- Reproducción de experimentos de VLA: al ser un checkpoint intermedio con hiperparámetros documentados (LR, batch, pasos), sirve para reproducir curvas de entrenamiento y comparar el efecto del número de pasos en el éxito de la tarea.
- Punto de partida para ajuste fino: al estar entrenado solo sobre 20 episodios, es una base ligera para adaptar el experto de acciones a nuevas variantes de la tarea con datasets pequeños adicionales.
- Docencia y formación en robótica: su tamaño (450 M parámetros, 0,9 GB) y su entrenamiento en una GPU de 8 GB lo hacen viable en cursos donde los alumnos entrenan y despliegan politicas VLA en robots asequibles.
- Despliegue en entornos con recursos limitados: el modelo cabe en GPUs de consumo y puede ejecutarse a 30 fps en una estación de trabajo con RTX 3070 o superior, sin necesidad de clústeres.
- Evaluación comparativa de checkpoints: permite medir empíricamente si el paso 10.000 de un entrenamiento de 20.000 ya satisface la tarea o si conviene continuar, mediante rollouts episódicos de 10 episodios de 30 segundos.
- Prototipado de pipelines de datos: el flujo documentado (grabación de rollouts con `lerobot-rollout` y guardado en un dataset) sirve para generar nuevos datos de entrenamiento etiquetados para iteraciones posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay evaluación en robot real ("No real-robot evaluation yet").

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 8 GB en precisión nativa; el entrenamiento se realizó en una RTX 3070 Laptop de 8 GB, por lo que la inferencia cabe holgadamente en ese rango.
- GPU recomendadas: NVIDIA RTX 3070 o superior para tiempo real; A100/H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, al menos en RTX 3070 Laptop (8 GB) y presumiblemente en cualquier GPU con 8 GB o más.
- Opciones de despliegue: LeRobot 0.7.0 mediante `lerobot-rollout` con `--device=cuda`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de política robótica).
- Latencia y throughput: el dataset de entrenamiento está a 30 fps y el ejemplo de rollout usa cámaras a 30 fps y 640x480, pero no se publican medidas de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arno-mni/g07_smolvla_so101_pickplace_v1_10k | 450 M | Pick-and-place SO-101 | no disponible | Apache 2.0 | Hugging Face |
| tigrouboom/g07_smolvla_so101_pickplace_v1 | no disponible | Pick-and-place SO-101 | no disponible | no disponible | Hugging Face |
| lerobot/smolvla_base | no disponible | VLA general base | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 10.000 de 20.000 planificados; no es el modelo final y su calidad puede ser inferior a la de un entrenamiento completado.
- Sin evaluación en robot real: no hay evidencia publicada de tasa de éxito en la tarea, por lo que no debe asumirse un rendimiento concreto en producción.
- Dataset muy pequeño: 20 episodios y 10.732 fotogramas limitan la generalización a variaciones de iluminación, posiciones de objetos o entornos distintos a los de la grabación.
- Tarea única: el modelo está especializado en "Pick the cube and place it in the box"; no se documenta su comportamiento en otras instrucciones.
- Dependencia de hardware concreto: el mapeo de cámaras (`front` → `camera1`, `wrist` → `camera2`) y el robot SO-101 están fijados; usarlo con otra configuración requiere ajustes.
- Riesgo de sobreajuste: con 7,5 épocas sobre 20 episodios, es plausible que memorice trayectorias del dataset; no hay datos que lo confirmen o descarten.
- Idiomas: la instrucción de tarea está en inglés y no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de `lerobot/smolvla_base` conviene verificar las condiciones de los modelos base de la cadena.
- Sin datos de sesgos, alucinación o robustez: no se han publicado análisis al respecto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arno-mni/g07_smolvla_so101_pickplace_v1_10k
- Modelo base: https://huggingface.co/tigrouboom/g07_smolvla_so101_pickplace_v1
- Modelo original SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/tigrouboom/so101_pickplace_v1
