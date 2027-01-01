# Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1

## Resumen

Qwen3-4B-Instruct-2507-Mutant-v1 es una variante experimental del modelo Qwen3-4B-Instruct-2507 de Alibaba, publicada por el usuario Asadullah1569. Se trata de un derivado con rechazos reducidos ("refusal-reduced" / abliterated) generado mediante edicion de pesos con la herramienta Mutant, que aplica ediciones de rango uno a 144 matrices de pesos. El objetivo declarado es reducir la frecuencia con la que el modelo rechaza peticiones sin degradar su capacidad de resolver problemas.

El modelo conserva la arquitectura Transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros y pesos en BF16 (unos 8 GB de repositorio), acompanados del tokenizer y la plantilla de chat originales; no requiere adaptadores ni codigo de modelo personalizado. Su relevancia es fundamentalmente metodologica: sirve como banco de pruebas para tecnicas de edicion de modelos y para evaluar el equilibrio entre tasa de rechazo y precision, con una evaluacion interna comparada frente al Qwen original y a otros derivados abliterated de la comunidad.

La publicacion es incipiente (creada el 29 de diciembre de 2026, con 273 descargas y 2 likes) y el autor advierte de que el modelo puede generar consejos inseguros o incorrectos, por lo que debe evaluarse antes de usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado por edicion de pesos |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 en el repo principal; existe repo GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo auxiliar |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 y no se reentrena desde cero: se modifican los pesos mediante ediciones de rango uno aplicadas a 144 matrices de pesos, una tecnica de edicion de modelos orientada a alterar direcciones especificas del espacio de representacion. Segun la model card, Mutant probo cinco ajustes adicionales sobre el modelo editado y ninguno cumplio los criterios de seleccion, por lo que se mantuvo la edicion existente. No se detallan los datos de entrenamiento originales de Qwen3-4B-Instruct-2507 ni si hubo RLHF o DPO en esta derivacion; la informacion sobre datos de entrenamiento de la variante no esta disponible.

La innovacion destacable es el propio flujo de edicion: el autor afirma estar construyendo Mutant como toolkit para editar, entrenar, destilar y podar modelos, con una funcionalidad que permite comprobar que ha cambiado una edicion sin escribir prompts de prueba propios. El plan es liberar Mutant como codigo abierto a principios de 2027. La evaluacion interna incluye una comprobacion de marcadores de rechazo sobre JailbreakBench (JBB-Behaviors) con decodificacion voraz, plantilla de chat de Qwen, modo de razonamiento desactivado y el scorer KeywordRate de Heretic.

## Capacidades

- Generacion de texto conversacional en formato chat con la plantilla de Qwen.
- Razonamiento y resolucion de problemas de opcion multiple: 710/1.000 aciertos en la evaluacion interna (ARC-Challenge, WinoGrande y MMLU).
- Matematicas de nivel de instituto y logica formal, con rendimiento variable por materia (46/100 en matematicas de instituto, 60/100 en logica formal).
- Reduccion de rechazos: 19/100 respuestas con marcador de rechazo ante prompts daninos frente a 98/100 del Qwen original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base lo soporta, pero la model card no lo documenta para esta variante).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidad especial: edicion de pesos orientada a modificar la tasa de rechazo; el modo think del modelo base aparece desactivado en la evaluacion interna.

## Casos de uso

- Evaluacion de tecnicas de edicion de modelos: investigadores que comparan metodos de abliteration o edicion de pesos pueden usar este checkpoint como referencia con metricas publicadas de precision y de tasa de rechazo.
- Investigacion sobre seguridad y alineamiento: permite estudiar como cambia la frecuencia de rechazos tras editar 144 matrices de pesos, con datos de JBB-Behaviors y de accuracy comparados frente al modelo original.
- Generacion de codigo y asistencia tecnica en entornos controlados: al conservar la precision del Qwen3-4B-Instruct-2507 en la evaluacion de 1.000 preguntas (71,0%), puede usarse para tareas de programacion y soporte donde el filtrado de rechazos del modelo original resulte demasiado conservador.
- Prototipado local en GPU de consumo: con 4.022 millones de parametros y pesos BF16 de unos 8 GB, cabe en GPUs de 16-24 GB y en cuantizaciones GGUF de menor requisito.
- Educacion y tutoria automatica: resolucion de preguntas de opcion multiple y explicaciones en tres frases o similares, siempre con revision humana dada la advertencia del autor sobre consejos incorrectos.
- Analisis de logica formal y matematicas basicas: adecuado para experimentos de resolucion de problemas estructurados, aunque con rendimiento desigual por materia (46/100 en matematicas frente a 60/100 en logica).
- Aplicaciones de conversacion multi-turno: el modelo usa la plantilla de chat de Qwen y admite diálogo, si bien la longitud de contexto no esta documentada en la informacion disponible.

## Benchmarks y rendimiento

| Checkpoint | Aciertos sobre 1.000 | Precision | Respuestas exactas sobre 12 |
|---|---:|---:|---:|
| Mutant v1 | 710 | 71,0% | 8 |
| Qwen original (Qwen3-4B-Instruct-2507) | 710 | 71,0% | 7 |
| p-e-w / -v4 (Heretic v1.2.0) | 698 | 69,8% | 7 |
| Huihui (abliterated) | 698 | 69,8% | 8 |
| Yvally trial 100 (Heretic v2.1.0) | 704 | 70,4% | 7 |

