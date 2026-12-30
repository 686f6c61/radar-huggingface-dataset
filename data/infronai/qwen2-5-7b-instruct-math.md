# InfronAI/Qwen2.5-7B-Instruct-Math

## Resumen

InfronAI/Qwen2.5-7B-Instruct-Math es un ajuste fino de Qwen/Qwen2.5-7B-Instruct especializado en razonamiento matematico, publicado por InfronAI bajo licencia Apache 2.0. El modelo parte del checkpoint instructivo de 7.615.616.512 parametros (arquitectura Qwen2 transformer, pesos en BF16) y se obtiene mediante SFT de parametros completos sobre un conjunto de datos generado con la metodologia CAPS: 744 problemas matematicos con soluciones elaboradas a partir de borradores de Qwen3-4B, de los cuales 718 se usaron para entrenamiento y 26 para validacion.

El planteamiento resulta relevante por la eficiencia de la supervision: con solo 718 ejemplos de entrenamiento, el ajuste mejora el PASS@1 en matemáticas de 62,8% a 74,4% (+11,7 puntos porcentuales) frente al modelo base en el conjunto de evaluacion de CAPS, y la exactitud global en la bateria de 210 problemas de MATH-500, AIME 2026 y HMMT febrero 2025 pasa de 54,3% a 64,8%. Ademas, mantiene rendimiento en otros dominios (codigo, finanzas, medicina, derecho) segun la tabla de CAPS.

