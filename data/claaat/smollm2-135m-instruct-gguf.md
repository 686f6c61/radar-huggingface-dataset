# claaat/SmolLM2-135M-Instruct-GGUF

## Resumen
`claaat/SmolLM2-135M-Instruct-GGUF` es un conjunto de cuantizaciones en formato GGUF del modelo `HuggingFaceTB/SmolLM2-135M-Instruct`, publicado por el usuario `claaat`. No es un modelo nuevo: es una redistribución optimizada del modelo base de 134.515.008 parámetros orientado a generación de texto conversacional, pensado para ejecutarse con llama.cpp, Ollama y LM Studio.

Su relevancia está en el método de cuantización: en lugar de aplicar el reparto estándar de bits de llama.cpp, el autor usa una matriz de importancia (imatrix) y reasigna bits a las matrices sensibles, consiguiendo una menor divergencia respecto al modelo original con el mismo tamaño de fichero. Según la model card, su `Q4_K_M` (105 MB) presenta una distancia KL de 0,0226 frente a 0,0341 del `Q4_K_M` de bartowski, y su `Q3_K_M` (94 MB) obtiene 0,0385 frente a 0,0674.

Al tratarse de un modelo de 135 millones de parámetros, su utilidad práctica es acotada: encaja en entornos con recursos mínimos, pruebas de pipelines de cuantización y prototipado de inferencia local, no en tareas que requieran razonamiento complejo o multilingüismo fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con imatrix en todas las tallas inferiores a Q8_0) |
| Idiomas soportados | no disponible en metadatos; la model card indica uso mayoritariamente en ingles y pruebas con preguntas y respuestas en 7 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Tamano de los ficheros publicados:

| Fichero | Tamano | Distancia al original (KL) | Misma siguiente palabra |
|---|---|---|---|
| `SmolLM2-135M-Instruct-Q3_K_M.gguf` | 94 MB | 0.0385 | 88.2% |
| `SmolLM2-135M-Instruct-Q4_K_M.gguf` | 105 MB | 0.0226 | 90.5% |
| `SmolLM2-135M-Instruct-Q5_K_M.gguf` | 112 MB | 0.0130 | 93.8% |
| `SmolLM2-135M-Instruct-Q6_K.gguf` | 138 MB | 0.0052 | 95.9% |
| `SmolLM2-135M-Instruct-Q8_0.gguf` | 145 MB | 0.0034 | 96.6% |

## Arquitectura y entrenamiento
El modelo subyacente es `HuggingFaceTB/SmolLM2-135M-Instruct`, un transformer de 134.515.008 parámetros decodificador y ajustado para instrucciones. La model card de esta publicación no detalla la arquitectura interna, el número de tokens de entrenamiento ni el proceso de ajuste (RLHF, DPO u otros), por lo que esos datos quedan como no disponibles en la información proporcionada.

La aportación técnica de esta versión es el procedimiento de cuantización. El autor emplea llama.cpp (build b13865) y una importance matrix para todas las tallas inferiores a Q8_0. Para las tallas de la tabla principal, midió el daño de cada matriz y asignó más bits a las matrices sensibles, manteniendo un tamaño de fichero casi idéntico al reparto convencional de llama.cpp. Los resultados publicados comparan la distancia KL frente al reparto habitual:

| Tamano | Fichero de claaat | Reparto habitual |
|---|---|---|
| Q3_K_M | 0.0385 | 0.0864 |
| Q4_K_M | 0.0226 | 0.0350 |
| Q5_K_M | 0.0130 | 0.0151 |
| Q6_K | 0.0052 | 0.0065 |

La evaluación se realizó sobre 20.440 tokens: artículos de Wikipedia, preguntas y respuestas en 7 idiomas, instrucciones en inglés y tareas de Python, sin usar texto de test en la generación de los ficheros. Las mediciones se hicieron en CPU.

## Capacidades
- Generación de texto conversacional en inglés mediante el formato de instrucciones del modelo base.
- Ejecución local en CPU o GPU a través de llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints de la Hub (`endpoints_compatible` en los metadatos).
- Capacidades de razonamiento, código y matemáticas del base: limitadas por el tamaño de 135 millones de parámetros; no hay mediciones propias publicadas en la model card.
- Multilingüismo: la model card menciona pruebas en 7 idiomas, pero señala que ninguno de los cinco ficheros fue capaz de traducir una frase del alemán al inglés en las preguntas de muestra.
- No incluye visión ni audio: es un modelo solo de texto.
- Tool calling y uso de agentes: capacidades del modelo base no documentadas en la información proporcionada.

