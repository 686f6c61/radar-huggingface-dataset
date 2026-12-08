# KTTRCDL/HiLoRD_GSM8K_step_000900

## Resumen

HiLoRD_GSM8K_step_000900 es un adaptador LoRA publicado por KTTRCDL para el modelo base GSAI-ML/LLaDA-8B-Instruct, un modelo de lenguaje de difusion enmascarada (masked diffusion language model, MDLM) de 8.000 millones de parametros. El adaptador implementa la tecnica HiLo-RD (High-to-Low Budget Representation Distillation), un metodo de auto-destilacion entre presupuestos de generacion que busca mejorar el rendimiento de los MDLM cuando el numero de tokens de decodificacion es limitado.

El problema que aborda es el que los autores denominan "budget-induced premature commitment": en los modelos de difusion enmascarada, el modelo decide simultaneamente que tokens generar y en que posiciones fijarlos. Con una ventana de generacion corta, el modelo puede fijar fragmentos de respuesta cerca del limite de la ventana antes de haber resuelto los pasos intermedios, lo que redirige el razonamiento posterior hacia trayectorias incorrectas. HiLo-RD empareja estados de un profesor de ventana grande con vistas recortadas de ventana pequena y alinea sus representaciones ocultas en las posiciones comprometidas, sin necesidad de un profesor externo.

