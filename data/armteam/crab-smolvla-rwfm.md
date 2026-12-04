# armteam/crab-smolvla-rwfm

## Resumen

Crab SmolVLA — SA-RWFM Teacher es un modelo de visión-lenguaje-acción (VLA) para manipulación robótica, desarrollado por el equipo `armteam` a partir de un ajuste fino de `lerobot/smolvla_base` (450M parámetros). Está especializado en manipulación de brazo derecho sobre el robot Crab e incorpora un codificador táctil dual que procesa matrices de fuerza de 10×10 procedentes de dos sensores, además de propriocepción de 6 dimensiones. El modelo actúa como profesor condicionado por tacto dentro de un esquema de destilación de conocimiento hacia HapticVLA, un modelo posterior que elimina la necesidad de sensores táctiles en inferencia.

La innovación principal es el entrenamiento con *Sensitivity-Aware Reward-Weighted Flow Matching* (SA-RWFM), una variante de flow matching que pondera las muestras de entrenamiento según recompensas (demostraciones exitosas con mayor peso, fallidas con menor) e incorpora regularización por anclaje para evitar el colapso de los pesos de recompensa. El espacio de acciones es de 6 grados de libertad en posiciones articulares absolutas (índices 6–11).

El modelo es relevante en el contexto de la manipulación rica en contacto, donde la señal visual por sí sola es insuficiente para tareas que requieren control de fuerza (huevos, latas, gofres). Su licencia Apache 2.0 y su tamaño contenido (repo de 0.9 GB) lo hacen desplegable en hardware de consumo, aunque exige sensores táctiles físicos en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA) con codificador táctil dual (DualTactileEncoder) y flow matching ponderado por recompensa |
| Parametros totales | 450M (modelo base SmolVLA) más el codificador táctil dual añadido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a robótica, no a texto general) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`best/model.pt`, cargado con `torch.load`) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLA, una arquitectura VLA compacta de 450M parámetros, y le añade un codificador táctil dual que procesa dos matrices de fuerza de 10×10 (sensores izquierdo y derecho), produciendo un embedding de 128 dimensiones que se concatena con la propriocepción de 6 dimensiones para formar el estado de entrada. El espacio de acciones es de 6 grados de libertad en posiciones articulares absolutas (índices 6–11 del vector de acción). El entrenamiento emplea *Sensitivity-Aware Reward-Weighted Flow Matching* (SA-RWFM), que repondera las muestras de flow matching según etiquetas de recompensa (demostraciones exitosas con mayor peso, fallidas con menor) e incorpora un término de regularización por anclaje para prevenir el colapso de los pesos de recompensa.

Los datos de entrenamiento consisten en 27 demostraciones con etiquetas de recompensa repartidas en 3 tareas (huevos, lata y gofres). El ajuste fino se realizó durante 50.000 pasos en una RTX 5090 con una duración aproximada de 4 horas, alcanzando una mejor pérdida de validación de 6,56 (el autor advierte que la pérdida RWFM no es directamente comparable con MSE estándar). No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de las 27 demostraciones.

## Capacidades

- Manipulación robótica de brazo derecho con 6 grados de libertad en posiciones articulares absolutas.
- Percepción táctil dual mediante dos matrices de fuerza de 10×10, integradas como embedding de 128 dimensiones.
- Control rico en contacto: las tareas evaluadas (huevos, lata, gofres) requieren regular la fuerza aplicada, no solo la trayectoria.
- Flow matching ponderado por recompensa para favorecer políticas que reproducen demostraciones exitosas.
- Condicionamiento multimodal: visión, lenguaje (instrucción de tarea), propriocepción y tacto.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso en el sentido de los LLM; su «razonamiento» es de política motora.
- Capacidades multilingües: no aplicables; el modelo no genera texto libre.

## Casos de uso

