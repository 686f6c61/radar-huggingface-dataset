# LeON-Nie/vela3-fast-factcheck-candidate

## Resumen

Vela3 Fast FactCheck candidate es un adaptador LoRA experimental publicado por LeON-Nie como candidato dentro del proyecto Semantic Router de vLLM (PR #7544, vinculado a la issue #3200). No es un modelo de lenguaje completo, sino un adaptador que modifica una rama concreta del paquete base `vllm-sr/vela3-fast` (desarrollado por vLLM Semantic Router y KR Labs) para una tarea especifica de fact-checking. El repositorio ocupa 0,6 GB e incluye el archivo `factcheck_adapter.safetensors`, que contiene los factores LoRA entrenados junto con el readout de marcador y capas congeladas.

El adaptador se entrena sobre 5.248 filas depuradas del suite, 638 ejemplos adicionales y 100 pares de evidencia, con dos epocas y semilla 42. Su proposito es servir como candidato de cualificacion dentro del pipeline del Semantic Router, donde sustituye una rama de una copia del paquete fijado sin alterar el preset publicado. La relevancia actual es acotada: se trata de un artefacto de evaluacion interna para validar una ruta semantica de fact-checking, no de un modelo listo para produccion general.

La licencia es Apache 2.0 y el modelo base tambien es Apache 2.0. No se publican datos de arquitectura, parametros, contexto ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base `vllm-sr/vela3-fast` (arquitectura del base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`factcheck_adapter.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre el archivo `router_adapter.safetensors` del paquete `vllm-sr/vela3-fast` (SHA-256 inicial `30c7f350bcc4060b302b26f57d73c965da8e8b75509c1262ae953942b11adac8`). El archivo `factcheck_adapter.safetensors` contiene los factores LoRA entrenados, el readout de marcador y capas congeladas. No se detalla la arquitectura interna del modelo base ni si es un transformer denso, MoE o hibrido.

El entrenamiento se realizo durante dos epocas con semilla 42 sobre 5.248 filas depuradas del suite, 638 ejemplos adicionales y 100 pares de evidencia. Las fuentes de entrenamiento, segun el inventario fijado, incluyen Dolly y Dolly multilingue (CC BY-SA 3.0), NF-CATS (MIT), Open Question Type y prompts de usuario de Search Arena 24k (CC BY 4.0) y URS (Apache 2.0). El texto del suite y las etiquetas de evaluacion por ejemplo quedan excluidos del entrenamiento. No se menciona RLHF ni DPO.

## Capacidades

- Clasificacion binaria de fact-checking: el adaptador produce una puntuacion que permite decidir si una entrada debe marcarse como positiva o negativa en la tarea de fact-checking.
- Integracion en un semantic router: el adaptador reemplaza una rama concreta del paquete `vllm-sr/vela3-fast` dentro de una copia del paquete fijado, sin modificar el preset publicado.
- Deteccion de positivos y negativos: en la evaluacion original, con umbral 0,5, el candidato detecto 352/400 positivos y marco 49/400 negativos.
- Readout de marcador: el archivo incluye un readout de marcador junto con los factores LoRA y capas congeladas.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling, agentes ni multilingue mas alla de lo implicito en las fuentes de entrenamiento.

## Casos de uso

- Cualificacion de rutas semanticas en Semantic Router: el adaptador se usa para sustituir una rama del paquete base y medir si mejora la deteccion de fact-checking frente al preset publicado, siguiendo el procedimiento de reevaluacion documentado.
- Evaluacion controlada de umbrales: permite reproducir el experimento con `diagnostic-probes.jsonl` y `qualification-probes.jsonl` para seleccionar un umbral en dev antes de la evaluacion held-out.
- Investigacion de adaptadores LoRA para clasificacion de afirmaciones: sirve como referencia reproducible (semilla 42, dos epocas, dataset fijado) para estudiar el efecto de un adaptador pequeno sobre un router semantico.
- Auditoria de deteccion de sesgos en fact-checking: los 49/400 falsos positivos y 48/400 falsos negativos a umbral 0,5 permiten analizar patrones de error en el conjunto de prueba.
- Reproduccion de experimentos en CI: el procedimiento con `python -m src.training.model_experiment.vela3_factcheck.package` y `.evaluate` se puede integrar en un pipeline de validacion de candidatos.
- Comparacion de configuraciones de umbral: el caso documentado muestra que el umbral 0,9999 del preset publicado no detecta ningun positivo del conjunto de prueba con este candidato, lo que ilustra la necesidad de recalibrar el umbral por rama.
- No se recomienda su uso en produccion general de fact-checking fuera del contexto del Semantic Router, dado que no hay datos de arquitectura, contexto ni rendimiento fuera del suite de evaluacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ROC AUC (test original) | 0,934 |
| Positivos detectados a umbral 0,5 | 352/400 |
| Negativos marcados a umbral 0,5 | 49/400 |
| Positivos detectados a umbral 0,9999 (preset publicado) | 0/400 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,6 GB, pero no se especifica el tamano del modelo base ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: el procedimiento documentado usa Python con el modulo `src.training.model_experiment.vela3_factcheck` del repositorio Semantic Router, no vLLM, llama.cpp, Ollama ni TGI de forma directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores LoRA de fact-checking sobre routers semanticos) en la informacion disponible.

## Limitaciones y advertencias

- Es un candidato experimental de cualificacion, no un modelo publicado para uso general; el preset oficial del Semantic Router permanece sin cambios.
- El umbral del preset publicado (0,9999) no detecta ningun positivo del conjunto de prueba con este candidato; es obligatorio seleccionar el umbral en dev antes de la evaluacion held-out.
- A umbral 0,5 se observan 49/400 falsos positivos y 48/400 falsos negativos en el conjunto de prueba original, lo que indica una tasa de error no despreciable.
- No se dispone de datos de arquitectura, parametros, contexto, idiomas ni cuantizacion del modelo base, lo que impide estimar su comportamiento fuera del suite de evaluacion.
- El entrenamiento excluye el texto del suite y las etiquetas por ejemplo, pero las fuentes incluyen datasets de terceros con licencias diversas (CC BY-SA 3.0, MIT, CC BY 4.0, Apache 2.0); conviene revisar la compatibilidad de cada fuente antes de redistribuir derivados.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un clasificador de fact-checking, el riesgo principal es de falsos positivos y falsos negativos, no de generacion.
- La licencia Apache 2.0 permite uso comercial, pero el caracter experimental del artefacto desaconseja su despliegue en produccion sin una reevaluacion propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja su caracter interno y no validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LeON-Nie/vela3-fast-factcheck-candidate
- Modelo base: https://huggingface.co/vllm-sr/vela3-fast/tree/7cbefd4b92b57234bd0ffb9872451e81abcdac79
- Dataset de entradas: https://huggingface.co/datasets/LeON-Nie/vela3-fast-factcheck-inputs/tree/d0fde20e0f8eb08e1429f2b33376b9122c05c02b
- PR Semantic Router #7544: https://github.com/vllm-project/semantic-router/pull/7544
- Issue Semantic Router #3200: https://github.com/vllm-project/semantic-router/issues/3200
- Instrucciones de experimento: https://github.com/vllm-project/semantic-router/tree/4955a46dfc72cffce2d4d5f4dba76d4010eb15a1/src/training/model_experiment/vela3_factcheck
- Inventario de fuentes: https://huggingface.co/datasets/vllm-sr/router-signal-suite/blob/fa08b2a642df30955ad2ad2206d74050c7f12b5c/sources.json
- Dolly: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dolly multilingue: https://huggingface.co/datasets/argilla/databricks-dolly-15k-curated-multilingual
- NF-CATS: https://github.com/Lurunchik/NF-CATS
- Open Question Type: https://huggingface.co/datasets/launch/open_question_type
- Search Arena 24k: https://huggingface.co/datasets/lmarena-ai/search-arena-24k
- URS: https://huggingface.co/datasets/JiayinWang/URS
