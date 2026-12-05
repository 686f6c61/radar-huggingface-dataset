# mradermacher/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-GGUF` es una coleccion de cuantizaciones en formato GGUF generadas por el usuario mradermacher a partir de un modelo base alojado en `kitaniai/Qwen4-35B-A3B-Uncensored`. Se trata, por tanto, de un artefacto de conversion y no de un modelo entrenado desde cero por este autor. El nombre sugiere una arquitectura tipo Mixture of Experts con 35B parametros totales y 3B activos, aunque los datos reales del repositorio no lo confirman.

La relevancia de esta ficha es limitada: el repositorio registra cero descargas y cero likes en el momento de la consulta, no declara licencia, idiomas ni pipeline, y la unica informacion tecnica verificable es el conjunto de cuantizaciones generadas y el tamano del repo (1,5 GB). El dato de parametros totales reportado por Hugging Face (446.571.248) contradice frontalmente el nombre del modelo (35B-A3B), lo que apunta a que la metadata del repo no es fiable o a que el modelo base es mucho mas pequeno de lo que sugiere su denominacion.

Por todo ello, esta ficha debe leerse como una advertencia: no hay evidencia publicada de que el modelo funcione, de que respete la arquitectura que anuncia su nombre ni de que sea seguro para uso en produccion. Cualquier evaluacion seria requiere inspeccionar el modelo base original en `kitaniai/Qwen4-35B-A3B-Uncensored`, que tampoco aporta datos verificables en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 446.571.248 segun metadata de safetensors; el nombre indica 35B (contradiccion no resuelta) |
| Parametros activos | no disponible (el nombre sugiere 3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura del modelo base. El nombre `Qwen4-35B-A3B` sugiere una arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, siguiendo el patron de la familia Qwen, pero esta afirmacion no esta respaldada por ningun dato del repositorio ni de la model card. La metadata de safetensors reporta 446.571.248 parametros, un orden de magnitud inferior, lo que impide confirmar la arquitectura real.

Respecto al entrenamiento, no se dispone de informacion sobre volumen de tokens, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones tecnicas. La unica informacion tecnica relevante es el proceso de cuantizacion: el autor ha generado 12 variantes GGUF estaticas (desde f16 hasta Q2_K e IQ4_XS) mediante herramientas de conversion estandar, con `quantize_version: 2` y `output_tensor_quantised: 1` como parametros del pipeline. El sufijo "Uncensored" en el nombre indica que el modelo base ha sido sometido a algun proceso de ablacion o fine-tuning para eliminar filtros de seguridad, pero no se documenta el metodo.

## Capacidades

- Generacion de texto: capacidad esperada de cualquier modelo de lenguaje, sin confirmar por benchmarks.
- Razonamiento y codigo: no disponible, sin evidencia publicada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible, el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Al ser una version "Uncensored", se presume una menor tasa de rechazos ante peticiones sensibles, aunque el grado de ablacion no esta documentado.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo puede emplearse en entornos controlados para estudiar como responde un modelo sin filtros a prompts sensibles, comparandolo con su version censurada. Requiere supervision humana y aislamiento.
- Pruebas de red teaming: util como sujeto de prueba para evaluar clasificadores de contenido y sistemas de moderacion, dado su caracter presuntamente sin restricciones.
- Despliegue local en hardware modesto: las cuantizaciones Q4_K_M e IQ4_XS, si el modelo real ronda los 446M parametros, caben en CPU y GPU de gama baja mediante llama.cpp u Ollama, lo que permite experimentacion sin infraestructura dedicada.
- Evaluacion de pipelines de cuantizacion: util para comparar la degradacion de calidad entre las 12 variantes GGUF publicadas (de f16 a Q2_K) sobre una misma base.
- Generacion creativa sin restricciones tematicas: escritura de ficcion o guiones que aborden temas que los modelos alineados suelen rechazar, siempre que el usuario asuma la responsabilidad legal y etica del contenido.
- Prototipado rapido offline: integracion en herramientas de escritorio o notebooks para pruebas de concepto sin dependencia de API, gracias al formato GGUF y su compatibilidad con llama.cpp.
- No se recomienda su uso en atencion al cliente, produccion comercial ni aplicaciones expuestas a usuarios finales sin una capa adicional de moderacion y sin verificar antes el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, y el modelo base tampoco aporta datos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: si el modelo real tiene 446M parametros, la variante f16 ocupa aproximadamente 0,9 GB y Q4_K_M alrededor de 0,3 GB. Si realmente tuviera 35B totales y 3B activos, f16 requeriria unos 70 GB y Q4_K_M unos 20 GB. La discrepancia impide dar una cifra fiable.
- GPU recomendadas: para el escenario de 446M, cualquier GPU con 2 GB o mas (GTX 1050, RTX 3050, integradas modernas). Para el escenario de 35B MoE, A100 80GB, H100 o dos RTX 4090 en paralelo.
- Cabe en GPU de consumo: si el modelo es de 446M, si, en practicamente cualquier GPU de los ultimos diez anos; si es de 35B, solo en configuraciones multi-GPU de gama alta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para GGUF, aunque admiten algunos formatos.
- Latencia y throughput: no disponible. El tamano del repo (1,5 GB) sugiere que las cuantizaciones agregadas son pequenas, coherente con un modelo de menos de 1B parametros mas que con uno de 35B.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no permite identificar modelos comparables fiables, dado que no se confirma la arquitectura, el tamano real ni la licencia. Como referencia generica de la categoria "GGUF cuantizado de modelo presuntamente MoE", se podria comparar con cuantizaciones de Qwen1.5-MoE-A2.7B o Mixtral-8x7B, pero sin datos de rendimiento del modelo evaluado la comparacion carece de valor.

## Limitaciones y advertencias

- Contradiccion critica de metadata: el nombre indica 35B-A3B pero safetensors reporta 446M parametros. No se puede confiar en ninguna de las dos cifras sin inspeccionar los pesos.
- Cero descargas y cero likes: no hay evidencia de que el modelo haya sido validado por la comunidad.
- Licencia no declarada: imposible determinar si el uso comercial esta permitido. No usar en produccion sin aclarar la licencia del modelo base.
- Modelo "Uncensored": la ausencia de filtros incrementa el riesgo de generar contenido danino, ilegal o sesgado. Requiere moderacion externa obligatoria.
- Riesgo de alucinacion: no evaluado, pero previsiblemente alto en un modelo de este tipo sin benchmarks publicados.
- Idiomas y contexto desconocidos: no se puede planificar su uso multilingue ni con ventanas largas.
- Cadena de custodia opaca: es una cuantizacion de un modelo de un tercero (`kitaniai`) a su vez derivado de otro. Cada eslabon puede haber introducido cambios no documentados.
- Fecha de creacion futura (2026-12-05): la metadata temporal es inconsistente con la fecha actual, lo que anade incertidumbre sobre la procedencia.
- No apto para produccion sin auditoria completa del modelo base, de los pesos y de la licencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base declarado: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
