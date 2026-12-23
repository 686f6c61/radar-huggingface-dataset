# Morris0401/act-toyblocks-l2r-60

## Resumen

`Morris0401/act-toyblocks-l2r-60` es un checkpoint de política robótica basada en ACT (Action Chunking Transformer) publicado en el Hub de Hugging Face dentro del ecosistema LeRobot. Lo desarrolla el usuario Morris0401 como parte de un proyecto de curso de IA física, y su propósito es servir como punto de comparación reproducible frente a otros checkpoints del mismo proyecto (la política principal es L2-T-60, con 96/100 de éxito en las mismas escenas).

La política está entrenada para una tarea concreta: la recogida de bloques de juguete ("toy blocks") en un entorno simulado, con 60 demostraciones (40 de la ronda L1-R-40 más 20 adicionales con posiciones aleatorias). El modelo emplea una arquitectura ACT con backbone ResNet18 y predicción de "action chunks" de 100 pasos, entrenada desde cero durante 40.000 pasos con batch size 32. El checkpoint ocupa 0,2 GB y contiene 51.673.736 parámetros.

Su relevancia es acotada pero clara: no es un modelo de propósito general, sino un artefacto de investigación reproducible que permite validar metodologías de aprendizaje por imitación con pocos datos (60 demostraciones) y comparar variantes de entrenamiento bajo condiciones controladas. Resulta útil para desarrolladores e investigadores de robótica que quieran reproducir resultados o como referencia de cómo se estructura un checkpoint LeRobot/ACT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet18 |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje; horizonte de acción de 100 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una política de aprendizaje por imitación que combina un codificador visual (ResNet18) con un transformer que predice un bloque o "chunk" de 100 acciones futuras de forma conjunta, en lugar de una acción por paso. Este diseño reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El checkpoint se entrenó con LeRobot 0.4.4, desde cero, durante 40.000 pasos con batch size 32.

Los datos de entrenamiento provienen del dataset `Morris0401/toyblocks-l2r-60`, compuesto por 60 demostraciones: las 40 de la ronda L1-R-40 más 20 adicionales con posicionamiento aleatorio. No se indica en la información disponible si hubo aumento de datos, regularización específica ni técnicas de RL o DPO (no aplicables en este paradigma de imitación supervisada). Cada política del proyecto proviene de una única ejecución de entrenamiento.

## Capacidades

- Generación de acciones robóticas para la tarea específica de recogida de bloques de juguete en simulación.
- Predicción de chunks de acción de 100 pasos, lo que permite control continuo y coherente durante varios pasos sin replanificación constante.
- Aprendizaje por imitación a partir de demostraciones (60 episodios), sin necesidad de recompensas explícitas.
- Integración con el ecosistema LeRobot (carga de checkpoints, evaluación en simulación).
- No dispone de capacidades de lenguaje, visión general, tool calling, agentes, razonamiento multi-paso ni multilingüismo: es una política especializada de robótica.

## Casos de uso

- Reproducción de experimentos de comparación: el checkpoint se publica explícitamente para reproducir las comparativas del informe del proyecto; se carga con LeRobot y se evalúa en las mismas escenas y semillas (101 y 202) para verificar los resultados reportados.
- Estudio de aprendizaje por imitación con pocos datos: sirve como referencia de hasta dónde llega una política ACT entrenada con solo 60 demostraciones, útil para diseñar experimentos de bajo presupuesto de datos.
- Baseline en investigación de manipulación: al ser un checkpoint público con métricas conocidas (75/100), puede usarse como línea base frente a nuevas políticas o variantes de entrenamiento en la misma tarea.
- Validación de pipelines de entrenamiento LeRobot: permite comprobar que una instalación de LeRobot 0.4.4, un entorno simulado y el dataset asociado reproducen el entrenamiento y la evaluación esperados.
- Docencia y formación en robótica: ejemplo completo y trazable de un flujo LeRobot (dataset, entrenamiento, checkpoint, evaluación en simulación) con código y pasos de reproducción públicos.
- Pruebas de integración de inferencia robótica: útil para validar la carga de safetensors, el preprocesado de observaciones con ResNet18 y la ejecución de action chunks en un bucle de control simulado.

## Benchmarks y rendimiento

Evaluación formal en simulación reportada en la model card:

| Semilla | Éxitos |
|---|---|
| Seed 101 | 36/50 |
| Seed 202 | 39/50 |
| Total | 75/100 |

Referencia comparativa del mismo proyecto: la política principal L2-T-60 obtiene 96/100 en las mismas escenas. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repo), la inferencia en fp32 requiere del orden de 0,2-0,3 GB de pesos más el estado del entorno y buffers de observación, por lo que es viable en GPUs consumer de gama baja.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en la práctica; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40 o superiores), aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: LeRobot (librería indicada en el checkpoint); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Morris0401/act-toyblocks-l2r-60 | 51.673.736 | action chunk 100 | 75/100 en simulación | no disponible | Hub de Hugging Face (LeRobot) |
| Morris0401/act-toyblocks-l2t-60 | no disponible | action chunk 100 (según proyecto) | 96/100 en las mismas escenas | no disponible | Hub de Hugging Face (LeRobot) |
| Otras políticas ACT de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa más directa es con L2-T-60 del mismo autor y proyecto, que supera a este checkpoint (96/100 frente a 75/100) en las mismas escenas. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea de recogida de bloques de juguete en simulación; no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- Rendimiento moderado: 75/100 de éxito en simulación, inferior a la política principal del proyecto (96/100); no debe usarse como política de producción para la tarea.
- Entrenado con solo 60 demostraciones y una única ejecución por política, lo que limita la robustez y la significancia estadística de las comparaciones.
- Sin información sobre licencia: no se puede asumir uso comercial libre; conviene contactar con el autor antes de cualquier uso fuera de investigación.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución; al ser una política de imitación, puede fallar de forma silenciosa ante configuraciones de escena no vistas.
- No es un modelo de lenguaje: no soporta texto, idiomas, tool calling ni razonamiento; cualquier uso fuera de robótica es inadecuado.
- Checkpoint publicado para reproducibilidad de un informe académico; su mantenimiento y soporte no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Morris0401/act-toyblocks-l2r-60
- Dataset de entrenamiento: https://huggingface.co/datasets/Morris0401/toyblocks-l2r-60
- Política principal del proyecto (L2-T-60): https://huggingface.co/Morris0401/act-toyblocks-l2t-60
- Código y pasos de reproducción: https://github.com/morris0401/physical-ai26-course-project/tree/main/experiments/lowdata
