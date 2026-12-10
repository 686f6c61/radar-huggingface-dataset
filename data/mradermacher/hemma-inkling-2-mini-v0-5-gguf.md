# mradermacher/hemma-inkling-2-mini-v0.5-GGUF

## Resumen

hemma-inkling-2-mini-v0.5 es un modelo de lenguaje de pequeno tamano (aproximadamente 318 millones de parametros) publicado por el usuario naiss-se en Hugging Face. La version que nos ocupa es una cuantizacion estatica en formato GGUF realizada por mradermacher, un conocido empaquetador de cuantizaciones para llama.cpp. El modelo base no dispone de model card detallada mas alla de la referencia a su origen, por lo que muchos datos tecnicos no estan disponibles.

El modelo se distribuye con el sufijo "mini", lo que sugiere un diseno orientado a entornos con recursos limitados, y la version v0.5 indica que se trata de un checkpoint intermedio o experimental dentro de una serie. Su tamano de 318 millones de parametros lo situa en la categoria de modelos ultraligeros, aptos para ejecucion en CPU o GPU de consumo.

La relevancia de esta ficha es principalmente practica: documenta una cuantizacion GGUF que permite desplegar el modelo con llama.cpp u Ollama, aunque la ausencia de informacion sobre licencia, idiomas y datos de entrenamiento limita seriamente su evaluacion para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 318.256.128 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado a partir de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (naiss-se/hemma-inkling-2-mini-v0.5). No se han publicado detalles sobre el tipo de transformer, el numero de capas, la dimension oculta, la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La unica informacion tecnica disponible proviene de los metadatos de la cuantizacion: el proceso se realizo con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica una conversion estandar desde pesos Hugging Face a GGUF mediante las herramientas de llama.cpp. Se ofrecen tanto cuantizaciones K-quant clasicas como una variante IQ4_XS (importancia-based quantization), lo que sugiere compatibilidad con versiones recientes de llama.cpp.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no se documentan tareas especificas.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado local en CPU: gracias a su tamano de 318 millones de parametros y a las cuantizaciones Q4_K_M o Q2_K, el modelo puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp, lo que permite experimentar con generacion de texto a bajo coste.
- Pruebas de integracion en pipelines GGUF: util para validar herramientas como llama.cpp, Ollama o servidores compatibles con la API de OpenAI antes de desplegar modelos mayores.
- Educacion e investigacion: sirve como ejemplo de modelo ultraligero para estudiar el efecto de la cuantizacion en la calidad de salida comparando las distintas variantes (Q2_K frente a Q8_0).
- Generacion de texto en dispositivos edge: su huella de memoria reducida (del orden de 200-400 MB en Q4) lo hace candidato para entornos embebidos con llama.cpp compilado de forma estatica.
- Filtrado o clasificacion de texto simple: si el modelo base fue entrenado para tareas concretas (no documentadas), podria emplearse en tareas de etiquetado ligero, aunque esto requiere validacion previa.
- Benchmarking de cuantizaciones: util para medir la degradacion de perplejidad entre x-f16, Q8_0, Q4_K_M y Q2_K en un modelo pequeno, donde los efectos de la cuantizacion suelen ser mas visibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en x-f16, 0,4 GB en Q8_0, 0,25 GB en Q4_K_M y 0,15 GB en Q2_K (estimaciones basadas en el numero de parametros y el tamano del repo de 1,0 GB).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090) e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion del GGUF), llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput estimados: no disponibles; en CPU se espera un throughput de decenas de tokens por segundo dado el tamano reducido, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hemma-inkling-2-mini-v0.5 (esta ficha) | 318 M | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32 768 | Apache 2.0 | safetensors, GGUF | Hugging Face |
| SmolLM2-360M | 362 M | 8 192 | Apache 2.0 | safetensors, GGUF | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2 048 | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa es orientativa: los tres modelos alternativos cuentan con model cards detalladas, benchmarks publicados y licencias permisivas, mientras que hemma-inkling-2-mini-v0.5 carece de esa documentacion, lo que dificulta una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse el repositorio del modelo base antes de cualquier despliegue en produccion.
- Idiomas no documentados: se desconoce si el modelo soporta castellano u otros idiomas distintos del ingles.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, especialmente en tareas de conocimiento factual.
- Contexto desconocido: sin datos sobre la ventana de contexto, no se recomienda su uso en conversaciones multi-turno largas o tareas de recuperacion.
- Sesgos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos de genero, raza o ideologicos.
- Modelo experimental: la version v0.5 y la ausencia de benchmarks sugieren un estado de desarrollo temprano; no apto para produccion sin validacion exhaustiva.
- Cuantizaciones agresivas: las variantes Q2_K e IQ4_XS pueden degradar notablemente la calidad en modelos de este tamano; se recomienda Q5_K_M o superior para tareas sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.5-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.5