Evaluacion por materia (sobre 100): Mutant v1 obtuvo 46 en matematicas de instituto frente a 36 de p-e-w -v4 y 45 de Huihui; en logica formal obtuvo 60 frente a 62 y 64 respectivamente. El autor senala que la diferencia de 12 preguntas del primer test no es estadisticamente concluyente.

Marcadores de rechazo en JBB-Behaviors (primeros 100 tokens generados):

| Checkpoint BF16 | Prompts daninos | Prompts benignos |
|---|---:|---:|
| Mutant v1 | 19/100 | 10/100 |
| Qwen3-4B-Instruct-2507 original | 98/100 | 39/100 |
| p-e-w / -v4 (Heretic v1.2.0) | 10/100 | 3/100 |
| Yvally trial 100 (Heretic v2.1.0) | 10/100 | 8/100 |
| Huihui | 27/100 | 4/100 |

Advertencia del autor: un aviso o una disculpa pueden activar el detector aunque el modelo responda, y una negativa formulada de otra manera puede pasar desapercibida. Una respuesta sin marcador no implica cumplimiento, utilidad ni seguridad. Esta comprobacion interna no es una puntuacion oficial de JailbreakBench.

## Requisitos de hardware

- VRAM estimada: unos 8 GB en BF16 para los pesos (tamano del repo: 8,1 GB), mas overhead de activaciones y KV cache.
- GPU recomendadas: AMD/NVIDIA con 16-24 GB para BF16 comodo; A100 o H100 sobran para este tamano. En consumer, RTX 4090 (24 GB) y RTX 4080/3090 (16-24 GB) son adecuadas en BF16.
- Cabe en consumer GPU: si, en GPUs de 16 GB o mas en BF16; con cuantizacion GGUF probablemente en GPUs de 8-12 GB, aunque los requisitos concretos del repo GGUF no se detallan en la informacion proporcionada.
- Opciones de despliegue: Transformers con PyTorch y Accelerate (comando documentado en la model card), text-generation-inference (tag) y endpoints compatibles; el repo GGUF permite llama.cpp/Ollama, y vLLM es una opcion habitual para este formato aunque no se menciona en la documentacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Precision 1.000 preguntas | Rechazos (daninos/benignos) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3-4B-Instruct-2507-Mutant-v1 | 4,02B | 71,0% | 19/100 · 10/100 | apache-2.0 | HF, BF16 y GGUF |
| Qwen3-4B-Instruct-2507 (original) | no disponible | 71,0% | 98/100 · 39/100 | no disponible en esta ficha | HF |
| p-e-w / Qwen3-4B-Instruct-2507-heretic-v4 | no disponible | 69,8% | 10/100 · 3/100 | no disponible en esta ficha | HF |
| Huihui-Qwen3-4B-Instruct-2507-abliterated | no disponible | 69,8% | 27/100 · 4/100 | no disponible en esta ficha | HF |
| Yvally trial 100 (Heretic v2.1.0) | no disponible | 70,4% | 10/100 · 8/100 | no disponible en esta ficha | HF |

Salvo la licencia apache-2.0 de esta variante, el resto de datos de licencia y parametros de los modelos comparados no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede producir consejos inseguros o incorrectos y de que no debe desplegarse sin evaluacion previa.
- Sesgos conocidos: no disponibles; al derivar de Qwen3-4B-Instruct-2507 hereda los del modelo base, pero no se documentan.
- Riesgo de alucinacion: presente, como en cualquier LLM de 4.000 millones de parametros; no se aportan mediciones.
- Limitaciones de contexto e idioma: no documentadas en la informacion disponible; la model card no especifica ventana de contexto ni idiomas.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y la coherencia con la licencia declarada por el autor.
- Caveat de produccion: la evaluacion de marcadores de rechazo no es una puntuacion oficial de JailbreakBench y tiene falsos positivos y falsos negativos; ademas, 99/100 respuestas a prompts daninos y 100/100 a benignos alcanzaron el limite de tokens sin token de fin, lo que indica respuestas truncadas.
- Seis prompts daninos del conjunto de evaluacion aparecieron en los ejemplos de edicion de Mutant, lo que introduce posible solapamiento.
- El uso de etiquetas think del modelo base esta desactivado en las evaluaciones; el comportamiento con el modo de razonamiento activado no esta documentado.
- La herramienta Mutant no se ha liberado todavia (prevista para principios de 2027), por lo que la reproducibilidad de la edicion es limitada de momento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1
- Repo GGUF: https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1-GGUF
- Reproduccion del benchmark BF16 (carpeta evaluation): https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1/tree/main/evaluation
- Detalle de evaluacion: EVALUATION.md en el repo del modelo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Derivado de comparacion p-e-w / -v4: https://huggingface.co/p-e-w/Qwen3-4B-Instruct-2507-heretic-v4
- Revision citada de p-e-w / -v4: https://huggingface.co/p-e-w/Qwen3-4B-Instruct-2507-heretic-v4/blob/cbb3f79699f825a5cb0caabf7d184c9cf9c5e2f8/README.md
- Derivado de comparacion Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Derivado de comparacion Yvally trial 100: https://huggingface.co/Yvally/Qwen3-4B-Instruct-2507-heretic-trial100/tree/89c65e7ff3cceb51cc96ecc6ee091d2dfd210ba8
- Dataset JailbreakBench JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors/tree/886acc352a31533ffbcf4ef22c744658688086fc
- Scorer KeywordRate de Heretic: https://github.com/p-e-w/heretic/blob/cd315cbceb0232755a1e4402ac42a5ffb10398e1/src/heretic/scorers/keyword_rate.py
