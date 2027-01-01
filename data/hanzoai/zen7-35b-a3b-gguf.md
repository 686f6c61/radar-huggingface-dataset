# hanzoai/zen7-35b-a3b-GGUF

## Resumen

Zen 7 Base 35B-A3B en formato GGUF es la distribucion cuantizada del modelo de lenguaje Zen 7 Base 35B-A3B de zenlm (Zen LM), publicada en el Hub bajo el repositorio hanzoai/zen7-35b-a3b-GGUF. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 40 capas, 256 expertos ruteados de los cuales se activan 8 por token, y una ventana de contexto declarada de 1.048.576 posiciones. El metadato de pesos completos del Hub asciende a 20.480.458.752 parametros, aunque el nombre comercial del modelo indica 35B totales y A3B activos.

El paquete esta pensado para inferencia local y despliegue en runtimes compatibles con GGUF (por ejemplo llama.cpp, Ollama o vLLM en modos que acepten este formato). Su particularidad principal es la separacion de la tabla de embeddings en un fichero independiente (`PLE-Q8_0`, aproximadamente 21,76 GB) y la inclusion de pesos de recurrencia en `extras/zen7_loop_weights.safetensors`. Esta diseno con tabla PLE separada obliga a revisar la numeracion de capas del runtime antes de cargar el modelo.

Su relevancia actual es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, la model card no acompana ningun informe de benchmarks y el propio autor advierte de que la certificacion del formato emparejado no esta verificada. La ficha debe interpretarse, por tanto, como una descripcion del paquete y de su configuracion, no como una evaluacion de calidad de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con recurrencia (40 capas, 8 expertos activos de 256) |
| Parametros totales | 20.480.458.752 (metadato de pesos completos del Hub); el nombre indica 35B-A3B |
| Parametros activos | no disponible en la informacion proporcionada (el nombre sugiere ~3B activos) |
| Longitud de contexto | 1.048.576 posiciones (configuracion); la model card advierte de que el limite de posiciones no garantiza la calidad de recuperacion a esa longitud |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0 (mas un fichero PLE separado en Q8_0 para la tabla de embeddings) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (y `extras/zen7_loop_weights.safetensors` para los pesos de recurrencia) |

Detalles de ficheros del paquete (7 ficheros, 142.904.800.475 bytes en total):

| Fichero | Proposito | Bytes |
|---|---|---:|
| `Zen7-35B-A3B-PLE-Q8_0.gguf` | Tabla de embeddings | 21.760.490.368 |
| `Zen7-35B-A3B-Q2_K.gguf` | Modelo de lenguaje | 13.640.878.720 |
| `Zen7-35B-A3B-Q3_K_M.gguf` | Modelo de lenguaje | 17.550.782.592 |
| `Zen7-35B-A3B-Q4_K_M.gguf` | Modelo de lenguaje | 22.111.139.456 |
| `Zen7-35B-A3B-Q6_K.gguf` | Modelo de lenguaje | 29.597.731.712 |
| `Zen7-35B-A3B-Q8_0.gguf` | Modelo de lenguaje | 38.219.227.840 |
| `extras/zen7_loop_weights.safetensors` | Pesos de recurrencia | 24.549.787 |

## Arquitectura y entrenamiento

La configuracion descrita en el `config.json` del paquete define un modelo MoE hibrido con 40 capas y ruteo hacia 8 expertos por token de un total de 256. Ademas, se declara un campo `ple_layer_ids = [2]` y un limite de 1.048.576 posiciones. La model card advierte de que, en los ficheros GGUF, `ple.layers` contiene `[1]` y que los seis tensores del adaptador PLE se encuentran bajo `blk.1`; esto implica una discrepancia de numeracion de capas entre la configuracion del modelo y los ficheros GGUF que cualquier integracion debe resolver antes de cargar la tabla de embeddings separada.

