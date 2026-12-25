# jjwilkin/roll-duck

## Resumen

Roll Duck es un modelo de control para robótica publicado por el usuario jjwilkin en Hugging Face, diseñado específicamente como agente ("duck") para el entorno MicroDuck Wipeout, un espacio interactivo de simulación robótica alojado en Hugging Face Spaces. El modelo resuelve una tarea concreta de navegación y control motor: seguir la línea central de un circuito y ejecutar una voltereta hacia delante entrenada cuando detecta que el terreno termina más adelante.

Se distribuye en formato ONNX y su arquitectura, tamaño y proceso de entrenamiento no están documentados en la model card, que se limita a describir la tarea y las entradas/salidas del agente (sentidos: cuerpo, circuito, terreno; actuadores: habilidades). El repositorio tiene un tamaño de 0.0 GB, cero descargas y cero likes en el momento de la consulta, lo que indica un proyecto experimental o de demostración recién publicado (creado y actualizado el 24 de diciembre de 2026).

Su relevancia es limitada fuera del contexto de MicroDuck Wipeout: se trata de un artefacto de política entrenada para un simulador específico, no de un modelo de propósito general. Resulta útil como ejemplo de integración de políticas de control en ONNX dentro de un entorno tipo juego o benchmark de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no disponibles (modelo de control robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura de la red (tipo de capas, número de parámetros, función de pérdida ni algoritmo de entrenamiento). Se indica únicamente que el modelo ha sido entrenado para una habilidad concreta: realizar una voltereta hacia delante ("trained forward roll") cuando el final de la plataforma se detecta por delante, además de mantener la trayectoria por la línea central.

Las entradas del agente se describen como "sentidos" (cuerpo, circuito y terreno) y las salidas como "habilidades" o "drives". No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RL, imitación o evolución. El modelo se exporta en ONNX, lo que sugiere que se integra en el entorno MicroDuck Wipeout mediante un runtime de inferencia ONNX.

## Capacidades

- Control de navegación: seguimiento de la línea central del circuito.
- Detección de fin de plataforma y ejecución de una voltereta hacia delante entrenada.
- Procesamiento de observaciones de cuerpo, circuito y terreno como entradas sensoriales.
- Generación de acciones motoras ("skills") como salida de control.
- Integración con el entorno MicroDuck Wipeout mediante formato ONNX.
- No se documentan capacidades de generación de texto, visión general, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Demostración interactiva en MicroDuck Wipeout: el modelo actúa como política de control del pato dentro del espacio de Hugging Face, permitiendo a los usuarios observar el comportamiento entrenado en tiempo real.
- Benchmark de políticas robóticas en simulador: sirve como referencia base para comparar estrategias de navegación y maniobras acrobáticas en el mismo entorno.
- Prototipo de integración ONNX en pipelines de simulación: ejemplo práctico de cómo cargar y ejecutar una política exportada a ONNX dentro de un entorno de juego o simulación física.
- Investigación educativa sobre control por aprendizaje: útil para estudiar cómo una política entrenada para una tarea compuesta (seguir línea + voltereta) se comporta ante variaciones del terreno.
- Pruebas de robustez de entornos de simulación: el modelo puede emplearse para validar la física y la detección de colisiones del simulador al ejecutar maniobras acrobáticas.
- Base para fine-tuning o evolución de políticas: al ser un artefacto pequeño en ONNX, puede servir como punto de partida para experimentos de optimización de control en el mismo espacio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB, lo que sugiere un modelo muy pequeño que probablemente se ejecuta en CPU.
- GPU recomendadas: no disponibles; por el tamaño del artefacto, no se requiere GPU dedicada.
- Compatibilidad con GPU de consumo: probable en cualquier GPU o incluso en CPU, aunque no está confirmado en la documentación.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) dentro del espacio MicroDuck Wipeout; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada otros modelos comparables de control para MicroDuck Wipeout ni políticas robóticas equivalentes publicadas por el mismo autor.

## Limitaciones y advertencias

- La model card no documenta arquitectura, tamaño, datos de entrenamiento ni métricas, lo que impide evaluar su calidad de forma rigurosa.
- El modelo está especializado en una tarea muy concreta (seguir la línea central y hacer una voltereta al final de la plataforma); no es transferible a otras tareas de robótica sin reentrenamiento.
- No se especifica la licencia, por lo que no se puede confirmar si su uso comercial está permitido.
- El repositorio tiene cero descargas y cero likes, y fue publicado el mismo día de la consulta: se trata de un artefacto sin validación externa.
- No hay información sobre sesgos, robustez ante terrenos no vistos ni comportamiento en condiciones fuera de distribución.
- Al ser un modelo de control y no lingüístico, no aplican consideraciones de idioma, contexto o alucinación textual.

## Enlaces

- Hugging Face: https://huggingface.co/jjwilkin/roll-duck
- Entorno MicroDuck Wipeout: https://huggingface.co/spaces/jjwilkin/microduck-wipeout