## Casos de uso
- Prototipado de pipelines de cuantización: sirve como caso de estudio reproducible para validar metodologías con imatrix frente al reparto por defecto, ya que se publican distancias KL y porcentaje de coincidencia en la siguiente palabra.
- Inferencia local con recursos mínimos: con ficheros de 94 a 145 MB cabe en Raspberry Pi, contenedores pequeños o equipos sin GPU, útil para demos de chat offline.
- Clasificación y etiquetado simples de texto corto: con instrucciones en inglés y salidas breves, encaja en tareas de extracción o categorización sobre lotes pequeños, siempre validando la calidad porque el modelo es muy pequeño.
- Autocompletado y generación de texto de baja exigencia: el reparto de bits ajustado con imatrix conserva más del 88% de coincidencia en la siguiente palabra incluso en Q3_K_M, lo que lo hace viable para autocompletado de plantillas.
- Evaluación de calidad de cuantizaciones: el autor compara explícitamente con los ficheros de bartowski sobre los mismos 20.440 tokens, de modo que servir como referencia en pruebas de degradación por cuantización.
- Pruebas de integración con llama.cpp, Ollama y LM Studio: los comandos publicados (`llama-cli -hf ...` y `ollama run hf.co/...`) permiten verificar despliegues sin descargar modelos grandes.
- Generación de código trivial: el conjunto de prueba incluye tareas de Python, pero no hay benchmarks publicados de HumanEval ni similares, así que el uso en producción de código requeriría validación previa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos publicados son las métricas de fidelidad de cuantización descritas en la sección de especificaciones (distancia KL y porcentaje de coincidencia en la siguiente palabra). No hay valores de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware
- VRAM estimada: el modelo completo cuantizado ocupa entre 94 MB y 145 MB según la talla; la ejecución en llama.cpp permite inferencia en memoria por debajo de ese rango, sin necesidad de VRAM dedicada.
- GPU recomendadas: no hay recomendaciones publicadas; por el tamaño, cualquier GPU consumer (por ejemplo, una RTX 3060 o superior) o incluso una iGPU puede cargarlo sin problemas.
- Compatibilidad con GPU consumer: sí, en todas las cuantizaciones.
- Despliegue: llama.cpp (build b13865), Ollama y LM Studio son compatible según la model card; vLLM y TGI no se mencionan y no hay confirmación en la información disponible.
- Latencia y throughput: no medidas. La model card indica explícitamente que no se midió la velocidad y que las distancias se evaluaron en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Metrica publicada | Licencia |
|---|---|---|---|---|---|
| claaat/SmolLM2-135M-Instruct-GGUF (Q4_K_M) | 134.5M | GGUF | no disponible | Distancia KL 0.0226, 90.5% misma siguiente palabra | Apache-2.0 |
| bartowski/SmolLM2-135M-Instruct-GGUF (Q4_K_M) | 134.5M | GGUF | no disponible | Distancia KL 0.0341, 89.8% misma siguiente palabra | Apache-2.0 |
| HuggingFaceTB/SmolLM2-135M-Instruct | 134.5M | safetensors (formato base) | no disponible | Modelo de referencia; distancia 0 | Apache-2.0 |

La única comparación cuantitativa publicada es la de la tabla anterior. Otros modelos de la misma categoría no se comparan en la model card.

## Limitaciones y advertencias
- La distancia KL mide fidelidad respecto al original, no la calidad de las respuestas. Un fichero más fiel no implica mejores respuestas que otro modelo.
- No se han medido velocidad ni comportamiento con textos largos.
- Solo texto: no hay soporte para imágenes ni audio.
- El modelo puede haber aprendido de los textos de prueba públicos empleados en la evaluación; el autor indica que ese factor afecta por igual a todos los ficheros.
- Es un modelo muy pequeño y mayoritariamente inglés; en las preguntas de muestra, ninguno de los cinco ficheros logró traducir una frase del alemán al inglés.
- No es una publicación oficial de los autores de `HuggingFaceTB/SmolLM2-135M-Instruct`; todo el crédito del modelo corresponde a sus autores.
- Riesgo de alucinación elevado y razonamiento limitado por el tamaño; no apta para tareas que exijan pre cisión factual sin verificación.
- Licencia Apache-2.0: permite uso comercial, pero al tratarse de una redistribución derivada de un modelo de terceros conviene revisar además las condiciones del modelo base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/claaat/SmolLM2-135M-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Cuantizaciones alternativas de referencia: https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF
