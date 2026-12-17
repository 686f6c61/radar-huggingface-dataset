# jvpc0d3r/microduck-sprint-stop

## Resumen

`microduck-sprint-stop` es una política de control para robótica entrenada mediante aprendizaje por refuerzo, publicada por el usuario `jvpc0d3r` en Hugging Face bajo el formato ONNX y la librería `microduck` (proyecto de Pollen Robotics). Su función es hacer que un robot cuadrúpedo de tipo microduck avance en línea recta a aproximadamente 1,6 m/s y se detenga ante una orden en torno a 1 segundo.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una política de control continuo que mapea un comando de velocidad (`twist`) a acciones de actuadores. Acepta únicamente dos comandos discretos: sprint (`twist = [0.35, 0, 0]`, interpretado como interruptor, no como velocidad objetivo) y parada (`twist = [0, 0, 0]`). No puede girar ni desplazarse hacia atrás.

Su relevancia es limitada y experimental: el propio autor advierte que solo ha sido validado en simulación y no se ha probado en un robot real. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere un artefacto muy pequeño o vacío.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por aprendizaje por refuerzo (detalles de red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada basada en comandos `twist`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura de la red neuronal ni el algoritmo de aprendizaje por refuerzo empleado (PPO, SAC u otro), ni el número de parámetros, capas o entradas/salidas exactas más allá del comando `twist`. Tampoco se especifican el entorno de simulación, el número de pasos de entrenamiento ni la composición del dataset de experiencias.

La única información técnica disponible es que la política se exporta en formato ONNX y se integra con la librería `microduck` de Pollen Robotics, lo que sugiere una red pequeña orientada a inferencia embebida en el robot. La tarea aprendida es un comportamiento de locomoción simple: acelerar hasta velocidad de sprint y frenar hasta parada en aproximadamente 1 segundo.

## Capacidades

- Locomoción hacia delante en línea recta a aproximadamente 1,6 m/s.
- Parada ante el comando `twist = [0, 0, 0]` en torno a 1 segundo.
- Interpretación del comando de sprint (`twist = [0.35, 0, 0]`) como interruptor binario, no como velocidad proporcional.
- Ejecución de inferencia en formato ONNX, compatible con despliegue embebido.
- No soporta giro, marcha atrás ni control proporcional de velocidad.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Demostración de locomoción básica en simulación: la política permite reproducir el comportamiento de sprint y parada dentro del entorno simulado de microduck para validar el pipeline de entrenamiento por refuerzo.
- Benchmark de políticas de control en robótica: sirve como referencia mínima para comparar tiempos de aceleración y frenado frente a otras políticas entrenadas para el mismo robot.
- Pruebas de integración con la librería `microduck`: útil para verificar que el pipeline de carga de modelos ONNX y envío de comandos `twist` funciona correctamente antes de entrenar políticas más complejas.
- Prototipado de control reactivo simple: en escenarios simulados donde solo se requiere avance recto y parada (por ejemplo, recorridos lineales en pasillo), la política cubre el comportamiento sin necesidad de un controlador adicional.
- Base para fine-tuning o currículo de entrenamiento: puede servir como punto de partida para entrenar políticas que añadan giro y marcha atrás mediante aprendizaje por refuerzo incremental.
- Validación de latencia de inferencia ONNX en hardware embebido: al ser un artefacto pequeño, permite medir tiempos de inferencia en la plataforma objetivo antes de desplegar políticas más pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica las cifras de comportamiento nominal: velocidad de sprint de aproximadamente 1,6 m/s y tiempo de parada de aproximadamente 1 segundo, sin datos de éxito, varianza ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que indica un artefacto muy pequeño que previsiblemente cabe en CPU.
- GPU recomendadas: no disponible; al ser una política ONNX de robótica, no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: previsiblemente sí, aunque no hay datos confirmados; el formato ONNX permite ejecución en CPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime), integración con la librería `microduck` de Pollen Robotics; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (políticas de control para microduck) ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias

- Solo validado en simulación: el autor indica explícitamente que no se ha probado en un robot real.
- Sin capacidad de giro ni marcha atrás: la política solo ejecuta avance recto y parada.
- El comando de sprint es un interruptor, no una velocidad objetivo proporcional; no permite control fino de velocidad.
- Arquitectura, parámetros y detalles de entrenamiento no documentados, lo que dificulta la reproducibilidad.
- Repositorio sin descargas ni likes y con tamaño de 0,0 GB: posible artefacto incompleto o vacío; conviene verificar los archivos antes de usarlo.
- Licencia Apache-2.0: permite uso comercial con atribución, pero la ausencia de validación en hardware real limita su uso en producción.
- No es un modelo de lenguaje: no soporta texto, visión, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/jvpc0d3r/microduck-sprint-stop
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
