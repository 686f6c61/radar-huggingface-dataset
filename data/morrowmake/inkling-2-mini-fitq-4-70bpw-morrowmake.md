# Morrowmake/Inkling-2-Mini-FITQ-4.70bpw-Morrowmake

## Resumen

Inkling-2-Mini-FITQ-4.70bpw-Morrowmake es una cuantizacion de precision mixta del modelo thinkingmachines/Inkling-2-Mini, un MoE con vision de 26.4B parametros con arquitectura de capas recurrentes (looped). La publica Morrowmake bajo licencia Apache 2.0 y emplea el formato propietario FITQ (trellis de precision mixta de 2 a 6 bits por peso), que decodifica directamente a INT8 para ejecucion nativa en tensor cores sin tablas de busqueda.

El checkpoint ocupa 15.903 GB en un unico fichero `.fitq` con 10.399 tensores, lo que supone una reduccion de aproximadamente el 21% respecto al modelo original (20.19 GB) y esta dimensionado para GPUs de 64 GB como la CMP 170HX. La cuantizacion asigna anchos de bits por experto enrutado (3-6 bpw) segun la sensibilidad medida, mantiene atencion a 6-8 bpw y conserva en 8 bits el `lm_head`, los embeddings y los pesos 2D del codificador visual.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion poco habitual (asignacion por experto con calibracion Hessiana secuencial) y, por otro, aporta benchmarks de fidelidad y de ejecucion real frente al modelo original y frente a otra cuantizacion (TFQ3), con perdidas de calidad medibles y acotadas. Incluye un drafter DFlash2 separado para decodificacion especulativa, aunque omite los pesos MTP integrados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (24 capas fisicas, capas 6-17 aplicadas 3 veces = 48 aplicaciones), 20 capas de atencion sliding-window + 4 globales, codificador visual de 23 capas |
| Parametros totales | 26.4B (modelo base) |
| Parametros activos | 128 expertos enrutados por capa, top-8 activos |
| Longitud de contexto | no disponible (el benchmark GPQA se evalua a 64K) |
| Tipos de cuantizacion | FITQ precision mixta: expertos enrutados 3-6 bpw, atencion 6-8 bpw, `lm_head` 8 bpw (`plain8`), embeddings y pesos 2D de vision 8 bits (`int8row`), normas/routers/controladores/residuales exactos en fp16/bf16/fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (fichero unico, 15.903 GB, 10.399 tensores); decodificador de referencia C99 en github.com/Morrowmake/fitq |

## Arquitectura y entrenamiento

El modelo base es un MoE con atencion hibrida: 24 capas fisicas en las que el bloque de capas 6-17 se reaplica tres veces (48 aplicaciones efectivas), combinando 20 capas de atencion de ventana deslizante con 4 capas de atencion global. Cada capa contiene 128 expertos enrutados con activacion top-8. Incorpora un codificador visual de 23 capas para entrada image-text-to-text y pesos MTP (multi-token prediction) integrados, que esta cuantizacion omite deliberadamente para delegar la decodificacion especulativa en un drafter DFlash2 independiente.

