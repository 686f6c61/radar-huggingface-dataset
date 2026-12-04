# gulucaptain/RoboKata

## Resumen

RoboKata es un adaptador LoRA para robótica publicado por el usuario gulucaptain sobre el checkpoint fundacional Robbyant-Research/zero-wam-pretrain. Se trata de un "world action model" (WAM): un modelo que predice observaciones futuras y, a partir de ellas, genera acciones de control para un robot. El adaptador se ha entrenado para que la rama de acción lea directamente una demostración de referencia (vídeo de una tarea realizada por un humano u otro robot) y la use para guiar la predicción de la siguiente acción, en lugar de limitarse a imitar de forma genérica.

El problema que aborda es la fidelidad a la demostración: una política puede completar la tarea (por ejemplo, coger el objeto correcto) pero ignorar el procedimiento demostrado (ruta distinta, punto de agarre distinto). RoboKata introduce tres mecanismos —Demo Cross-Attention, semantic foresight y Foresight Indexing— para que la predicción de vídeo futuro determine qué fotogramas de la demostración son relevantes para la acción siguiente, sin necesidad de etiquetas de alineamiento de fotogramas.

El modelo se publica como adaptador LoRA (1,9 GB de repositorio) con licencia Apache 2.0, y el paper asociado reporta un 63,2 % de éxito estricto en RoboKata-Bench y un 54,3 % de éxito de tarea en seis tareas no vistas de RoboTwin 2.0 con demostraciones en vídeo humano. Es relevante ahora porque propone una vía para reutilizar demostraciones entre morfologías (cross-embodiment) en imitación en contexto, un área activa en robótica basada en modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World action model (WAM) sobre checkpoint fundacional zero-wam-pretrain; adaptador LoRA con Demo Cross-Attention, semantic foresight y Foresight Indexing |
| Parametros totales | no disponible (el adaptador LoRA pesa 1,9 GB; el checkpoint base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible (modelo orientado a percepción visual y control motor, no a texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter.safetensors) + adapter_config.json, normalization.json y adapter.json |

## Arquitectura y entrenamiento

RoboKata es un adaptador LoRA sobre el modelo fundacional Robbyant-Research/zero-wam-pretrain, que actúa como "world action model": predice observaciones futuras y deriva de ellas las acciones. El adaptador añade tres componentes. Demo Cross-Attention (DCA) permite que los tokens de acción lean directamente características de demostración congeladas extraídas con DINOv2. Semantic foresight (SF) supervisa durante el entrenamiento la predicción de características DINOv2 futuras. Foresight Indexing (FI) compara las características del vídeo predicho con las de la demostración y sesga la atención hacia los fotogramas relevantes, sin necesidad de etiquetas de alineamiento entre fotogramas.

El adaptador publicado corresponde a la variante "11.11 mixed25k" y espera como entrada RGB de cámara externa de la demostración y una consulta con RGB de cámara externa y de muñeca izquierda. El número de tokens de entrenamiento, la composición exacta del dataset y si hubo RLHF o DPO no se detallan en la información disponible. La innovación principal es el uso de la predicción de vídeo como índice sobre la demostración, lo que permite reutilizar demostraciones de otra morfología (cross-embodiment) para guiar la acción.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones RGB (cámara externa y muñeca izquierda) y de una demostración de referencia.
- Predicción de observaciones futuras (world model) y uso de esas predicciones para indexar la demostración.
- Imitación en contexto fiel a la demostración: respeta puntos de paso y procedimiento, no solo el resultado final.
- Generalización cross-embodiment: la demostración puede proceder de otra morfología o de vídeo humano.
- Funcionamiento en bucle cerrado (closed-loop) según los resultados del paper.
- Inferencia offline: el punto de entrada offline predice el primer chunk de acciones a partir de un par grabado.
- No se documentan capacidades de texto, tool calling, agentes conversacionales, visión general ni audio.

## Casos de uso

- Manipulación robótica guiada por demostración: el robot ejecuta una tarea siguiendo el procedimiento mostrado en un vídeo, usando DCA para leer las características de la demostración y FI para seleccionar los fotogramas relevantes en cada paso.
- Reutilización de vídeos humanos como demostraciones: al ser cross-embodiment, permite entrenar o guiar políticas con grabaciones de operarios humanos sin teleoperación específica del robot.
- Tareas de ensamblaje con puntos de paso estrictos: el éxito estricto en RoboKata-Bench exige pasar por los waypoints demostrados, lo que encaja en procesos donde el orden y la ruta importan (atornillado, inserción, apilado).
- Evaluación de políticas en simulación: RoboTwin 2.0 se usa como banco de pruebas para medir éxito de tarea en tareas no vistas, útil para validar adaptadores antes de desplegar en hardware.
- Investigación en imitación en contexto: sirve como referencia reproducible (adaptador, normalización y configuración publicados) para estudiar fidelidad a la demostración en world action models.
- Predicción offline de chunks de acción: el punto de entrada offline permite generar el primer chunk de acciones a partir de un par grabado, útil para análisis post-hoc de políticas o para arrancar un bucle cerrado.
- Prototipado en laboratorio con GPUs de consumo: al ser un adaptador LoRA de 1,9 GB sobre un checkpoint fundacional, el coste de almacenamiento y distribución es bajo, aunque los requisitos de inferencia dependen del modelo base.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| RoboKata-Bench | Exito estricto (pasa los waypoints demostrados) | 63,2 % |
| RoboTwin 2.0 (6 tareas no vistas, demostraciones en vídeo humano) | Exito de tarea | 54,3 % |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos benchmarks, ni cifras de MMLU, HumanEval o GSM8K (no aplicables a un modelo de robótica).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del checkpoint fundacional zero-wam-pretrain, cuyos parámetros no se detallan; el adaptador LoRA en sí ocupa 1,9 GB en disco.
- GPU recomendadas: no disponible. Para robótica con modelos de vídeo y DINOv2 se suele requerir GPU con memoria amplia (A100, H100 o RTX 4090), pero no hay datos confirmados para este modelo.
- ¿Cabe en GPU de consumo? No confirmado; el adaptador es pequeño, pero el modelo base y el procesamiento de vídeo condicionan la viabilidad.
- Opciones de despliegue: implementación de inferencia propia de RoboKata (según la model card), con el checkpoint fundacional fijado en adapter_config.json. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros world action models, políticas de imitación o adaptadores LoRA de robótica, ni datos de parámetros, contexto o rendimiento de alternativas.

## Limitaciones y advertencias

- El adaptador está acoplado a una revisión concreta del checkpoint fundacional (fijada en adapter_config.json); usar otra revisión puede romper la inferencia.
- Requiere un formato de entrada específico: RGB de cámara externa de la demostración y consulta con RGB externo y de muñeca izquierda. No admite otras configuraciones sin reentrenamiento.
- Los resultados reportados son en benchmarks de simulación (RoboKata-Bench y RoboTwin 2.0); no hay evidencia publicada de despliegue en hardware real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual (gulucaptain), no un laboratorio consolidado; conviene tratar la reproducibilidad con cautela.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; en robótica, los fallos de percepción o de predicción de vídeo pueden provocar colisiones o daños, por lo que se recomienda supervisión y límites de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base zero-wam-pretrain puede tener sus propias condiciones; verificar antes de producción.
- No hay información sobre idiomas, contexto textual ni capacidades de lenguaje; no es un modelo de propósito general.
- El paper está citado con año 2026 y el repositorio se creó en diciembre de 2026; verificar la disponibilidad y vigencia de los enlaces arXiv.

## Enlaces

- Hugging Face: https://huggingface.co/gulucaptain/RoboKata
- Modelo base: https://huggingface.co/Robbyant-Research/zero-wam-pretrain
- Búsqueda arXiv del paper: https://arxiv.org/search/?query=Watching+the+Demo%2C+or+Ignoring+It%3F+Demonstration-Faithful+In-Context+Imitation+for+World+Action+Models&searchtype=title
- Repositorio de pesos (descarga): https://huggingface.co/gulucaptain/RoboKata/tree/main
- Figura de overview: https://huggingface.co/gulucaptain/RoboKata/blob/main/assets/robokata-overview.png
