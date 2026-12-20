# CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF es una distribucion cuantizada en formato GGUF de un modelo MoE de la familia Qwen4 (35B de parametros totales, 3B activos), publicada por el usuario CreeJee. El paquete fusiona en una sola pasada en FP32 el modelo base ukisai/Swift-Qwen4-35B-A3B con dos LoRA correctoras: Baguvics langleak-fix (scale=1.0, 190 modulos del tronco) y LPFchan Multilingual-Fix v3.2 (rank=37, scale=0.80, sobre lm_head), y reempaqueta todos los tensores modificados en Q8_0 antes de aplicar la cuantizacion GSQ-RCO de ISTA-DASLab.

El resultado es una matriz de cuatro niveles de cuantizacion (IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S) pensada para reducir el sesgo de doble cuantizacion en modelos de 2 y 3 bits, con un shard de embeddings por capa (PLE/Engram) separado en IQ4_NL (10,73 GiB) o Q8_0 (20,27 GiB) y un bloque MTP de decodificacion especulativa (blk.40) preservado. Incluye tambien un proyector multimodal BF16 (0,84 GiB) para tareas image-text-to-text.

Es relevante porque permite ejecutar un modelo MoE de ~56.400 millones de parametros de pesos en hardware de consumo (8-12 GB de VRAM con PLE en RAM del host) usando llama.cpp, LM Studio, Ollama, Unsloth o Strata, manteniendo las correcciones de fuga multilingue y de atencion del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion hibrida GDN/attention, bloque MTP de decodificacion especulativa y PLE (Per-Layer Embedding / Engram) |
| Parametros totales | 56.376.690.560 (metadatos Hub); ~35B nominales segun nombre del modelo |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); PLE en IQ4_NL o Q8_0; tronco y head en Q8_0 |
| Idiomas soportados | no disponible (etiquetas mencionan "korean" y "multilingual-fix") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards de 2 partes + mmproj BF16 + drafters DFlash) |

## Arquitectura y entrenamiento

El modelo parte de ukisai/Swift-Qwen4-35B-A3B, una variante MoE de Qwen4 con atencion hibrida que combina proyecciones GDN (gated delta network) con atencion clasica, y con un bloque MTP (multi-token prediction) en la capa blk.40 destinado a decodificacion especulativa. Sobre esa base se aplican dos LoRA: Baguvics langleak-fix (190 modulos del tronco, scale 1.0) y LPFchan Multilingual-Fix v3.2 (rank 37, scale 0.80, sobre lm_head), orientadas a corregir fugas de atencion y deriva multilingue.

