# llm-jp/llm-jp-4.1-33b-thinking-eagle3

## Resumen

llm-jp-4.1-33b-thinking-eagle3 es un modelo borrador (draft model) basado en EAGLE-3 para decodificacion especulativa sobre el modelo objetivo llm-jp-4.1-33b-thinking. Lo desarrolla el Research and Development Center for Large Language Models del National Institute of Informatics (NII) de Japon, dentro del proyecto LLM-jp. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica, acelerando la generacion sin alterar la distribucion de salida del modelo verificado.

El modelo tiene 848.956.288 parametros (aproximadamente 0,85 mil millones) y se distribuye en formato safetensors con un repositorio de 1,7 GB. Soporta la ventana completa de contexto de 65.536 tokens del modelo objetivo y esta pensado para servirse con vLLM mediante su configuracion de decodificacion especulativa. La licencia es Apache 2.0.

Su relevancia practica es directa: acelera la inferencia del modelo denso de 33B entre 1,87x y 2,15x en regimen de baja concurrencia, con ganancias que se reducen a medida que aumenta la concurrencia (hasta 1,03x-1,23x con 256 peticiones simultaneas). Para despliegues de un solo usuario o baja carga, la mejora en latencia es sustancial sin coste alguno en calidad de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (modelo borrador para decodificacion especulativa, familia llama) |
| Parametros totales | 848.956.288 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 65.536 tokens (soporta el contexto completo del modelo objetivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa EAGLE-3, una tecnica de decodificacion especulativa en la que un modelo borrador ligero predice varios tokens futuros que el modelo objetivo valida en paralelo. La familia de pesos es llama y el modelo se sirve exclusivamente a traves de vLLM, que integra el metodo eagle3 en su configuracion de decodificacion especulativa. El modelo borrador se entrena sobre las representaciones internas del modelo objetivo (llm-jp-4.1-33b-thinking) para alinear sus predicciones con la distribucion del verificador.

Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite al informe tecnico del proyecto LLM-jp para esos datos. La innovacion clave es que la decodificacion especulativa no modifica la distribucion de salida del modelo objetivo: la verificacion garantiza que el texto generado sea identico en distribucion al que produciria el modelo sin el borrador, por lo que la aceleracion es puramente de rendimiento.

## Capacidades

- Aceleracion de inferencia: propone tokens candidatos para el modelo objetivo llm-jp-4.1-33b-thinking, con ganancias de hasta 2,15x en tokens de salida por segundo.
- Decodificacion especulativa con 3 tokens especulativos por paso (configuracion recomendada en la model card).
- Soporte del contexto completo de 65.536 tokens del modelo objetivo.
- Compatibilidad con streaming y con el modo de razonamiento del modelo objetivo (reasoning effort "low" en la evaluacion).
- Idiomas: ingles y japones, heredados del modelo objetivo.
- No es un modelo generativo autonomo: no debe usarse sin el modelo objetivo al que acompana.

## Casos de uso

- Despliegue interactivo de baja concurrencia: en un chatbot o asistente con un solo usuario o pocas peticiones simultaneas, el borrador reduce la latencia de generacion hasta 2,15x con temperatura 0 y 1,98x con temperatura 1, manteniendo la calidad del modelo de 33B.
- Generacion de codigo en produccion: integrado en un pipeline de vLLM con tool calling, acelera la generacion de parches y completados donde la latencia por peticion es critica y la concurrencia es moderada (c=1 a c=4).
- Razonamiento multi-paso con contexto largo: al soportar los 65.536 tokens del objetivo, permite acelerar tareas de analisis de documentos extensos o cadenas de razonamiento largas sin truncar el contexto.
- Atencion al cliente automatizada en japones e ingles: conversaciones multi-turno con contexto largo donde la velocidad de respuesta percibida importa, con la ventaja de que el texto generado es identico en distribucion al del modelo verificado.
- Servicio de inferencia en una sola GPU H200: con concurrencia moderada, el borrador permite servir mas peticiones por unidad de tiempo en el mismo hardware, reduciendo coste por token generado.
- Evaluacion y benchmarking de modelos: util para equipos que comparan latencias de modelos densos de 33B con y sin decodificacion especulativa, ya que las metricas de velocidad de SPEED-Bench estan publicadas para este borrador.

## Benchmarks y rendimiento

Resultados de velocidad de llm-jp-4.1-33b-thinking-eagle3 frente a decodificacion sin borrador (tokens de salida por segundo, mismas peticiones y ajustes), medidos con SPEED-Bench en una GPU H200 con vLLM 0.34.0:

| Split de SPEED-Bench | Temperatura | c=1 | c=4 | c=16 | c=64 | c=256 |
|---|---|---|---|---|---|---|
| qualitative | 0 | 2,15x | 2,10x | 1,92x | 1,45x | 1,07x |
| qualitative | 1 | 1,98x | 1,95x | 1,82x | 1,25x | 1,13x |
| throughput_2k | 0 | 1,95x | 2,03x | 1,77x | 1,34x | 1,23x |
| throughput_2k | 1 | 1,87x | 1,76x | 1,52x | 1,08x | 1,03x |

Nota del autor: con concurrencia 256 la cache KV de una H200 alcanza su capacidad para este modelo y las peticiones se encolan, por lo que los valores c=256 son menos fiables. La evaluacion uso 880 conversaciones (split qualitative) y 1.536 prompts (split throughput_2k), con streaming, reasoning effort "low" y un limite de 4.096 tokens de salida. No se reportan resultados de benchmarks de calidad porque la decodificacion especulativa no altera la distribucion de salida.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,7 GB en safetensors; el borrador anade una huella pequena frente a los pesos del modelo objetivo de 33B.
- GPU de referencia en la evaluacion: una sola NVIDIA H200, con vLLM 0.34.0.
- GPU recomendadas: H200, H100 y A100 para el modelo objetivo; el borrador es lo suficientemente ligero como para no dominar el consumo de memoria.
- GPU de consumo: no disponible; el modelo objetivo de 33B condiciona el requisito real de memoria, no el borrador.
- Despliegue: exclusivamente vLLM con `--speculative-config '{"method": "eagle3", "model": "llm-jp/llm-jp-4.1-33b-thinking-eagle3", "num_speculative_tokens": 3}'`. La model card no menciona soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: ganancia de hasta 2,15x en tokens por segundo con c=1 y temperatura 0; la ganancia decrece con la concurrencia hasta aproximadamente 1,03x-1,23x con c=256.

## Comparativa con modelos similares

El proyecto LLM-jp publica tres borradores EAGLE-3 para la serie LLM-jp-4.1 Thinking, uno por tamano de modelo objetivo:

| Modelo | Modelo objetivo | Parametros | Contexto | Licencia |
|---|---|---|---|---|
| llm-jp-4.1-33b-thinking-eagle3 | llm-jp-4.1-33b-thinking (denso, 33B) | 848.956.288 | 65.536 | Apache 2.0 |
| llm-jp-4.1-8b-thinking-eagle3 | llm-jp-4.1-8b-thinking | no disponible | no disponible | Apache 2.0 |
| llm-jp-4.1-32b-a3b-thinking-eagle3 | llm-jp-4.1-32b-a3b-thinking (MoE) | no disponible | no disponible | Apache 2.0 |

No se dispone de datos de rendimiento de los otros dos borradores en la informacion proporcionada, salvo que aparecen en el grafico comparativo de la model card. No se han identificado en la informacion disponible borradores EAGLE-3 comparables de otros proyectos para modelos de 33B en japones.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere siempre el modelo objetivo llm-jp-4.1-33b-thinking y el servidor vLLM; usarlo de forma aislada no produce generacion valida.
- Las ganancias de velocidad se degradan con la concurrencia: por encima de c=64 la mejora cae por debajo de 1,5x y con c=256 se aproxima a 1,0x-1,2x.
- Los valores de c=256 son menos fiables porque la cache KV de una H200 se satura y las peticiones se encolan.
- La evaluacion se realizo unicamente en una H200 con vLLM 0.34.0; el rendimiento en otro hardware o versiones de vLLM puede diferir.
- Idiomas limitados a ingles y japones; no se garantiza un comportamiento equivalente en castellano.
- Riesgo de alucinacion: aunque el borrador no altera la distribucion del modelo objetivo, el modelo verificado de 33B conserva los sesgos y riesgos propios de un LLM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo al que acompana.
- No se dispone de informacion sobre cuantizaciones soportadas ni sobre el comportamiento del borrador con pesos cuantizados del objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-jp/llm-jp-4.1-33b-thinking-eagle3
- Modelo objetivo: https://huggingface.co/llm-jp/llm-jp-4.1-33b-thinking
- Borrador para 8B: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-eagle3
- Borrador para 32B-A3B: https://huggingface.co/llm-jp/llm-jp-4.1-32b-a3b-thinking-eagle3
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Informe tecnico (ingles): https://llmc.nii.ac.jp/en/llm-jp/blog/llm-jp-4-1-draft-model/
- Informe tecnico (japones): https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-1-draft-model/
- Centro de I+D de LLM del NII: https://llmc.nii.ac.jp/
- National Institute of Informatics: https://www.nii.ac.jp/en/
- Dataset SPEED-Bench: https://huggingface.co/datasets/nvidia/SPEED-Bench
- NVIDIA AIPerf: https://github.com/ai-dynamo/aiperf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
