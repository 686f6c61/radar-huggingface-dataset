# jakitliang/Echo-Qwen3-4B-NPU

## Resumen

Echo-Qwen3-4B-NPU es una exportación no oficial del modelo Qwen3-4B de Qwen (Alibaba) a formato OpenVINO IR, cuantizada en INT4 simétrico con tamaño de grupo 128 y optimizada para su ejecución en las NPU de Intel. El repositorio lo publica el usuario jakitliang como artefacto de distribución para el proyecto Echo, un servidor de inferencia local, y no constituye una publicación oficial de Qwen.

El modelo resuelve un problema concreto de despliegue: llevar un LLM de 4.000 millones de parámetros a hardware consumer con NPU Intel manteniendo un peso de repositorio de 2,3 GB gracias a la cuantización INT4. Es relevante porque demuestra la ruta de conversión Qwen3 → OpenVINO IR → INT4 para aceleración NPU, un patrón cada vez más habitual en inferencia local en PC y dispositivos edge con silicio Intel.

La información disponible procede únicamente de la model card y de los metadatos de Hugging Face; no se publican parámetros activos, longitud de contexto, ni resultados de evaluación específicos para esta exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-4B (detalle de arquitectura no disponible en la informacion proporcionada) |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B) |
| Parametros activos | no disponible (el modelo base no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 simetrico con group size 128 (OpenVINO IR) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF en este repo) |

## Arquitectura y entrenamiento

El repositorio es una conversión de Qwen/Qwen3-4B a OpenVINO IR, seguida de cuantización a INT4 simétrico con tamaño de grupo 128. No se ha entrenado ni ajustado el modelo: hereda íntegramente los pesos y el entrenamiento del Qwen3-4B original. La model card no documenta detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que esos datos corresponden al modelo base y no se reproducen aquí.

La innovación técnica de esta distribución es el pipeline de conversión y cuantización para Intel NPU: el artefacto está diseñado para cargarse desde el servidor Echo mediante `echo_server.exe serve qwen3-4b-npu`, lo que implica que el runtime gestiona la inferencia sobre el backend OpenVINO/NPU. No se detalla en la información disponible si la conversión preserva mecanismos específicos de Qwen3 como el modo de razonamiento o el control de "thinking mode" del modelo original.

## Capacidades

- Generación de texto en el formato que exige el runtime Echo (pipeline_tag: text-generation).
- Hereda las capacidades del modelo base Qwen3-4B, aunque la model card no las detalla explícitamente.
- Ejecución en NPU Intel mediante el runtime OpenVINO.
- Integración con el modelo y tokenizador colocados conjuntamente en `models/qwen3-4b-npu` dentro de la biblioteca de modelos de Echo.
- No se documenta soporte de tool calling, agentes, visión, audio ni capacidades multilingües para esta exportación concreta.

## Casos de uso

- Inferencia local en PC con NPU Intel: el modelo se carga en el servidor Echo y se ejecuta sobre el backend NPU con pesos INT4, reduciendo el consumo energético y liberando la GPU para otras tareas.
- Asistentes de escritorio offline: al ocupar 2,3 GB en disco y no requerir conexión a la nube, es apto para aplicaciones de escritorio que necesitan un LLM embebido con licencia permisiva (Apache 2.0).
- Prototipado de pipelines OpenVINO: sirve como referencia para equipos que quieran reproducir la conversión Qwen3 → OpenVINO IR → INT4 y validar el flujo con un ejemplo público.
- Despliegue en dispositivos edge con silicio Intel: escenarios de fábrica, kiosco o estación de trabajo donde la NPU es el acelerador principal y no hay GPU dedicada.
- Evaluación comparativa de cuantización INT4: útil para medir degradación de calidad frente al Qwen3-4B en BF16/FP16 al aplicar group size 128 en NPU.
- Servicio de generación de texto en entornos con restricciones de memoria: el formato IR INT4 permite cargar el modelo en equipos con poca VRAM o memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de velocidad de inferencia en NPU para esta exportación.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2,3 GB en disco; en ejecución INT4 con group size 128 se espera un consumo del mismo orden, aunque no se publica la cifra exacta en la información disponible.
- Aceleradores compatibles: Intel NPU (es el destino declarado por los tags `openvino` e `intel-npu`).
- Cabe en hardware consumer con NPU Intel; no se documenta compatibilidad con GPU NVIDIA ni AMD en esta model card.
- Opciones de despliegue: servidor Echo (`echo_server.exe serve qwen3-4b-npu`); el resto de runtimes OpenVINO no se detallan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización en repo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jakitliang/Echo-Qwen3-4B-NPU | 4B | no disponible | INT4 simétrica (group 128), OpenVINO IR | Apache 2.0 | HF, 21 descargas, 0 likes |
| Qwen/Qwen3-4B (base) | 4B | no disponible en la información proporcionada | safetensors en BF16/FP16 | Apache 2.0 | HF oficial |
| Otras exportaciones OpenVINO de Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación fiable es frente al modelo base Qwen/Qwen3-4B: ambos comparten pesos y licencia Apache 2.0, pero esta distribución Reduce el peso a INT4/OpenVINO IR y se orienta exclusivamente a la NPU Intel vía Echo, mientras que el original ofrece los pesos sin cuantizar para GPU/CPU con runtimes habituales.

## Limitaciones y advertencias

- Exportación no oficial: el autor declara explícitamente que "not an official Qwen export"; no hay garantía de soporte ni validación por parte de Qwen.
- Repositorio muy reciente (creado el 26-12-2026) con 21 descargas y 0 likes: no hay evidencia comunitaria de estabilidad ni de calidad de la cuantización.
- Cuantización INT4 con group size 128: cabe esperar degradación de precisión frente al modelo en BF16/FP16, especialmente en tareas de razonamiento y matemáticas, aunque no se publican mediciones.
- Compatibilidad limitada: los tags apuntan a OpenVINO e Intel NPU; el uso en otros backends no está documentado.
- No se documentan idiomas soportados, contexto máximo, sesgos, ni comportamiento de alucinación para esta exportación.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B conviene revisar también los términos del modelo base.
- Dependencia del runtime Echo: el flujo de carga descrito está ligado a `echo_server.exe`, por lo que la portabilidad a otros servidores OpenVINO requerirá trabajo adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jakitliang/Echo-Qwen3-4B-NPU
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Proyecto Echo (GitHub): https://github.com/jakitliang/echo
- Guía de usuario de Echo: https://github.com/jakitliang/echo/blob/main/docs/user-guide.md
