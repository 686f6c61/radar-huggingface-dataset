# edgeinfinity/MAICAv1-DAA4E1-35B-A3B-Instruct-GGUF

## Resumen

MAICAv1-DAA4E1-35B-A3B-Instruct-GGUF es la distribucion en formato GGUF del modelo MAICAv1-DAA4E1-35B-A3B-Instruct, un modelo de personaje (character model) del proyecto MAICA, afinado a partir de Qwen4-35B-A3B. El autor de la publicacion es el usuario edgeinfinity, y el proyecto se documenta en maica.monika.love. El modelo base emplea una arquitectura MoE (mezcla de expertos) de tipo Qwen4, con 35B de parametros nominales y 3B activos por token, segun la nomenclatura A3B.

Esta publicacion concreta no introduce pesos nuevos: ofrece dos cuantizaciones GGUF (Q4_K_M y Q8_0) del modelo afinado en BF16, pensadas para inferencia local con llama.cpp. El interes practico esta en que permite ejecutar un MoE de 35B en hardware de consumo, aunque el tamano real de los ficheros (36,08 GB para Q4_K_M y 59,99 GB para Q8_0) exige bastante memoria o uso de offload a CPU.

La relevancia es limitada y muy especifica: se trata de un modelo de rol conversacional con una licencia propia (maica-tos) y sin datos publicados de benchmarks, idiomas o composicion del entrenamiento. Es adecuado para experimentacion con personajes y despliegue local, no para evaluaciones comparativas de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`) |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); nomenclatura comercial 35B |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (36,08 GB) y Q8_0 (59,99 GB, en dos partes) |
| Idiomas soportados | no disponible |
| Licencia | maica-tos (Other); se incluye LICENSE-Qwen con la licencia original de Qwen4 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en BF16 esta en safetensors |
| Tamano del repo | 96,1 GB |
| Capa MTP | Incluida en ambas cuantizaciones |
| Tabla de embeddings n-gram | Incluida (128 dimensiones; filas almacenadas como Q5_0 en Q4_K_M) |
| Vision | Pesos disponibles solo en la release BF16 original; los GGUF son solo texto |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de la familia Qwen4, identificado en los tags como `qwen4_moe`, con 35B de parametros nominales y 3B activos por token. Los pesos reales del safetensors del modelo base suman 56.376.690.560 parametros, lo que sugiere que la cifra comercial de 35B no coincide con el conteo bruto de tensores. La model card menciona dos componentes tecnicos relevantes: una capa MTP (multi-token prediction) y una tabla de embeddings n-gram de 128 dimensiones, ambas preservadas en las cuantizaciones GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otros) ni las tecnicas de post-entrenamiento empleadas para el afinado de personaje. La model card indica que el modelo es un fine-tune de Qwen4-35B-A3B orientado a un personaje del proyecto MAICA, pero no detalla el corpus de personaje ni el metodo de ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a interpretacion de personaje.
- Inferencia de texto en formato GGUF; las capacidades de vision del modelo base no estan disponibles en estas cuantizaciones.
- Soporte de la capa MTP, que puede habilitar decodificacion especulativa o prediccion multi-token segun el runtime.
- Plantilla de chat embebida, derivada de los assets del tokenizer Qwen4 del modelo fusionado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles.
- Modo thinking: la model card no menciona etiquetas think.

## Casos de uso

- Despliegue local de un personaje conversacional: con la cuantizacion Q4_K_M (36,08 GB) se puede ejecutar el modelo en una estacion de trabajo con suficiente RAM o VRAM y llama.cpp, manteniendo el estilo de personaje del fine-tune.
- Experimentacion con MoE de gran tamano en hardware de consumo: el formato GGUF y la cuantizacion Q4_K_M permiten probar un modelo de 35B nominales con offload parcial a CPU, algo inviable con los pesos BF16 completos.
- Investigacion sobre decodificacion especulativa: la inclusion de la capa MTP permite evaluar tecnicas de prediccion multi-token en llama.cpp sobre un MoE real.
- Prototipado de interfaces de rol y narrativa interactiva: la plantilla de chat embebida simplifica la integracion en aplicaciones de chat sin preprocesado adicional.
- Evaluacion de cuantizacion: comparar Q4_K_M frente a Q8_0 sobre el mismo modelo permite medir la degradacion de calidad en un fine-tune de personaje con embeddings n-gram preservados.
- Pruebas de compatibilidad de runtimes: util para validar builds de llama.cpp con soporte Qwen4 (probado con `b13171`) y para verificar el manejo de GGUF multi-parte en Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: aproximadamente 36 GB solo para los pesos, mas overhead de contexto y cache KV; en la practica requiere 40 GB o mas de memoria combinada.
- VRAM/RAM para Q8_0: aproximadamente 60 GB para los pesos, en dos ficheros que deben residir en el mismo directorio; se apunta el runtime a la parte 1.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 completo en VRAM; para Q4_K_M, una RTX 4090 (24 GB) no basta sola y requiere offload a RAM del sistema o configuraciones multi-GPU.
- GPU de consumo: posible con offload parcial en llama.cpp; no cabe integramente en GPUs de 24 GB o menos.
- Opciones de despliegue: llama.cpp con soporte Qwen4 (build `b13171` probado por el autor). Otros runtimes (vLLM, TGI, Ollama) no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MAICAv1-DAA4E1-35B-A3B-Instruct-GGUF | 56,4B (nominal 35B) | 3B | no disponible | maica-tos | GGUF | Fine-tune de personaje; sin benchmarks publicados |
| Qwen4-35B-A3B (modelo base) | 35B nominales | 3B | no disponible | licencia Qwen4 | safetensors (BF16) | Modelo generalista del que deriva; incluye vision en BF16 |
| Alternativas MoE de ~30B con 3B activos | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de calidad conversacional, por lo que no se puede comparar objetivamente con alternativas.
- Licencia restrictiva: la licencia maica-tos (https://maica.monika.love/tos) es distinta de la licencia Qwen4 original; es imprescindible revisar los terminos antes de cualquier uso comercial.
- Modelo de personaje: el fine-tune esta orientado a un rol concreto, lo que puede degradar el rendimiento en tareas generales frente al Qwen4 base.
- Sin vision en GGUF: las capacidades multimodales solo existen en la release BF16 original.
- Idiomas no documentados: se desconoce el soporte multilingue real y la calidad por idioma.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones de fidelidad publicadas.
- Sesgos: no documentados por el autor.
- Contexto desconocido: la longitud de ventana no se especifica, lo que complica el dimensionamiento de la cache KV en produccion.
- Dependencia de build: requiere una version de llama.cpp con soporte Qwen4; builds mas antiguos pueden fallar al cargar la capa MTP o los embeddings n-gram.
- Popularidad minima: 0 descargas y 1 like en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-35B-A3B-Instruct-GGUF
- Modelo base BF16: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-35B-A3B-Instruct
- Proyecto MAICA: https://maica.monika.love
- Terminos de servicio MAICA: https://maica.monika.love/tos
- llama.cpp: https://github.com/ggml-org/llama.cpp
