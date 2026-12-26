# Nekodeus/minicpm5-1b-openvino

## Resumen

MiniCPM5-1B OpenVINO (INT8) es una conversion a formato OpenVINO IR del modelo causal openbmb/MiniCPM5-1B, realizada por el usuario Nekodeus. Se trata de una exportacion con cuantizacion weight-only INT8 generada con `optimum-cli` y `optimum-intel 2.4.1` sobre un kernel de Kaggle solo con CPU, sin uso de GPU. El modelo base es un language model causal de 1.1B de parametros orientado a generacion de texto y conversacion.

El artefacto resultante ocupa aproximadamente 1.1 GB en el repositorio e incluye los ficheros `openvino_model.xml/.bin`, el tokenizer, el detokenizer y las configuraciones necesarias para su carga directa. Es relevante porque permite ejecutar un LLM de 1.1B en hardware Intel, principalmente CPU, mediante OpenVINO y OpenVINO GenAI, sin necesidad de GPU dedicada.

La ficha refleja unicamente la informacion disponible en la model card y en los metadatos de Hugging Face. El autor no publica detalles sobre datos de entrenamiento, idiomas, benchmarks ni evaluaciones de calidad de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal language model (transformer); detalles internos no disponibles |
| Parametros totales | 1.1B (segun la model card, referidos al modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Weight-only INT8 (NNCF); activaciones segun el trazado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` / `openvino_model.bin`) |

## Arquitectura y entrenamiento

El modelo base es `openbmb/MiniCPM5-1B`, un language model causal de 1.1B de parametros segun la model card. La conversion no altera la arquitectura, solo exporta los pesos a OpenVINO IR con cuantizacion INT8 weight-only aplicada mediante NNCF. Las activaciones se mantienen tal como se trazaron durante la exportacion.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas del modelo base. La unica informacion de proceso disponible es la cadena de herramientas empleada para la conversion: `optimum-intel 2.4.1`, `openvino 2026.5.1` y el comando `optimum-cli export openvino` con `--task text-generation --weight-format int8`.

## Capacidades

- Generacion de texto autoregresiva, tarea declarada en el pipeline (`text-generation`).
- Conversacion multi-turno: los tags incluyen `conversational`, aunque no se detallan plantillas de chat ni formatos de prompt.
- Ejecucion en CPU mediante OpenVINO y OpenVINO GenAI (`ov::genai::LLMPipeline`).
- Carga via `optimum-intel` (`OVModelForCausalLM`) con tokenizer de Hugging Face.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible.
- Multilingue: no disponible.

## Casos de uso

- Inferencia local en CPU Intel: el modelo puede cargarse con OpenVINO y ejecutarse en equipos sin GPU, util para prototipos y entornos de desarrollo donde no hay acelerador dedicado.
- Generacion de texto en aplicaciones de escritorio: gracias a sus 1.1B de parametros y al formato IR de ~1.1 GB, es viable integrarlo como asistente de completado o redaccion dentro de una aplicacion de escritorio en Windows o Linux con CPU Intel.
- Integracion con pipelines C++ mediante OpenVINO GenAI: el ejemplo de la model card muestra `ov::genai::LLMPipeline`, lo que facilita incrustar el modelo en servicios nativos con baja dependencia de Python.
- Chat conversacional de bajo coste: el tag `conversational` sugiere uso en dialogos, si bien el autor no especifica plantilla de chat ni calidad de las respuestas.
- Pruebas de cuantizacion INT8: util como referencia para comparar el impacto de la cuantizacion weight-only NNCF frente al modelo base en float en tareas de generacion.
- Despliegue en edge con presupuesto de memoria reducido: el tamano de ~1.1 GB permite cargar el modelo en dispositivos con RAM limitada, siempre que el contexto y los requisitos reales de memoria sean compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El autor indica que la conversion se realizo en un kernel de Kaggle solo con CPU; no registra requisitos de VRAM.
- Al ser una conversion a OpenVINO pensada para CPU, el despliegue tipico es en procesadores Intel con instrucciones vectoriales (AVX2/AVX-512) y memoria RAM suficiente para alojar los ~1.1 GB de pesos INT8 mas los estados de inferencia.
- GPU recomendadas: no disponible.
- Uso en GPU consumer (RTX 4090, etc.): no disponible para este artefacto; OpenVINO soporta GPU Intel, pero la model card no detalla configuracion ni rendimiento.
- Opciones de despliegue: `optimum-intel` (`OVModelForCausalLM`) y OpenVINO GenAI (`ov::genai::LLMPipeline`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia estructural aparece el propio modelo base `openbmb/MiniCPM5-1B` en formato original, del que este artefacto es una conversion INT8 para OpenVINO; el autor no publica metricas que permitan comparar calidad o rendimiento entre ambos.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/minicpm5-1b-openvino | 1.1B | No disponible | OpenVINO IR INT8 | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-1B | 1.1B | No disponible | Pesos originales (formato no indicado) | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No hay datos sobre sesgos, calidad de generacion ni evaluaciones de seguridad del modelo.
- Riesgo de alucinacion no evaluado: al tratarse de un modelo de 1.1B sin benchmarks publicados, el riesgo de respuestas incorrectas o inventadas es relevante en aplicaciones de produccion.
- Los idiomas soportados no estan indicados en la model card.
- La cuantizacion INT8 weight-only puede degradar la calidad respecto al modelo base en float; no se publica la diferencia medida.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y sin validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero debe verificarse la licencia y condiciones del modelo base `openbmb/MiniCPM5-1B`, no detalladas en la informacion disponible.
- El artefacto esta pensado para OpenVINO; no es directamente utilizable en frameworks como vLLM o llama.cpp sin conversion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nekodeus/minicpm5-1b-openvino
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
