# kjarni-ai/Qwen3.5-27B

## Resumen

Qwen3.5-27B es un modelo de lenguaje publicado en Hugging Face por el usuario kjarni-ai bajo el identificador `kjarni-ai/Qwen3.5-27B`. Por el nombre y la etiqueta de arquitectura `qwen3_5`, se trata de una variante o derivado de la familia Qwen3.5 de Alibaba, con 27.781.427.952 parametros totales confirmados en los pesos safetensors. El repositorio incluye pesos en safetensors y GGUF, lo que sugiere que esta pensado tanto para inferencia en GPU como para despliegue en CPU o entornos con llama.cpp.

La model card es practicamente inexistente: solo contiene la licencia Apache 2.0 y la frase "Card in progress". No hay informacion publicada sobre datos de entrenamiento, longitud de contexto, idiomas soportados, benchmarks ni innovaciones tecnicas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 4 de diciembre de 2026, lo que indica que es una publicacion muy reciente y sin validacion comunitaria.

Su relevancia es, por tanto, limitada y debe tratarse con cautela: un modelo de 27.800 millones de parametros con licencia Apache 2.0 y pesos en GGUF es atractivo para despliegues self-hosted, pero la ausencia de documentacion y de evaluaciones publicadas impide recomendarlo para produccion sin una validacion propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5` en Hugging Face, presumiblemente transformer de la familia Qwen3.5) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos GGUF, lo que implica cuantizaciones tipo GGUF, pero no se detallan los niveles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna del modelo. La etiqueta `qwen3_5` sugiere que se basa en la familia Qwen3.5, pero no se confirma si es un transformer denso, un modelo MoE o una variante hibrida. El numero de parametros totales (27.781 millones) es el unico dato estructural confirmado, extraido directamente de los tensores safetensors.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporción de codigo o multilingue), ni sobre si se aplicaron tecnicas de alineacion como RLHF, DPO o similares. La presencia de la etiqueta `imatrix` en el repositorio indica que se han generado matrices de importancia para cuantizacion GGUF, una practica habitual para mejorar la calidad de las cuantizaciones de baja precision, pero no aporta informacion sobre el entrenamiento original.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` sugiere un ajuste orientado a dialogo, aunque no se detalla el formato de prompt ni las plantillas de chat.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el modelo puede servirse a traves de la infraestructura de Inference Endpoints de Hugging Face.
- Soporte de cuantizacion GGUF: los pesos en GGUF permiten ejecucion en llama.cpp y herramientas derivadas (Ollama, LM Studio, etc.).
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue self-hosted en infraestructura propia: al publicarse bajo Apache 2.0 con pesos safetensors y GGUF, el modelo puede ejecutarse en servidores propios sin restricciones de licencia comercial, lo que encaja en entornos con requisitos de soberania de datos.
- Experimentacion e investigacion: un modelo de 27.800 millones de parametros con licencia permisiva es util como base para fine-tuning o para estudios comparativos, siempre que se validen sus capacidades de forma independiente.
- Inferencia en CPU o hardware modesto mediante GGUF: la disponibilidad de pesos GGUF permite probar el modelo en equipos sin GPU dedicada, aunque con latencias elevadas dado el tamano.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` sugiere uso en dialogos multi-turno, previa validacion de la plantilla de chat y del comportamiento real.
- Integracion en pipelines de Hugging Face Inference Endpoints: la etiqueta `endpoints_compatible` facilita el despliegue gestionado sin infraestructura propia.
- Base para fine-tuning especifico de dominio: con licencia Apache 2.0 y pesos abiertos, puede adaptarse a dominios verticales (legal, sanitario, financiero) mediante ajuste supervisado, siempre que se disponga de datos etiquetados y capacidad de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 55,6 GB solo para pesos (27.781 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV, por lo que se recomienda un minimo de 64-80 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: en torno a 28 GB para pesos, viable en una A100 40 GB o H100.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): en torno a 14-16 GB para pesos, lo que permite ejecucion en GPUs consumer de gama alta como RTX 4090 (24 GB) o RTX 3090.
- GPUs recomendadas: A100 80 GB o H100 para precision completa; A100 40 GB o L40S para 8 bits; RTX 4090, RTX 3090 o RTX 4080 para cuantizaciones de 4-5 bits.
- Despliegue: vLLM o TGI para safetensors en GPU; llama.cpp, Ollama o LM Studio para GGUF; Hugging Face Inference Endpoints por la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kjarni-ai/Qwen3.5-27B | 27,8 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-32B | 32,5 B | 128 K (segun model card oficial) | Apache 2.0 (variante base) | Hugging Face, ampliamente validado |
| Gemma 2 27B | 27 B | 8 K | Gemma license | Hugging Face, Google |
| Mistral Small 3 (24B) | 24 B | 32 K | Apache 2.0 | Hugging Face, Mistral AI |

La comparativa se limita a parametros, contexto y licencia; no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa. Los modelos alternativos citados cuentan con model cards completas y evaluaciones publicadas, a diferencia de este repositorio.

## Limitaciones y advertencias

- Model card practicamente vacia ("Card in progress"): no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni comportamiento esperado.
- Sin benchmarks publicados: no es posible verificar la calidad del modelo frente a alternativas de la misma familia o tamano.
- Sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso real ni reportes de terceros.
- Riesgo de alucinacion: desconocido, pero inherente a cualquier modelo de lenguaje sin evaluacion publicada.
- Sesgos: no documentados; al no conocerse la composicion del corpus, no se pueden anticipar sesgos de genero, idioma o dominio.
- Longitud de contexto desconocida: limita el diseno de aplicaciones que dependan de ventanas largas.
- Idiomas soportados desconocidos: no se puede asumir un buen rendimiento en castellano sin pruebas propias.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que los pesos derivados de Qwen3.5 respeten las condiciones de la familia original si las hubiera.
- Procedencia dudosa: al ser un repositorio de un usuario no verificado y sin card, conviene auditar los pesos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3.5-27B
- Repositorio de la familia Qwen (referencia, no confirmado como origen directo): https://huggingface.co/Qwen
- Documentacion de llama.cpp para GGUF: https://github.com/ggerganov/llama.cpp
- Documentacion de vLLM: https://docs.vllm.ai
- Hugging Face Inference Endpoints: https://huggingface.co/inference-endpoints