Este checkpoint concreto corresponde al paso 900 de entrenamiento sobre el conjunto GSM8K y alcanza un 78,24 % de exactitud (1032/1319) en el split de test de GSM8K con prompts de cuatro ejemplos, presupuesto de 512 tokens y parada temprana sobre GPUs A100. Es relevante para investigadores que trabajen en decodificacion no autorregresiva, eficiencia en generacion y post-entrenamiento de modelos de difusion para texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LLaDA-8B-Instruct (transformer de difusion enmascarada) |
| Parametros totales | No disponible para el adaptador (modelo base: 8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (presupuesto de generacion evaluado: 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache-2.0 (adaptador); el modelo base y el dataset conservan sus terminos |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaDA-8B-Instruct, un transformer de difusion enmascarada que genera texto mediante un proceso de denoising iterativo en lugar de decodificacion autorregresiva token a token. A diferencia de los modelos autorregresivos, un MDLM elige tanto el contenido como el orden de compromiso de los tokens, lo que introduce el fenomeno de compromiso prematuro cuando el presupuesto de generacion es reducido.

HiLo-RD entrena el adaptador mediante auto-destilacion entre presupuestos: se generan estados de un profesor con ventana grande (por ejemplo, 1024 tokens) y se comparan con vistas recortadas de ventana pequena (por ejemplo, 512 tokens), alineando las representaciones ocultas en las posiciones ya comprometidas. Esta supervision guia tanto la prediccion de tokens como el orden de compromiso sin requerir un modelo profesor externo. El entrenamiento se realiza sobre el dataset openai/gsm8k y el checkpoint liberado corresponde al paso 900. Los autores reportan que las ganancias se extienden a generacion de codigo sin entrenamiento especifico en ese dominio.

## Capacidades

- Generacion de texto mediante decodificacion por difusion enmascarada (no autorregresiva).
- Razonamiento matematico de varios pasos, entrenado especificamente sobre GSM8K.
- Generacion de codigo: la model card indica que las mejoras del metodo se transfieren a este dominio sin entrenamiento especifico.
- Reduccion de la longitud de respuesta: en GSM8K la exactitud sube 9,4 puntos porcentuales mientras la longitud media legible cae aproximadamente un 25 %.
- Mejora de la exactitud en regimen de presupuesto bajo (ventana de generacion corta).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible mas alla del razonamiento matematico evaluado.
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion en decodificacion por difusion: el adaptador sirve como referencia reproducible para estudiar el efecto del presupuesto de generacion en MDLM, con codigo de evaluacion publicado en el repositorio GitHub del proyecto.
- Evaluacion comparativa de post-entrenamiento: permite contrastar tecnicas de destilacion entre ventanas frente a otros metodos de post-entrenamiento sobre LLaDA-8B-Instruct usando el split de test de GSM8K (1319 registros).
- Razonamiento matematico con latencia controlada: al reducir la longitud de respuesta un 25 % manteniendo o mejorando la exactitud, es adecuado para escenarios donde el coste por token generado importa, como pipelines de verificacion matematica por lotes.
- Generacion de codigo en entornos con presupuesto limitado: la transferencia de mejoras al dominio de codigo sin entrenamiento especifico lo hace util para prototipos de generacion de codigo con ventanas cortas.
- Experimentos de eficiencia en inferencia: util para medir el impacto de recortar la ventana de generacion de 1024 a 512 tokens en calidad y tiempo de respuesta sobre hardware A100.
- Base para nuevos adaptadores: al ser un adaptador PEFT de 0,1 GB sobre un modelo base publico, se puede combinar o comparar con otros adaptadores LoRA en flujos de investigacion sobre MDLM.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| GSM8K (test, 1319 registros) | 4-shot, presupuesto 512 tokens, parada temprana, A100 | 78,24 % (1032/1319) |
| GSM8K (mejora reportada en paper) | Presupuesto bajo | +9,4 puntos porcentuales de exactitud; longitud media legible -25 % aproximadamente |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, etc.) ni comparaciones numericas con modelos alternativos. Los resultados del paper usan hardware y ajustes de entrenamiento/evaluacion distintos a los del checkpoint liberado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base LLaDA-8B-Instruct requiere en torno a 16 GB en precision de 16 bits, aunque esta cifra no se confirma en la informacion proporcionada.
- GPUs recomendadas: la evaluacion oficial se ejecuta sobre NVIDIA A100; el script de evaluacion admite multiples GPUs mediante el parametro `--gpus` (el ejemplo usa 4).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Entorno: Linux, Python >= 3.10 y GPUs NVIDIA con soporte CUDA.
- Opciones de despliegue: el proyecto proporciona su propio codigo de evaluacion (`python -m hilo_rd.evaluate`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota: el modelo base incluye codigo personalizado que se carga con `trust_remote_code=True`; conviene revisar ese codigo y sus terminos antes de cargarlo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos numericos de modelos comparables (por ejemplo, otros adaptadores sobre LLaDA-8B-Instruct u otros MDLM de tamano similar) que permitan una comparacion rigurosa de parametros, contexto, rendimiento y licencia. La unica referencia cuantitativa es el resultado propio en GSM8K (78,24 %). Comparativa: no disponible.

## Limitaciones y advertencias

- El adaptador esta entrenado sobre GSM8K; su especializacion en matematicas de nivel escolar puede limitar la generalizacion a otras tareas sin evaluacion adicional.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en el adaptador.
- Sesgos conocidos: no documentados en la informacion disponible.
- El checkpoint corresponde al paso 900 de un entrenamiento concreto; los resultados del paper pueden no reproducirse exactamente con este adaptador y hardware distinto.
- La licencia Apache-2.0 cubre el adaptador, pero el modelo base (GSAI-ML/LLaDA-8B-Instruct) y el dataset (openai/gsm8k) conservan sus propios terminos, que deben revisarse para uso comercial.
- El modelo base requiere `trust_remote_code=True`, lo que implica ejecutar codigo del proveedor; es un riesgo de seguridad a evaluar en produccion.
- No se documentan cuantizaciones ni formatos de despliegue estandar (GGUF, etc.), lo que complica su integracion en stacks de inferencia convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/KTTRCDL/HiLoRD_GSM8K_step_000900
- ModelScope: https://www.modelscope.cn/models/kttrcdl/HiLoRD_GSM8K_step_000900
- GitHub del proyecto: https://github.com/KTTRCDL/HiLoRD
- Paper (arXiv): https://arxiv.org/abs/2610.36901
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Licencia del proyecto: https://github.com/KTTRCDL/HiLoRD/blob/main/LICENSE
