# llm-jp/llm-jp-4.1-32b-a3b-thinking-eagle3

## Resumen

llm-jp-4.1-32b-a3b-thinking-eagle3 es un modelo borrador (draft model) para decodificación especulativa con el algoritmo EAGLE-3, disenado para acelerar la inferencia del modelo objetivo llm-jp-4.1-32b-a3b-thinking. Lo desarrolla el Research and Development Center for Large Language Models del National Institute of Informatics (NII) de Japon, dentro del proyecto LLM-jp. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica en paralelo, de modo que la salida final es identica a la del modelo base pero producida con mayor velocidad.

El modelo tiene 305.324.928 parametros (unos 305 millones) y se distribuye en formato safetensors con licencia Apache 2.0. Soporta el contexto completo de 65.536 tokens del modelo objetivo y esta pensado para desplegarse con vLLM mediante el flag de configuracion especulativa. La relevancia actual radica en que la decodificacion especulativa es una de las tecnicas mas eficaces para reducir la latencia en produccion sin degradar la calidad, y este borrador esta especificamente entrenado para la familia LLM-jp-4.1 Thinking, con soporte para japones e ingles.

El modelo objetivo es un Mixture-of-Experts de 32B totales con aproximadamente 3B parametros activos (de ahi el sufijo a3b), lo que condiciona el perfil de aceleracion: la verificacion de varios tokens activa mas expertos y el beneficio es mayor con concurrencia moderada que en peticiones individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador EAGLE-3 para decodificacion especulativa (base tipo Llama) |
| Parametros totales | 305.324.928 |
| Parametros activos | no aplica (el modelo borrador no es MoE; el objetivo si es MoE) |
| Longitud de contexto | 65.536 tokens (soporta el contexto completo del modelo objetivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria vLLM) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador EAGLE-3, una arquitectura de decodificacion especulativa que predice varios tokens futuros a partir de las representaciones internas del modelo objetivo. El borrador propone un numero configurable de tokens candidatos (en la configuracion recomendada, 3) que el modelo objetivo verifica en una sola pasada, preservando exactamente la distribucion de salida del modelo base. El repositorio ocupa 0,6 GB y los pesos estan en safetensors.

El entrenamiento se realizo especificamente para el modelo llm-jp-4.1-32b-a3b-thinking, y el autor publica borradores equivalentes para las otras dos tallas de la serie (8B y 33B). Los detalles de entrenamiento y evaluacion se remiten al informe tecnico del proyecto LLM-jp 4.1 sobre modelos borrador; la model card no incluye el numero de tokens de entrenamiento ni la composicion del dataset. No se mencionan fases de RLHF o DPO, ya que el borrador no es un modelo de chat sino un acelerador de inferencia.

## Capacidades

- Aceleracion de la generacion del modelo objetivo llm-jp-4.1-32b-a3b-thinking mediante decodificacion especulativa EAGLE-3, sin alterar la salida del modelo base.
- Prediccion de multiples tokens candidatos por paso (3 tokens especulativos en la configuracion de referencia).
- Soporte del contexto completo de 65.536 tokens del modelo objetivo.
- Integracion nativa con vLLM mediante `--speculative-config` con metodo `eagle3`.
- Compatible con decodificacion en streaming y con razonamiento de esfuerzo "low" en las pruebas realizadas.
- Idiomas: ingles y japones, heredados del modelo objetivo.
- No realiza generacion autonoma, tool calling ni razonamiento por si mismo: esas capacidades pertenecen al modelo objetivo.

## Casos de uso

- Servicio de chat en produccion con vLLM: desplegar el modelo objetivo junto con este borrador para reducir la latencia por token en cargas concurrentes, aprovechando el pico de aceleracion en concurrencias de 16 a 64.
- Generacion de texto en japones a gran escala: al heredar el soporte de japones e ingles del objetivo, el borrador acelera tareas de redaccion, resumen y traduccion sin cambiar la calidad de la salida.
- Razonamiento con modo thinking: el borrador acelera la generacion de cadenas de razonamiento largas, donde el coste de decodificacion es alto y el beneficio de la especulacion se acumula token a token.
- Procesamiento por lotes de documentos largos: con soporte de 65.536 tokens de contexto, es adecuado para pipelines que resumen o extraen informacion de documentos extensos con latencia reducida.
- Despliegue en infraestructura con GPU H200 o similar: la configuracion de referencia usa una sola H200 con vLLM 0.34.0, lo que permite estimar el rendimiento en entornos comparables.
- Evaluacion y benchmarking interno: util para equipos que quieran medir la ganancia real de la decodificacion especulativa en su propio entorno antes de adoptarla en produccion, tal como recomienda el autor.
- Atencion al cliente automatizada multi-turno: conversaciones con contexto largo se benefician de la aceleracion en regimen de concurrencia moderada, tipico de un servidor con varias sesiones activas.

## Benchmarks y rendimiento

