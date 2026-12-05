# flintglass/PrismVerify-8B-v2-GGUF

## Resumen

PrismVerify-8B-v2 es un modelo verificador de alucinaciones y "groundedness" para pipelines de generacion aumentada por recuperacion (RAG), desarrollado por el usuario flintglass. Se construye sobre Qwen/Qwen3-8B y se ha especializado, mediante aprendizaje por refuerzo con recompensa verificable (RLVR) y entrenamiento con corpus contrafactuales, en determinar si una respuesta generada esta respaldada por el contexto recuperado. El repositorio que nos ocupa contiene unicamente las cuantizaciones GGUF del modelo BF16 original, listas para llama.cpp y Ollama.

El modelo resuelve un problema concreto y muy presente en produccion: detectar cuando un LLM alucina o se sale del contexto en sistemas RAG de hasta 8K tokens. La model card reporta una mejora de +8,63 puntos en precision por pares frente al modelo base y un 100% de salida en JSON valido, lo que lo hace apto para integrarse como paso de validacion automatica. El tamano de 8.190.735.360 parametros (8B) permite desplegarlo en GPU de consumo con las cuantizaciones adecuadas.

La relevancia actual radica en que la verificacion de groundedness se ha convertido en una capa casi obligatoria de los sistemas RAG en produccion, y este modelo ofrece una alternativa de 8B, con licencia Apache-2.0 y formato GGUF, ejecutable en local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 (8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8K tokens (verificacion RAG de hasta 8K) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); BF16 en el modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); safetensors en el modelo base BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8B parametros inicializado desde Qwen/Qwen3-8B. Sobre esa base, el autor aplica un proceso de ajuste orientado a la verificacion de groundedness: entrenamiento con datasets propios (flintglass/PrismVerify-Corpus y flintglass/PrismVerify-Hard-Corpus) y aprendizaje por refuerzo con recompensa verificable (RLVR), segun indican las etiquetas de la model card. La model card describe el resultado como "Counterfactual-Hardened", es decir, endurecido frente a contraejemplos, lo que sugiere un entrenamiento con casos dificiles donde la respuesta parece plausible pero no esta respaldada por el contexto.

No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo fases de DPO o RLHF adicionales. La innovacion principal declarada es el uso de RLVR para optimizar directamente la tarea de verificacion (clasificacion de respaldo contextual) y la robustez fuera de distribucion (OOD) medida sobre el corpus PrismVerify-Hard. El modelo produce salida en JSON valido en el 100% de los casos reportados, lo que indica un ajuste explicito del formato de salida.

## Capacidades

- Verificacion de groundedness: determina si una respuesta esta respaldada por el contexto recuperado en un pipeline RAG.
- Deteccion de alucinaciones: identifica afirmaciones no soportadas o contradictorias respecto al contexto.
- Comparacion por pares (pairwise): evalua y compara respuestas candidatas, con 89,12% de precision por pares reportada.
- Salida estructurada: genera JSON valido de forma consistente (100% reportado), apto para consumo programatico.
- Contexto largo: manejo de contextos RAG de hasta 8K tokens (91,03% en LongRAG-8K reportado).
- Robustez OOD: rendimiento mantenido en casos dificiles y contrafactuales (94,52% F1 en PrismVerify-Hard).
- Generacion de texto conversacional: pipeline de text-generation con soporte conversacional.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible (modelo de texto).

## Casos de uso

- Validacion automatica en pipelines RAG: insertar el modelo como paso posterior a la generacion para comprobar que cada afirmacion de la respuesta esta respaldada por los documentos recuperados, usando su salida JSON para bloquear o marcar respuestas no fundamentadas.
- Moderacion de respuestas en atencion al cliente: verificar en tiempo real que las respuestas del agente virtual se ciñen a la base de conocimiento, reduciendo el riesgo de informacion inventada ante el usuario final.
- Evaluacion offline de calidad de un sistema RAG: usar el modelo como juez automatico para puntuar lotes de respuestas generadas y detectar regresiones tras cambios en el recuperador o en el generador.
- Filtrado de datos sinteticos: descartar pares pregunta-respuesta generados que no esten soportados por la fuente, antes de incorporarlos a un dataset de entrenamiento.
- Verificacion de resumenes y extraccion de documentos: comprobar que resumenes o campos extraidos de contratos, informes o articulos se corresponden con el texto original.
- Despliegue local con privacidad: ejecutar la verificacion en hardware propio con la cuantizacion Q4_K_M (~5 GB) para entornos donde no se permite enviar datos a APIs externas.
- Comparacion de candidatos en sistemas de generacion multiple: emplear la evaluacion por pares para seleccionar la mejor respuesta entre varias propuestas por distintos modelos.

## Benchmarks y rendimiento

Datos reportados en la model card del autor (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| PrismVerify-Hard (OOD) F1 | 94,52% |
| Precision por pares (pairwise) | 89,12% (+8,63 pts vs base) |
| LongRAG-8K | 91,03% |
| Salida JSON valida | 100,0% |
| Comparativa vs Base | 6 de 6 victorias limpias |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo esta especializado en verificacion y no en tareas generales.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,7 GB; BF16 ~16 GB.
- GPU de consumo: la cuantizacion Q4_K_M cabe en GPU de 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) y en portatiles con GPU dedicada; Q8_0 requiere al menos 10-12 GB (RTX 3080, RTX 4070 Ti, RTX 4080).
- GPU de datacenter: A100, H100 o L40S para despliegues de alta concurrencia con BF16 o Q8_0.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (ollama run hf.co/flintglass/PrismVerify-8B-v2-GGUF:Q4_K_M); vLLM y TGI no estan confirmados para este repositorio GGUF en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada. La model card indica que las cuantizaciones fueron probadas con llama-cli antes de su publicacion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de verificacion de groundedness con los que contrastar parametros, contexto y rendimiento. La comparacion directa disponible es contra el modelo base Qwen3-8B, sobre el que la model card reporta una mejora de +8,63 puntos en precision por pares y 6 victorias de 6.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismVerify-8B-v2 (GGUF) | 8B | 8K | Apache-2.0 | GGUF | Verificador RAG especializado |
| Qwen3-8B (base) | 8B | no disponible | Apache-2.0 | safetensors | Modelo generalista de partida |
| Alternativas de verificacion de groundedness | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta validado.
- Especializacion estrecha: esta disenado para verificacion de groundedness y comparacion por pares; no debe usarse como modelo generativo generalista.
- Contexto limitado a 8K tokens: documentos o conversaciones mas largos requieren troceado previo, lo que puede degradar la verificacion de afirmaciones que cruzan fragmentos.
- Riesgo de alucinacion del propio verificador: como todo LLM, puede emitir juicios incorrectos, especialmente en dominios muy tecnicos o con contexto ambiguo; conviene calibrar con datos propios.
- Sesgos: no se documentan en la informacion disponible analisis de sesgos; al derivar de Qwen3-8B puede heredar sesgos del corpus de entrenamiento original.
- Resultados no verificados de forma independiente: las cifras de la model card proceden del autor y no se han contrastado externamente.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-8B y de los datasets empleados.
- Madurez: el repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Formato GGUF: las cuantizaciones introducen perdida de precision respecto al BF16; para maxima fidelidad usar Q8_0 o el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismVerify-8B-v2-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismVerify-8B-v2
- Dataset PrismVerify-Corpus: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Dataset PrismVerify-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus
- Coleccion GGUF del autor: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
- Modelo base de origen: https://huggingface.co/Qwen/Qwen3-8B
