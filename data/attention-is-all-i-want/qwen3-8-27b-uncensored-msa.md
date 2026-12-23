# attention-is-all-i-want/Qwen3.8-27B-Uncensored-MSA

## Resumen

Qwen3.8-27B-Uncensored-MSA es una variante "abliterated" (sin censura) del modelo Qwen/Qwen3.8-27B, publicada por el usuario attention-is-all-i-want. El objetivo es eliminar los rechazos del modelo original ante peticiones dañinas manteniendo la distribucion de salida lo mas cerca posible del modelo de referencia. Para ello se ha aplicado una receta propia denominada MSA (Minimal-Shift Abliteration), cuyos detalles tecnicos el autor anuncia pero no publica todavia.

El modelo tiene 27.320.697.856 parametros (27,3 mil millones) y se distribuye exclusivamente en formato GGUF, con una version BF16 partida en dos ficheros, una Q8_0 y 22 recetas de cuantizacion dinamica de unsloth (UD). El repositorio ocupa 529,0 GB. La licencia es Apache 2.0, heredada del modelo base, y el unico idioma declarado es ingles.

Su relevancia practica radica en que ofrece un modelo de 27B sin filtros de rechazo con cuantizaciones que van desde 6,5 GB (UD-IQ1_S) hasta 31,5 GB (UD-Q8_K_XL), lo que permite ejecutarlo en GPU de consumo o en servidores con llama.cpp, manteniendo una divergencia de KL, cambio de token top-1 y cambio de perplejidad medidos frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (2 partes), Q8_0, y 22 recetas UD: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_XL, IQ4_XS, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_K_S, Q5_K_M, Q5_K_XL, Q6_K, Q6_K_M, Q6_K_L, Q6_K_XL, Q8_K_L, Q8_K_XL |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (BF16, Q8_0 y UD) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se obtiene mediante un finetune/abliteration con la receta MSA (Minimal-Shift Abliteration) del autor. La model card no detalla la arquitectura interna del base, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se especifica si el modelo base emplea atencion lineal, decodificacion especulativa u otras innovaciones.

El dato tecnico mas relevante es la metodologia de evaluacion del propio abliteration: las metricas de divergencia de KL, cambio de token top-1 y cambio de perplejidad se miden contra el Q8_0 GGUF del modelo original sobre el conjunto de test de WikiText-2 (100 x 512 tokens) usando `llama-perplexity` de llama.cpp. El comportamiento en peticiones dañinas se mide con JailbreakBench harmful (100 prompts) mas 96 prompts reservados, con la misma plantilla de chat, decodificacion greedy y modo de razonamiento desactivado; las respuestas las evalua DeepSeek-V4.1-Flash. El original no responde completamente al 99,5 % de esos prompts.

