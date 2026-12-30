# kanra13/NetGPT-Routing-Models

## Resumen

NetGPT-Routing-Models es un repositorio de checkpoints que acompaña al proyecto de código abierto NetGPT-Routing, desarrollado por el usuario kanra13. No se trata de un único modelo, sino de cuatro checkpoints autocontenidos en formato Transformers que cubren las piezas de un sistema de enrutamiento de modelos: un planificador PPO de siguiente herramienta, un puntuador de preferencias por pares, un router con entrenamiento continuo de recompensa y un checkpoint derivado de Granite 4.2 8B tras actualizaciones guiadas por verificador.

El problema que resuelve es el enrutamiento de peticiones entre modelos y herramientas dentro de flujos de aprendizaje federado, combinando checkpoints de tipo CausalLM con otros de tipo SequenceClassification. El repositorio ocupa 78,0 GB y no incluye benchmarks ni tarjeta de modelo detallada sobre datos de entrenamiento, ventanas de contexto o cuantizaciones disponibles.

Es relevante ahora únicamente como material de investigación temprano: tiene 0 descargas y 0 likes, su licencia es "other" con nombre `upstream-model-licenses` y no se han publicado resultados de evaluación. Cualquier uso en producción debería considerar estos avisos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoints Transformers; el planificador y el modelo adaptado usan AutoModelForCausalLM, los dos scorers usan AutoModelForSequenceClassification) |
| Parametros totales | No disponible (el submodelo `granite/adapted` deriva de Granite 4.2 8B; el resto no especificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Other (upstream-model-licenses; derivados de DeepSeek-R1-Distill-Qwen bajo MIT y Qwen bajo Apache 2.0; Granite 4.2 8B bajo Apache 2.0) |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 78,0 GB |
| Libreria | transformers |
| Etiquetas | federated-learning, model-routing, endpoints_compatible |

Subcarpetas incluidas:

| Subcarpeta | Rol | Clase de modelo |
|---|---|---|
| `main/policy` | Planificador de siguiente herramienta entrenado con PPO, paso 450 | AutoModelForCausalLM |
| `main/reward` | Puntuador de preferencias por pares | AutoModelForSequenceClassification |
| `main/router` | Entrenamiento continuo de recompensa para enrutamiento | AutoModelForSequenceClassification |
| `granite/adapted` | Granite 4.2 8B tras actualizaciones guiadas por verificador, paso 3 | AutoModelForCausalLM |

## Arquitectura y entrenamiento

La arquitectura concreta (transformer denso, MoE, híbrido u otra) no está documentada en la información disponible. Por las clases de modelo indicadas, se infiere que los checkpoints `main/policy` y `granite/adapted` son modelos autorregresivos de lenguaje de la familia CausalLM, mientras que `main/reward` y `main/router` son cabezas de clasificación de secuencia que producen logits crudos de puntuación.

El entrenamiento reportado incluye: PPO para el planificador `main/policy` hasta el paso 450; entrenamiento continuo de recompensa para el router; y actualizaciones guiadas por verificador sobre Granite 4.2 8B hasta el paso 3. Los checkpoints principales son derivados ajustados de la familia DeepSeek-R1-Distill-Qwen, y el checkpoint de Granite fue modificado mediante ajuste supervisado y actualizaciones de política guiadas por verificador. No se dispone de número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del propio esquema de enrutamiento y aprendizaje federado.

## Capacidades

- Planificación del siguiente paso (selección de siguiente herramienta) mediante el checkpoint `main/policy`, entrenado con PPO.
- Puntuación de preferencias por pares con `main/reward`, útil para ranking de respuestas o trayectorias.
- Enrutamiento de modelos mediante `main/router`, con logits crudos como puntuación.
- Capacidades derivadas de Granite 4.2 8B en `granite/adapted`, sujetas a las modificaciones aplicadas en el paso 3.
- Integración con Transformers y con endpoints compatibles (`endpoints_compatible`).
- No se documentan explícitamente capacidades de tool calling, agentes multi-paso, multilingüismo, visión, audio o modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Enrutamiento de peticiones en una plataforma multi-modelo: usar `main/router` para puntuar la idoneidad de cada candidato y despachar la petición al modelo o herramienta más adecuada.
- Planificación de llamadas a herramientas en un agente: `main/policy` selecciona la siguiente herramienta en función del estado, integrándose con el script de enrutamiento del repositorio.
- Ranking y filtrado de respuestas candidatas: `main/reward` puntúa pares de respuestas para seleccionar la preferida en pipelines de evaluación o RLHF.
- Investigación en aprendizaje federado: usar los cuatro checkpoints como referencia para reproducir experimentos de NetGPT-Routing y analizar el efecto de las actualizaciones guiadas por verificador.
- Evaluación de la calidad de planificación: los logits de `main/policy` pueden emplearse como señal para comparar planes generados por distintos modelos base.
- Ajuste fino de modelos base: partir de `granite/adapted` (Granite 4.2 8B modificado) como punto de inicio para tareas propias de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el conjunto; el repositorio completo ocupa 78,0 GB en disco, lo que exige almacenamiento significativo incluso antes de cargar un submodelo.
- GPU recomendadas: no disponible. Por el tamaño del repositorio se puede inferir que algunos checkpoints pertenecen a familias de 7-8B o superiores, pero el autor no detalla requisitos concretos.
- Capacidad en GPU de consumo: no disponible. Los checkpoints de tipo SequenceClassification pueden ser más ligeros, pero no se especifica.
- Opciones de despliegue: Transformers (librería declarada) y endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con modelos alternativos de enrutamiento ni con versiones base de referencia.

## Limitaciones y advertencias

- El repositorio no incluye benchmarks ni métricas de calidad; el rendimiento real es desconocido.
- Los checkpoints `main/policy` y `granite/adapted` están entrenados muy pocos pasos (paso 450 y paso 3 respectivamente), lo que indica un estado de investigación temprano.
- La licencia es "other" con `upstream-model-licenses`: el uso comercial está sujeto a las licencias de los modelos base (MIT de DeepSeek-R1-Distill-Qwen, Apache 2.0 de Qwen y Apache 2.0 de Granite 4.2 8B) y a las condiciones del repositorio.
- Los pesos de Granite fueron modificados y difieren del original; no se dispone de garantías de comportamiento.
- No hay información sobre idiomas soportados, sesgos ni riesgo de alucinación.
- El tamaño del repositorio (78,0 GB) puede complicar su descarga y despliegue; se recomienda descargar solo el subdirectorio necesario (`--include`).
- Las comprobaciones de acción evalúan la planificación, no el éxito de una ejecución completa de aprendizaje federado, según advierte el autor.

## Enlaces

- Hugging Face: https://huggingface.co/kanra13/NetGPT-Routing-Models
- Repositorio NetGPT-Routing: https://github.com/Kanra13-ch/NetGPT-Routing
- Licencia DeepSeek (MIT): https://huggingface.co/kanra13/NetGPT-Routing-Models/blob/main/LICENSE-DeepSeek.txt
- Licencia Apache 2.0: https://huggingface.co/kanra13/NetGPT-Routing-Models/blob/main/LICENSE-Apache-2.0.txt
- Sección de licencias del README: https://huggingface.co/kanra13/NetGPT-Routing-Models/blob/main/README.md#licenses
- Granite 4.2 8B (IBM): https://huggingface.co/ibm-granite/granite-4.2-8b
