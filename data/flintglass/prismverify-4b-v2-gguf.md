# flintglass/PrismVerify-4B-v2-GGUF

## Resumen

PrismVerify-4B-v2 es un modelo verificador de alucinaciones y fidelidad (faithfulness) en pipelines de generación aumentada por recuperación (RAG), desarrollado por Flintglass Labs. Se construye sobre `Qwen/Qwen3.5-4B` y se distribuye bajo licencia Apache-2.0. El repositorio que nos ocupa contiene únicamente las cuantizaciones GGUF del modelo base en BF16, verificadas con `llama-cli`, pensadas para ejecución local en CPU o GPU de gama media.

El modelo resuelve un problema concreto: dado un documento recuperado y una respuesta generada, determinar si la respuesta está respaldada por el contexto (groundedness) y detectar afirmaciones no soportadas. El autor reporta un barrido unánime de 6 sobre 6 en 9.923 documentos, una mejora de +7,44 puntos en Macro F1 sobre 5 benchmarks, un 81,42 % de Macro F1 en RAGTruth y una reducción de falsos positivos de 3,0×, además de superar al modelo denso `Qwen3.8-27B` en su variante base con un GGUF de 2,7 GB.

La relevancia práctica está en el tamaño: con 4.326.350.848 parámetros totales (4,3B) y cuantizaciones desde 2,7 GB, ofrece una capacidad de verificación que el autor sitúa por encima de modelos mucho mayores, lo que permite integrar un verificador RAG en entornos con recursos limitados, incluidos portátiles y contenedores de CI/CD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B; detalles de atención no disponibles) |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de `llama-server` con `--ctx-size 16384`; máximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (BF16 en el repo base) |
| Idiomas soportados | en, multilingüe (sin listado de idiomas concreto) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (este repo); safetensors en el repo base BF16 |

## Arquitectura y entrenamiento

El modelo base es `flintglass/PrismVerify-4B-v2`, una adaptación de `Qwen/Qwen3.5-4B`, por lo que hereda una arquitectura transformer decoder-only de 4,3B parámetros. La model card etiqueta el entrenamiento como RLVR (Reinforcement Learning with Verifiable Rewards) y describe el enfoque como «Counterfactual Pairwise»: el verificador se entrena para comparar pares de respuestas contrapuestas respecto a un contexto, lo que encaja con una tarea de clasificación pairwise de fidelidad (Pairwise 94,56 % reportado). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO.

La innovación destacable no es arquitectónica sino de eficiencia: el autor afirma que la variante cuantizada Q4_K_M de 2,7 GB supera al `Qwen3.8-27B` base en la tarea de verificación, lo que sugiere un ajuste muy especializado sobre un modelo pequeño en lugar de escalado de parámetros. El repo GGUF incluye además integración con plantillas Jinja (`--jinja`) para el formateo de conversaciones en `llama.cpp`.

## Capacidades

- Verificación de groundedness y faithfulness: evalúa si una respuesta está respaldada por el contexto recuperado.
- Detección de alucinaciones en RAG, incluidas afirmaciones numéricas y de citación sutiles (el autor recomienda Q5_K_M o superior para estos casos).
- Clasificación pairwise: compara dos respuestas candidatas frente al mismo contexto.
- Salida de veredicto con FPR bajo (1,50 % en el conjunto OOD `PrismVerify-Hard` reportado por el autor).
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte multilingüe declarado, con inglés como idioma principal.
- Integración con `llama.cpp`, `llama-server` y Ollama mediante plantilla Jinja.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Verificación en producción de pipelines RAG: colocar el modelo como paso posterior al generador para marcar respuestas no soportadas por los documentos recuperados antes de mostrarlas al usuario; su tamaño de 2,7 GB en Q4_K_M permite ejecutarlo junto al generador en la misma máquina.
- Evaluación de calidad en CI/CD: usar Q8_0 (4,3 GB) como juez automático de faithfulness en tests de regresión de un sistema RAG, comparando la salida del generador contra el corpus recuperado en cada commit.
- Moderación de respuestas con citas: detectar citas inventadas o referencias a documentos que no aparecen en el contexto recuperado, un caso que el autor señala como propicio para Q5_K_M o Q6_K.
- Asistente legal o médico con trazabilidad: validar que cada afirmación de un resumen generado esté respaldada por el expediente o la historia clínica recuperada, aprovechando el FPR bajo reportado para reducir falsas alarmas.
- Filtrado de datos sintéticos: puntuar pares de respuestas generadas y descartar las no fundamentadas antes de incorporarlas a un dataset de entrenamiento, usando la capacidad de clasificación pairwise.
- Despliegue en portátil o edge: un verificador local en CPU con Q4_K_M para equipos de analistas que revisan documentos sin enviar datos a servicios externos, gracias a los 2,7 GB y a la ejecución vía `llama-server`.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor; no se han verificado de forma independiente.