El proceso de cuantizacion no incluye fine-tuning: solo se ajustan escalas y anchos de bits. La asignacion de precision se hace por experto (3-6 bpw) a partir de la sensibilidad medida de cada uno bajo un presupuesto de tamano de fichero, en lugar de un ancho uniforme por capa. La calibracion usa Hessianas por capa recogidas secuencialmente sobre un corpus con respuestas del propio modelo en codigo, matematicas, chat, uso de herramientas y razonamiento, sin solapamiento con los conjuntos de evaluacion. El decodificador FITQ convierte directamente a INT8, lo que evita tablas de busqueda y permite ejecucion en tensor cores INT8.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat heredada del modelo base.
- Razonamiento con niveles de esfuerzo configurables (de `off` a `high`, segun el desglose de benchmarks).
- Generacion de codigo: evaluado en MBPP+ con 75.75% Pass@1.
- Uso de herramientas y function calling: evaluado en BFCL v3 con 78.05% Live AST.
- Razonamiento cientifico de nivel experto: evaluado en GPQA Diamond a contexto de 64K.
- Capacidades de agentes y razonamiento multi-paso (categoria "agentic / tool use" en la evaluacion de fidelidad).
- Vision image-text-to-text mediante codificador visual de 23 capas, con pesos 2D cuantizados a 8 bits y normas 1D exactas.
- Decodificacion especulativa mediante drafter DFlash2 externo (500.4 MB, 6.00 bpw).
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene 75.75% Pass@1 en MBPP+, ligeramente por encima del original (75.21%), por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE sin degradacion medible en esta tarea.
- Agentes con tool calling: con 78.05% en BFCL v3 y fidelidad top-1 del 97.06% en la categoria agentic/tool use, es adecuado para orquestacion de funciones, consultas a APIs y flujos multi-paso.
- Razonamiento cientifico y analisis tecnico: GPQA Diamond a 64K con 84.34% avg@4 permite usarlo en tareas de dominio experto que requieren contexto largo y esfuerzo de razonamiento alto.
- Asistencia conversacional multi-turno: la fidelidad top-1 del 96.59% en chat y la preservacion de la plantilla de chat original permiten desplegarlo en atencion al cliente o asistentes internos con degradacion acotada.
- Analisis de documentos e imagenes: el pipeline image-text-to-text con codificador visual de 23 capas habilita extraccion de informacion de capturas, diagramas o documentos escaneados combinados con texto.
- Despliegue en GPU de 64 GB: al ocupar 15.90 GB, cabe holgadamente en una CMP 170HX o en GPUs profesionales de 48-80 GB, dejando espacio para cache KV en contextos largos (evaluado a 64K).
- Servicio de inferencia de bajo coste con decodificacion especulativa: emparejado con el drafter DFlash2 (500 MB) reduce la latencia por token manteniendo la calidad del checkpoint cuantizado.
- Investigacion en cuantizacion: el formato FITQ y su decodificador C99 de referencia permiten reproducir y comparar estrategias de asignacion de bits por experto.

## Benchmarks y rendimiento

| Metrica | Original (20.19 GB) | TFQ3 (16.76 GB) | FITQ 4.70 bpw (15.90 GB) |
|---|---:|---:|---:|
| MBPP+ (730 items, Pass@1) | 75.21% | 74.66% | 75.75% |
| BFCL v3 (1.695 items, Live AST) | 77.99% | 77.40% | 78.05% |
| GPQA Diamond 64K (avg@4 / pass@4) | 86.49% / 92.42% | 84.72% / 90.40% | 84.34% / 90.40% |
| KL en respuestas propias (6 dominios, 1.35M tok) | 0.0000 | 0.006810 | 0.004978 |
| Top-1 en respuestas propias | 100.0% | 97.10% | 97.56% |
| Flips de alta confianza propios (p >= 0.90) | 0 | no disponible | 0.00096% (7 / 727.217) |
| KL externo (240 docs, 1.03M tok) | 0.0000 | 0.004937 | 0.004213 |
| Top-1 externo | 100.0% | 98.20% | 98.40% |
| Flips de alta confianza externos (p >= 0.90) | 0 | 25 / 716.348 (0.0035%) | 27 / 716.348 (0.0038%) |
| KL de cola externa (p99.9) | 0.0000 | 0.2060 | 0.1825 |
| Victorias por documento vs TFQ3 | no disponible | 23 / 240 | 217 / 240 (90.4%) |

Desglose por dominio de la fidelidad en respuestas propias (1.35M tokens):

| Dominio | Tokens | KL TFQ3 | KL FITQ 4.70 | Delta KL | Top-1 FITQ / TFQ3 |
|---|---:|---:|---:|---:|---:|
| Matematicas | 200.769 | 0.003727 | 0.002288 | -38.61% | 98.69% / 98.30% |
| Chat | 156.308 | 0.008819 | 0.006104 | -30.78% | 96.59% / 95.80% |
| Agentic / tool use | 102.991 | 0.009464 | 0.006884 | -27.26% | 97.06% / 96.54% |
| Mixto | 284.453 | 0.006821 | 0.005065 | -25.75% | 97.52% / 97.06% |
| Esfuerzo de razonamiento (off-high) | 187.135 | 0.008802 | 0.006571 | -25.35% | 97.18% / 96.66% |
| Codigo | 422.568 | 0.005995 | 0.004613 | -23.05% | 97.68% / 97.36% |
| Total | 1.354.224 | 0.006810 | 0.004978 | -26.89% | 97.56% / 97.10% |

La diferencia de -0.38 pp en GPQA Diamond frente a TFQ3 queda dentro del intervalo de confianza del 95% [-2.15, +1.26] segun el autor. El desglose del corpus externo por categoria esta truncado en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 15.90 GB de pesos (14.811 GiB); anadir cache KV para contexto largo (evaluado a 64K).
- GPU objetivo declarada: CMP 170HX de 64 GB para esta variante de 4.70 bpw.
- Variante alternativa de 2.89 bpw (10.10 GB) pensada para GPUs de 24 GB como la RTX 3090.
- GPU recomendadas: CMP 170HX (64 GB), A100 40/80 GB, H100, y en general GPUs con soporte de tensor cores INT8; en consumer, RTX 3090/4090 solo con la variante de 2.89 bpw o cuantizaciones adicionales.
- Opciones de despliegue: el formato `.fitq` requiere el decodificador de referencia C99 de github.com/Morrowmake/fitq; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor recomienda el drafter DFlash2 (500.4 MB) para decodificacion especulativa, que reduce la latencia por token sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (original) | 26.4B MoE | no disponible (evaluado a 64K) | safetensors, 20.19 GB | Apache 2.0 | Referencia de calidad; incluye pesos MTP integrados |
| Inkling-2-Mini-FITQ-4.70bpw (este) | 26.4B MoE | no disponible (evaluado a 64K) | `.fitq`, 15.90 GB | Apache 2.0 | Mejor KL y top-1 que TFQ3; sin MTP integrado |
| Inkling-2-Mini-FITQ-2.89bpw | 26.4B MoE | no disponible | `.fitq`, 10.10 GB | Apache 2.0 | Mitad del tamano original; orientado a 24 GB |
| TFQ3 (referencia de cuantizacion) | 26.4B MoE | no disponible | 16.76 GB | no disponible | Peor KL (0.006810 vs 0.004978) y top-1 (97.10% vs 97.56%) |

No se dispone de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL de 0.004978 en respuestas propias y 0.004213 en corpus externo, con top-1 del 97.56% y 98.40% respectivamente; no es identico al modelo original.
- Se producen flips de alta confianza (p >= 0.90): 7 de 727.217 tokens en respuestas propias y 27 de 716.348 en corpus externo, es decir, casos en los que el modelo cuantizado cambia una prediccion que el original daba con alta seguridad.
- GPQA Diamond baja de 86.49% a 84.34% en avg@4 y de 92.42% a 90.40% en pass@4 respecto al original, aunque la diferencia frente a TFQ3 no es significativa.
- Los pesos MTP integrados se omiten; sin el drafter DFlash2 externo no hay decodificacion especulativa.
- El formato `.fitq` es propietario y requiere el decodificador C99 de referencia; no hay soporte documentado en frameworks de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita su integracion en produccion.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Longitud de contexto maxima no declarada; los benchmarks usan 64K pero no se confirma el limite oficial.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini y de los datos de calibracion.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en la cola de la distribucion (KL p99.9 de 0.1825 en corpus externo).
- El corpus de calibracion incluye respuestas generadas por el propio modelo, lo que puede introducir sesgo hacia ese estilo de respuesta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Morrowmake/Inkling-2-Mini-FITQ-4.70bpw-Morrowmake
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante 2.89 bpw (10.10 GB): https://huggingface.co/Morrowmake/Inkling-2-Mini-FITQ-2.89bpw-Morrowmake
- Drafter DFlash2 (6.00 bpw, 500.4 MB): https://huggingface.co/Morrowmake/Inkling-2-Mini-DFlash2-FITQ-6.00bpw-Morrowmake
- Especificacion del formato FITQ y decodificador C99: https://github.com/Morrowmake/fitq