- Manipulación de objetos frágiles en línea de montaje: el modelo usa las matrices de fuerza para limitar la presión al agarrar huevos, con una tasa de éxito del 85% y solo 3 errores de fuerza en 20 ensayos según la model card.
- Clasificación y agarre de piezas deformables o irregulares (gofres): la señal táctil permite adaptar la fuerza cuando la geometría no es rígida, con 85% de éxito reportado.
- Tareas de inserción y ensamblaje con tolerancia estrecha: la propriocepción de 6 dimensiones junto con el tacto permite controlar la posición articular mientras se detecta el contacto.
- Investigación en destilación de conocimiento táctil: el modelo sirve como profesor para entrenar alumnos sin sensores táctiles (HapticVLA), útil para estudiar qué información táctil es realmente necesaria en la política final.
- Generación de datos sintéticos de política para *sim-to-real*: al ser un checkpoint pequeño (0.9 GB), puede ejecutarse en paralelo para generar trayectorias etiquetadas en experimentos de investigación.
- Prototipado rápido en laboratorio con GPU de consumo: entrenado en una RTX 5090 en 4 horas, es replicable en entornos académicos con presupuesto limitado.
- Evaluación comparativa de esquemas de recompensa en flow matching: el modelo permite contrastar SA-RWFM frente a flow matching estándar en tareas de contacto.

## Benchmarks y rendimiento

Resultados reportados por el autor en modo síncrono, 20 ensayos por tarea:

| Tarea | Tasa de éxito | Errores de fuerza |
|---|---|---|
| Eggs | 85% | 3/20 |
| Can | 55% | 9/20 |
| Waffles | 85% | 3/20 |
| Media | 75,0% | 15/60 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; estos no aplican a un modelo VLA de manipulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 0.9 GB en disco y el modelo base tiene 450M parámetros, por lo que la inferencia en FP32 rondaría los 2 GB y en FP16 los 1 GB, sin contar el codificador táctil.
- GPU recomendadas: el autor entrenó en una RTX 5090; por tamaño, cualquier GPU con al menos 4–8 GB de VRAM debería poder ejecutar inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: carga directa con PyTorch (`torch.load("best/model.pt")`); el pipeline completo de inferencia está en el repositorio `Advanced-Robotic-Manipulation/crab`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Requisito hardware adicional: sensores táctiles físicos duales en inferencia; sin ellos el modelo no es funcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crab SmolVLA SA-RWFM (este) | 450M + encoder táctil | no disponible | 75,0% medio en 3 tareas | Apache 2.0 | Hugging Face |
| HapticVLA (`armteam/crab-smolvla-hapticsvla`) | no disponible | no disponible | el autor indica mejor rendimiento que este modelo | no disponible | Hugging Face |
| SmolVLA base (`lerobot/smolvla_base`) | 450M | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de HapticVLA ni de SmolVLA base en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Requiere sensores táctiles físicos duales en inferencia; sin hardware táctil el modelo no puede operar. El propio autor recomienda HapticVLA como alternativa sin tacto y con mejor rendimiento.
- Dataset de entrenamiento muy reducido: solo 27 demostraciones en 3 tareas, lo que limita la generalización a objetos y escenarios no vistos.
- Rendimiento desigual entre tareas: la tarea «Can» cae al 55% de éxito con 9 errores de fuerza en 20 ensayos, frente al 85% de las otras dos.
- La pérdida de validación (6,56) no es comparable con MSE estándar, según advierte el autor; no debe usarse como métrica absoluta de calidad.
- Sesgos conocidos: no documentados; al ser un modelo de política motora, los sesgos relevantes serían de distribución de datos (objetos, posiciones, fuerzas del dataset de entrenamiento).
- Riesgo de alucinación: no aplica en el sentido de texto generado, pero sí existe riesgo de acciones incorrectas o fuera de distribución en estados no vistos.
- Licencia Apache 2.0 permite uso comercial, pero el hardware táctil requerido y la escasez de datos de validación limitan su uso en producción sin evaluación adicional.
- No hay información sobre cuantizaciones soportadas, latencia ni throughput, lo que dificulta planificar despliegues en tiempo real.
- El modelo está diseñado específicamente para el robot Crab y el brazo derecho; no es portable a otras morfologías sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armteam/crab-smolvla-rwfm
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo alumno HapticVLA: https://huggingface.co/armteam/crab-smolvla-hapticsvla
- Repositorio de inferencia: https://github.com/Advanced-Robotic-Manipulation/crab
- Paper citado (HapticVLA, IROS 2026): doi 10.1109/IROS61738.2026.11777360
