# ibrahim14072003/Qwen2.5-1.5B-Instruct-s1K-LoRA

## Resumen
Este repositorio contiene un adaptador LoRA para Qwen/Qwen2.5-1.5B-Instruct, entrenado por el usuario ibrahim14072003 con la receta s1 (Muennighoff et al., 2025) sobre el conjunto de trazas de razonamiento s1K. El objetivo del experimento es comprobar si el ajuste fino estilo s1 y las técnicas de budget forcing siguen funcionando a escala de 1.500 millones de parámetros en una única GPU de 12 GB. El adaptador se distribuye como artefacto de investigación y no como un modelo mejorado.

La arquitectura subyacente es la del transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.540 millones de parámetros, contexto de 32.768 tokens y licencia Apache 2.0. El adaptador añade un comportamiento de razonamiento extendido: el modelo genera un bloque de pensamiento tras la cabecera think y después una respuesta tras la cabecera answer, siguiendo el formato de la receta s1. El entrenamiento se realizó en inglés y el modelo solo declara soporte para ese idioma.

La relevancia de esta ficha es doble. Por un lado, documenta un resultado negativo reproducible: el adaptador no supera al modelo base en MATH-500 y, de hecho, queda 15,4 puntos por debajo del base con prompting de cadena de pensamiento. Por otro, cuantifica con intervalos de confianza bootstrap el efecto de las técnicas de test-time scaling (budget forcing, extensión con "Wait") en un modelo pequeño, lo que resulta útil para quien planee replicar s1 en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 1.540 millones (modelo base); adaptador LoRA de rango bajo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No especificados en la model card; el adaptador se distribuye en safetensors bf16. El base admite cuantizaciones estándar de la familia Qwen2.5 (GGUF, AWQ, GPTQ) a través de herramientas externas |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json); carpetas epoch-1 a epoch-4 con adaptadores intermedios |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, 1.540 millones de parámetros y ventana de contexto de 32.768 tokens. El ajuste fino emplea LoRA (PEFT) sobre el checkpoint base fijado en el commit 989aa79. Los datos de entrenamiento son las trazas de razonamiento del dataset s1K (simplescaling/s1K), que contiene 1.000 problemas con cadenas de pensamiento destiladas y curadas. No se menciona en la información disponible el uso de RLHF o DPO adicionales; el entrenamiento es supervisado sobre trazas.

La innovación metodológica es la aplicación de la receta s1 a un modelo pequeño: formato think/answer, budget forcing (truncar el pensamiento a un presupuesto fijo de tokens y forzar la cabecera de respuesta) y extensión forzada con la palabra "Wait". El adaptador principal corresponde a la época 5, fijada de antemano; la época 2 tuvo el menor NLL de validación (0,406 frente a 0,415 en la época 5), pero solo la época 5 se evaluó en MATH-500 para evitar selección sobre el conjunto de test. El entrenamiento se realizó en una única GPU de 12 GB, lo que sitúa el experimento en el rango de hardware de consumo.

## Capacidades
- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento matemático con formato de pensamiento explícito: el modelo genera un bloque tras la cabecera think y responde tras la cabecera answer.
- Soporte de budget forcing: se puede limitar el número de tokens de pensamiento y forzar la respuesta, con una precisión prácticamente idéntica a la del pensamiento ilimitado según la evaluación del autor.
- Capacidad de extensión del razonamiento mediante la palabra "Wait", aunque la model card reporta que no produce mejora medible.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking nativo más allá del formato entrenado.
- Capacidades multilingües limitadas al inglés según la model card, aunque el base Qwen2.5 tiene cobertura multilingüe más amplia que el adaptador no preserva necesariamente.

## Casos de uso
- Reproducción de experimentos de test-time scaling: el adaptador y sus métricas permiten replicar el estudio de budget forcing en un modelo de 1,5B con una sola GPU de 12 GB, comparando precisión y coste en tokens.
- Investigación sobre destilación de razonamiento: sirve para estudiar cómo se comporta la receta s1 con 1.000 trazas en modelos pequeños y dónde aparecen los fallos de parada del pensamiento.
- Evaluación de formatos de prompting: útil para comparar el formato think/answer frente a cadenas de pensamiento naturales y prompts explícitos de "resolver paso a paso" en el mismo modelo base.
- Docencia y formación: ejemplo completo de ajuste LoRA con PEFT, evaluación con bootstrap pareado y análisis de curvas de presupuesto de tokens, con código y cuaderno publicados en el repositorio del autor.
- Análisis de eficiencia computacional: el informe incluye tablas de cómputo y energía, útil para estudiar el coste de generar 6.787 tokens de media frente a 808 del base con prompting directo.
- Punto de partida para ajustes posteriores: el adaptador puede servir como inicialización para experimentos con más datos o con correcciones de parada, aunque no se recomienda su uso directo en producción por el resultado negativo reportado.
- Estudio de fallos de terminación: el modo de fallo documentado (63% de salidas alcanzan el tope de 8.192 tokens y solo aciertan el 27,3%) es un caso práctico para investigar mecanismos de parada y control de longitud.

