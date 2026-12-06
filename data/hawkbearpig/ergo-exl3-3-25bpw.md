# HawkBearPig/Ergo-EXL3-3.25bpw

## Resumen

Ergo-EXL3-3.25bpw es una cuantizacion de precision mixta del modelo Ergo de Amazon, publicada por el usuario HawkBearPig. Ergo es un modelo de mezcla de expertos (MoE) de 1,1 billones de parametros con 64 capas y 256 expertos enrutados por capa, cuyo peso en BF16 ocupa 2,2 TB. Esta version lo comprime a 458,6 GB en formato EXL3 (exllamav3) con una media de 3,25 bits por peso, lo que lo hace desplegable en cuatro maquinas con 128 GB de memoria unificada cada una.

El interes de esta ficha no es el modelo base en si, sino la tecnica de cuantizacion: el autor asigna anchos de bits distintos a cada capa (2, 3 y 4 bits para los expertos enrutados, 6 bits para atencion, experto compartido y cabeza de salida) basandose en mediciones del error de cada capa. El resultado se compara directamente con la release oficial de 4 bits de Amazon (MXFP4, 626 GB), mostrando menor divergencia respecto a BF16 en chat, tool calling, codigo y prosa tecnica.

La relevancia practica es clara: permite ejecutar un modelo de escala frontera en hardware mucho mas modesto que el BF16 original, aunque sigue requiriendo un clúster de cuatro nodos con memoria unificada. La licencia es la Amazon Ergo Open-Weights License, no una licencia open source estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos enrutados por capa) |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 precision mixta: expertos enrutados 2/3/4 bits, atencion y experto compartido 6 bits, cabeza de salida 6 bits; media 3,25 bpw |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License |
| Formato de pesos | safetensors EXL3 (65 archivos, 458,6 GB), codebook `mul1` |

## Arquitectura y entrenamiento

El modelo base Ergo es un transformer de mezcla de expertos con 64 capas y 256 expertos enrutados por capa. El 98 % de los pesos reside en los expertos enrutados, con dos matrices por experto (up_proj y down_proj), lo que determina el tamano del paquete cuantizado. La capa 0 tiene un feed-forward denso y existe un experto compartido ademas de los enrutados.

Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento con el cuantizador de exllamav3 (LDLQ con feedback de error contra una Hessiana de calibracion, seguido de codificacion trellis). La calibracion usa 720 filas de 2.048 tokens que mezclan texto general, codigo y sesiones de chat en el formato propio de Ergo, incluyendo bloques de razonamiento y tool calls. Cada capa se calibra sobre la salida de las capas cuantizadas anteriores, y cada experto sobre los tokens que el router le asigna. La receta asigna menos bits a las primeras capas (donde el modelo absorbe mejor el error) y mas bits hacia la salida, manteniendo el ruido estimado de cada capa por debajo del de los expertos MXFP4 de Amazon.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso con bloques de razonamiento (etiquetas think).
- Tool calling y function calling, con sesiones de llamada a herramientas medidas en la evaluacion.
- Generacion de codigo fuente.
- Escritura tecnica (documentacion, RFC).
- Prosa literaria.
- Capacidades de agente en conversaciones multi-turno.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Servicio de chat conversacional en produccion: el pack mantiene una divergencia KL de 0,0102 y un 97,72 % de acuerdo con BF16 en tokens del asistente, suficiente para atencion al cliente multi-turno donde la fidelidad al modelo original importa.
- Asistentes con tool calling: con KL de 0,0975 y 92,47 % de acuerdo en sesiones de llamada a herramientas, es adecuado para agentes que invocan APIs y APIs internas en pipelines automatizados.
- Generacion de codigo en produccion: el 98,72 % de acuerdo con BF16 en codigo fuente permite integrarlo en flujos de autocompletado o revision de codigo donde se requiere consistencia con el modelo de referencia.
- Redaccion tecnica asistida: documentacion, RFC y textos de ingenieria, con 98,88 % de acuerdo y perplexity de 1,131 frente a 1,122 en BF16.
- Investigacion sobre cuantizacion: el pack sirve como referencia reproducible de precision mixta por capa para estudiar el impacto del error en modelos MoE de gran escala.
- Despliegue en clúster de cuatro DGX Spark: mediante el servidor dgpp del autor, que carga el pack en cuatro maquinas con 128 GB de memoria unificada cada una, un presupuesto que la release MXFP4 de Amazon excede.
- Generacion literaria: con 99,42 % de acuerdo y KL de 0,0053, iguala a MXFP4 en prosa literaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la informacion disponible. La model card mide acuerdo con BF16 en prediccion de siguiente token sobre texto no visto en calibracion:

