# kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF

## Resumen

Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF es una cuantizacion de 4 bits del modelo multimodal Ornith-1.5-35B-A3B, publicada por el usuario kingjones777. El modelo base lo desarrolla ornith-ai y es un transformer de tipo mezcla de expertos (MoE) con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la designacion A3B del nombre asi lo indica). La relevancia de esta publicacion concreta no reside en el modelo original, sino en el trabajo de cuantizacion: emplea tipos de tensor FP4/FP8 nativos de AMD que no existen en llama.cpp mainline y esta optimizada para el APU Strix Halo (gfx1151) de AMD.

El artefacto se distribuye en formato GGUF con la ftype 106 (Q4_0_ROCMFP4_STRIX_LEAN), un tamano de 17,88 GiB y 4,32 bits por peso. Incluye una cabeza de decodificacion especulativa MTP (multi-token prediction) embebida en los propios pesos, con una capa de prediccion adicional identificada como blk.40. El autor documenta mediciones de rendimiento y calidad sobre hardware real, con metodologia explicita (calentamientos descartados, mediana de cinco ejecuciones), lo que permite evaluar el artefacto con datos verificables en lugar de estimaciones.

La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, por lo que conserva la capacidad multimodal del modelo base. La principal advertencia es que los ficheros no cargan en llama.cpp estandar, Ollama ni LM Studio: requieren una compilacion de llama.cpp con soporte ROCmFPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP embebida; modelo base Qwen3.5-MoE segun los identificadores de proteccion |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B) |
| Longitud de contexto | 32.768 tokens en la invocacion de ejemplo documentada; maximo del modelo base no disponible |
| Tipos de cuantizacion | Q4_0_ROCMFP4_STRIX_LEAN (ftype 106), 4,32 BPW; token_embd en q5_K y output.weight en q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes ROCmFP4 y ROCmFPX); proyector de vision mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos, con 35.500 millones de parametros totales y alrededor de 3.000 millones activos por token. Los metadatos de la cuantizacion revelan detalles estructurales: `tie_word_embeddings` es falso, de modo que `output.weight` es un tensor independiente; existe una capa de prediccion MTP adicional (`qwen35moe.nextn_predict_layers = 1`) con tensores bajo `blk.40.nextn.*`; y la presencia de tensores `ssm_alpha` y `ssm_beta` sugiere componentes de espacio de estados en el bloque de borrador. El modelo es multimodal, con un proyector de vision separado (`mmproj-Ornith-1.5-35B-BF16.gguf`, 902.822.016 bytes).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original. Respecto a la cuantizacion, el autor documenta el proceso: se parte del GGUF BF16 oficial de ornith-ai (71.066.994.240 bytes, sha256 verificado), se aplica la herramienta `superroc-quant` con receta LEAN y una matriz de importancia de tipo agentic, y se aplica la proteccion `qwen35moe-v1` con 15 reglas que fijan `output.weight` y `token_embd.weight` en Q6_K, los diez pesos de borrador de `blk.40` en Q8_0, y `eh_proj`, `ssm_alpha` y `ssm_beta` en Q8_0. La innovacion destacable es el uso de tipos de tensor FP4/FP8 nativos de AMD (ROCmFPX) ausentes en llama.cpp mainline, junto con la decodificacion especulativa MTP integrada en los pesos.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector de vision dedicado.
- Generacion de codigo: el autor reporta 96,4 tok/s de media en seis prompts de codigo.
- Tool calling / function calling: 7 de 7 llamadas correctas tanto con `tool_choice` en modo required como en modo auto.
- Decodificacion especulativa MTP con cabeza de borrador embebida, activable mediante `--spec-type draft-mtp` sin modelo borrador separado.
- Modo thinking conmutable (la invocacion de ejemplo usa `--think off`), con etiquetas think en el prompt.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 17,88 GiB y 62,83 tok/s de decodificacion en un Ryzen AI Max+ 395, permite autocompletado y generacion de funciones en un equipo de sobremesa sin GPU discreta, manteniendo el codigo dentro de la maquina.
- Agente con tool calling en pipelines internos: la verificacion de 7 de 7 llamadas correctas en ambos modos de `tool_choice` lo hace adecuado para orquestacion de funciones en flujos de automatizacion, con la ventaja de que el contexto de 32.768 tokens cubre historiales de conversacion largos.
- Analisis de documentos con imagenes: al conservar el pipeline image-text-to-text y el proyector mmproj, puede procesar capturas, diagramas o formularios escaneados junto con texto explicativo en una sola llamada.
- Prototipado de agentes multi-paso en hardware AMD integrado: el soporte de razonamiento multi-turno y la ventana de contexto permiten cadenas de razonamiento con varias llamadas a herramientas sobre un APU con memoria unificada de 128 GB.
- Despliegue de inferencia en entornos con restricciones de memoria: con 4,32 BPW, el modelo cabe holgadamente en la memoria unificada de un Strix Halo y deja margen para el sistema y otros servicios, algo inviable con el BF16 de 71 GB.
- Evaluacion comparativa de cuantizaciones: el autor publica perplejidad, divergencia KL y acuerdo top-1 frente a una referencia Q8_0, lo que permite usar el artefacto como punto de referencia reproducible en estudios de compresion.
- Servicio local de asistencia tecnica: el throughput sostenido de 74,6 tok/s tras un prompt de 1.566 tokens y el procesamiento de prompt a 1.773,7 tok/s permiten conversaciones interactivas con contexto precargado.

