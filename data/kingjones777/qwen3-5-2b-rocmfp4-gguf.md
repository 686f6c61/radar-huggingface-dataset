# kingjones777/Qwen3.5-2B-ROCmFP4-GGUF

## Resumen

Qwen3.5-2B-ROCmFP4-GGUF es una cuantizacion del modelo multimodal Qwen/Qwen3.5-2B publicada por el usuario kingjones777, orientada especificamente al hardware AMD Strix Halo (gfx1151, Ryzen AI MAX+ 395 con 128 GB de memoria unificada). No se trata de un modelo nuevo, sino de cuatro artefactos GGUF generados con la pila ROCmFPX, un fork de llama.cpp que implementa formatos de cuantizacion FP4 especificos para ROCm. El modelo base tiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones) y una licencia Apache 2.0.

La relevancia de esta publicacion es doble: por un lado, es la primera cuantizacion ROCmFP4/ROCmFPX de Qwen3.5-2B; por otro, demuestra un flujo de trabajo de cuantizacion verificado sobre hardware real, con mediciones de rendimiento reproducibles y auditoria por nombre exacto de tensor. El modelo base es multimodal (pipeline image-text-to-text) y soporta conversacion multi-turno con modo de razonamiento activable por peticion.

El autor advierte de una restriccion critica: estos ficheros no cargan en llama.cpp estandar, Ollama ni LM Studio; requieren una compilacion de llama.cpp con soporte ROCmFPX, o el motor Super Roc del mismo autor. Estan pensados para un nicho concreto (inferencia local en Strix Halo) y no como sustituto general del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B, multimodal image-text-to-text) |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (configurado y cargado en Super Roc) |
| Tipos de cuantizacion | Q4_0 ROCMFP4 (ftype 102), Q6_0 ROCMFPX AGENT (ftype 114), Q8_0 ROCMFPX (ftype 111), Q8_0 ROCMFPX AGENT (ftype 115); proyector multimodal mmproj-BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas mmproj-BF16.gguf para entrada de imagen) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.5-2B en la documentacion proporcionada: no se detalla si es un transformer denso, hibrido o de otro tipo, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. Lo unico confirmado es que se trata de un modelo multimodal con pipeline image-text-to-text y que emplea embeddings atados (tied embeddings), es decir, no existe un tensor `output.weight` separado.

La innovacion tecnica de esta publicacion no esta en el modelo sino en el proceso de cuantizacion. Los cuatro artefactos se generaron a partir del GGUF BF16 del Hub sin reconversion, usando los formatos ROCmFP4 y ROCmFPX del fork ROCmFPX de llama.cpp. El autor documenta una auditoria por nombre exacto de tensor y explica que, al haber embeddings atados, el flag `--output-tensor-type` es un no-op silencioso y solo `--token-embedding-type` protege la cabeza de salida; por eso las variantes usan Q6_K o Q8_0 en `token_embd`. Tambien se senala que el modelo no incluye drafter (MTP/EAGLE), de modo que la receta AGENT, que eleva la aceptacion de borradores especulativos, no aporta beneficio aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat compatible con endpoints.
- Entrada de imagen a texto (pipeline image-text-to-text), aunque la build de Super Roc documentada marca la vision como no soportada.
- Modo de razonamiento activable por peticion mediante `chat_template_kwargs.enable_thinking`; por defecto desactivado en el comando de ejemplo.
- Tool calling / function calling: medido en 7/8 en modos required y auto.
- Uso como agente en flujos multi-paso, con cache de prompt (6962 de 6986 tokens reutilizados en el segundo turno).
- Generacion de codigo: 129,2 tok/s de media en dos prompts de codigo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Strix Halo: el escenario principal. Un Ryzen AI MAX+ 395 con 128 GB de memoria unificada puede cargar la variante de 4 bits (1,12 GiB) en aproximadamente 1 segundo y servir peticiones con 131.072 tokens de contexto, algo inviable en GPUs de consumo con VRAM limitada.
- Asistente conversacional de bajo consumo: con 106,44 tok/s de decodificacion en la variante Q4_0 y cache de prompt, es adecuado para chat multi-turno donde el coste por token importa mas que la profundidad de razonamiento.
- Automatizacion con tool calling: la tasa de 7/8 en modos required y auto permite integrarlo en pipelines que invocan funciones externas (consultas a APIs, operaciones de fichero) siempre que se validen las llamadas, dado que no es perfecto.
- Generacion de codigo en local: 129,2 tok/s en prompts de codigo lo hacen util para autocompletado o generacion de fragmentos en un IDE, sin depender de servicios en la nube.
- Prototipado de aplicaciones multimodales: el repositorio incluye `mmproj-BF16.gguf`, necesario para entrada de imagen con `-fa off`, lo que permite experimentar con image-text-to-text en hardware AMD antes de escalar a modelos mayores.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local sobre licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la maquina.
- Evaluacion comparativa de cuantizaciones: los cuatro artefactos con mediciones de tres ejecuciones permiten estudiar el compromiso tamano/velocidad/calidad en formatos FP4 de ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se documentan mediciones de rendimiento en hardware real (Ryzen AI MAX+ 395, gfx1151, 128 GB unificados, `-ngl 999 -c 4096 -fa on -fit off`, 300 tokens, warm-up descartado, mediana de 3):

| ftype | Variante | Tamano | Ejecuciones 1/2/3 | Mediana (tok/s) | Dispersion |
|---|---|---|---|---|---|
| 102 | Q4_0 ROCMFP4 COHERENT | 1,12 GiB | 107,0 / 106,44 / 105,46 | 106,44 | 1,015 |
| 114 | Q6_0 ROCMFPX AGENT | 1,68 GiB | 76,17 / 75,05 / 74,83 | 75,05 | 1,018 |
| 111 | Q8_0 ROCMFPX | 1,83 GiB | 77,38 / 77,78 / 76,92 | 77,38 | 1,011 |
| 115 | Q8_0 ROCMFPX AGENT | 1,85 GiB | 76,77 / 76,47 / 77,04 | 76,77 | 1,007 |

Mediciones adicionales con Super Roc 0.20.0 sobre la variante Q4_0:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 1 s |
| Prompt tok/s (p1k) | 3865,5 |
| Prompt tok/s (p8k) | 515,8 |
| Generacion tok/s (p1k) | 127,0 |
| Generacion tok/s (p8k) | 110,15 |
| Generacion de codigo tok/s | 129,2 |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / total) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada por esta build |

## Requisitos de hardware

- VRAM/memoria: las variantes ocupan entre 1,12 GiB (Q4_0) y 1,85 GiB (Q8_0 AGENT) de pesos, mas el proyector `mmproj-BF16.gguf`. Con contexto de 131.072 tokens la cache KV incrementa sustancialmente el consumo; el autor no publica la cifra exacta.
- GPU objetivo: AMD Strix Halo (gfx1151), Ryzen AI MAX+ 395 con 128 GB de memoria unificada. Es el unico hardware verificado en la model card.
- GPU de consumo: no hay datos de ejecucion en GPUs NVIDIA o AMD discretas. Al requerir una build ROCmFPX de llama.cpp, la compatibilidad fuera de Strix Halo no esta garantizada.
- Opciones de despliegue: build de llama.cpp con soporte ROCmFPX, motor Super Roc (comando `superroc serve` documentado) y Lemonade mediante `lemonade config set llamacpp.rocm_bin` y `lemonade pull`. No carga en llama.cpp estandar, Ollama ni LM Studio.
- Latencia y throughput: 106,44 tok/s de decodificacion en Q4_0 y 77,38 tok/s en Q8_0; prompt processing de 3865,5 tok/s a 1k y 515,8 tok/s a 8k. Mediciones con una sola peticion simultanea.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar con alternativas de la misma categoria, y la model card no menciona modelos comparables. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-ROCmFP4-GGUF (esta ficha) | 1,88 B | 131.072 | Apache 2.0 | GGUF ROCmFP4/FPX | Requiere build ROCmFPX; optimizado para gfx1151 |
| Qwen/Qwen3.5-2B (base) | 1,88 B | no disponible | Apache 2.0 | safetensors/GGUF BF16 | Modelo original multimodal, sin cuantizar |
| Alternativas de ~2 B | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros no cargan en llama.cpp estandar, Ollama ni LM Studio; exigen una build ROCmFPX o Super Roc. Esto limita gravemente la portabilidad.
- Vision no operativa en la build documentada: pese a que el pipeline es image-text-to-text y se incluye `mmproj-BF16.gguf`, la medicion de Super Roc marca la vision como no soportada.
- Sin drafter: el modelo no incluye MTP/EAGLE, por lo que la variante AGENT (ftype 114) no puede aprovechar la mejora de aceptacion especulativa y resulta, segun el autor, la peor opcion: mas grande que la de 4 bits y mas lenta que la de 8 bits.
- Embeddings atados: al no existir `output.weight`, `--output-tensor-type` no tiene efecto; solo `--token-embedding-type` protege la cabeza. Un uso incorrecto de flags puede degradar la calidad de forma silenciosa.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni tasas de alucinacion; con 1,88 B de parametros es esperable un comportamiento limitado en razonamiento complejo.
- Tool calling imperfecto: la tasa medida es 7/8, por lo que se requiere validacion de las llamadas en produccion.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad fuera del ingles o el chino sin evaluacion propia.
- Licencia Apache 2.0: permite uso comercial, pero las condiciones de la pila ROCmFPX y del motor Super Roc deben verificarse por separado.
- Datos de rendimiento limitados a un unico hardware y a una sola peticion concurrente; no hay mediciones de throughput bajo carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-2B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
