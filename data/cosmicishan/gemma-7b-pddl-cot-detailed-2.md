# cosmicishan/gemma-7b-PDDL-CoT-Detailed

## Resumen

`cosmicishan/gemma-7b-PDDL-CoT-Detailed` es un ajuste fino (fine-tune) del modelo base `cosmicishan/gemma-7b-PDDL-CoT-SFT`, que a su vez deriva de la familia Gemma 7B de Google. El modelo está especializado en la generación de planes en formato PDDL (Planning Domain Definition Language) mediante razonamiento en cadena de pensamiento (chain-of-thought), es decir, produce trazas de razonamiento intermedias antes de emitir el plan final. Lo desarrolla el usuario `cosmicishan` y se distribuye bajo la licencia Gemma en Hugging Face, con acceso restringido (gated).

El problema que aborda es la planificación automática clásica: dado un dominio y un problema descritos en PDDL, el modelo genera un plan válido. La variante "Detailed" sugiere un ajuste orientado a producir explicaciones o cadenas de razonamiento más extensas que la versión SFT de la que parte. Con 8.537.680.896 parámetros reales (según los pesos en safetensors) y un repositorio de 17,1 GB, se trata de un modelo denso de escala 7B-8B, no de una arquitectura MoE.

Es relevante para investigadores que trabajan en la intersección entre modelos de lenguaje y planificación simbólica, un área donde los LLM generalistas suelen fallar al no respetar la sintaxis estricta de PDDL ni la lógica de precondiciones y efectos. No obstante, la información pública disponible es muy escasa: cero descargas, cero likes y sin model card detallada más allá de los metadatos de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma) |
| Parametros totales | 8.537.680.896 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (uso sujeto a los terminos de la licencia Gemma de Google) |
| Formato de pesos | safetensors |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Libreria | transformers |
| Tamano del repositorio | 17,1 GB |
| Modelo base | cosmicishan/gemma-7b-PDDL-CoT-SFT |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 7B: un transformer decoder-only denso con atención multi-cabeza y las innovaciones propias de la familia Gemma (normalización RMSNorm, activaciones GeGLU, embeddings rotatorios). El fine-tune se realiza sobre la variante `gemma-7b-PDDL-CoT-SFT`, que a su vez fue ajustada sobre el Gemma 7B original. El número real de parámetros (8.537.680.896) es ligeramente superior al nominal de 7B, coherente con el recuento de pesos de la familia Gemma 7B al incluir embeddings y cabezas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se emplearon técnicas de RLHF o DPO. Por el nombre del modelo y de su base, cabe inferir que el entrenamiento consistió en supervisión (SFT) sobre pares de instrucciones y respuestas que incluyen cadenas de razonamiento (chain-of-thought) seguidas de planes PDDL, pero este extremo no está documentado en la información disponible. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto especializada en planificación automática en formato PDDL.
- Razonamiento en cadena de pensamiento (chain-of-thought) previo a la emisión del plan, orientado a explicar los pasos de decisión.
- Producción de planes que, en principio, respetan la sintaxis de dominios y problemas PDDL.
- Generación de texto autoregresiva estándar heredada del modelo base Gemma.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado más allá del propio CoT de planificación.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Planificación automática en dominios clásicos: dado un dominio PDDL (por ejemplo, logística o bloques) y un problema concreto, el modelo genera un plan de acciones que puede validarse con un planificador simbólico como VAL o Fast Downward.
- Generación asistida de dominios PDDL: el modelo puede proponer definiciones de predicados, acciones y precondiciones a partir de una descripción en lenguaje natural, útil para prototipar dominios nuevos.
- Explicabilidad de planes: gracias al ajuste CoT "Detailed", puede producir trazas de razonamiento que justifican cada acción del plan, lo que facilita la revisión humana en entornos de investigación.
- Docencia e investigación en IA simbólica: sirve como herramienta para generar ejemplos de planes y razonamientos en cursos o experimentos sobre la integración de LLM y planificadores clásicos.
- Generación de datos sintéticos para entrenar planificadores neuronales: el modelo puede producir pares (problema, plan) con razonamiento asociado que alimenten pipelines de entrenamiento posteriores.
- Validación cruzada de planes: comparar el plan generado por el LLM con el de un planificador clásico para detectar discrepancias y estudiar los modos de fallo del modelo.
- Prototipado de asistentes para robótica de alto nivel: traducción de objetivos en lenguaje natural a secuencias de acciones PDDL que un sistema de control pueda interpretar, siempre con validación simbólica posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 17 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 5-6 GB (aunque no se publican pesos cuantizados oficiales).
- GPU recomendadas: A100 40/80 GB o H100 para producción en fp16; RTX 4090 (24 GB) para fp16 ajustado; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más en fp16, y en tarjetas de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta TGI presente), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cosmicishan/gemma-7b-PDDL-CoT-Detailed | 8.537.680.896 | no disponible | PDDL + chain-of-thought | Gemma | Gated en HF |
| cosmicishan/gemma-7b-PDDL-CoT-SFT | ~8.5B (heredado) | no disponible | PDDL + CoT (SFT) | Gemma | HF |
| google/gemma-7b | ~8.5B | 8192 tokens | Proposito general | Gemma | Publico en HF |
| Llama 3.1 8B Instruct | 8.03B | 128K tokens | Proposito general | Llama 3.1 | Publico en HF |

La comparativa con modelos de propósito general es solo orientativa: ninguno de ellos está especializado en PDDL, por lo que su rendimiento en esta tarea sería previsiblemente inferior en cuanto a validez sintáctica de los planes, aunque no hay datos de benchmarks que lo confirmen.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no se documentan datos de entrenamiento, evaluación ni limitaciones conocidas por el autor.
- Riesgo elevado de alucinación en la sintaxis PDDL: sin validación con un planificador simbólico, los planes generados pueden ser inválidos o contener acciones inexistentes en el dominio.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni de validación independiente.
- Idiomas soportados no documentados; probable herencia del inglés predominante en Gemma, con posible degradación en castellano.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google, que incluyen restricciones de uso aceptable y obligaciones de atribución; conviene revisarlos antes de desplegar en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de pipelines.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin trabajo adicional de conversión.
- Modelo derivado de un fine-tune previo del mismo autor, sin evaluación intermedia publicada: el riesgo de degradación acumulada respecto al Gemma original no puede descartarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmicishan/gemma-7b-PDDL-CoT-Detailed
- Modelo base (SFT): https://huggingface.co/cosmicishan/gemma-7b-PDDL-CoT-SFT
- Gemma 7B original de Google: https://huggingface.co/google/gemma-7b
- Licencia Gemma: https://ai.google.dev/gemma/terms