La fusion se realiza en una unica pasada en FP32 desde tensores BF16 puros y se cuantiza directamente a Q8_0, evitando la doble cuantizacion 2-bit/3-bit. Los 130 tensores del tronco y output.weight (131 tensores Q8_0 en total) presentan un coseno de pesos medio de 0,999977 (minimo 0,999943) frente al objetivo FP32, y el ratio de proyeccion direccional medio es 1,000207. La cuantizacion GSQ-RCO (calibrada por expertos, con imatrix) proviene de ISTA-DASLab y asigna bits por tier segun la importancia de cada experto. El shard 2 contiene los embeddings por capa (PLE) en IQ4_NL (10,73 GiB) o, opcionalmente, en Q8_0 (20,27 GiB) para hosts con 64 GB o mas de RAM.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo multi-turno.
- Capacidad multimodal image-text-to-text mediante el proyector mmproj-Qwen4-35B-A3B-BF16.gguf (0,84 GiB).
- Decodificacion especulativa nativa con bloque MTP (blk.40) y drafters DFlash2 empaquetados (Q8_0 de 431 MB y Q4_K_M de 240 MB).
- Soporte de correcciones multilingues (etiquetas "multilingual-fix" y "korean").
- Compatibilidad con tool calling y function calling heredada del modelo base Qwen4 (no detallada en la model card).
- Capacidad de agentes y razonamiento multi-paso mediante MTP y contexto extendido (longitud no especificada).
- Compatible con llama.cpp, Unsloth, LM Studio, Ollama, Strata (v0.2.29+) y Basalt.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con 32 GB de RAM y GPU de 8-12 GB: usando IQ2_S o Q2_K_XL con el shard PLE en RAM del host, el modelo mantiene capacidades de razonamiento de un MoE de ~35B con solo 3B activos por token.
- Procesamiento de imagenes y texto en pipelines de documentacion: el proyector mmproj BF16 permite extraer descripciones, resumenes y preguntas sobre capturas o diagramas tecnicos sin salir del entorno local.
- Generacion de codigo asistida en IDE: la combinacion de tool calling y decodificacion especulativa MTP reduce latencia en tareas de autocompletado y refactorizacion.
- Atencion al cliente multilingue con correcciones de fuga de atencion: las LoRA langleak-fix y Multilingual-Fix reducen mezclas de idioma y respuestas derivadas en conversaciones largas.
- Despliegue en servidores con RAM abundante (64 GB o mas) usando el shard PLE Q8_0: mejora la fidelidad de los embeddings por capa a costa de ~9,5 GiB adicionales de memoria.
- Evaluacion comparativa de tecnicas de cuantizacion: la matriz IQ2_S/Q2_K_XL/IQ3_XXS/IQ3_S con calibracion GSQ-RCO permite medir el impacto de la precision por experto en tareas de razonamiento y codigo.
- Investigacion sobre decodificacion especulativa: los drafters DFlash2 incluidos permiten reproducir experimentos de MTP en llama.cpp sin entrenar drafters propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia graficos de evaluacion upstream de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,2-14,1 GiB (shard 1 IQ2_S/Q2_K_XL) mas PLE en RAM del host (10,73 GiB IQ4_NL) o en VRAM si se opta por cargarlo completo; el total del modelo sin vision oscila entre 23,91 GiB (IQ2_S) y 26,75 GiB (IQ3_S).
- Shard PLE Q8_0 opcional: 20,27 GiB, recomendado para hosts con 64 GB o mas de RAM.
- Proyector multimodal: 0,84 GiB adicionales.
- GPU recomendadas: no disponibles en la informacion proporcionada; la guia de hardware menciona escenarios de 8-12 GB de VRAM con 32 GB de RAM para IQ2_S y Q2_K_XL.
- Cabe en GPU de consumo: si, en el rango de 8-12 GB de VRAM con PLE en RAM; para IQ3_S completo se requiere mas VRAM o descarga parcial.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, Unsloth, Strata (v0.2.29+) y Basalt.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF (este) | ~35B totales / 3B activos | no disponible | Apache 2.0 | GGUF con 4 niveles GSQ-RCO, PLE IQ4_NL/Q8_0, mmproj BF16, drafters DFlash2 | Incluye LoRA langleak-fix y Multilingual-Fix |
| ukisai/Swift-Qwen4-35B-A3B | ~35B / 3B activos | no disponible | no disponible | Safetensors BF16 | Modelo base sin cuantizacion GSQ-RCO ni correcciones multilingues |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | ~35B / 3B activos | no disponible | no disponible | GGUF GSQ-RCO | Origen de la metodologia de cuantizacion GSQ-RCO |
| Qwen4-35B-A3B base | ~35B / 3B activos | no disponible | no disponible | Safetensors | Modelo original sin LoRA correctoras |

## Limitaciones y advertencias

- Las cuantizaciones IQ2_S y Q2_K_XL (2,75-3,00 bpw) pueden degradar tareas de razonamiento y codigo respecto a cuantizaciones mayores; IQ3_S (3,50 bpw) es el nivel con mayor precision GSQ.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar ventanas largas en produccion.
- Los idiomas soportados no estan listados formalmente; las etiquetas sugieren coreano y multilingue, pero no hay evaluacion publicada.
- El shard PLE debe emparejarse correctamente con el shard 1 elegido (renombrando el archivo a -00002-of-00002.gguf); un emparejamiento incorrecto impide la carga.
- El repo ocupa 97,6 GB en total; el despliegue requiere gestionar varios shards y verificar los SHA-256 publicados.
- El modelo fusiona dos LoRA de terceros; la calidad final depende de la fidelidad de la fusion (coseno minimo 0,999943 en tronco, pero 0,970685 en subespacios LoRA muestreados).
- Licencia Apache 2.0 permite uso comercial, pero los componentes upstream (modelo base, LoRA, drafters DFlash) deben verificarse individualmente.
- La decodificacion especulativa MTP requiere soporte del runtime; no todos los backends la habilitan por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Metodologia GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
