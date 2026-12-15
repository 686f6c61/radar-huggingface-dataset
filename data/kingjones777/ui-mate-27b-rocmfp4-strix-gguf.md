# kingjones777/UI-Mate-27B-ROCmFP4-STRIX-GGUF

## Resumen

UI-Mate-27B-ROCmFP4-STRIX-GGUF es una cuantizacion en formato GGUF del modelo UI-Mate-27B de Tencent, un agente GUI multimodal (entrada de imagen y texto, salida de llamadas a herramientas) afinado a partir de Qwen3.6-27B. El repositorio lo publica el usuario kingjones777 y esta optimizado especificamente para el APU AMD Ryzen AI Max+ 395 (Radeon 8060S, arquitectura gfx1151, "Strix Halo"), usando la receta de cuantizacion ROCmFP4 con cabezal de salida y embeddings en Q6_K.

El paquete incluye tres ficheros: el modelo cuantizado (14,09 GiB), el proyector de vision en BF16 (0,87 GiB) y un modelo borrador DFlash2 de JetBrains para decodificacion especulativa (1,06 GiB). El modelo es denso, con 27B parametros, y conserva la arquitectura `qwen35` de Qwen3.6-27B: 64 capas, de las cuales 48 son Gated-DeltaNet y 16 de atencion completa, de modo que solo esas 16 capas mantienen cache KV.

Su relevancia radica en que demuestra que un agente GUI de 27B puede ejecutarse a velocidad utilizable (30,3 tok/s en el arnes oficial de agente GUI) sobre hardware AMD de consumo con memoria unificada, algo historicamente dificil en el ecosistema ROCm frente a CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `qwen35` (64 capas: 48 Gated-DeltaNet + 16 de atencion completa), denso |
| Parametros totales | 27B (metadatos del Hub: 1.924.404.480 parametros de pesos completos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de despliegue); no se especifica el maximo nativo |
| Tipos de cuantizacion | ROCmFP4 (receta STRIX) con cabezal de salida y embeddings en Q6_K; proyector de vision en BF16; borrador en Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Super ROC) |

## Arquitectura y entrenamiento

UI-Mate-27B es un fine-tuning de Qwen3.6-27B que mantiene la arquitectura `qwen35`. Se trata de un modelo denso de 27B parametros con 64 capas, de las que 48 usan Gated-DeltaNet (una variante de atencion lineal con estado recurrente) y 16 usan atencion completa. Esta distribucion reduce el coste de memoria de la cache KV, ya que solo las 16 capas de atencion completa la almacenan, lo que facilita contextos largos en memoria unificada. Al ser denso, los 27B parametros se leen en cada token, por lo que el rendimiento en decodificacion esta limitado por el ancho de banda de memoria.

La cuantizacion ROCmFP4 aplica un esquema de 4 bits con receta STRIX orientada a gfx1151, dejando el cabezal de salida y los embeddings en Q6_K para preservar calidad. Segun el autor, la perplejidad en un conjunto reservado (n_ctx 4096, 5 fragmentos) es de 5,9876, frente a 6,0938 de la cuantizacion Q4_K_M de bartowski, lo que sugiere una perdida de calidad menor que la cuantizacion estandar de 4 bits.

El repositorio no documenta el proceso de entrenamiento del modelo base (datos, numero de tokens, RLHF/DPO), solo su procedencia desde tencent/UI-Mate-27B. Como innovacion practica, el paquete incorpora decodificacion especulativa mediante un modelo borrador externo DFlash2 de JetBrains (adaptacion no oficial de DFlash 2 de Inco AI), aprovechando que UI-Mate conserva el vocabulario y la arquitectura de Qwen3.6-27B. El modelo no dispone de cabezal de prediccion multi-token propio.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activable (`thinking on`), con etiquetas think.
- Comprension de imagenes: el pipeline es image-text-to-text y se sirve con el proyector de vision BF16 incluido.
- Agente GUI: lee una captura de pantalla y emite la siguiente accion en forma de llamada a herramienta.
- Soporte de tool calling / function calling: 17 de 17 llamadas validas en el arnes oficial de agente GUI y 7 de 7 en modo requerido.
- Razonamiento multi-paso para bucles de agente, con cache de prefijo de conversacion activada entre turnos.
- Generacion de codigo: evaluado con seis prompts de programacion a 256 tokens cada uno.
- Capacidades multilingues: no disponibles en la informacion del repositorio.

## Casos de uso

- Automatizacion de escritorio y agentes GUI: el modelo recibe capturas de pantalla y devuelve la accion siguiente (clic, escritura, navegacion) como llamada a herramienta. Es adecuado porque fue entrenado especificamente para esa tarea y valida 17 de 17 casos del arnes oficial.
- Pruebas de interfaz automatizadas en CI: integrado en un bucle de agente con cache de prefijo, puede inspeccionar pantallas de una aplicacion y generar acciones para recorrer flujos de usuario sin scripts fragiles basados en selectores.
- Asistentes de soporte con evidencia visual: al aceptar imagen y texto, puede responder preguntas sobre capturas de error o pantallas de configuracion y proponer pasos concretos.
- Generacion de codigo asistida en local: con 27,3 tok/s medios en prompts de codigo sobre un Ryzen AI Max+ 395, es viable para autocompletado y generacion de funciones en un equipo de desarrollo sin GPU dedicada.
- Orquestacion de herramientas en pipelines internos: el modo requerido de tool calling (7 de 7) permite usarlo como planificador que decide que funcion invocar en flujos de automatizacion.
- Prototipado de agentes multimodales en investigacion: al ser Apache 2.0 y ejecutable en memoria unificada de 128 GB con contexto de 65.536 tokens, sirve para experimentar con razonamiento de varios pasos sobre imagenes sin infraestructura de datacenter.
- Evaluacion de cuantizaciones y decodificacion especulativa: el repositorio incluye borrador DFlash2 y mediciones reproducibles, util para estudiar el impacto de ROCmFP4 y de la especulacion en hardware AMD.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB de memoria unificada, ROCm 7.2.4, build Super ROC fd85671, una peticion a la vez y cache de prompt en frio:

| Prompt | Tokens de prompt | Prefill (tok/s) | Decode (tok/s) | Tokens borrador aceptados |
|---|---:|---:|---:|---:|
| 1K | 1.564 | 586,1 | 37,9 | 183 de 387 |
| 8K | 13.382 | 570,1 | 24,4 | 146 de 422 |
| 16K | 26.819 | 547,3 | 24,4 | 156 de 394 |

| Metrica | Resultado |
|---|---:|
| Decode en arnes de agente GUI, sin borrador | 13,9 tok/s |
| Decode en arnes de agente GUI, con borrador DFlash2 | 30,3 tok/s (42 % de aceptacion) |
| Generacion de codigo (6 prompts, 256 tokens) | 27,3 tok/s de media (rango 25,8-29,9) |
| Llamadas a herramienta, arnes de agente GUI | 17 de 17 validas |
| Llamadas a herramienta, modo requerido | 7 de 7 correctas |
| Perplejidad (reservado, n_ctx 4096, 5 fragmentos) | 5,9876 (Q4_K_M de bartowski: 6,0938) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el modelo ocupa 14,09 GiB, el proyector de vision 0,87 GiB y el borrador 1,06 GiB; en total unos 16 GiB de pesos, mas cache KV de las 16 capas de atencion completa y el estado recurrente de las 48 capas Gated-DeltaNet.
- Hardware probado: AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada y GPU Radeon 8060S (gfx1151), ROCm 7.2.4.
- GPU dedicadas: no se han publicado mediciones en A100, H100 ni RTX 4090; la cuantizacion ROCmFP4 esta orientada a gfx1151.
- GPU de consumo: cabe en equipos con al menos 16-20 GB de memoria disponible, pero el formato ROCmFP4 es especifico de la receta STRIX para AMD Strix Halo.
- Despliegue: servidor Super ROC (`superroc serve`) con llama.cpp; se configura `--mmproj` para vision, `--context 65536`, `--think on`, `--speculative dflash2 --dflash-model` y `--prompt-lookup` para cache de prefijo. El limite de tamano de peticion debe subirse a 64 MiB (`--max-request-bytes 67108864`) para admitir capturas de pantalla.
- Latencia y throughput: prefill de 547-586 tok/s y decode de 24,4-37,9 tok/s segun longitud de prompt; 30,3 tok/s en el arnes de agente GUI con el borrador, frente a 13,9 tok/s sin el (mejora de 2,18x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UI-Mate-27B-ROCmFP4-STRIX (este) | 27B densos | 65.536 (configurado) | Agente GUI multimodal, cuantizado para gfx1151 | Apache 2.0 | GGUF en Hugging Face |
| tencent/UI-Mate-27B | 27B densos | No disponible | Agente GUI multimodal original | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen3.6-27B-DFlash2 (JetBrains) | 27B | No disponible | Borrador DFlash2 para decodificacion especulativa sobre Qwen3.6-27B | Apache 2.0 | GGUF Q4_K_M en este repositorio |
| Cuantizacion Q4_K_M de bartowski (UI-Mate-27B) | 27B densos | No disponible | Cuantizacion GGUF generica | Apache 2.0 | Referenciada por el autor; perplejidad 6,0938 |

No se dispone de datos comparativos de rendimiento frente a otros agentes GUI en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo denso de 27B: cada token requiere leer todos los parametros, por lo que el throughput depende del ancho de banda de memoria; en hardware sin memoria unificada amplia puede resultar lento.
- La cuantizacion ROCmFP4 esta optimizada para gfx1151 (Ryzen AI Max+ 395); no hay garantia de funcionamiento ni rendimiento en otras GPU AMD o NVIDIA.
- La decodificacion especulativa depende de un borrador externo no oficial (DFlash2 de JetBrains) y solo es valida porque UI-Mate conserva vocabulario y arquitectura de Qwen3.6-27B; la tasa de aceptacion es del 42 % en el arnes GUI y de aproximadamente 38-47 % en los prompts fijos.
- El modelo base no documenta composicion de datos de entrenamiento ni tecnicas de alineacion, por lo que los sesgos y el riesgo de alucinacion no estan caracterizados en la informacion disponible.
- El modo de pensamiento activado y la temperatura 1,0 con top-p 0,95 y top-k 20 son los ajustes recomendados por el autor; desviarse puede degradar la validez de las llamadas a herramienta.
- El contexto de 65.536 tokens es el valor configurado en el ejemplo, no necesariamente el maximo nativo del modelo.
- Los idiomas soportados no estan documentados; no se puede asumir un rendimiento multilingue uniforme.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo original y el borrador tienen sus propias condiciones que conviene verificar antes de produccion.
- Las capturas de pantalla requieren subir el limite de tamano de peticion a 64 MiB; con el valor por defecto las peticiones de vision pueden fallar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/UI-Mate-27B-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/tencent/UI-Mate-27B
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