| Texto | Tokens | KL (este pack) | KL (MXFP4) | Acuerdo (este pack) | Acuerdo (MXFP4) | Perplexity BF16 | Este pack | MXFP4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Chat, tokens del asistente | 103.416 | 0,0102 | 0,0140 | 97,72 % | 97,27 % | 2,253 | 2,258 | 2,252 |
| Tool calls, tokens del asistente | 24.767 | 0,0975 | 0,1104 | 92,47 % | 91,78 % | 2,738 | 2,786 | 2,799 |
| Codigo fuente | 32.752 | 0,0118 | 0,0143 | 98,72 % | 98,62 % | 1,140 | 1,148 | 1,151 |
| Escritura tecnica | 12.282 | 0,0107 | 0,0126 | 98,88 % | 98,63 % | 1,122 | 1,131 | 1,134 |
| Prosa literaria | 24.564 | 0,0053 | 0,0053 | 99,42 % | 99,37 % | 1,083 | 1,087 | 1,086 |
| Total | 197.781 | 0,0208 | 0,0250 | 97,51 % | 97,15 % | 1,803 | 1,813 | 1,812 |

Error relativo mediano del estado oculto frente a BF16 por profundidad:

| Tras capa | 7 | 15 | 23 | 31 | 39 | 47 | 55 | 63 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Este pack | 2,4 % | 4,9 % | 6,0 % | 6,5 % | 7,7 % | 5,7 % | 11,8 % | 15,7 % |
| MXFP4 | 3,1 % | 5,0 % | 7,1 % | 7,0 % | 8,7 % | 6,4 % | 12,6 % | 17,9 % |

## Requisitos de hardware

- Tamano del pack: 458,6 GB en 65 archivos safetensors; requiere al menos esa memoria agregada mas overhead de runtime.
- Objetivo de despliegue: cuatro maquinas con 128 GB de memoria unificada cada una (por ejemplo, cuatro DGX Spark), presupuesto que la release MXFP4 (626 GB) excede.
- No cabe en una GPU consumer individual ni en configuraciones de 24-80 GB; el modelo base es de 1,1T parametros.
- Servidor recomendado: dgpp (https://github.com/HawkBearPig/dgpp), que sirve el pack en un clúster de cuatro DGX Sparks.
- Runtimes alternativos: exllamav3 no implementa la arquitectura Ergo y `transformers` no lee EXL3, por lo que otros runtimes necesitan un loader propio que lea el layout descrito en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / bits | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Ergo-EXL3-3.25bpw (este) | 1,1T | EXL3, 3,25 bpw media | 458,6 GB | Amazon Ergo Open-Weights | KL 0,0208, acuerdo 97,51 % |
| Ergo-EXL3-3.23bpw | 1,1T | EXL3, 3,23 bpw | no disponible | Amazon Ergo Open-Weights | KL 0,0213, acuerdo 97,47 % |
| Ergo-EXL3-3.08bpw | 1,1T | EXL3, 3,08 bpw | no disponible | Amazon Ergo Open-Weights | KL 0,0237, acuerdo 97,34 % |
| Amazon Ergo MXFP4 | 1,1T | MXFP4, 4 bits | 626 GB | Amazon Ergo Open-Weights | KL 0,0250, acuerdo 97,15 % |
| Amazon Ergo BF16 | 1,1T | BF16 | 2,2 TB | Amazon Ergo Open-Weights | Referencia sin cuantizar |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se han ejecutado benchmarks de tarea sobre este pack; las cifras son de acuerdo con BF16 en prediccion de siguiente token, no de calidad absoluta.
- Ergo amplifica pequenas diferencias numericas capa a capa, por lo que incluso una variante casi sin perdida muestra divergencia medible; las cifras deben leerse contra MXFP4, no contra cero.
- El error relativo del estado oculto crece con la profundidad, alcanzando el 15,7 % tras la capa 63.
- La licencia Amazon Ergo Open-Weights License no es open source estandar; revisar los terminos de uso comercial en LICENSE.md antes de desplegar en produccion.
- Requiere hardware especializado (cuatro nodos con 128 GB de memoria unificada) y un loader propio; no es desplegable en GPU consumer.
- Riesgo de alucinacion inherente al modelo base; no cuantificado en la informacion disponible.
- Sesgos del modelo base no documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.25bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Variante 3.23 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.23bpw
- Variante 3.08 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw
- Servidor dgpp: https://github.com/HawkBearPig/dgpp
- exllamav3: https://github.com/turboderp-org/exllamav3
