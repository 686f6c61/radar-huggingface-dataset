# HawkBearPig/Ergo-EXL3-3.25bpw

## Resumen

Ergo-EXL3-3.25bpw es una cuantización en formato EXL3 (exllamav3) del modelo Ergo de Amazon, un transformer de tipo Mixture of Experts (MoE) con 1,1 billones de parámetros totales y 256 expertos enrutados por capa. La ficha la publica el usuario HawkBearPig en Hugging Face y reduce los pesos BF16 originales (2,2 TB) a 458,6 GB, es decir, un promedio de 3,25 bits por peso.

El objetivo declarado es que el modelo quepa en cuatro máquinas con 128 GB de memoria unificada cada una, un presupuesto que la propia versión de 4 bits de Amazon (MXFP4, 626 GB) excede. Según las mediciones del autor, esta cuantización se mantiene más cerca del modelo BF16 que MXFP4 en sesiones de chat, sesiones con tool calls, código fuente y escritura técnica, y lo iguala en prosa literaria.

Es relevante ahora porque demuestra que es factible comprimir un MoE de escala de billón de parámetros por debajo de los 4 bits manteniendo la fidelidad, aunque con una advertencia importante: ningún runtime publicado carga aún este formato, por lo que el repositorio debe tratarse como un checkpoint para desarrolladores de runtimes más que como un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 64 capas, 256 expertos enrutados por capa |
| Parametros totales | 1,1 billones (1,1 T) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con codebook `mul1`; expertos enrutados a 2, 3 y 4 bits según capa; atención, experto compartido, FFN densa de la capa 0 y cabeza de salida a 6 bits; media de 3,25 bits por peso |
| Idiomas soportados | inglés (en) |
| Licencia | Amazon Ergo Open-Weights License (amazon-ergo-open-weight-license) |
| Formato de pesos | safetensors (65 ficheros, uno por capa) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 64 capas con 256 expertos enrutados por capa, donde el 98 % de los pesos reside en dichos expertos (dos matrices por experto). La cuantización emplea el cuantizador de exllamav3: retroalimentación de error LDLQ contra una matriz Hessiana de calibración, seguida de codificación trellis. Cada capa se calibra sobre la salida de las capas ya cuantizadas anteriores, y cada experto sobre los tokens que el router le asigna.

La receta asigna anchos de bits por capa de forma individualizada: gasta menos bits en las primeras capas (donde el modelo absorbe mejor el error) y más bits donde el error cuesta más, en la salida. La calibración usó 720 filas de 2.048 tokens que mezclan texto general, código y sesiones de chat en el formato propio de Ergo, incluyendo bloques de razonamiento y tool calls. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con bloques de pensamiento (reasoning blocks), según el formato de calibración empleado.
- Soporte de tool calling / function calling (las sesiones de calibración incluyen tool calls).
- Generación de código fuente.
- Escritura técnica (documentación, RFC).
- Prosa literaria y narrativa.
- Capacidades multilingües limitadas al inglés.
- No se dispone de información sobre visión, audio u otras modalidades.

## Casos de uso

- Desarrollo de runtimes de inferencia: el repositorio sirve como checkpoint de referencia para implementar el cargador del formato EXL3 en exllamav3 o en otros motores, ya que la model card describe explícitamente el layout que debe leer un loader.
- Evaluación de fidelidad de cuantización: investigadores pueden comparar la divergencia KL y la tasa de acuerdo frente a BF16 y MXFP4 sobre textos de retención para validar recetas de cuantización mixta.
- Despliegue en clústeres de memoria unificada: pensado para cuatro máquinas de 128 GB cada una, permite servir un MoE de billón de parámetros en hardware que no admite la versión MXFP4 de 626 GB.
- Asistentes de código en pipelines internos: dado su buen comportamiento en código fuente (KL de 0,0118 y 98,72 % de acuerdo), es adecuado para tareas de autocompletado y revisión una vez exista runtime.
- Atención al cliente y agentes conversacionales: las sesiones de chat muestran 97,72 % de acuerdo con BF16, lo que lo hace apto para diálogos multi-turno con tool calls.
- Generación de documentación técnica: la escritura técnica mantiene 98,88 % de acuerdo, útil para resúmenes y redacción de RFCs.
- Investigación sobre compresión de MoE: la tabla de error por profundidad y por anchura de bits sirve de base para estudiar cómo se propaga el error en modelos de este tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que no se ha ejecutado ningún benchmark de tarea sobre este pack y que ningún runtime ha generado texto con él. Las métricas disponibles miden acuerdo con BF16 sobre texto de retención:

