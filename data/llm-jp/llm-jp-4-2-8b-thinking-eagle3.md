# llm-jp/llm-jp-4.2-8b-thinking-eagle3

## Resumen

llm-jp-4.2-8b-thinking-eagle3 es un modelo borrador (draft model) basado en EAGLE-3 para decodificacion especulativa sobre el modelo objetivo llm-jp-4.2-8b-thinking. Lo desarrolla el Research and Development Center for Large Language Models del National Institute of Informatics (NII) de Japon, dentro del proyecto LLM-jp. Su funcion no es generar respuestas por si mismo, sino acelerar la decodificacion del modelo objetivo sin alterar su distribucion de salida.

El modelo cuenta con 490.470.272 parametros (aproximadamente 490 millones), lo que lo situa en el rango de los modelos borrador ligeros que se ejecutan junto al modelo objetivo de 8.000 millones de parametros. Es relevante ahora porque la decodificacion especulativa se ha consolidado como una de las tecnicas mas efectivas para reducir la latencia en inferencia de LLMs sin sacrificar calidad, y este borrador ofrece incrementos de velocidad de hasta 1,87x en un unico H200.

Un detalle importante: los pesos son identicos a los de llm-jp-4.1-8b-thinking-eagle3. Se entrenaron para la version 4.1 y no se han reentrenado para la 4.2, aunque la evaluacion publicada demuestra que sigue funcionando correctamente con el modelo objetivo 4.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (modelo borrador para decodificacion especulativa, familia llama) |
| Parametros totales | 490.470.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (soporta el contexto completo del modelo objetivo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo objetivo | llm-jp/llm-jp-4.2-8b-thinking |
| Libreria de inferencia | vLLM |
| Tamano del repo | 1.0 GB |

## Arquitectura y entrenamiento

El modelo implementa la tecnica EAGLE-3 (referencia arXiv:2503.01840), un metodo de decodificacion especulativa en el que un modelo borrador ligero predice varios tokens futuros que luego son verificados en paralelo por el modelo objetivo. Al verificar las predicciones, la distribucion de salida del modelo objetivo permanece inalterada, por lo que la aceleracion se obtiene sin coste en calidad. El borrador se integra en vLLM mediante el parametro `--speculative-config` con `method: eagle3` y un numero configurable de tokens especulativos (3 en la configuracion recomendada).

Los pesos son identicos a los de llm-jp-4.1-8b-thinking-eagle3: el borrador se entreno para llm-jp-4.1-8b-thinking y no se ha reentrenado para la version 4.2. Los detalles de entrenamiento se remiten al informe tecnico de LLM-jp-4.1, disponible en ingles y japones. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Aceleracion de la generacion del modelo objetivo llm-jp-4.2-8b-thinking mediante decodificacion especulativa.
- Prediccion de hasta 3 tokens especulativos por paso (configurable).
- Soporte del contexto completo del modelo objetivo: 65.536 tokens.
- Integracion nativa con vLLM mediante configuracion de speculative decoding.
- Preserva la distribucion de salida del modelo objetivo (no modifica la calidad de las respuestas).
- No es un modelo generativo autonomo: no debe usarse solo, sino siempre emparejado con su modelo objetivo.
- Idiomas: ingles y japones (heredados del modelo objetivo).

## Casos de uso

- Servicio de inferencia en produccion con llm-jp-4.2-8b-thinking: desplegar el objetivo con este borrador en vLLM para reducir la latencia por token en hasta 1,87x con temperatura 0 y concurrencia 1, sin cambiar las respuestas generadas.
- Atencion al cliente automatizada en japones e ingles: el modelo objetivo con el borrador puede gestionar conversaciones multi-turno con contexto largo (hasta 65.536 tokens) manteniendo latencias bajas, algo critico en interacciones en tiempo real.
- Generacion de codigo y razonamiento en pipelines de CI/CD: la aceleracion de hasta 1,83x en el split throughput_2k con temperatura 0 permite procesar lotes de prompts tecnicos con mayor rendimiento por GPU.
- Procesamiento por lotes de documentos largos: para resumenes o extraccion sobre entradas cercanas al limite de contexto, el borrador mantiene incrementos de velocidad de 1,25x o superiores incluso con concurrencia 256.
- Investigacion sobre decodificacion especulativa: como referencia EAGLE-3 entrenada para modelos japoneses, sirve para estudiar el impacto del borrador en distintos regimenes de temperatura y concurrencia.
- Despliegue con presupuesto de GPU ajustado: al anadir solo ~490 millones de parametros al modelo objetivo de 8B, se obtiene una mejora de throughput sin necesidad de cambiar de hardware ni de cuantizar el modelo objetivo.

## Benchmarks y rendimiento

La evaluacion publicada mide el incremento de velocidad (tokens/s con borrador dividido entre tokens/s sin borrador) sobre SPEED-Bench, con NVIDIA AIPerf 0.14.0 contra un servidor vLLM 0.34.0 en una unica GPU H200, 3 tokens especulativos, streaming, reasoning effort "low" y limite de 4.096 tokens de salida.

| Modelo objetivo | Split SPEED-Bench | Temperatura | c=1 | c=4 | c=16 | c=64 | c=256 |
|---|---|---|---|---|---|---|---|
| llm-jp-4.2-8b-thinking | qualitative | 0 | 1,87x | 1,84x | 1,76x | 1,36x | 1,25x |
| llm-jp-4.2-8b-thinking | qualitative | 1 | 1,67x | 1,65x | 1,56x | 1,30x | 1,07x |
| llm-jp-4.2-8b-thinking | throughput_2k | 0 | 1,83x | 1,75x | 1,62x | 1,39x | 1,32x |
| llm-jp-4.2-8b-thinking | throughput_2k | 1 | 1,57x | 1,51x | 1,42x | 1,22x | 1,10x |
| llm-jp-4.1-8b-thinking | qualitative | 0 | 1,95x | 1,91x | 1,80x | 1,34x | 1,26x |
| llm-jp-4.1-8b-thinking | qualitative | 1 | 1,73x | 1,71x | 1,62x | 1,29x | 1,16x |
| llm-jp-4.1-8b-thinking | throughput_2k | 0 | 1,91x | 1,84x | 1,69x | 1,37x | 1,25x |
| llm-jp-4.1-8b-thinking | throughput_2k | 1 | 1,66x | 1,59x | 1,48x | 1,22x | 1,11x |

Como la decodificacion especulativa no altera la distribucion de salida, el autor solo reporta velocidad y no metricas de calidad. El split qualitative comprende 880 conversaciones y el split throughput_2k, 1.536 prompts. c indica el numero de peticiones concurrentes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 1,0 GB en safetensors, por lo que el borrador anade aproximadamente 1 GB de memoria a la del modelo objetivo.
- GPU recomendadas: la evaluacion se realizo en una unica NVIDIA H200. No se han publicado pruebas en otras GPU.
- GPU de consumo: no hay datos publicados; al tratarse de un borrador de ~490 millones de parametros, es plausible que quepa en GPU de consumo junto con el objetivo cuantizado, pero no esta verificado en la informacion disponible.
- Despliegue: vLLM con `--speculative-config '{"method": "eagle3", "model": "llm-jp/llm-jp-4.2-8b-thinking-eagle3", "num_speculative_tokens": 3}'`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: incrementos de velocidad de 1,87x (mejor caso, temperatura 0, concurrencia 1) hasta 1,07x (peor caso, temperatura 1, concurrencia 256) sobre el modelo objetivo sin borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-jp-4.2-8b-thinking-eagle3 | 490 M | 65.536 | Borrador EAGLE-3 para llm-jp-4.2-8b-thinking | Apache 2.0 | Hugging Face, vLLM |
| llm-jp-4.1-8b-thinking-eagle3 | 490 M | 65.536 (segun modelo objetivo) | Borrador EAGLE-3 para llm-jp-4.1-8b-thinking | Apache 2.0 | Hugging Face, vLLM |
| llm-jp-4.2-8b-thinking | 8.000 M (aproximado, no disponible en la informacion) | 65.536 | Modelo objetivo generativo | no disponible en la informacion | Hugging Face |

No se dispone de informacion sobre otros borradores EAGLE-3 comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere siempre el modelo objetivo llm-jp-4.2-8b-thinking; usarlo solo produce salidas sin sentido.
- Los pesos son identicos a los de la version 4.1 y no se han reentrenado para 4.2; el rendimiento con el objetivo 4.2 es ligeramente inferior al obtenido con 4.1 (por ejemplo, 1,87x frente a 1,95x en el mejor caso).
- La aceleracion se degrada con la concurrencia: en c=256 el incremento baja a 1,07x con temperatura 1.
- La aceleracion tambien es menor con temperatura 1 que con temperatura 0, por la mayor entropia de las predicciones.
- Solo se ha evaluado en una unica H200 con vLLM 0.34.0; no hay datos de otros hardwares ni de otras librerias.
- Riesgo de alucinacion: no aplica de forma directa, ya que el borrador no altera la distribucion de salida del modelo objetivo; el riesgo de alucinacion depende del modelo objetivo.
- Idiomas limitados a ingles y japones (heredados del modelo objetivo).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo objetivo antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking-eagle3
- Modelo objetivo: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Borrador equivalente 4.1: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-eagle3
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Blog del draft model (ingles): https://llmc.nii.ac.jp/en/llm-jp/blog/llm-jp-4-1-draft-model/
- Blog del draft model (japones): https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-1-draft-model/
- Centro de investigacion: https://llmc.nii.ac.jp/
- National Institute of Informatics: https://www.nii.ac.jp/en/
- Dataset SPEED-Bench: https://huggingface.co/datasets/nvidia/SPEED-Bench
- NVIDIA AIPerf: https://github.com/ai-dynamo/aiperf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