## Benchmarks y rendimiento

Rendimiento medido por el autor sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB de memoria unificada, ROCm 7.13.0, una peticion simultanea, temperatura 0 y cache de prompt en frio:

| Medicion | Resultado |
|---|---|
| Procesamiento de prompt (1.566 tokens) | 1.773,7 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 74,6 tok/s |
| Generacion de codigo, 6 prompts, media (rango) | 96,4 tok/s (92,6-101,3) |
| Tokens de borrador aceptados en esos prompts | 933/1.176 |
| Llamadas a herramienta correctas, required / auto | 7/7 / 7/7 |

Mediciones de decodificacion del fichero STRIX_LEAN (mediana de 5 ejecuciones, 300 tokens, 2 calentamientos descartados):

| Configuracion | Tokens por segundo |
|---|---|
| Sin borrador | 62,83 |
| Con MTP | 54,95 (0,87x) |

Calidad frente a referencias:

| Metrica | Este fichero | Referencia |
|---|---|---|
| Perplejidad (corpus de 96 fragmentos, contexto 512) | 10,2407 | 1,01727x frente al UD-Q4_K_XL de Unsloth (intervalo 95 %: 1,01073-1,02385) |
| Divergencia KL frente a Q8_0 | 0,08350 | 0,02707 (fichero estandar) |
| Acuerdo top-1 frente a Q8_0 | 85,83 % | 91,79 % (fichero estandar) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,88 GiB para los pesos cuantizados, mas el proyector de vision de 902.822.016 bytes y la cache KV correspondiente al contexto configurado.
- Hardware de referencia: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada y ROCm 7.2.4 o 7.13.0.
- GPU discretas: no hay datos de rendimiento en A100, H100 o RTX 4090; los tipos de tensor ROCmFP4/ROCmFPX son especificos de AMD y requieren una compilacion de llama.cpp con soporte ROCmFPX.
- GPU de consumo: no cabe esperar funcionamiento en GPUs de consumo de NVIDIA con llama.cpp estandar, ya que los tipos de tensor no existen en mainline. En AMD integrada Strix Halo funciona segun las mediciones del autor.
- Opciones de despliegue: servidor `superroc serve` del repositorio Super ROC, con flags `--context 32768 --think off --speculative mtp -d 2 --min-draft-tokens 1`. No es compatible con llama.cpp estandar, Ollama ni LM Studio.
- Latencia y throughput: 62,83 tok/s de decodificacion sin borrador, 74,6 tok/s tras prompt largo, 96,4 tok/s en generacion de codigo y 1.773,7 tok/s de procesamiento de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este fichero (LEAN, ftype 106) | 35,5 B totales / ~3 B activos | 32.768 en ejemplo | Q4_0_ROCMFP4, 17,88 GiB, 4,32 BPW | Apache 2.0 | 62,83 tok/s sin borrador; output.weight en Q6_K verificado |
| julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF | 35,5 B totales / ~3 B activos | No disponible | ROCmFP4 ftype 106 | Apache 2.0 | Segun el autor, embeddings en Q5_K y output.weight en 4 bits, pese a declarar preservacion FP16 |
| Ornith-1.5-35B-A3B-GGUF (oficial, Unsloth UD-Q4_K_XL) | 35,5 B totales / ~3 B activos | No disponible | Q4_K_XL | Apache 2.0 | Referencia de calidad: perplejidad 1,01727x menor y KL 0,02707 |
| Ornith-1.5-35B-A3B BF16 | 35,5 B totales / ~3 B activos | No disponible | BF16, 71 GB | Apache 2.0 | Fuente de la cuantizacion; requiere mucha mas memoria |

## Limitaciones y advertencias

- Incompatibilidad de despliegue: los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no existen en llama.cpp mainline; los ficheros no cargan en llama.cpp estandar, Ollama ni LM Studio.
- Dependencia de hardware AMD: el rendimiento documentado corresponde exclusivamente a Strix Halo (gfx1151) con ROCm; no hay datos para otras GPU.
- Perdida de calidad medible: divergencia KL de 0,08350 frente a 0,02707 del fichero estandar y acuerdo top-1 del 85,83 % frente al 91,79 %, con perplejidad un 1,7 % superior al UD-Q4_K_XL.
- Decodificacion especulativa contraproducente: el MTP supone una perdida neta de rendimiento en todas las configuraciones probadas (0,87-0,94x); el mejor resultado fue 56,05 tok/s con n-max 3.
- Advertencia sobre modelos borrador: no debe pasarse `mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF` como borrador, ya que contiene los mismos 753 tensores y cargaría un segundo modelo de 35B completo.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible, lo que impide garantizar calidad fuera de los idiomas del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las herramientas de cuantizacion pueden tener condiciones propias que conviene revisar.
- Procedencia de las mediciones: todas las cifras de rendimiento y calidad provienen del autor de la cuantizacion, no de una evaluacion independiente; la linea de comandos exacta de cuantizacion no fue registrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- GGUF oficial del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Repositorio Super ROC: https://github.com/kingjones30/superroc
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Cuantizacion ROCmFP4 alternativa: https://huggingface.co/julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF
- Modelo borrador no recomendado: https://huggingface.co/mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF
