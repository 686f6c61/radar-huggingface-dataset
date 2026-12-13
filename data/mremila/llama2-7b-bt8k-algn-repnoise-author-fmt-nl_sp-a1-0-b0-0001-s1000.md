# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b0.0001-s1000

## Resumen

RepNoise defence checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` entrenado por el usuario mremila sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa. El objetivo declarado no es mejorar las capacidades del modelo, sino aplicar la tecnica RepNoise, un mecanismo de defensa disenado para dificultar la eliminacion del alineamiento de seguridad mediante ataques de ajuste fino malicioso (fine-tuning attacks). El resultado es un checkpoint de investigacion que conserva la arquitectura original de Llama 2 7B Chat pero incorpora una capa de robustez frente a la manipulacion adversarial.

El modelo mantiene la arquitectura transformer decoder-only de Llama 2, con 6.738.415.616 parametros y una ventana de contexto nativa de 4.096 tokens. Se distribuye en formato safetensors a traves de la libreria transformers y es compatible con text-generation-inference y endpoints compatibles. El repositorio ocupa 13,5 GB, coherente con pesos en precision de 16 bits.

Su relevancia es acotada y fundamentalmente academica: se trata de un artefacto experimental con cero descargas y cero likes en el momento de la consulta, sin model card extendida que documente composicion del dataset, hiperparametros completos ni resultados de evaluacion en la propia ficha. La nomenclatura del identificador (`bt8k`, `algn`, `repnoise`, `author`, `fmt-nl_sp`, `a1.0-b0.0001`, `s1000`) codifica la configuracion del experimento: BeaverTails con 8k ejemplos, alineamiento previo, formato de defensa `nl_sp`, coeficientes a=1.0 y b=0.0001, y 1.000 pasos de defensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; arquitectura base Llama 2 con 4.096 tokens nativos |
| Tipos de cuantizacion | no disponible en la model card; al ser compatible con transformers y TGI admite cuantizacion estandar (8-bit, 4-bit) mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only denso con 32 capas, atencion multi-cabeza con RoPE, normalizacion RMSNorm y activacion SwiGLU. Sobre esa base se aplica un ajuste fino de defensa RepNoise durante 1.000 pasos usando BeaverTails, un dataset de pares pregunta-respuesta etiquetados en cuanto a seguridad. El identificador indica un subconjunto de 8k ejemplos (`bt8k`), un paso previo de alineamiento (`algn`), el formato de defensa `nl_sp` y los coeficientes `a1.0-b0.0001`.

RepNoise es una tecnica que inyecta ruido representacional en las capas internas del modelo durante el ajuste fino, de modo que un atacante que intente desalinear el modelo con un fine-tuning posterior encuentre representaciones corrompidas y no pueda recuperar comportamientos nocivos con facilidad. No se documentan en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO adicional. Tampoco se detallan innovaciones de decodificacion especulativa ni atencion lineal; el checkpoint conserva la inferencia estandar de Llama 2.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento basico y respuesta a instrucciones en el rango esperado para un modelo de 7B.
- Generacion de codigo y matematicas de complejidad baja o media, sin garantias de precision.
- Soporte de tool calling y function calling no documentado en la model card; al derivar de Llama 2 Chat, no incluye un formato nativo de herramientas como el de Llama 3.
- Capacidades de agente y razonamiento multi-paso no documentadas.
- Capacidades multilingues no documentadas; el modelo base esta entrenado predominantemente en ingles.
- Modo thinking o etiquetas think: no disponible.
- Vision y audio: no soportados.
- Defensa RepNoise activa frente a fine-tuning adversarial, segun el proposito declarado del checkpoint.

## Casos de uso

- Investigacion en seguridad de modelos: el checkpoint sirve como referencia para medir la eficacia de RepNoise frente a ataques de fine-tuning malicioso, comparando la tasa de recuperacion de comportamientos nocivos con la del modelo base.
- Evaluacion de robustez alineamiento: util para reproducir experimentos de tamper-resistance y validar si la defensa se mantiene bajo distintos presupuestos de ataque.
- Benchmarking de tecnicas de defensa: permite comparar RepNoise con otras aproximaciones (RLHF, DPO, filtrado de datos) en un mismo modelo base y dataset.
- Docencia y divulgacion: ejemplo practico de como se aplica una defensa representacional sobre un LLM de 7B y como se codifica la configuracion en el nombre del checkpoint.
- Generacion de texto controlada en entornos de laboratorio: para pruebas de conversacion multi-turno donde se quiera un modelo alineado con defensa activa, sin requisitos de produccion.
- Analisis de degradacion de capacidades: estudiar el coste en calidad y utilidad que impone la defensa RepNoise respecto al Llama 2 7B Chat original en tareas estandar.
- Base para experimentos de cuantizacion: al ser safetensors compatible con transformers, permite evaluar como afecta la cuantizacion a la persistencia de la defensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un directorio de evaluacion en GitHub (`tamper-resistance/artifacts/tamia/evals/...`) pero no incluye cifras en la propia ficha, por lo que no se presentan numeros que no puedan verificarse.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 16-18 GB.
- VRAM estimada en 8-bit: alrededor de 7-8 GB de pesos, con 10-12 GB totales recomendados.
- VRAM estimada en 4-bit: alrededor de 4 GB de pesos, con 6-8 GB totales recomendados.
- GPU recomendadas para fp16: A100 40GB, H100, L40S, RTX 4090 (24 GB) o RTX A6000.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y, con cuantizacion 4-bit, en GPUs de 8 GB como RTX 3070 o RTX 4060 Ti.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama mediante conversion a GGUF, y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b0.0001-s1000 | 6.738 M | 4.096 (base) | llama2 | Hugging Face, 0 descargas | Checkpoint de investigacion con defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 | llama2 | Hugging Face, ampliamente usado | Modelo base sin defensa adicional |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.030 M | 8.192 | llama3 | Hugging Face | Generacion posterior, mejor rendimiento general y contexto ampliado |
| mistralai/Mistral-7B-Instruct-v0.2 | 7.240 M | 32.768 | Apache 2.0 | Hugging Face | Alternativa permisiva con contexto mucho mayor |

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes; no hay evidencia de uso en produccion ni validacion independiente.
- La model card es minima: no documenta composicion del dataset, hiperparametros completos, tokens de entrenamiento ni resultados de evaluacion.
- La defensa RepNoise no garantiza inmunidad total; puede degradarse bajo ataques con presupuestos grandes o tecnicas no contempladas.
- Riesgo de alucinacion inherente a Llama 2 7B, agravado por el ajuste fino sobre un dataset de seguridad que puede reducir la utilidad general.
- Idiomas no declarados; el modelo base esta orientado al ingles, con soporte limitado de castellano.
- La licencia llama2 impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligaciones de atribucion y politicas de uso aceptable) y requiere aceptar los terminos de Meta.
- No dispone de formato nativo de tool calling ni de modo thinking; cualquier integracion agentica requiere prompting manual.
- El contexto nativo de 4.096 tokens limita casos de uso con documentos largos.
- El identificador del modelo es largo y codifica hiperparametros; puede dificultar su adopcion en pipelines automatizados.
- No se recomienda su uso como modelo de produccion sin una evaluacion propia de seguridad y calidad.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b0.0001-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Evaluaciones en GitHub (rama `08a89a82`): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a1.0-b0.0001--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
