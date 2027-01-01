# JosiHosi/the-unanswered-e2b

## Resumen

The Unanswered — E2B 125-spell adapter preview es un conjunto de tres adaptadores PEFT LoRA (entrenados con QLoRA) publicados por el proyecto The Unanswered sobre el modelo base google/gemma-4-E2B-it de Google DeepMind. Cada adaptador se entrenó sobre el mismo conjunto de 125 hechizos ("spells") pero con textos de profesores distintos: DeepSeek v4.1 Flash, Qwen4 35B A3B y Mistral5 Flash. La pérdida supervisada se limitó a objetivos de llamada a herramienta de tipo Weave.

Se trata de una vista previa experimental, no de un modelo final ni de una versión cerrada del juego: los checkpoints son tempranos y, según el autor, todavía no igualan a la referencia de evaluación (Luna, usada solo como referencia de comparación y no como profesor de destilación) en la resolución de deseos completos. El repositorio no incluye pesos fusionados en GGUF, textos de entrenamiento ni registros de proveedores.

La relevancia es limitada pero específica: sirve como ejemplo reproducible de adaptación mediante QLoRA de un modelo de la familia Gemma 4 E2B a una tarea muy restringida (selección y ejecución de hechizos mediante llamadas a herramientas), con evaluación propia sobre deseos derivados de Reddit y métricas de precisión por cláusula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores PEFT LoRA (entrenados con QLoRA) sobre el modelo base google/gemma-4-E2B-it; la arquitectura del base no se detalla en la informacion disponible |
| Parametros totales | No disponible (solo se distribuyen los pesos del adaptador; el repo ocupa 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; no se especifican formatos de cuantizacion para inferencia |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT), con configuraciones PEFT originales |

## Arquitectura y entrenamiento

El repositorio contiene tres adaptadores LoRA independientes, uno por cada profesor (DeepSeek v4.1 Flash, Qwen4 35B A3B y Mistral5 Flash), todos aplicados sobre la misma revisión fijada del modelo base google/gemma-4-E2B-it (revisión `4adf15748de9e1a0097b6274cee9c15836c41c37`). El entrenamiento emplea QLoRA y limita la pérdida supervisada a los objetivos de llamada a herramienta Weave, de modo que el adaptador aprende a emitir llamadas de hechizo y no a generar texto libre.

La carga no es automática: la configuración archivada apunta a una ruta local de la máquina de entrenamiento (`/workspace/snapshot`), por lo que hay que cargar primero el modelo base fijado con el cargador de Transformers compatible y después aplicar un adaptador con `PeftModel.from_pretrained(base, "JosiHosi/the-unanswered-e2b", subfolder="125/deepseek")` (o `125/qwen`, `125/mistral`). El autor indica que se requiere el runtime y el arnés de juego adecuados. No se incluyen textos de entrenamiento ni de evaluación.

## Capacidades

- Generación de llamadas a herramientas (tool calling) restringidas al esquema Weave de hechizos.
- Selección y ejecución de hechizos dentro de un conjunto fijo de 125 entradas.
- Razonamiento de varios pasos orientado a la resolución de deseos del usuario, medido como cláusulas atómicas cumplidas.
- Adaptación específica por profesor: tres variantes con comportamientos distintos según los datos de destilación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Prototipado de agentes de juego con herramientas: el adaptador emite llamadas Weave estructuradas, útil para integrar un bucle de juego donde el modelo selecciona hechizos en lugar de generar texto libre.
- Evaluación de pipelines de destilación LoRA: los tres adaptadores comparten base y conjunto de datos, lo que permite comparar profesores (DeepSeek, Qwen, Mistral) bajo un mismo arnés.
- Investigación sobre generalización en tareas cerradas: el conjunto de 69 deseos derivados de Reddit y 209 cláusulas atómicas ofrece una métrica reproducible de precisión por cláusula.
- Experimentos de QLoRA de bajo coste: al ser adaptadores sobre un modelo E2B, el coste de entrenamiento y almacenamiento es reducido respecto a ajustes completos.
- Integración en arneses de prueba de juegos: permite medir tiempo de respuesta mediano por petición (12,77 a 15,16 s en las variantes evaluadas) en un entorno controlado.
- Referencia didáctica de despliegue PEFT: sirve para practicar la carga manual de un modelo base fijado por revisión y la aplicación de subcarpetas de adaptadores.

## Benchmarks y rendimiento

Evaluación previa según el autor: 69 deseos primarios derivados de Reddit y 209 cláusulas atómicas solicitadas; cada deseo pesa igual independientemente del número de cláusulas. Los rangos inferior y superior tratan las cláusulas desconocidas como 0 o 1 y no son intervalos de confianza.

| Modelo | Precisión por cláusula % | Jugables / 69 | Completos / 69 | Estrictos / 69 | Respuesta mediana (s) |
|---|---:|---:|---:|---:|---:|
| Stock E2B | 4,16 | — | — | — | — |
| DeepSeek 125 | 7,37–8,45 | 67 | 0 | 0 | 13,72 |
| Qwen 125 | 6,79–8,12 | 68 | 0 | 0 | 15,16 |
| Mistral 125 | 7,27–8,24 | 68 | 0 | 0 | 12,77 |
| Luna reference | 40,03–45,03 | 58 | 8 | 3 | 23,83 |

Los resultados son observaciones específicas de la tarea y del arnés empleado, no garantías de generalización. Un caso de la referencia Luna quedó marcado como interrumpido por infraestructura; C026 es un diagnóstico separado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Gemma 4 E2B y de la cuantización elegida.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante Transformers y PEFT (`PeftModel.from_pretrained` sobre el modelo base fijado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta mediana de respuesta por petición de 13,72 s (DeepSeek 125), 15,16 s (Qwen 125) y 12,77 s (Mistral 125) en su arnés de evaluación; no se especifica hardware ni throughput.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Rendimiento (cláusula %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| The Unanswered E2B 125 (DeepSeek/Qwen/Mistral) | gemma-4-E2B-it | No disponible | No disponible | 6,79–8,45 | Apache-2.0 | HF, 3 adaptadores |
| Gemma 4 E2B IT (stock) | — | No disponible | No disponible | 4,16 | No disponible | HF |
| Luna reference | No disponible | No disponible | No disponible | 40,03–45,03 | No disponible | Referencia de evaluación, no publicada como modelo comparable |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Vista previa experimental: los checkpoints son tempranos y no igualan a la referencia Luna en deseos completos (0 de 69 frentes a 8 de 69 en Luna).
- Riesgo de alucinación de llamadas a herramientas: la pérdida se limita a objetivos Weave, pero no hay datos de robustez fuera del arnés.
- Idiomas soportados y sesgos conocidos: no disponibles.
- La configuración PEFT archivada apunta a una ruta local de la máquina de entrenamiento; la carga automática puede fallar.
- Requiere el runtime y el arnés de juego del proyecto para funcionar correctamente.
- No se incluyen pesos fusionados ni GGUF, textos de entrenamiento o de evaluación, registros de proveedores ni secretos.
- Licencia Apache-2.0 en el adaptador; los términos del modelo base deben consultarse en su repositorio y en la atribución de Google DeepMind.
- Los resultados de evaluación son específicos de la tarea y no garantizan generalización a otros dominios o conjuntos de hechizos.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/JosiHosi/the-unanswered-e2b
- Proyecto The Unanswered (GitHub): https://github.com/josihosi/The-Unanswered
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
