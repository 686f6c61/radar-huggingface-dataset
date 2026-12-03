# nalshareef/Qwen2.5-1.5B-Instruct-AWQ-W4A16

## Resumen

Qwen2.5-1.5B-Instruct-AWQ-W4A16 es una cuantizacion de 4 bits del modelo Qwen2.5-1.5B-Instruct, desarrollada por el usuario nalshareef con la libreria llm-compressor 0.15.0 en el contexto de un proyecto de curso sobre TinyML y computacion eficiente. El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de la familia Qwen2.5 de Alibaba, con 1.543.714.304 parametros y entrenado para seguir instrucciones y mantener conversaciones multi-turno.

El objetivo de esta version es reducir el peso del modelo de 2.944 MB a 1.095 MB (un 63% menos) mediante cuantizacion AWQ asimetrica W4A16 con grupo de tamano 128, manteniendo el lm_head sin cuantizar. La perplexity sobre los logs de agente usados para calibracion pasa de 4,36 a 4,66, una degradacion contenida que hace viable el despliegue en entornos con VRAM limitada.

Es relevante para desarrolladores que necesitan ejecutar un modelo instruct pequeno en GPUs de consumo o en dispositivos edge dentro de pipelines de agentes, ya que el formato compressed-tensors permite cargarlo con vLLM y otras herramientas compatibles, aunque requiere una dependencia adicional explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ W4A16 asimetrica, group size 128, lm_head sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion causal estandar, sin mezcla de expertos. El proceso de cuantizacion aplicado en esta version es AWQ (Activation-aware Weight Quantization) en esquema W4A16, es decir, pesos en 4 bits y activaciones en 16 bits, con cuantizacion asimetrica por grupos de 128 elementos. La capa lm_head se mantiene en precision completa para preservar la calidad de la distribucion de salida.

La calibracion se realizo con 128 ventanas de 512 tokens extraidas de logs de agentes de codigo, lo que orienta la cuantizacion hacia ese dominio concreto. No se dispone de informacion sobre el proceso de entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada. La herramienta utilizada fue llm-compressor 0.15.0, que genera pesos en formato compressed-tensors.

## Capacidades

- Generacion de texto y seguimiento de instrucciones, heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a preguntas en conversaciones multi-turno.
- Generacion de codigo y asistencia en tareas de programacion, dado el dominio de calibracion.
- Soporte de tool calling y function calling segun las capacidades del modelo base.
- Capacidades multilingues segun el modelo base (no detalladas en la informacion disponible).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en esta cuantizacion.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en un editor o CLI para autocompletar y explicar fragmentos de codigo, aprovechando que la calibracion se hizo sobre logs de agentes de codigo y que cabe en GPUs de consumo.
- Agente de automatizacion de tareas: con soporte de tool calling heredado del base, puede orquestar llamadas a APIs y ejecutar pasos encadenados en entornos con recursos limitados.
- Prototipado rapido de chatbots: permite levantar un servicio de conversacion multi-turno en una sola GPU de 8-12 GB, reduciendo costes frente al modelo en fp16.
- Clasificacion y extraccion de informacion: util para procesar lotes de texto y extraer campos estructurados en pipelines de datos, con latencia baja gracias al tamano reducido.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion AWQ en calidad y rendimiento, dado que el autor publica codigo y resultados.
- Despliegue en edge o dispositivos con VRAM limitada: el peso de 1.095 MB permite ejecutarlo en hardware modesto o incluso en CPU con backends compatibles, para tareas de asistencia offline.
- Generacion de documentacion tecnica: puede redactar docstrings y resumenes de codigo en pipelines de CI/CD, con la ventaja de un footprint de memoria reducido.

## Benchmarks y rendimiento

| Metrica | Modelo original | Esta cuantizacion |
|---|---|---|
| Perplexity en logs de agente | 4,36 | 4,66 |
| Tamano del repositorio | 2.944 MB | 1.095 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la perplexity sobre el conjunto de calibracion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB para los pesos en 4 bits, mas overhead de activaciones y cache KV; en la practica, 2-4 GB segun longitud de contexto y batch.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100; cualquier GPU con al menos 4 GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: vLLM con soporte de compressed-tensors, y backends que acepten el formato compressed-tensors; requiere `pip install compressed-tensors`. La compatibilidad con llama.cpp u Ollama no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles en la documentacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-AWQ-W4A16 (este) | 1,54 B | no disponible | apache-2.0 | Hugging Face, 36 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (base fp16) | 1,54 B | no disponible | apache-2.0 | Hugging Face, ampliamente usado |
| Otras cuantizaciones AWQ/GPTQ de Qwen2.5-1.5B-Instruct | 1,54 B | no disponible | apache-2.0 | Hugging Face, varias alternativas de la comunidad |

No se dispone de datos de rendimiento comparativo con otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: perplexity de 4,66 frente a 4,36 del original en el conjunto de calibracion, lo que puede afectar a tareas sensibles a la precision.
- La calibracion se hizo sobre logs de agentes de codigo, por lo que el rendimiento puede ser peor en otros dominios (texto juridico, medico, conversacional general).
- Requiere la dependencia compressed-tensors para cargar los pesos, lo que anade complejidad al despliegue.
- No se documentan sesgos especificos, pero al heredar el modelo base puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion inherente a modelos de 1,5 B de parametros, especialmente en tareas de conocimiento factual.
- No se especifican los idiomas soportados en esta ficha; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Licencia apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen2.5-1.5B-Instruct.
- Modelo con muy pocas descargas (36) y sin likes, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/nalshareef/Qwen2.5-1.5B-Instruct-AWQ-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Codigo y resultados del proyecto: https://github.com/geneshkim/tinyml-sentinel (rama `quantization`)
