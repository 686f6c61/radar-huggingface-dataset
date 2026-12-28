# greycat111/L2WM-Reacher

## Resumen

L2WM-Reacher es un checkpoint de un modelo del mundo (world model) orientado a planificación visual en el entorno Reacher, desarrollado por Yupu Yao y Lu Cheng (Pennsylvania State University). El modelo predicen transiciones de estado visual: dado un estado latente y una secuencia de acciones, estima el estado visual resultante, lo que permite planificar acciones sin interactuar con el entorno real.

La arquitectura mantiene un estado latente de 192 dimensiones que se actualiza mediante un operador de rango 32 dependiente del historial, con cuatro cabezas de predicción. El checkpoint corresponde al diccionario de estado de PyTorch de la época 10 y utiliza tres estados latentes y cinco controles de entorno por bloque de acción. Se distribuye como pesos `weights.pt` más un `config.json`, sin pipeline declarado en Hugging Face.

Su relevancia es acotada: es un artefacto de investigación con 30 descargas y sin licencia especificada, pensado para reproducir los resultados del artículo asociado (arXiv:2612.39633) dentro del proyecto L2WM, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo latente con operador de rango 32 dependiente del historial y cuatro cabezas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el predictor usa tres estados latentes y cinco controles por bloque de accion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision/planificacion, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dictionary (`weights.pt`) y `config.json` |

## Arquitectura y entrenamiento

L2WM es un modelo del mundo que representa el estado del entorno en un espacio latente de 192 dimensiones. La transición entre estados se calcula con un operador matricial de rango 32 cuya aplicación depende del historial de estados y acciones, y la salida se reparte en cuatro cabezas de predicción. El checkpoint de Reacher usa tres estados latentes de contexto y cinco controles de entorno por bloque de acción, lo que define la interfaz entre acciones y predicción visual.

El modelo se entrenó sobre el conjunto de datos del entorno Reacher del proyecto L2WM y el artefacto publicado corresponde a la época 10. No se dispone de información sobre el número de tokens o transiciones de entrenamiento, la composición del dataset ni sobre el uso de técnicas de ajuste por refuerzo o preferencias. El artículo asociado se titula "The Geometry of Action-Induced Change in World Models".

## Capacidades

- Predicción de transiciones de estado visual en el entorno Reacher a partir de un estado latente y una acción.
- Planificación visual basada en modelo: simular trayectorias en el espacio latente para seleccionar acciones.
- Representación latente compacta de 192 dimensiones con actualización mediante operador de rango bajo (32).
- Condicionamiento por historial: el operador de transición depende de los estados latentes previos.
- Cuatro cabezas de predicción (su cometido concreto no está detallado en la model card).
- No se documenta soporte de tool calling, agentes generales, multilingüismo ni modalidades distintas de la visual.

## Casos de uso

- Reproducción de resultados de investigación: ejecutar `eval.py --config-name=reacher policy=weights/reacher` con el dataset de Reacher instalado para validar las cifras del artículo.
- Planificación en entornos de control continuo de bajo dimensionalidad: usar el predictor para evaluar secuencias de acciones candidatas en el espacio latente antes de ejecutarlas.
- Simulación de bajo coste para entrenamiento de políticas: generar transiciones latentes sintéticas sin llamar al simulador físico en cada paso.
- Estudio de operadores de rango bajo en modelos del mundo: el checkpoint sirve como referencia para comparar representaciones latentes de 192 dimensiones y rango 32.
- Evaluación de generalización por bloques de acción: los cinco controles por bloque permiten analizar cómo escala la predicción con la longitud de la secuencia de acciones.
- Docencia y prototipado en cursos de aprendizaje por refuerzo basado en modelo: el tamaño reducido del repositorio (0,0 GB declarados) y el formato de pesos simplifican la puesta en marcha.
- Integración como componente de un pipeline mayor de L2WM: el checkpoint de Reacher es uno de los cuatro publicados en la colección del proyecto y puede combinarse con el resto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; no se declara el número de parámetros ni el tamaño real de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada, aunque el tamaño declarado del repositorio (0,0 GB) y el formato `weights.pt` indican que el artefacto publicado es pequeño; no hay confirmación oficial.
- Opciones de despliegue: ejecución mediante el script `eval.py` del repositorio del proyecto (https://github.com/yupuyao/l2wm) con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas concretas. La model card no menciona modelos comparables y no se han encontrado datos de rendimiento en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| L2WM-Reacher | no disponible | no disponible | no disponible | Hugging Face, 30 descargas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint específico del entorno Reacher; no debe esperarse transferencia a otras tareas sin reentrenamiento.
- No hay licencia declarada, lo que impide asumir permisos de uso comercial o de redistribución.
- No se publican métricas de rendimiento ni comparativas en la información disponible.
- El artefacto corresponde a la época 10; no se indica si es el mejor checkpoint ni si existen versiones posteriores.
- La model card no detalla el cometido de las cuatro cabezas de predicción ni la interfaz completa de entrada y salida.
- El pipeline no está declarado en Hugging Face, por lo que no puede invocarse mediante la Inference API estándar.
- El repositorio tiene 30 descargas y 0 likes, lo que limita la validación externa por parte de la comunidad.
- No se dispone de información sobre sesgos, riesgos de alucinación o limitaciones de contexto más allá de los tres estados latentes y los cinco controles por bloque de acción.

## Enlaces

- Hugging Face: https://huggingface.co/greycat111/L2WM-Reacher
- Artículo (arXiv): https://arxiv.org/abs/2612.39633
- Colección con los cuatro checkpoints: https://huggingface.co/collections/greycat111/l2wm-6b2c0234d4088ad35e103a13
- Código: https://github.com/yupuyao/l2wm