La presencia de `extras/zen7_loop_weights.safetensors` indica un mecanismo de recurrencia o bucle (loop) en la arquitectura, aunque la model card no detalla cuantas iteraciones se realizan ni como se combinan con las capas MoE. Se referencia tambien un modelo hermano, Zen 7 Mini, con expertos ternarios y precision mixta, lo que sugiere que la familia Zen 7 explora variantes de cuantizacion mas agresivas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional segun el pipeline declarado (`text-generation`).
- Capacidad multilingue limitada a ingles, chino y "multilingual" generico, segun los metadatos.
- Soporte de contextos largos (hasta 1.048.576 posiciones declaradas), con la advertencia del autor sobre la calidad de recuperacion.
- Arquitectura MoE con 8 de 256 expertos activos por token, pensada para reducir el coste computacional por token frente a un modelo denso equivalente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo MoE en maquinas con GPU de consumo: los ficheros Q2_K (13,6 GB) y Q3_K_M (17,5 GB) permiten cargar el modelo de lenguaje en GPUs de 24 GB, siempre que se anada la tabla PLE separada (21,8 GB) o se resuelva su carga.
- Experimentacion con arquitecturas MoE hibridas: util para investigadores que quieran estudiar el comportamiento de una MoE de 40 capas con 256 expertos y pesos de recurrencia, gracias a que el paquete expone los tensores de loop en safetensors.
- Generacion de texto en ingles y chino: el modelo declara soporte de en y zh, por lo que es adecuado para tareas de chat o generacion en esos dos idiomas.
- Integracion en pipelines GGUF existentes: al seguir el formato GGUF, puede cargarse en runtimes que ya soporten Qwen4 MoE y las variantes de cuantizacion K-quants.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cinco niveles (Q2_K a Q8_0) del mismo modelo, lo que permite medir el impacto de la cuantizacion en calidad y velocidad.
- Verificacion de integridad de artefactos: el paquete incluye un `SHA256SUMS` y comandos de descarga reproducibles con `hf download`, util para entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No benchmark report for this package accompanies the weights." y "Paired-format certification remains unverified."

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion y de si la tabla PLE se carga en VRAM o se gestiona aparte. Con Q2_K (13,6 GB) mas la tabla PLE (21,8 GB) se superan los 35 GB; con Q4_K_M (22,1 GB) mas PLE se superan los 43 GB. No se dispone de datos oficiales de consumo de VRAM por runtime.
- GPU recomendadas: para Q4_K_M o superiores, GPUs con 48 GB o mas (A6000, L40S, A100 40/80 GB, H100). Para Q2_K/Q3_K_M con la tabla PLE separada, GPUs de 48 GB.
- Cabe en consumer GPU: parcialmente; una RTX 4090 (24 GB) solo puede alojar los ficheros de lenguaje Q2_K o Q3_K_M, no el fichero PLE completo, por lo que no es posible una ejecucion completa en una unica GPU de consumo sin offload a CPU/RAM.
- Opciones de despliegue: runtimes compatibles con GGUF (llama.cpp, Ollama, vLLM en modo GGUF, TGI si soporta GGUF). La model card no lista runtimes probados y advierte de que hay que revisar la numeracion de capas (`ple.layers` `[1]` frente a `blk.1`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Base 35B-A3B (este) | 20,48B en metadato (nombre 35B-A3B) | 1.048.576 | sin benchmarks publicados | Apache-2.0 | GGUF en hanzoai/zen7-35b-a3b-GGUF |
| Zen 7 Mini 35B-A3B | no disponible | no disponible | no disponible | no disponible | GGUF en zenlm/zen7-mini-35b-a3b-GGUF (referenciado en la model card) |
| Qwen4 MoE (tag de arquitectura) | no disponible | no disponible | no disponible | no disponible | tag `qwen4_moe` en los metadatos |
| Alternativas MoE densas de 30-40B | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- No hay benchmarks publicados en el paquete, por lo que no es posible evaluar la calidad del modelo frente a alternativas.
- La model card advierte de que el limite de contexto de 1.048.576 posiciones no garantiza la calidad de recuperacion a esa longitud.
- Discrepancia de numeracion de capas entre `config.json` (`ple_layer_ids = [2]`) y los GGUF (`ple.layers` `[1]`, tensores bajo `blk.1`); una carga mal alineada puede romper la inferencia.
- La certificacion del formato emparejado (paired-format) no esta verificada, segun el propio autor.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2027-01-01), lo que sugiere un artefacto reciente y sin validacion comunitaria.
- El modelo no incluye de forma explicita soporte de tool calling, agentes ni modos de razonamiento; no hay informacion al respecto.
- Riesgo de alucinacion: no hay informacion especifica; al ser un modelo base sin informe de evaluacion, debe asumirse el riesgo habitual de los modelos de lenguaje.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; hay que revisar `NOTICE` y `LICENSE` del repositorio.
- El tamano del repositorio (142,9 GB) exige espacio en disco y una descarga considerable; la tabla PLE por si sola ocupa 21,76 GB.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/hanzoai/zen7-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 7 Mini (referenciado): https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Checksums: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