| Texto | Tokens | KL este pack | KL MXFP4 | Acuerdo este pack | Acuerdo MXFP4 | Perplejidad BF16 | Este pack | MXFP4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Sesiones de chat | 103.416 | 0,0102 | 0,0140 | 97,72 % | 97,27 % | 2,253 | 2,258 | 2,252 |
| Sesiones con tool calls | 24.767 | 0,0975 | 0,1104 | 92,47 % | 91,78 % | 2,738 | 2,786 | 2,799 |
| Código fuente | 32.752 | 0,0118 | 0,0143 | 98,72 % | 98,62 % | 1,140 | 1,148 | 1,151 |
| Escritura técnica | 12.282 | 0,0107 | 0,0126 | 98,88 % | 98,63 % | 1,122 | 1,131 | 1,134 |
| Prosa literaria | 24.564 | 0,0053 | 0,0053 | 99,42 % | 99,37 % | 1,083 | 1,087 | 1,086 |
| Todas las anteriores | 197.781 | 0,0208 | 0,0250 | 97,51 % | 97,15 % | 1,803 | 1,813 | 1,812 |

Error relativo mediano del estado oculto frente a BF16 por profundidad:

| Tras capa | 7 | 15 | 23 | 31 | 39 | 47 | 55 | 63 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Este pack | 2,4 % | 4,9 % | 6,0 % | 6,5 % | 7,7 % | 5,7 % | 11,8 % | 15,7 % |
| MXFP4 | 3,1 % | 5,0 % | 7,1 % | 7,0 % | 8,7 % | 6,4 % | 12,6 % | 17,9 % |

## Requisitos de hardware

- Tamaño del repositorio: 458,6 GB en 65 ficheros safetensors.
- VRAM/memoria estimada para inferencia: el autor lo diseña para cuatro máquinas con 128 GB de memoria unificada cada una (512 GB agregados).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el requisito es memoria unificada de 128 GB por nodo.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el tamaño del checkpoint.
- Opciones de despliegue: exllamav3 es el runtime objetivo, pero el autor advierte que exllamav3 no soporta aún la arquitectura Ergo y que `transformers` no lee EXL3. No hay runtime que cargue este layout actualmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-EXL3-3.25bpw | 1,1 T (MoE) | EXL3, 3,25 bpw | 458,6 GB | Amazon Ergo Open-Weights | Checkpoint sin runtime |
| Ergo-bf16 (base) | 1,1 T (MoE) | BF16 | 2,2 TB | Amazon Ergo Open-Weights | Disponible |
| Ergo MXFP4 (Amazon) | 1,1 T (MoE) | MXFP4, 4 bits | 626 GB | Amazon Ergo Open-Weights | Disponible |
| Ergo-EXL3-3.23bpw | 1,1 T (MoE) | EXL3, 3,23 bpw | no disponible | Amazon Ergo Open-Weights | Checkpoint sin runtime |

## Limitaciones y advertencias

- Ningún runtime publicado carga este formato: exllamav3 no implementa la arquitectura Ergo y `transformers` no lee EXL3; es un checkpoint para desarrolladores de runtimes.
- No se ha ejecutado ningún benchmark de tarea ni generación de texto con este pack.
- Ergo amplifica pequeñas diferencias numéricas capa a capa, por lo que incluso una variante casi sin pérdida muestra divergencia medible frente a BF16.
- El modelo solo soporta inglés.
- La licencia Amazon Ergo Open-Weights License impone condiciones específicas; debe revisarse el fichero LICENSE.md antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- El tamaño de 458,6 GB exige infraestructura de memoria unificada distribuida; no es desplegable en hardware de consumo.
- La fidelidad en sesiones con tool calls es la más baja (92,47 % de acuerdo, KL 0,0975), por lo que conviene validar ese caso de uso antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.25bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Variante 3.23 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.23bpw
- Runtime exllamav3: https://github.com/turboderp-org/exllamav3
- Licencia: LICENSE.md (en el repositorio)
