# B1h14/qwen3-1.7b-math-e1-fullft-concise-1k

## Resumen

Qwen3-1.7B Math Reasoning (Ablation E1) es un ajuste fino supervisado del modelo base Qwen/Qwen3-1.7B-Base, desarrollado por el usuario B1h14 como parte de un estudio de ablacion arquitectonica sobre destilacion de razonamiento matematico. El modelo se entrena sobre 843 trazas de cadena de pensamiento (CoT) concisas generadas por un profesor mayor, Qwen/Qwen3-8B-AWQ cuantizado a 4 bits, y busca evaluar la eficiencia de parametros a escala de 1.000 ejemplos frente a alternativas con LoRA.

Se trata de un modelo denso de 1.720.574.976 parametros (aproximadamente 1,7 mil millones), con arquitectura transformer derivada de la familia Qwen3, pesos en safetensors y licencia Apache 2.0. Su relevancia es fundamentalmente metodologica: sirve como punto de referencia reproducible para comparar estrategias de ajuste fino completo (full fine-tuning) en BF16 frente a adaptadores de bajo rango en tareas de razonamiento matematico, con un enfoque en respuestas concisas que reduce la longitud media de generacion.

El modelo esta orientado a generacion de texto en ingles, con enfasis en matematicas y razonamiento paso a paso, y esta pensado para investigadores que necesiten una linea base ligera y de bajo coste computacional para experimentos de destilacion y ablacion, no como un asistente generalista de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el profesor usa AWQ 4-bit, pero no se documentan cuantizaciones del estudiante) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer denso de la familia Qwen3 con aproximadamente 1,7 mil millones de parametros. Sobre esta base se realiza un ajuste fino completo (full fine-tuning) en precision BF16, sin congelar la cabeza de lenguaje, durante la fase 2A del estudio de ablacion arquitectonica (experimento E1). El entrenamiento utiliza 843 trazas de cadena de pensamiento concisas destiladas del profesor Qwen/Qwen3-8B-AWQ (4 bits, 5,78 GiB), recogidas en el dataset B1h14/qwen3-math-distillation-training-data.

La innovacion principal es metodologica: el experimento demuestra que el ajuste fino completo sobre 843 trazas iguala el rendimiento de una configuracion LoRA con cabeza descongelada (63,0 % greedy, 80,8 % pass@4, 14,8 % truncamiento, 72,5 % en Val-Dev), lo que confirma la eficiencia de parametros a escala de 1.000 ejemplos. El enfasis en CoT concisa reduce la longitud media de generacion (793,6 tokens en MATH-500) a costa de un truncamiento del 14,8 %. No se documenta el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso con cadenas de pensamiento concisas.
- Resolucion de problemas de matemáticas de competicion (MATH-500, AMC23) y de aritmetica escolar (GSM8K).
- Generacion de texto conversacional en ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modelo produce CoT pero no se describe integracion agentica.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: modo de razonamiento conciso (no se documenta un modo thinking extendido ni vision/audio).

## Casos de uso

- Investigacion en destilacion de razonamiento: sirve como linea base reproducible para comparar full fine-tuning frente a LoRA en tareas de matematicas con presupuestos de datos reducidos (843 trazas).
- Evaluacion de eficiencia de parametros: permite medir el impacto de descongelar todos los parametros frente a adaptadores en un modelo de 1,7B, util para decidir estrategias de entrenamiento en entornos con GPU limitadas.
- Generacion de soluciones matematicas concisas: adecuado para pipelines que priorizan respuestas breves (media de 310,9 tokens en GSM8K) y toleran cierto truncamiento.
- Benchmarking de tecnicas de CoT: al estar entrenado con trazas concisas, sirve para estudiar el equilibrio entre precision y longitud de razonamiento en modelos pequenos.
- Prototipado de tutores matematicos en ingles: puede integrarse en demos educativas de bajo coste donde se requiera resolucion de problemas de nivel escolar y competicion.
- Ablacion de truncamiento y presupuesto de tokens: util para analizar como afecta el limite de generacion al rendimiento en MATH-500 (14,8 % de truncamiento) y AMC23 (27,5 %).
- Fine-tuning posterior como student en cascadas de destilacion: su tamano (3,5 GB en repo) facilita experimentos iterativos en una sola GPU consumer.

## Benchmarks y rendimiento

| Benchmark | Greedy | S@1 | maj@4 | pass@4 | Tokens medios | Truncamiento |
|---|---|---|---|---|---|---|
| HuggingFaceH4/MATH-500 (n=500) | 63,0 % | 62,0 % | 70,8 % | 80,8 % | 793,6 | 14,8 % |
| openai/gsm8k (300-slice, OOD) | 83,67 % | no disponible | no disponible | no disponible | 310,9 | 1,0 % |
| math-ai/amc23 (n=40, OOD) | 40,0 % | 32,5 % | 42,5 % | 55,0 % | 1189,6 | 27,5 % |
| Held-out Val-Dev-200 (n=200) | 72,5 % | no disponible | no disponible | no disponible | 735,1 | 14,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-5 GB con contexto moderado.
- VRAM estimada en cuantizacion 8 bits: alrededor de 2 GB de pesos; en 4 bits, en torno a 1 GB, aunque no se documentan cuantizaciones oficiales del estudiante.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; A100, H100 o L40S para despliegues con mayor concurrencia.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, entre otras.
- Opciones de despliegue: transformers (carga reproducible documentada), text-generation-inference (tag endpoints_compatible), y potencialmente llama.cpp u Ollama si se generan conversiones GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B1h14/qwen3-1.7b-math-e1-fullft-concise-1k | 1,72B | no disponible | 63,0 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible | no disponible (base, sin ajuste matematico) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-AWQ (profesor) | 8B (4-bit AWQ) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Variante LoRA + cabeza descongelada del mismo estudio | 1,72B | no disponible | 63,0 % (segun model card) | Apache 2.0 | no disponible como checkpoint publico |

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta evaluado y probablemente sea deficiente.
- Riesgo de alucinacion en problemas matematicos fuera de distribucion: el rendimiento cae al 40,0 % greedy en AMC23 (OOD) frente al 63,0 % en MATH-500.
- Truncamiento significativo: 14,8 % en MATH-500 y 27,5 % en AMC23, lo que indica que el presupuesto de tokens afecta al rendimiento y debe ajustarse en produccion.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la ficha; no hay validacion comunitaria ni mantenimiento documentado.
- No se documentan sesgos especificos, pero al derivar de Qwen3-Base hereda los sesgos del corpus original de Qwen.
- No se documenta soporte de tool calling ni integracion agentica; no recomendado para pipelines que requieran function calling.
- No hay cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajo consumo sin conversion manual.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de ablacion sin garantias de calidad para produccion.
- La fecha de creacion indicada (2026-12-06) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/B1h14/qwen3-1.7b-math-e1-fullft-concise-1k
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Profesor: https://huggingface.co/Qwen/Qwen3-8B-AWQ
- Dataset de entrenamiento: https://huggingface.co/datasets/B1h14/qwen3-math-distillation-training-data
- Notebook complementario: submission/additional_experiments/additional_experiments.ipynb (referenciado en la model card, no enlazado publicamente)
