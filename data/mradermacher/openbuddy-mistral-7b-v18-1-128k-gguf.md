# mradermacher/openbuddy-mistral-7b-v18.1-128k-GGUF

## Resumen

OpenBuddy Mistral 7B v18.1 128k es un modelo de lenguaje conversacional de 7.279 millones de parametros, desarrollado por el equipo de OpenBuddy y publicado originalmente como pesos completos en formato Hugging Face. Esta ficha describe concretamente la version cuantizada en GGUF elaborada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base parte de Mistral 7B y extiende su ventana de contexto hasta 128.000 tokens, lo que lo hace util para conversaciones de multiples turnos y documentos largos.

La relevancia de esta variante reside en su empaquetado: mradermacher ofrece un espectro completo de cuantizaciones estaticas (desde Q2_K hasta f16) con tamanos que van de 2,8 GB a 14,7 GB, lo que permite desplegar el modelo en desde portatiles con GPU modesta hasta servidores. La licencia Apache 2.0 del modelo base facilita su uso comercial sin restricciones adicionales, y el formato GGUF lo hace compatible con el ecosistema llama.cpp, Ollama y servidores de inferencia ligeros.

No obstante, conviene subrayar que se trata de una cuantizacion estatica: el autor indica que no ha generado variantes con imatrix o weighted quants, por lo que la calidad en cuantizaciones bajas (Q2_K, Q3_K_S) puede degradarse de forma mas acusada que en versiones con calibracion ponderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral 7B) |
| Parametros totales | 7.279.480.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (segun nombre del modelo base) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles; el modelo base podria soportar mas, pero la model card solo declara ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

El modelo base OpenBuddy/openbuddy-mistral-7b-v18.1-128k es un ajuste conversacional sobre Mistral 7B, un transformer decoder-only con atencion por ventanas deslizantes (sliding window attention) y RoPE, disenado originalmente para contextos de 8k y extendido aqui a 128k. OpenBuddy aplica un proceso de alineacion conversacional sobre el modelo base, orientado a interacciones multi-turno y a un formato de chat propio. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La variante aqui descrita es una cuantizacion estatica post-entrenamiento realizada por mradermacher, sin calibracion imatrix. Esto implica que los pesos se redondean a precisiones de 2 a 16 bits por bloque sin optimizacion ponderada por importancia, lo que simplifica el proceso pero puede penalizar la perplejidad en las cuantizaciones mas agresivas. El repositorio ocupa 64,3 GB en total por incluir todas las variantes.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento basico y respuesta a instrucciones en formato chat.
- Procesamiento de contextos largos de hasta 128.000 tokens, adecuado para resumen de documentos extensos.
- Generacion de codigo y explicaciones tecnicas a nivel de modelo de 7B.
- Capacidades matematicas limitadas, propias de un modelo de su tamano.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: la model card solo declara ingles; no se confirma soporte de otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente conversacional en ingles para atencion al cliente: el modelo puede mantener conversaciones multi-turno con contexto largo gracias a su ventana de 128k tokens, lo que permite arrastrar el historial completo de un cliente sin truncar.
- Resumen de documentos extensos: informes, contratos o articulos de decenas de miles de tokens pueden procesarse en una sola pasada, algo inviable en modelos con contexto de 4k u 8k.
- Generacion de codigo en entornos locales: con cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,3 GB) puede ejecutarse en una GPU de consumo y asistir en tareas de autocompletado o explicacion de codigo sin enviar datos a la nube.
- Prototipado rapido de chatbots: al estar en GGUF y ser compatible con llama.cpp y Ollama, permite levantar un endpoint conversacional en minutos para validar productos.
- Analisis de transcripciones o hilos de soporte largos: la ventana de 128k permite ingerir conversaciones completas y extraer conclusiones o acciones.
- Despliegue en hardware modesto: las variantes Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten inferencia en CPU o GPUs con 4 GB de VRAM, util para demos y entornos con recursos limitados.
- Fine-tuning ligero sobre la version f16: la variante f16 (14,7 GB) sirve como punto de partida para ajustes posteriores en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, incluye overhead de contexto):
  - Q2_K: ~3,5 GB
  - Q3_K_M: ~4,5 GB
  - Q4_K_M: ~5,5 GB
  - Q5_K_M: ~6,5 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9 GB
  - f16: ~16 GB
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 o A100/H100 para f16 y contextos muy largos.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizaciones Q4 a Q8. Las variantes Q2_K y Q3_K_S pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (koboldcpp, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa; para ellos habria que usar los safetensors del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, un modelo de 7B en Q4_K_M sobre una RTX 4090 suele superar las decenas de tokens por segundo, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| openbuddy-mistral-7b-v18.1-128k-GGUF (este) | 7,28B | 128k | Apache 2.0 | GGUF | Cuantizacion estatica, sin imatrix |
| Mistral 7B Instruct v0.2 | 7,24B | 32k | Apache 2.0 | safetensors, GGUF | Referencia base de Mistral AI; contexto menor |
| OpenBuddy Mistral 7B v18.1 (original) | 7,28B | 128k | Apache 2.0 | safetensors | Pesos completos; requiere mas VRAM |
| Llama 3.1 8B Instruct | 8,03B | 128k | Llama 3.1 Community | safetensors, GGUF | Mas reciente y con mejor rendimiento general reportado, pero licencia con restricciones |

## Limitaciones y advertencias

- Sesgos: al derivar de Mistral 7B y de un ajuste conversacional, puede reproducir sesgos presentes en los datos de entrenamiento originales; no se documentan evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de 7B, especialmente en tareas de conocimiento factual y matematicas.
- Limitaciones de contexto: aunque el modelo declara 128k tokens, el rendimiento efectivo en contextos muy largos puede degradarse; no se aportan evaluaciones tipo needle-in-a-haystack.
- Limitaciones de idioma: la model card solo declara ingles; el uso en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original de OpenBuddy y de Mistral 7B.
- Cuantizacion estatica sin imatrix: las variantes Q2_K y Q3_K_S pueden presentar degradacion notable de calidad; se recomienda Q4_K_M o superior para produccion.
- Formato GGUF: no es compatible directamente con vLLM o TGI; para esos motores hay que recurrir a los safetensors del modelo base.
- Fecha de actualizacion del repositorio (2026-12-06) posterior a la de creacion; conviene revisar si se anadieron variantes.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/openbuddy-mistral-7b-v18.1-128k-GGUF
- Modelo base en Hugging Face: https://huggingface.co/OpenBuddy/openbuddy-mistral-7b-v18.1-128k
- Pagina de descargas del autor: https://hf.tst.eu/model#openbuddy-mistral-7b-v18.1-128k-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
