# favmatteo/Inkling-2-Mini-Efficient-540-LoRA

## Resumen

Inkling-2-Mini-Efficient-540-LoRA es un adaptador QLoRA de bajo rango (rank 16, alpha 32) desarrollado por el usuario favmatteo sobre el modelo base unsloth/Inkling-2-Mini-unsloth-bnb-4bit. Su objetivo es mejorar la eficiencia de tokens en razonamiento y la generacion de codigo algoritmico en Python, reduciendo el numero de tokens de salida necesarios sin degradar la precision. Se distribuye como adaptador PEFT en safetensors junto a una exportacion GGUF en F16 de 17,52 MB (16,70 MiB), y requiere descargar por separado el modelo base compatible con Inkling 2 Loop.

El adaptador se entreno sobre 540 ejemplos (270 de nvidia/OpenMathInstruct-2 y 270 de nvidia/OpenCodeInstruct) con una unica epoca y 135 pasos de optimizador. La fuerza recomendada del adaptador es 0,75. En la confirmacion independiente sobre 554 preguntas, el adaptador resolvio 409/554 frente a 396/554 del base, con una precision macro en cuatro dominios del 68,25% frente al 64,47%, y una reduccion del 50,4% en tokens de finalizacion (167,4 frente a 337,2 de media). Es relevante porque demuestra que un ajuste muy pequeno puede mejorar la eficiencia computacional en tareas de razonamiento y codigo sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Inkling-2-Mini con arquitectura MoE (segun configuracion de llama.cpp: --n-cpu-moe 24) |
| Parametros totales | No disponible (el recuento de parametros del repo es sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens (configuracion de evaluacion) |
| Tipos de cuantizacion | Base en 4-bit bitsandbytes (QLoRA); adaptador exportado en F16 GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF (F16, 17,52 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Inkling-2-Mini, que emplea una arquitectura de mezcla de expertos (MoE), segun se deduce de los parametros de inferencia documentados (--n-cpu-moe 24, --moe-cache-mib 6500). El ajuste es un QLoRA con cuantizacion de 4 bits del base mediante bitsandbytes y supervisacion solo sobre la respuesta. Los objetivos LoRA son las proyecciones lineales Q, K, V y de salida, ademas de la proyeccion de puerta de salida de atencion, en 24 capas (120 capas LoRA en total). Se uso rank 16, alpha 32, dropout 0, sin sesgo y escalado estandar.

El entrenamiento utilizo 540 ejemplos: 270 de OpenMathInstruct-2 (usando la solucion generada como respuesta) y 270 de OpenCodeInstruct (tareas algoritmicas con puntuacion media de test upstream de 1,0). Se aplico deduplicacion por fuente y un filtro de 900 tokens sobre la combinacion pregunta-respuesta. La longitud de secuencia fue de 1.024 tokens, con batch de un ejemplo por dispositivo, cuatro pasos de acumulacion de gradiente, una GPU, una epoca, 135 pasos de optimizador, schedule lineal con 5 pasos de calentamiento, optimizador AdamW de 8 bits y tasa de aprendizaje inicial de 5e-5. Semilla 3407 y gradient checkpointing de Unsloth. Versiones archivadas: PEFT 0.22.0, Transformers 5.24.0, TRL 1.15.0, bitsandbytes 0.51.0.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento token-eficiente y matematicas.
- Generacion de codigo algoritmico en Python, evaluado con tests funcionales en contenedores Docker aislados.
- Razonamiento de multiples pasos con bajo esfuerzo de razonamiento (low reasoning effort) en la configuracion de evaluacion.
- Soporte de decodificacion greedy y prompts fijos en la evaluacion; no se documenta tool calling ni function calling.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo thinking explicito (etiquetas think no mencionadas en la model card).

## Casos de uso

- Generacion de codigo algoritmico en produccion: el adaptador mejora MBPP+ pass@1 del 74,03% al 75,69% con un 50,4% menos de tokens de finalizacion, lo que reduce coste y latencia en pipelines de generacion de codigo Python.
- Razonamiento matematico con presupuesto de tokens ajustado: en MATH-500 sube del 77,08% al 83,33% manteniendo respuestas mas cortas, adecuado para entornos con limites estrictos de longitud de salida.
- Evaluacion comparativa de adaptadores LoRA: el repositorio incluye informes de evaluacion y analisis estadistico (McNemar exacto pareado) que sirven como plantilla para validar adaptadores con rigor estadistico.
- Despliegue en GPU de consumo mediante llama.cpp: el adaptador GGUF de 17,52 MB se carga con --lora-scaled sobre el base cuantizado IQ3_XXS, permitiendo inferencia local con Flash Attention y cache KV en F16.
- Servicio de chat o asistente tecnico en ingles: con 4.096 tokens de contexto y decodificacion greedy, puede atender consultas de matematicas y programacion en entornos con recursos limitados.
- Investigacion en eficiencia de tokens: la reduccion del 50,4% en tokens de finalizacion lo convierte en referencia para estudiar el equilibrio entre precision y coste computacional en adaptadores de bajo rango.

## Benchmarks y rendimiento

Resultados en la confirmacion independiente (554 preguntas pareadas, fuerza 0,75, mismo base GGUF y ajustes de generacion):

| Benchmark | Base | V1 a 0,75 |
| --- | ---: | ---: |
| MBPP+ pass@1 | 268/362 (74,03%) | 274/362 (75,69%) |
| GSM8K | 43/48 (89,58%) | 42/48 (87,50%) |
| MATH-500 | 37/48 (77,08%) | 40/48 (83,33%) |
| BBH | 26/54 (48,15%) | 27/54 (50,00%) |
| MMLU-Pro | 22/42 (52,38%) | 26/42 (61,90%) |

Resumen agregado: 409/554 resueltas frente a 396/554 del base; precision macro en cuatro dominios 68,25% frente a 64,47%. Tokens de finalizacion: 167,4 de media frente a 337,2 (50,4% menos). Ninguna de las cinco comparaciones alcanzo significacion estadistica tras correccion de Holm en 15 tests McNemar exactos pareados (analisis realizado a posteriori). Los resultados de HumanEval y HumanEval+ con prompts previos conocidos de RunPod se reportan por separado y se excluyen del titular de 554 preguntas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el adaptador GGUF ocupa 17,52 MB y se suma al modelo base cuantizado en IQ3_XXS.
- GPU recomendadas: no se especifican modelos concretos; la evaluacion se realizo con una GPU y configuracion --gpu-layers all, --n-cpu-moe 24 y --moe-cache-mib 6500, lo que indica que parte de los expertos MoE se descargan a CPU.
- Cabe en GPU de consumo: si, siempre que el base cuantizado IQ3_XXS quepa junto con la cache MoE de 6.500 MiB; no se detalla el modelo exacto de GPU usado.
- Opciones de despliegue: llama.cpp (build compatible con Inkling 2 Loop, build 13171, commit 368fbb730) con llama-server; PEFT con Unsloth/FastModel y bitsandbytes en 4 bits.
- Latencia y throughput: no disponibles; se documenta la reduccion de tokens de finalizacion como proxy de eficiencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. La unica comparacion documentada es frente al modelo base sin adaptador (ver seccion de benchmarks).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Efficient-540-LoRA (V1) | No disponible (adaptador LoRA) | 4.096 | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | No disponible | No disponible | No disponible | Hugging Face (unsloth) |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento se limita a dos datasets de NVIDIA (matematicas y codigo) en ingles.
- Riesgo de alucinacion: no evaluado de forma especifica; los denominadores de precision incluyen respuestas invalidas y timeouts.
- Limitaciones de contexto e idioma: solo ingles; contexto de evaluacion de 4.096 tokens; entrenamiento con secuencias de 1.024 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- Caveats para produccion: ninguna de las cinco comparaciones de benchmarks alcanzo significacion estadistica tras correccion de Holm; el analisis se realizo a posteriori; la fuerza recomendada 0,75 debe aplicarse manualmente con PEFT (coeficiente nominal 1,50 con alpha 32 y rank 16); se requiere un build de llama.cpp compatible con Inkling 2 Loop; el adaptador no incluye el modelo base y debe descargarse aparte; el recuento de parametros del repo no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/favmatteo/Inkling-2-Mini-Efficient-540-LoRA
- Modelo base (bitsandbytes 4-bit): https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit
- Modelo base GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Informe final de benchmarks: evaluation/rapporto_24h.md (en el repositorio)
- Analisis suplementario: evaluation/analisi_integrativa.md (en el repositorio)
- Resultados estadisticos: evaluation/statistica_conferma.csv (en el repositorio)
- Configuracion de inferencia: evaluation/inference_config.json (en el repositorio)