## Benchmarks y rendimiento
Resultados declarados por el autor en MATH-500 (500 problemas, decodificación greedy). Los valores no están verificados de forma independiente según el model-index.

| Condición | Modelo | Precisión | Tokens generados (media) |
|---|---|---:|---:|
| B: prompt "solve step by step" | Base | 56,6% | 808 |
| B2_C: formato think/answer s1 | Base | 41,8% | 923 |
| C: razonamiento natural (adaptador, época 5) | Adaptado | 41,2% | 6.787 |
| D1024: pensamiento limitado a 1.024 tokens | Adaptado | 41,0% | 1.884 |
| D2048: pensamiento limitado a 2.048 tokens | Adaptado | 41,8% | 2.715 |
| D256: pensamiento limitado a 256 tokens | Adaptado | 34,2% | 1.314 |
| E1: una extensión forzada con "Wait" | Adaptado | 41,4% | 7.228 |
| A: solo respuesta final | Base | 30,4% | 371 |

Comparaciones pareadas con bootstrap (10.000 remuestreos, IC 95%):
- Efecto del entrenamiento a formato fijo (B2_C a C): −0,6 pp [−5,6; +4,4], sin ganancia medible.
- Adaptador frente a cadena de pensamiento del base (C a B): +15,4 pp [+10,8; +20,0] a favor del base.
- Truncar el pensamiento a 1.024 tokens o más no cuesta precisión (D1024: −0,2 pp [−3,0; +2,6]) y ahorra cerca del 72% de tokens.
- La extensión con "Wait" no tiene efecto (E1: +0,2 pp [−1,6; +1,8]; E2: −0,6 pp [−2,4; +1,2]).

## Requisitos de hardware
- VRAM para inferencia: el adaptador en bf16 requiere cargar el modelo base de 1,5B (aproximadamente 3 GB en bf16) más el adaptador LoRA, que es pequeño; con overhead de activaciones y KV cache, cabe holgadamente en GPUs de 8-12 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) es suficiente; en profesional, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, el autor indica que el entrenamiento se realizó en una única GPU de 12 GB.
- Opciones de despliegue: transformers + PEFT para el adaptador; para alto rendimiento se recomienda la versión fusionada (merged) con vLLM. No se documentan en la información disponible integraciones con llama.cpp, Ollama o TGI para este adaptador concreto, aunque el base Qwen2.5-1.5B-Instruct sí tiene soporte en esos ecosistemas.
- Latencia y throughput: no disponibles de forma directa; la media de tokens generados por consulta (6.787 en razonamiento natural, 1.884 con presupuesto de 1.024) da una idea del coste relativo, pero no se publican medidas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen2.5-1.5B-Instruct-s1K-LoRA (este) | 1,5B + LoRA | 32.768 | 41,2% (adaptador) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 | 56,6% con CoT; 41,8% con formato s1 | Apache 2.0 | Hugging Face |
| Modelos s1 de referencia (p. ej. s1-32B) | 32B | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información |
| Alternativas de razonamiento pequeño (p. ej. DeepSeek-R1-Distill-Qwen-1.5B) | 1,5B | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información |

La comparación directa más relevante es con el propio modelo base: el adaptador no mejora la precisión en MATH-500 y el base con prompting de cadena de pensamiento obtiene 15,4 puntos más. Para el resto de alternativas, la información proporcionada no incluye resultados comparables, por lo que se indica "no disponible".

## Limitaciones y advertencias
- Artefacto de investigación: el propio autor advierte que no es un modelo matemático mejor y que no supera al base en MATH-500.
- Modo de fallo principal: el modelo rara vez deja de pensar por sí solo; el 63% de las salidas alcanzan el tope de 8.192 tokens y solo aciertan el 27,3%, frente al 64,9% de las que terminan de forma natural.
- Se recomienda budget forcing (limitar el pensamiento a unos 1.024 tokens y forzar la cabecera de respuesta) para un uso razonable en coste.
- Idioma: solo se declara inglés; el adaptador puede degradar el comportamiento multilingüe del base.
- Sesgos: no se documentan análisis de sesgos en la información disponible; al heredar el base Qwen2.5, arrastra los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo generativo de 1,5B, y agravado por la tendencia a generar cadenas de pensamiento largas que pueden contener pasos incorrectos.
- Licencia Apache 2.0 permite uso comercial, pero el resultado negativo y el modo de fallo hacen desaconsejable su uso en producción sin evaluación adicional.
- El adaptador se publica con múltiples épocas; la época 2 tuvo mejor NLL de validación que la época 5, lo que sugiere que la selección de checkpoint no está optimizada para precisión final.
- No se han verificado de forma independiente los resultados declarados en el model-index.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/ibrahim14072003/Qwen2.5-1.5B-Instruct-s1K-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Versión fusionada: https://huggingface.co/ibrahim1522025/Qwen2.5-1.5B-Instruct-s1K-merged
- Dataset s1K: https://huggingface.co/datasets/simplescaling/s1K
- Paper de la receta s1: https://arxiv.org/abs/2501.19393
- Repositorio con código y cuaderno: https://github.com/Mibrahim2003/NLP-Project
- Informe completo: results/NLP_Project_Report.pdf (dentro del repositorio del modelo)
