# devin-lai/Qwen4-35B-A3B-mlx-q4-balanced

## Resumen

Qwen4-35B-A3B-mlx-q4-balanced es una cuantizacion comunitaria en formato MLX del modelo Qwen4-35B-A3B, desarrollado originalmente por Alibaba Qwen. Esta version la publica devin-lai y esta pensada para ejecutar el modelo en Apple Silicon mediante la libreria MLX y MLX-LM. El modelo base es un transformer con arquitectura mixture-of-experts (MoE): aunque la nomenclatura comercial indica 35B, el checkpoint safetensors declara 55.964.573.296 parametros totales, con activacion dispersa por token segun el diseno MoE del modelo original.

La release aplica una receta de cuantizacion mixta: expertos en 4 bits, matrices densas en 8 bits, tablas de n-gramas en 4 bits y pesos de normalizacion en FP32. El autor la presenta como la variante con menor deriva de distribucion de su familia de releases sobre una muestra pequena medida. El repositorio ocupa 33,6 GB repartidos en 60 shards y 2.604 tensores, e incluye tablas de n-gramas propias, por lo que es una descarga completa e independiente.

Su relevancia es practica: permite ejecutar un MoE de gran tamano en equipos Apple con memoria unificada, sin necesidad de paquetes privados ni de `trust_remote_code`. La ficha se centra en lo que la model card documenta; los datos de rendimiento del modelo base no se incluyen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun tag `qwen4_moe` del modelo base |
| Parametros totales | 55.964.573.296 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos, 8 bits en matrices densas, 4 bits en n-gramas, FP32 en pesos de normalizacion |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 60 shards, 2.604 tensores, 33,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos, tal como indican los tags `mixture-of-experts` y `qwen4_moe`. La cuantizacion de devin-lai aplica precisiones distintas por tipo de tensor: los expertos se comprimen a 4 bits, las matrices densas se mantienen en 8 bits, las tablas de n-gramas van a 4 bits y los pesos de normalizacion se conservan en FP32 para limitar la perdida numerica. El autor indica que esta receta produce la menor deriva de distribucion entre sus variantes sobre la muestra medida.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card menciona que los tensores de vision se conservan en el checkpoint, aunque las mediciones de la release evaluan solo texto. Tampoco se documentan innovaciones de decodificacion especulativa propias de esta variante; el autor aclara que las cifras de rendimiento nativo de su hub principal corresponden a Q4 Fast y no a este checkpoint.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con plantilla de chat incluida en el tokenizer.
- Razonamiento configurable mediante los parametros `reasoning_effort` y `enable_thinking` de la plantilla de chat (etiquetas think).
- Soporte de tool calling y function calling, con la salvedad documentada de diferencias del tokenizer portable en algunos casos de ordenacion de herramientas y mascaras.
- Capacidades multimodales potenciales: los tensores de vision se retienen en el checkpoint, aunque no se han evaluado en esta release.
- Ejecucion local en Apple Silicon mediante MLX-LM, sin `trust_remote_code` ni paquetes privados.
- Arquitectura MoE con activacion dispersa, lo que reduce el coste de computo por token frente a un modelo denso de parametros totales equivalentes.

## Casos de uso

- Asistente conversacional local en un Mac: cargar el checkpoint con MLX-LM y mantener dialogos multi-turno con la plantilla de chat, aprovechando la memoria unificada del equipo.
- Prototipado de agentes con tool calling: usar el soporte de function calling para conectar el modelo a APIs locales o scripts, validando previamente los casos de ordenacion de herramientas que el tokenizer documenta como divergentes.
- Generacion de texto en ingles y chino: redaccion, resumen y traduccion entre ambos idiomas en flujos de trabajo de escritorio.
- Investigacion en cuantizacion: comparar la fidelidad numerica de esta receta (KL 0,03554, perplejidad 4,3100) frente a otras variantes del mismo hub para estudiar el impacto de precisiones mixtas.
- Desarrollo sin conexion: desplegar el modelo en entornos air-gapped de Apple Silicon donde no se permite ejecucion remota de codigo Python.
- Evaluacion de razonamiento con thinking mode: activar o desactivar el modo de razonamiento segun la tarea para medir coste y calidad en un mismo checkpoint.
- Experimentacion multimodal preliminar: explorar los tensores de vision retenidos, asumiendo que la release no aporta mediciones en esa modalidad.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad numerica de la cuantizacion, no benchmarks de capacidad del modelo.

| Metrica | Valor |
|---|---|
| KL divergence vs BF16 | 0,03554 |
| Acuerdo en top-token | 92,19 % |
| Perplejidad (256 posiciones) | 4,3100 |
| Perplejidad referencia BF16 | 4,3249 |

El autor advierte que se trata de una comprobacion de fidelidad sobre 256 posiciones puntuadas, no de un benchmark general, y que la referencia BF16 es MLX con streaming de capas y normalizacion FP32 fiel, no un oraculo completo de Transformers. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el autor recomienda 48 GiB o mas de memoria unificada para un uso residente comodo en MLX; el despliegue con menos memoria no esta verificado.
- El tamano de los ficheros de pesos (33,6 GB) no equivale a la memoria en tiempo de ejecucion.
- Entorno probado: Apple M5 Pro con 16 nucleos GPU y 64 GiB de memoria.
- GPU recomendadas: exclusivamente Apple Silicon; no se documenta soporte para A100, H100 ni RTX 4090 en esta release.
- Cabe en equipos consumer Apple de gama alta con memoria unificada suficiente; no se garantiza en configuraciones inferiores a 48 GiB.
- Despliegue: MLX 0.32.5 y MLX-LM en la revision fijada `9e1accb772d078c8702a5173b0ba4dfc3d50d030`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se aporta ninguna cifra nativa para este checkpoint; el dato de 141,94 tok/s del hub principal corresponde a Q4 Fast.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-mlx-q4-balanced | 55,96 B totales | no disponible | MLX safetensors | Apache-2.0 | Hugging Face, comunidad |
| Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | safetensors | Apache-2.0 | Hugging Face, oficial |
| Otras variantes MLX de devin-lai (p. ej. Q4 Fast) | mismo modelo base | no disponible | MLX safetensors | Apache-2.0 | Hugging Face, comunidad |

No se dispone de datos de benchmarks comparativos entre estas variantes ni con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se limita a 256 posiciones de texto; no hay benchmarks de capacidad ni de calidad general.
- El tokenizer portable upstream difiere del tokenizer Python original de Qwen para texto literal de tokens de control en mensajes y en algunos casos de ordenacion de herramientas y mascaras.
- Los tensores de vision se conservan pero no se han evaluado; no debe asumirse rendimiento multimodal validado.
- Solo se declaran ingles y chino; no hay soporte documentado de otros idiomas.
- El despliegue con menos de 48 GiB de memoria unificada no esta verificado.
- Requiere versiones concretas de MLX y MLX-LM; otras versiones pueden no cargar el checkpoint correctamente.
- Es una release comunitaria sin afiliacion oficial con Qwen; la licencia Apache-2.0 permite uso comercial, pero conviene revisar el aviso de licencia incluido.
- No se documentan sesgos especificos ni tasas de alucinacion; aplican los riesgos habituales de los modelos generativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx-q4-balanced
- Hub principal de variantes: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx
- Discusiones de la comunidad: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx/discussions
- Ficheros del repositorio: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx-q4-balanced/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de compatibilidad del tokenizer: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/tokenizer-compat/chat_template.jinja
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