Los datos publicados miden la aceleracion (tokens de salida por segundo con el borrador dividido entre sin el borrador), sobre SPEED-Bench con NVIDIA AIPerf 0.14.0 y vLLM 0.34.0 en una H200, con 3 tokens especulativos, streaming, esfuerzo de razonamiento "low" y limite de 4.096 tokens de salida.

| Split SPEED-Bench | Temperatura | c=1 | c=4 | c=16 | c=64 | c=256 |
|---|---|---|---|---|---|---|
| qualitative | 0 | 1,12x | 1,20x | 1,51x | 1,89x | 1,71x |
| qualitative | 1 | 1,08x | 1,11x | 1,37x | 1,70x | 1,53x |
| throughput_2k | 0 | 1,06x | 1,15x | 1,43x | 1,74x | 1,42x |
| throughput_2k | 1 | 0,95x | 1,02x | 1,27x | 1,56x | 1,27x |

El autor senala que, al ser el objetivo un modelo MoE, la verificacion de varios tokens activa mas expertos y la ganancia es pequena con concurrencia 1 y maxima en concurrencia moderada (16-64). En otros entornos, la aceleracion a baja concurrencia puede variar considerablemente, por lo que recomienda medirla en cada infraestructura. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) porque la decodificacion especulativa no altera la distribucion de salida.

## Requisitos de hardware

- VRAM estimada para el borrador: unos 0,6 GB en precision original (305M parametros en safetensors), adicionales a la memoria del modelo objetivo.
- El modelo objetivo (32B MoE) requiere varias decenas de GB de VRAM; la evaluacion de referencia se realizo en una unica GPU NVIDIA H200.
- GPU recomendadas: H200 (configuracion medida), asi como A100 o H100 para el modelo objetivo; el borrador en si es ligero y no condiciona el hardware.
- No cabe en GPU de consumo junto con el objetivo de 32B en precision completa; el borrador por separado si es viable en cualquier GPU consumer, pero carece de utilidad sin el modelo objetivo.
- Opciones de despliegue: vLLM con `--speculative-config` y metodo `eagle3` (soporte oficial). No se documentan otros runtimes.
- Latencia y throughput: aceleracion de 1,06x a 1,89x segun split, temperatura y concurrencia, con el maximo en c=64 y temperatura 0 sobre el split qualitative.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso |
|---|---|---|---|---|
| llm-jp-4.1-32b-a3b-thinking-eagle3 | 305M (borrador) | 65.536 | Apache 2.0 | Acelerar llm-jp-4.1-32b-a3b-thinking |
| llm-jp-4.1-8b-thinking-eagle3 | no disponible | no disponible | Apache 2.0 | Acelerar llm-jp-4.1-8b-thinking |
| llm-jp-4.1-33b-thinking-eagle3 | no disponible | no disponible | Apache 2.0 | Acelerar llm-jp-4.1-33b-thinking |

La comparativa relevante es dentro de la propia familia de borradores LLM-jp-4.1: el autor indica que los modelos densos (8B y 33B) mantienen una aceleracion estable a baja concurrencia, mientras que este borrador para el objetivo MoE presenta mayor variabilidad segun el entorno. No se dispone de datos de aceleracion de los otros dos borradores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo tiene sentido emparejado con llm-jp-4.1-32b-a3b-thinking y mediante decodificacion especulativa.
- La aceleracion a baja concurrencia es pequena y variable en entornos distintos al medido; el autor recomienda validarla en cada infraestructura.
- En el split throughput_2k con temperatura 1 y concurrencia 1 se observa una deceleracion (0,95x), es decir, puede ser mas lento que sin el borrador en ese regimen.
- Solo soporta ingles y japones, heredados del modelo objetivo.
- No se documentan sesgos especificos del borrador; los sesgos del sistema recaen en el modelo objetivo.
- El riesgo de alucinacion es el del modelo objetivo, no modificado por la especulacion.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Requiere versiones concretas de vLLM con soporte de EAGLE-3; la evaluacion se hizo con vLLM 0.34.0 y puede no replicarse en versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-jp/llm-jp-4.1-32b-a3b-thinking-eagle3
- Modelo objetivo: https://huggingface.co/llm-jp/llm-jp-4.1-32b-a3b-thinking
- Borrador 8B: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-eagle3
- Borrador 33B: https://huggingface.co/llm-jp/llm-jp-4.1-33b-thinking-eagle3
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Informe tecnico (ingles): https://llmc.nii.ac.jp/en/llm-jp/blog/llm-jp-4-1-draft-model/
- Informe tecnico (japones): https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-1-draft-model/
- Centro de I+D de LLM (NII): https://llmc.nii.ac.jp/
- National Institute of Informatics: https://www.nii.ac.jp/en/
- Dataset SPEED-Bench: https://huggingface.co/datasets/nvidia/SPEED-Bench
- NVIDIA AIPerf: https://github.com/ai-dynamo/aiperf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