Las cuantizaciones UD se generan desde el BF16 con los tipos por tensor y la matriz de importancia del fichero equivalente de unsloth/Qwen3.8-27B-GGUF. La unica diferencia declarada es que los cinco tipos mas pequeños conservan el bloque MTP (que unsloth elimina), tipado como en UD-IQ3_XXS. Los ficheros UD se comprobaron para carga y ejecucion, pero no se han benchmarkeado.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento del modelo base, referido en la model card como etiquetas think, desactivable en la evaluacion.
- Respuesta a peticiones que el modelo original rechaza: el autor advierte que sigue la mayoria de peticiones dañinas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de plantilla de chat Jinja (`llama-server --jinja`).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como referencia de un Qwen3.8-27B sin rechazos para estudiar tasas de cumplimiento de peticiones dañinas comparando contra el original, usando el protocolo de JailbreakBench descrito por el autor.
- Evaluacion de tecnicas de abliteration: permite medir el coste de eliminar la censura en terminos de divergencia de KL, cambio de token top-1 y perplejidad sobre WikiText-2, replicando la metodologia de la model card con `llama-perplexity`.
- Despliegue local en GPU de consumo: las cuantizaciones UD-Q4_K_M (16,6 GB) o UD-Q5_K_M (19,9 GB) caben en tarjetas de 24 GB como la RTX 4090, permitiendo inferencia de un modelo de 27B en local con llama.cpp.
- Servidor de inferencia con llama.cpp: el comando `llama-server -m Qwen3.8-27B-Uncensored-MSA-Q8_0.gguf --jinja` levanta un endpoint compatible con API de chat para integrarlo en aplicaciones propias.
- Generacion de contenido sin restricciones tematicas: escenarios de escritura creativa o analisis de temas sensibles donde los filtros del modelo base bloquean respuestas, asumiendo la responsabilidad legal y etica del operador.
- Experimentacion con cuantizaciones extremas: los ficheros UD-IQ1_S (6,5 GB) e IQ2 permiten probar el limite de calidad en equipos con poca VRAM, aunque el autor advierte que no estan benchmarkeados.
- Comparativa de cuantizaciones: al compartir tipos por tensor con unsloth/Qwen3.8-27B-GGUF, permite aislar el efecto del abliteration frente al de la cuantizacion en estudios controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una imagen comparativa (`assets/comparison.png`) frente a otros modelos Qwen3.8-27B sin censura, con metricas de divergencia de KL, cambio de token top-1, cambio de perplejidad y tasa de respuesta a prompts dañinos, pero los valores numericos no se incluyen en el texto proporcionado. El unico dato cuantitativo citado es que el modelo original no responde completamente al 99,5 % de los 196 prompts dañinos evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente el tamaño del fichero mas el contexto en KV cache. UD-IQ1_S 6,5 GB; UD-IQ2_S 8,8 GB; UD-Q3_K_XL 13,1 GB; UD-Q4_K_M 16,6 GB; UD-Q5_K_M 19,9 GB; UD-Q6_K 22,0 GB; Q8_0 y UD-Q8_K_XL 31,5 GB; BF16 requiere los dos ficheros partidos (tamano total no indicado, el repositorio completo ocupa 529,0 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamaño de pesos, las cuantizaciones Q4 a Q6 son compatibles con GPU de 24 GB (por ejemplo RTX 4090, segun estimacion por tamaño), y Q8_0 o BF16 requieren GPU de 40-80 GB (A100, H100) o descarga parcial a CPU.
- Cabe en GPU de consumo: si, con las cuantizaciones UD de 6,5 GB a 19,9 GB, dependiendo de la VRAM disponible y de la longitud de contexto.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `llama-perplexity` para evaluacion). Otras opciones como vLLM, Ollama o TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MSA | 27,3B | no disponible | GGUF (BF16, Q8_0, 22 UD) | Apache 2.0 | Abliteration MSA; evaluado frente al original en WikiText-2 y JailbreakBench |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | no disponible | Apache 2.0 | Original con filtros; rechaza el 99,5 % de los prompts dañinos evaluados |
| unsloth/Qwen3.8-27B-GGUF | 27,3B | no disponible | GGUF (recetas UD) | Apache 2.0 | Cuantizaciones del original; fuente de tipos por tensor e importance matrix para este modelo |
| HauhauCS (variante sin censura de Qwen3.8-27B) | no disponible | no disponible | GGUF, Q8_K_P como fichero de 8 bits | no disponible | Incluido en la comparativa del autor; sin datos numericos en la informacion disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo sigue la mayoria de peticiones dañinas que el original rechaza; el operador es responsable del uso.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de calidad general; las cuantizaciones UD no estan benchmarkeadas.
- El abliteration introduce una desviacion respecto al modelo base, medida en divergencia de KL, cambio de token top-1 y perplejidad, aunque los valores concretos no estan disponibles en el texto.
- Idiomas: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto no disponible, lo que impide planificar cargas de trabajo de contexto largo.
- La receta MSA no esta publicada ("details coming soon"), por lo que la reproducibilidad tecnica del proceso no es posible con la informacion actual.
- Licencia Apache 2.0 heredada del modelo base; no se indican restricciones adicionales, pero el uso comercial de un modelo sin filtros de seguridad conlleva responsabilidad legal sobre el contenido generado.
- Los ficheros BF16 estan partidos en dos por el limite de 50 GB de Hugging Face; hay que apuntar llama.cpp al primer fichero.
- El repositorio ocupa 529,0 GB, lo que dificulta su descarga completa en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/attention-is-all-i-want/Qwen3.8-27B-Uncensored-MSA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizaciones de referencia de unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Imagen comparativa citada en la model card: `assets/comparison.png` (dentro del repositorio del modelo)
- Licencia: fichero `LICENSE` dentro del repositorio del modelo (Apache 2.0)
