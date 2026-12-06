# HawkBearPig/Ergo-EXL3-3.23bpw

## Resumen

Ergo EXL3 3.23 bpw es una cuantizacion de precision mixta del modelo Ergo de Amazon (Amazon-FMR/Ergo-bf16), un transformer disperso de tipo mixture-of-experts con 1,1 billones de parametros, 64 capas y 256 expertos enrutados por capa. La publica el usuario independiente HawkBearPig bajo el formato EXL3 de exllamav3, un esquema de cuantizacion con codificacion trellis y realimentacion de error LDLQ que aqui se aplica con anchos de bits distintos por capa y por matriz, promediando 3,23 bits por peso.

El problema que resuelve es de despliegue: los pesos en BF16 ocupan 2,2 TB y la release oficial de 4 bits (MXFP4) de Amazon ocupa 626 GB, un presupuesto que no cabe en el objetivo declarado de cuatro maquinas con 128 GB de memoria unificada cada una. Este pack ocupa 456,2 GB repartidos en 65 ficheros safetensors, de modo que un token decodificado lee aproximadamente un 8 % menos de bytes de peso que el pack hermano de 3,25 bpw, a cambio de un incremento de divergencia KL frente a BF16 de en torno al 3 %.

Es relevante porque demuestra una cuantizacion agresiva (expertos enrutados a 2, 3 y 4 bits segun capa) manteniendo la fidelidad al modelo base por encima de la release oficial de 4 bits en chat, tool calls, codigo y escritura tecnica. No obstante, no es un modelo nuevo: es un artefacto de pesos cuantizados y su uso requiere runtimes especificos, ya que ni transformers lee EXL3 ni exllamav3 implementa la arquitectura Ergo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (base: Amazon Ergo), 64 capas, 256 expertos enrutados por capa |
| Parametros totales | 1,1 billones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con codebook `mul1`; expertos enrutados a 2, 3 y 4 bits por capa, atencion y experto compartido a 5 bits, cabeza de salida a 6 bits; media 3,23 bits por peso |
| Idiomas soportados | en (ingles) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | safetensors EXL3, un fichero por capa, 65 ficheros, 456,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 64 capas y 256 expertos enrutados por capa, en el que el 98 % de los pesos reside en los expertos enrutados (dos matrices por experto). Esta cuantizacion no reentrena el modelo: parte de Amazon-FMR/Ergo-bf16 y aplica el cuantizador de exllamav3, que combina realimentacion de error LDLQ contra una matriz hessiana de calibracion y codificacion trellis. La calibracion usa 720 filas de 2.048 tokens que mezclan texto general y codigo con sesiones de chat en el formato propio de Ergo, incluyendo bloques de razonamiento y tool calls.

La innovacion tecnica esta en la asignacion de anchos de bits por capa: se gastan menos bits en las primeras capas, donde el modelo absorbe mejor el error, y mas bits donde el error cuesta mas a la salida. Los expertos enrutados de este pack son identicos byte a byte a los del pack hermano de 6 bits (3,25 bpw); la reduccion se aplica a las matrices de atencion, al experto compartido y a la feed-forward densa de la capa 0, que pasan de 6 a 5 bits, y a la cabeza de salida, que queda en 6 bits. Aunque estas matrices suponen solo el 2 % de los pesos, un token decodificado las lee todas, por lo que su ancho condiciona buena parte del coste de decodificacion.

## Capacidades

- Generacion de texto conversacional en ingles, con sesiones multi-turno.
- Razonamiento con bloques de pensamiento (etiquetas think) heredado del modelo base.
- Tool calling y sesiones con llamadas a funciones, presentes en la calibracion.
- Generacion de codigo fuente y escritura tecnica.
- Escritura de prosa literaria.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Despliegue en cluster de cuatro maquinas con 128 GB de memoria unificada: el pack cabe donde la release MXFP4 de 626 GB no, y dgpp lo sirve sobre cuatro DGX Sparks, lo que permite operar Ergo en hardware de borde en lugar de en nodos con GPUs de gran memoria.
- Asistencia conversacional en ingles: con una divergencia KL de 0,0103 y un 97,70 % de acuerdo de prediccion top-1 frente a BF16 en tokens de asistente, es apto para chat multi-turno donde se prioriza fidelidad al modelo original.
- Agentes con tool calling: mantiene un 92,35 % de acuerdo en sesiones con llamadas a herramientas, suficiente para pipelines de agentes que encadenan busquedas y ejecucion de funciones.
- Generacion de codigo en produccion: el 98,64 % de acuerdo en ficheros fuente y una perplejidad de 1,149 frente a 1,140 en BF16 lo hacen utilizable en autocompletado y generacion de parches dentro de un IDE o CI/CD.
- Redaccion tecnica y documentacion: 98,94 % de acuerdo en escritura tecnica, adecuado para generar documentacion y RFCs con supervision humana.
- Investigacion sobre cuantizacion extrema: sirve como referencia para estudiar el impacto de anchos de 2 a 4 bits en expertos enrutados y comparar recetas de precision mixta frente a MXFP4.
- Inferencia de bajo coste por token: al leer menos bytes por token decodificado que el pack de 3,25 bpw, reduce el ancho de banda de memoria necesario en servidores con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la informacion disponible. La model card aporta metricas de fidelidad frente a BF16 sobre texto no visto en calibracion:

| Texto | Tokens | KL este pack | KL MXFP4 | Acuerdo este pack | Acuerdo MXFP4 | Perplejidad BF16 | Este pack | MXFP4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Chat, tokens de asistente | 103.416 | 0,0103 | 0,0140 | 97,70 % | 97,27 % | 2,253 | 2,257 | 2,252 |
| Tool calls, tokens de asistente | 24.767 | 0,1000 | 0,1104 | 92,35 % | 91,78 % | 2,738 | 2,810 | 2,799 |
| Codigo fuente | 32.752 | 0,0123 | 0,0143 | 98,64 % | 98,62 % | 1,140 | 1,149 | 1,151 |
| Escritura tecnica | 12.282 | 0,0113 | 0,0126 | 98,94 % | 98,63 % | 1,122 | 1,130 | 1,134 |
| Prosa literaria | 24.564 | 0,0054 | 0,0053 | 99,42 % | 99,37 % | 1,083 | 1,087 | 1,086 |
| Total | 197.781 | 0,0213 | 0,0250 | 97,47 % | 97,15 % | 1,803 | 1,815 | 1,812 |

Comparado con los packs hermanos sobre el total de filas: 3,25 bpw obtiene KL 0,0208 y 97,51 % de acuerdo; 3,08 bpw obtiene KL 0,0237 y 97,34 %.

Error relativo mediano del estado oculto frente a BF16 por profundidad:

| Tras capa | 7 | 15 | 23 | 31 | 39 | 47 | 55 | 63 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Este pack | 2,4 % | 5,0 % | 6,2 % | 6,6 % | 7,8 % | 5,8 % | 11,9 % | 16,0 % |
| MXFP4 | 3,1 % | 5,0 % | 7,1 % | 7,0 % | 8,7 % | 6,4 % | 12,6 % | 17,9 % |

## Requisitos de hardware

- VRAM/memoria estimada: 456,2 GB de pesos; el objetivo declarado son cuatro maquinas con 128 GB de memoria unificada cada una.
- GPU recomendadas: no se especifican modelos concretos; el despliegue documentado usa cuatro DGX Sparks.
- Cabe en GPU de consumo: no; el tamano de 456 GB excede la memoria de cualquier GPU consumer individual.
- Opciones de despliegue: dgpp (servidor del autor sobre cluster de DGX Sparks) y cargadores propios basados en el formato EXL3; exllamav3 no implementa la arquitectura Ergo y transformers no lee EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Fidelidad a BF16 | Licencia |
|---|---|---:|---:|---|---|
| Este pack (3,23 bpw) | 1,1 B | EXL3 | 456,2 GB | KL 0,0213, acuerdo 97,47 % | Amazon Ergo Open-Weights |
| Ergo EXL3 3,25 bpw | 1,1 B | EXL3 | no disponible | KL 0,0208, acuerdo 97,51 % | Amazon Ergo Open-Weights |
| Ergo EXL3 3,08 bpw | 1,1 B | EXL3 | no disponible | KL 0,0237, acuerdo 97,34 % | Amazon Ergo Open-Weights |
| Ergo MXFP4 (Amazon) | 1,1 B | MXFP4 | 626 GB | KL 0,0250, acuerdo 97,15 % | Amazon Ergo Open-Weights |
| Ergo BF16 (Amazon) | 1,1 B | safetensors | 2,2 TB | referencia | Amazon Ergo Open-Weights |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Ergo amplifica pequenas diferencias numericas capa a capa, por lo que incluso una variante casi sin perdida muestra divergencia medible frente a BF16.
- No se ha ejecutado ningun benchmark de tarea sobre este pack; las metricas disponibles miden acuerdo con BF16, no calidad absoluta.
- El formato EXL3 no lo lee transformers y exllamav3 no implementa la arquitectura Ergo, de modo que requiere un cargador propio; la portabilidad es muy limitada.
- La licencia Amazon Ergo Open-Weights impone condiciones de uso comercial que deben revisarse en LICENSE.md antes de produccion.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo en la informacion disponible.
- El despliegue exige hardware especializado (cluster de cuatro DGX Sparks o equivalente) y no cabe en GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.23bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Pack hermano 3,25 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.25bpw
- Pack hermano 3,08 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw
- Servidor dgpp: https://github.com/HawkBearPig/dgpp
- exllamav3: https://github.com/turboderp-org/exllamav3
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
