# m-aamir2979/gemma-2-2b-bnb-4bit-fineTuned-tool-calling-adapter

## Resumen
Este repositorio contiene un adaptador PEFT (QLoRA de 4 bits) sobre el modelo base google/gemma-2-2b-it, especializado en invocación estructurada de funciones y tool calling para flujos agénticos. Lo desarrolla el usuario m-aamir2979 y está pensado como un modelo de lenguaje pequeno (SLM) ligero, apto para despliegue en el borde o en entornos con recursos limitados, donde se necesita que el modelo emita JSON estructurado y seleccione herramientas de forma fiable.

El problema que aborda es la baja tasa de éxito de los SLM en tareas de function calling: el modelo base acierta el flujo completo en solo el 17,94 % de los escenarios de prueba, mientras que el adaptador lo eleva al 27,70 %. Se entrenó sobre el dataset NousResearch/Hermes-Function-Calling-V1 con QLoRA de 4 bits y Unsloth, y la infraestructura de entrenamiento fueron GPUs serverless en Modal.

Es relevante ahora porque los flujos agénticos exigen modelos que respeten esquemas JSON y secuencias de herramientas sin depender de modelos grandes; este adaptador demuestra una mejora medible (entre +8 y +13 puntos porcentuales en varias métricas) sobre el base de 2B parámetros, con un peso de repositorio de solo 0,2 GB y licencia Apache 2.0. El contexto y la arquitectura heredan las del base Gemma 2 2B, aunque la model card no los detalla explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Gemma 2 2B); adaptador PEFT/QLoRA |
| Parametros totales | 2B en el modelo base; adaptador LoRA de tamano no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Gemma 2 2B) |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; el adaptador se distribuye en safetensors; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA sobre google/gemma-2-2b-it, un transformer decoder-only de 2B parámetros. El ajuste se realizó con QLoRA de 4 bits usando Unsloth, lo que reduce el coste de memoria del entrenamiento y permite ajustar el modelo en GPUs de consumo o serverless (Modal). El dataset de entrenamiento es NousResearch/Hermes-Function-Calling-V1, orientado a invocación de funciones y salidas JSON estructuradas.

La innovación principal no está en la arquitectura, sino en el procedimiento de ajuste y en la evaluación: se midió el rendimiento frente al base con un benchmark propio (model_func_results_evaluation.py) sobre 379 escenarios retenidos, cubriendo éxito estricto end-to-end, F1 de claves de argumentos, coincidencia exacta de valores, recall de invocación y coincidencia exacta de secuencia de herramientas. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de su origen.

## Capacidades
- Generación de texto conversacional en inglés.
- Invocación de funciones y tool calling con salida JSON estructurada.
- Selección y ejecución de secuencias multi-herramienta.
- Adherencia a esquemas JSON y a claves/valores de argumentos.
- Flujos agénticos de varios pasos con menor sobrecarga de inferencia.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso
- Agentes de atención al cliente: el adaptador puede seleccionar herramientas de consulta (pedidos, facturas, estado de envío) y emitir JSON válido para orquestadores, gracias a su mejora en coincidencia exacta de secuencia de herramientas (44,33 % frente a 35,88 % del base).
- Automatización de APIs internas: integrado en un pipeline que recibe la petición del usuario y genera la llamada de función con argumentos tipados, reduciendo el coste frente a modelos grandes en tareas repetitivas.
- Despliegue en el borde o en dispositivos con poca VRAM: al ser un SLM de 2B con adaptador de 0,2 GB, cabe en GPUs de consumo y en entornos serverless.
- Enrutamiento de herramientas en asistentes de código: el modelo decide qué función invocar (buscar en repositorio, ejecutar test, consultar documentación) y devuelve la estructura esperada por el orquestador.
- Prototipado rápido de agentes: permite validar flujos agénticos con un modelo ligero antes de escalar a modelos mayores, usando la misma interfaz de chat template de Gemma.
- Extracción estructurada de datos: generar JSON con campos y valores exactos a partir de texto libre en inglés, apoyándose en la mejora de coincidencia exacta de valores de argumentos (45,27 % frente a 33,07 %).

## Benchmarks y rendimiento

| Metrica | Base (gemma-2-2b-it) | Fine-tuned | Cambio absoluto |
|---|---|---|---|
| Éxito estricto end-to-end | 17,94 % | 27,70 % | +9,76 pp (+54,7 % rel.) |
| F1 de claves de argumentos | 38,17 % | 51,13 % | +12,96 pp |
| Coincidencia exacta de valores de argumentos | 33,07 % | 45,27 % | +12,20 pp |
| Recall de invocación de herramientas | 50,26 % | 60,58 % | +10,32 pp |
| Coincidencia exacta de secuencia de herramientas | 35,88 % | 44,33 % | +8,45 pp |

Evaluación realizada sobre 379 escenarios retenidos con el script propio model_func_results_evaluation.py. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un base de 2B, en bf16 requiere aproximadamente 5-6 GB y en 4 bits alrededor de 2-3 GB, aunque la model card no lo confirma.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en GPUs serverless de Modal.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con 6-8 GB o más, aunque no está confirmado en la información disponible.
- Opciones de despliegue: Transformers con PEFT (el ejemplo de la model card usa AutoModelForCausalLM y AutoTokenizer con device_map="auto"); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este adaptador (Gemma 2 2B tool calling) | 2B (base) + LoRA | no disponible | Apache 2.0 | Tool calling / JSON estructurado |
| google/gemma-2-2b-it | 2B | no disponible | Gemma license | Chat general |
| NousResearch/Hermes-Function-Calling-V1 (dataset) | no aplica | no aplica | no disponible | Dataset de function calling |

No se dispone de datos de benchmarks comparativos con otros adaptadores de tool calling de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- El éxito estricto end-to-end es del 27,70 %, por lo que la mayoría de los escenarios complejos siguen fallando; no es adecuado para producción crítica sin validación y reintentos.
- Solo soporta inglés según la model card.
- No se documentan sesgos conocidos, pero al derivar de Gemma 2 hereda los del modelo base.
- Riesgo de alucinación en nombres de herramientas, claves o valores de argumentos, mitigado parcialmente por el ajuste pero no eliminado.
- La licencia del adaptador es Apache 2.0, pero el uso del modelo base Gemma 2 está sujeto a los términos de Google; conviene revisar ambas licencias para uso comercial.
- El repositorio tiene solo 21 descargas y 0 likes, por lo que la validación comunitaria es muy limitada.
- No se especifican cuantizaciones de inferencia ni formato GGUF; el despliegue requiere cargar el base más el adaptador PEFT.

## Enlaces
- Hugging Face: https://huggingface.co/m-aamir2979/gemma-2-2b-bnb-4bit-fineTuned-tool-calling-adapter
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Dataset: https://huggingface.co/datasets/NousResearch/Hermes-Function-Calling-V1
