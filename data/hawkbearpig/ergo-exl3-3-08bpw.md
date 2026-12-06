# HawkBearPig/Ergo-EXL3-3.08bpw

## Resumen

Ergo-EXL3-3.08bpw es una cuantización de precisión mixta del modelo Ergo de Amazon (Amazon-FMR/Ergo-bf16), un transformer MoE de 1,1 billones de parámetros con 64 capas y 256 expertos enrutados por capa. El pack, publicado por HawkBearPig, comprime los pesos BF16 (2,2 TB) hasta 435 GB en formato EXL3 de exllamav3, con un promedio de 3,08 bits por peso. El objetivo declarado es caber en cuatro máquinas con 128 GB de memoria unificada cada una, un presupuesto que la propia release de 4 bits de Amazon (MXFP4, 626 GB) excede.

La relevancia de esta ficha es doble. Por un lado, demuestra una receta de cuantización selectiva por capa y por matriz que mantiene la divergencia respecto a BF16 por debajo de la de MXFP4 en chat y código. Por otro, es explícitamente un checkpoint para desarrolladores de runtimes: ni exllamav3 implementa la arquitectura Ergo ni transformers lee EXL3, de modo que ningún motor publicado puede cargarlo todavía.

El modelo base está orientado a generación de texto, conversación, razonamiento y código, con soporte de tool calling y bloques de razonamiento en su formato de chat. Solo declara inglés como idioma soportado y se distribuye bajo la Amazon Ergo Open-Weights License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Ergo), 64 capas, 256 expertos enrutados por capa |
| Parametros totales | 1,1 billones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con codebook `mul1`: expertos enrutados a 2, 3 y 4 bits por capa; atención y experto compartido a 5 bits (6 en las 7 primeras capas); cabeza de salida a 6 bits; media de 3,08 bits por peso |
| Idiomas soportados | en (inglés) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | safetensors EXL3, un fichero por capa (65 ficheros, 435,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 64 capas y 256 expertos enrutados por capa, donde el 98 % de los pesos reside en dichos expertos (dos matrices por experto: up_proj y down_proj). La cuantización aplica una receta por capa: asigna las anchuras más bajas (2 bits en up_proj) a las primeras capas, donde el modelo absorbe mejor el error, y sube a 3 y 4 bits en las capas finales, donde el error al output cuesta más. Cada capa mantiene su ruido estimado de expertos dentro de 1,6 veces el de los expertos de 4 bits de Amazon.

El cuantizador es el de exllamav3: feedback de error LDLQ contra una Hessiana de calibración y codificación trellis. La calibración usa 720 filas de 2.048 tokens que mezclan texto general y código con sesiones de chat en el formato propio de Ergo, incluyendo bloques de razonamiento y tool calls. Cada capa se calibra sobre la salida de las capas ya cuantizadas anteriores, y cada experto sobre los tokens que el router le envía. No se dispone de información sobre el dataset de entrenamiento original del modelo base (número de tokens, composición, RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento con bloques de razonamiento en el formato de chat de Ergo (etiquetas think).
- Generación de código: el pack conserva una fidelidad alta respecto a BF16 en ficheros fuente (98,64 % de acuerdo en la predicción top-1).
- Tool calling y function calling: el formato de calibración incluye sesiones con llamadas a herramientas, y el pack iguala a MXFP4 en esa métrica.
- Escritura técnica y prosa literaria, con mayor divergencia que MXFP4 en ambos casos.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explícita en la información, aunque el soporte de tool calls y bloques de razonamiento lo hace plausible.
- Capacidades multilingües: solo inglés declarado.
- Visión y audio: no disponible.

## Casos de uso

- Desarrollo de runtimes de inferencia: el repositorio está pensado como checkpoint de referencia para implementadores que necesiten añadir la arquitectura Ergo y el lector EXL3 a exllamav3 u otros motores; la sección de diseño del model card describe el layout exacto que debe leer el loader.
- Despliegue en clústeres de memoria unificada: con 435 GB repartidos en cuatro nodos de 128 GB, permite servir un MoE de 1,1 billones de parámetros donde la release MXFP4 de 626 GB no cabe; útil para laboratorios con hardware de memoria compartida y no con GPUs discretas de gran VRAM.
- Asistentes de código en producción: el acuerdo del 98,64 % con BF16 en código fuente y un KL de 0,0131 lo hacen adecuado para autocompletado y revisión de parches, siempre que exista un runtime compatible.
- Atención al cliente y chat multi-turno: el KL de 0,0113 y el 97,62 % de acuerdo en tokens del asistente indican que las respuestas conversacionales se mantienen próximas al modelo original, con la ventaja de un coste de decodificación menor (un 9 % menos de bytes de pesos leídos por token que el pack de 3,25 bpw).
- Pipelines con tool calling: las sesiones con llamadas a herramientas muestran un acuerdo del 91,82 %, prácticamente idéntico al de MXFP4 (91,78 %), por lo que sirve para orquestación de funciones en agentes una vez disponible el soporte de runtime.
- Investigación en cuantización: la tabla de error por profundidad y el experimento de matrices densas aisladas (atención, experto compartido y cabeza en 5 y 6 bits con expertos en BF16) proporcionan una referencia reproducible para estudiar cómo se acumula el error en MoEs de muchas capas.
- Evaluación comparativa de formatos: permite contrastar EXL3 frente a MXFP4 con las mismas muestras de texto retenido, midiendo KL y acuerdo top-1 sin necesidad de ejecutar benchmarks de tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la información disponible. El autor indica explícitamente que ninguna prueba de tarea se ha ejecutado sobre este pack y que ningún runtime ha generado texto con él. Las únicas métricas publicadas son de fidelidad respecto a BF16 sobre texto retenido:

| Texto | Tokens | KL este pack | KL MXFP4 | Acuerdo este pack | Acuerdo MXFP4 | Perplejidad BF16 | Este pack | MXFP4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Sesiones de chat, tokens del asistente | 103.416 | 0,0113 | 0,0140 | 97,62 % | 97,27 % | 2,253 | 2,256 | 2,252 |
| Sesiones con tool calls | 24.767 | 0,1111 | 0,1104 | 91,82 % | 91,78 % | 2,738 | 2,830 | 2,799 |
| Código fuente | 32.752 | 0,0131 | 0,0143 | 98,64 % | 98,62 % | 1,140 | 1,148 | 1,151 |
| Escritura técnica | 12.282 | 0,0155 | 0,0126 | 98,59 % | 98,63 % | 1,122 | 1,137 | 1,134 |
| Prosa literaria | 24.564 | 0,0061 | 0,0053 | 99,39 % | 99,37 % | 1,083 | 1,087 | 1,086 |
| Conjunto total | 197.781 | 0,0237 | 0,0250 | 97,34 % | 97,15 % | 1,803 | 1,817 | 1,812 |

Para comparar con otros packs EXL3 del mismo modelo base: Ergo-EXL3-3.25bpw obtiene KL 0,0208 y 97,51 % de acuerdo, y Ergo-EXL3-3.23bpw obtiene KL 0,0213 y 97,47 % sobre el conjunto total. El error relativo mediano del estado oculto tras la capa 63 es del 17,1 % para este pack frente al 17,9 % de MXFP4.

## Requisitos de hardware

- Tamaño del pack: 435,1 GB en 65 ficheros safetensors, uno por capa.
- VRAM o memoria unificada: el autor lo diseña para cuatro máquinas con 128 GB de memoria unificada cada una; en un reparto de cuatro nodos ahorra unos 5,5 GiB por nodo respecto al pack de 3,25 bpw.
- GPUs recomendadas: no disponible de forma explícita; por volumen de pesos, requiere agregación de memoria entre nodos o GPUs con memoria unificada de gran capacidad. No cabe en una RTX 4090 (24 GB) ni en configuraciones consumer convencionales.
- Cabe en GPU consumer: no.
- Opciones de despliegue: exllamav3 es el runtime objetivo del formato, pero en la fecha de la model card no implementa la arquitectura Ergo; transformers no lee EXL3. No hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor solo cuantifica el coste de lectura: un token decodificado lee aproximadamente un 9 % menos de bytes de pesos que el pack de 3,25 bpw, y las matrices de atención, experto compartido y cabeza (2 % de los pesos) se leen enteras en cada token, por lo que su anchura condiciona buena parte del coste de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-EXL3-3.08bpw | 1,1 B MoE (base) | no disponible | EXL3, 435,1 GB, 3,08 bpw | Amazon Ergo Open-Weights | Checkpoint sin runtime compatible |
| Ergo-EXL3-3.25bpw | 1,1 B MoE (base) | no disponible | EXL3, mayor que 435 GB | Amazon Ergo Open-Weights | Checkpoint sin runtime compatible |
| Ergo MXFP4 (Amazon) | 1,1 B MoE | no disponible | MXFP4, 626 GB, 4 bits | Amazon Ergo Open-Weights | Release oficial de 4 bits |
| Ergo-bf16 (Amazon) | 1,1 B MoE | no disponible | BF16, 2,2 TB | Amazon Ergo Open-Weights | Pesos originales |

En fidelidad a BF16 sobre texto retenido, este pack supera ligeramente a MXFP4 en chat (KL 0,0113 frente a 0,0140) y código (0,0131 frente a 0,0143), empata en tool calls y queda por detrás en escritura técnica y prosa literaria. Frente a los packs de 3,25 y 3,23 bpw del mismo autor, ofrece un KL total algo mayor (0,0237 frente a 0,0208 y 0,0213) a cambio de menor huella y menor coste de decodificación.

## Limitaciones y advertencias

- No hay runtime que cargue este layout: exllamav3 carece de la arquitectura Ergo y transformers no lee EXL3. En la práctica, el repositorio no es ejecutable hoy sin trabajo de implementación previo.
- No se ha ejecutado ningún benchmark de tarea ni generación de texto con el pack; las métricas publicadas miden solo acuerdo con BF16 en predicción del siguiente token.
- Ergo amplifica pequeñas diferencias numéricas capa a capa, de modo que incluso una cuantización casi sin pérdidas muestra divergencia medible; las cifras deben leerse contra MXFP4 y no contra cero.
- Pérdida de fidelidad en escritura técnica y prosa literaria respecto a MXFP4 (KL 0,0155 frente a 0,0126 en técnica).
- Solo inglés declarado; no hay soporte multilingüe verificado.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado para este pack; aplican los del modelo base, no documentados aquí.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con ventanas largas.
- Licencia Amazon Ergo Open-Weights: es una licencia propia distinta de Apache 2.0 o MIT; hay que revisar el fichero LICENSE.md antes de cualquier uso comercial, y el tag `license: other` no aclara por sí mismo los términos.
- El tamaño del repositorio (608,8 GB según Hugging Face, frente a los 435,1 GB del pack declarado) implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Pack hermano de 3,25 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.25bpw
- Pack de 3,23 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.23bpw
- Runtime exllamav3: https://github.com/turboderp-org/exllamav3
- Licencia (LICENSE.md en el repositorio del modelo): https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw/blob/main/LICENSE.md