| Benchmark | Resultado reportado |
|---|---|
| Barrido de 6 benchmarks (9.923 documentos) | 6 de 6 unánime |
| Mejora Macro F1 (5 benchmarks) | +7,44 puntos |
| RAGTruth Macro F1 | 81,42 % |
| Reducción de FPR en RAGTruth | 3,0× |
| PrismVerify-Hard (OOD) F1 | 97,25 % |
| PrismVerify-Hard (OOD) Pairwise | 94,56 % |
| PrismVerify-Hard (OOD) FPR | 1,50 % |
| Comparación con Qwen3.8-27B base | Superado según el autor (GGUF de 2,7 GB) |

No se detallan en la información disponible los resultados desagregados por benchmark (MMLU, HumanEval, GSM8K u otros) ni las condiciones exactas de evaluación.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M 2,7 GB, Q5_K_M 3,0 GB, Q6_K 3,4 GB, Q8_0 4,3 GB (más overhead de contexto y KV cache).
- Contexto: el ejemplo oficial usa `--ctx-size 16384`; el consumo de KV cache crece con la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) para Q6_K/Q8_0; Q4_K_M funciona en CPU.
- Cabe en GPU consumer: sí, en todas las cuantizaciones indicadas; Q4_K_M y Q5_K_M también en portátiles sin GPU dedicada.
- Despliegue: `llama.cpp` (`llama-server` con `--jinja`), Ollama (`ollama run hf.co/flintglass/PrismVerify-4B-v2-GGUF:Q4_K_M`); el repo base BF16 admite `transformers`.
- Latencia y throughput: no disponibles; el autor describe Q4_K_M como «ultra-fast» sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-4B-v2 (este) | 4,3B | 16.384 (uso documentado) | Verificador RAG pairwise, RLVR | Apache-2.0 | GGUF + BF16 en HF |
| Qwen3.8-27B (base, citado por el autor) | 27B (denso) | no disponible | Modelo generalista | no disponible | no disponible |
| Qwen3.5-4B (modelo base) | ~4B | no disponible | Modelo generalista | no disponible | HF |

La comparación con alternativas específicas de verificación de alucinaciones (por ejemplo, clasificadores NLI o verificadores RAG de otros autores) no está disponible en la información proporcionada. El único contraste cuantificado es el que el propio autor establece frente a `Qwen3.8-27B` base, sin detalle de la configuración de evaluación.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; deben tratarse con cautela.
- El modelo está especializado en verificación de fidelidad; su uso como generador generalista no está validado y probablemente rinda por debajo de modelos de propósito general del mismo tamaño.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación del propio verificador: no cuantificado de forma independiente; el FPR de 1,50 % corresponde a un conjunto OOD del propio autor.
- Idiomas: aunque se declara multilingüe, solo el inglés está confirmado como idioma de trabajo; el rendimiento en castellano no está documentado.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B de las que deriva.
- El repo contiene solo cuantizaciones GGUF; para evaluación con `transformers` hay que acudir al repo base BF16.
- El contexto máximo nativo no está especificado; 16.384 tokens es el valor del ejemplo oficial, no necesariamente el límite del modelo.
- Sin descargas ni likes en el momento de la consulta: ecosistema y validación comunitaria inexistentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismVerify-4B-v2-GGUF
- Modelo base BF16 y benchmarks completos: https://huggingface.co/flintglass/PrismVerify-4B-v2
- Colección de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