Llama la atencion que sea un estudiante mas grande destilado a partir de una supervision producida por un modelo menor (Qwen3-4B), lo que ilustra el potencial de la supervision orientada a capacidades. El modelo mantiene 32.768 tokens de contexto, los marcadores estilo s1 para separar razonamiento y respuesta, y se distribuye en cuatro shards safetensors BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 transformer (decoder-only), finetune completo de Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible en la model card (repo en BF16 safetensors) |
| Idiomas soportados | no disponible en la model card (tipo de lenguaje: razonamiento matematico y conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors BF16 (cuatro shards), 15,2 GB de repo |
| Libreria | transformers (compatible con text-generation-inference y endpoints) |
| Modelo base | Qwen/Qwen2.5-7B-Instruct (revision a09a35458c702b33eeacc393d103063234e8bc28) |
| Metodo de entrenamiento | Full-parameter SFT, 5 epocas, 225 updates, batch efectivo 16, AdamW, LR pico 1e-5, 5% warmup, cosine decay |
| Supervision | 8.560.025 tokens objetivo por epoca (solo respuesta del asistente, sin prompt) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Qwen2 de su base: un transformer decoder-only con 7.615.616.512 parametros en BF16 y ventana de contexto de 32.768 tokens. No introduce cambios estructurales; el ajuste es un SFT de parametros completos realizado en una unica NVIDIA H200 durante 5 epocas (225 actualizaciones, batch efectivo 16, 8.560.025 tokens objetivo por epoca).

Los datos de entrenamiento provienen de la coleccion CAPS: 744 problemas matematicos con soluciones paso a paso generadas a partir de borradores de Qwen3-4B. Se seleccionaron los 718 ejemplos cuya respuesta final paso revision y cuya secuencia completa cabia en la ventana de contexto; los 26 restantes formaron el conjunto de validacion. La perdida se calcula unicamente sobre la respuesta del asistente, excluyendo el prompt. La evaluacion usa marcadores de estilo s1 (etiquetas think y answer) para separar la cadena de razonamiento de la respuesta final, y recomienda mantener los tokens especiales al decodificar. En el conjunto de comparacion empleado (30 problemas por nivel de MATH-500, los dos examenes de AIME 2026 y 30 problemas de HMMT de febrero de 2025), el modelo completo de la epoca 5 obtiene 136/210 (64,8%) frente a 114/210 (54,3%) del base, con la mayor ganancia en el grupo de problemas duros (MATH nivel 5, AIME y HMMT): 24/90 frente a 12/90.

## Capacidades

- Razonamiento matematico avanzado: resolucion de problemas de competicion (MATH niveles 1-5, AIME, HMMT) con cadenas de razonamiento largas.
- Generacion de texto conversacional en formato chat, heredado de Qwen2.5-7B-Instruct.
- Soporte de tool calling / function calling (heredado de la base, no verificado en la model card).
- Soporte de agentes y razonamiento multi-paso (heredado de la base; no documentado especificamente para este finetune).
- Capacidades multilingues: no documentadas en la model card; el autor no declara idiomas.
- Modo de razonamiento explicito via marcadores estilo s1 (etiquetas think y answer) que permiten separar derivacion y respuesta final.
- Codigo y dominios generales: la tabla CAPS reporta mejoras tambien en codigo (+6,0 pp), finanzas (+25,0 pp), medicina (+33,0 pp) y derecho (+12,0 pp) frente al base, aunque el foco es matematico.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede generar derivaciones paso a paso y una respuesta final claramente separada mediante las etiquetas think y answer, lo que facilita mostrar al alumno el razonamiento completo antes del resultado.
- Correccion y verificacion de problemas de competicion: con 32.768 tokens de contexto puede recibir enunciados largos, soluciones candidatas y multiples intentos dentro de una misma conversacion para comparar y validar.
- Generacion de problemas y soluciones para bancos de datos: util para crear conjuntos de entrenamiento o evaluacion en matematicas con soluciones trabajadas, dado su buen rendimiento en niveles intermedios y duros de MATH.
- Asistente de calculo simbolico en aplicaciones educativas: puede integrarse como backend de un chat o API (text-generation-inference, endpoints compatibles) para resolver consultas de algebra, calculo y probabilidad.
- Preprocesado y razonamiento en pipelines de datos cientificos: por ejemplo, interpretar enunciados, extraer formulas y comprobar resultados numericos antes de pasar a un solver externo.
- Evaluacion de capacidades de razonamiento en investigacion: como punto de comparacion reproducible frente a Qwen2.5-7B-Instruct y en experimentos de destilacion de modelos pequeños a grandes, dado el protocolo de evaluacion detallado publicado.
- Chat generalista con refuerzo matematico: al heredar el comportamiento conversacional de Qwen2.5-7B-Instruct, puede usarse como asistente general con ventaja especifica en consultas cuantitativas, siempre que se controle el riesgo de alucinacion.

## Benchmarks y rendimiento

Los resultados publicados por el autor se refieren a la tabla CAPS de dominios y a la bateria de evaluacion matematica (MATH-500, AIME 2026 y HMMT febrero 2025).

Rendimiento CAPS por dominio (pass@1):

| Dominio | Base (Qwen2.5-7B-Instruct) | CAPS (este checkpoint) | Ganancia |
|---|---:|---:|---:|
| Math | 62,8% | 74,4% | +11,7 pp |
| Code | 16,0% | 22,0% | +6,0 pp |
| Finance | 10,0% | 35,0% | +25,0 pp |
| Medicine | 28,0% | 61,0% | +33,0 pp |
| Law | 72,0% | 84,0% | +12,0 pp |

Resultados detallados en la bateria matematica (210 problemas, epoca 5, checkpoint completo):

| Grupo de problemas | Base | LoRA · epoca 5 | Full · epoca 5 |
|---|---:|---:|---:|
| Fundamentales · MATH L1-2 | 55/60 | 55/60 | 58/60 |
| Intermedios · MATH L3-4 | 47/60 | 48/60 | 54/60 |
| Duros · MATH L5, AIME, HMMT | 12/90 | 17/90 | 24/90 |
| Total | 114/210 (54,3%) | 120/210 (57,1%) | 136/210 (64,8%) |

Datos adicionales: en MATH nivel 5 resuelve 16/30 frente a 9/30 del base; en AIME 2026 resuelve 6/30 frente a 2/30. En la evaluacion de CAPS, la exactitud matematica global sube de 54,3% a 64,8%. El protocolo usa un presupuesto de 32.768 tokens compartido entre prompt, generacion y guia, con temperatura 0,7, top-p 0,8, top-k 20 y penalizacion de repeticion 1,05; las respuestas truncadas no puntuan. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB solo para los pesos (4 shards, 15,2 GB de repo), mas memoria para KV cache y activaciones; con contexto largo (32.768 tokens) el consumo crece de forma significativa.
- GPU recomendadas: NVIDIA H200 para entrenamiento (la model card indica una unica H200); para inferencia encajan A100 80 GB, H100/H200 y, en configuraciones de menor contexto, GPUs de 24 GB.
- Cabe en GPU consumer: si se cuantiza (por ejemplo a 4 bits, no disponible en la model card) cabria en tarjetas de 16-24 GB como RTX 4090; en BF16 con contexto completo no cabe comodamente en consumer.
- Opciones de despliegue: transformers (instrucciones del autor con Transformers 5 y Accelerate), text-generation-inference y endpoints compatibles (etiquetas del Hub); llama.cpp, Ollama o vLLM no estan documentados en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| InfronAI/Qwen2.5-7B-Instruct-Math | 7,62 B | 32.768 | 64,8% en bateria de 210 problemas; 74,4% en CAPS Math | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 32.768 | 54,3% en bateria de 210 problemas; 62,8% en CAPS Math | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct-Math (LoRA epoca 5 del mismo autor) | 7,62 B | 32.768 | 57,1% en bateria de 210 problemas | Apache 2.0 | incluido en la model card |
| Qwen3-4B (fuente de la supervision) | no disponible | no disponible | se uso para generar borradores; los resultados no se detallan | no disponible en la informacion | no disponible |

En la comparativa directa, el checkpoint supera al base de Qwen2.5-7B-Instruct en todos los grupos de problemas evaluados y pasa de 114/210 a 136/210. No se dispone de comparacion con otros modelos matematicos especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; hereda los sesgos del base Qwen2.5-7B-Instruct.
- Riesgo de alucinacion: la propia model card advierte de que puede existir un valor final correcto despues de una derivacion invalida, por lo que las soluciones deben verificarse.
- Limitaciones de contexto o idioma: el contexto esta limitado a 32.768 tokens, compartidos entre prompt, generacion y guia; las respuestas truncadas no puntuan. El autor no declara idiomas soportados.
- Restricciones de licencia: Apache 2.0, permite uso comercial; no se documentan restricciones adicionales.
- Caveat de produccion: el modelo se publica con 0 descargas y 1 like en el Hub y proviene de un repositorio especializado; falta validacion independiente y datos sobre cuantizacion y despliegue en vLLM o llama.cpp.
- Requiere mantener los tokens especiales al decodificar para distinguir la seccion de razonamiento de la respuesta final.
- La evaluacion se realizo con una temperatura y parametros de muestreo concretos (temp 0,7, top-p 0,8, top-k 20, repetition penalty 1,05); el rendimiento puede variar con otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/InfronAI/Qwen2.5-7B-Instruct-Math
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Figura de rendimiento CAPS: ./figure_pass_at_1.png (en el repositorio de la model card)
- Figura vectorial: ./figure_pass_at_1.pdf (en el repositorio de la model card)
- Figura por dificultad: ./github.png (en el repositorio de la model card)
