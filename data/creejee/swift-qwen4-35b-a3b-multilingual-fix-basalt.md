# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt es un merge de pesos publicado por el usuario CreeJee sobre la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token. El modelo combina tres lineas de trabajo previas: el ajuste Swift de UkisAI (orientado a reducir el numero de tokens de razonamiento), el parche langleak-fix de Baguvics y el parche Multilingual-Fix v3.2 de LPFchan, fusionados en FP32 a partir de pesos BF16.

La particularidad de esta publicacion no es el modelo en si, sino el formato: se distribuye como cinco paquetes en formato propietario Basalt, disenados especificamente para GPUs NVIDIA Blackwell (arquitectura sm_120, serie RTX 50) con cuantizaciones nativas NVFP4, MXFP8 y GSQ-RCO. Incluye ademas vision integrada (pipeline image-text-to-text), drafter MTP y DFlash2 para decodificacion especulativa, y una matriz de verificacion de secciones que reporta similitud coseno por bloque.

Es relevante ahora porque ejemplifica una tendencia de 2026: checkpoints MoE de gran tamano empaquetados con cuantizacion de precision mixta dependiente del hardware, de modo que el mismo modelo puede ejecutarse en 12 GB de VRAM o en 48 GB+ segun el pack elegido. La licencia es Apache 2.0 y el repositorio ocupa 235 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision y MTP; familia Qwen4 |
| Parametros totales | 35B (aproximado, segun el identificador del modelo) |
| Parametros activos | 3B (aproximado, segun el identificador del modelo) |
| Longitud de contexto | Hasta 65 536 tokens en el ejemplo de arranque (`--max-context 65536`); maximo nativo no disponible |
| Tipos de cuantizacion | GSQ-RCO Q2_0 (3,25 bpw), GSQ-RCO (3,50 bpw), NVFP4 (GPTQ calibrado), NVFP4 con PLE en Q8_0, MXFP8 nativo (8 bits); PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | No disponible (el nombre indica correccion multilingue y hay tag `korean`, pero no se lista el conjunto completo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (formato propietario, libreria `basalt`); existen variantes GGUF, MLX y Splash en otros repositorios del mismo autor |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35B de parametros totales y unos 3B activos por token, mas una torre de vision (pipeline `image-text-to-text`) y un modulo MTP (multi-token prediction) usado como drafter especulativo. Sobre ese base se aplican tres merges en una sola pasada en FP32: el ajuste Swift de UkisAI, que segun la model card consigue una reduccion mediana del 54,2 % en tokens de razonamiento; el parche `langleak-fix` de Baguvics con `scale=1.0`; y el parche Multilingual-Fix v3.2 de LPFchan con `rank=37` y `scale=0.80`.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es el empaquetado Basalt: cuantizacion por secciones con verificacion coseno por bloque (por ejemplo, `min_cos = 0.999943` en los packs GSQ-RCO y `0.999965–0.999985` en MXFP8), PLE (parameter-level embeddings) descargables a RAM del host, y decodificacion especulativa mediante drafter MTP o DFlash2 con `--spec 4`.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento y reduccion de tokens de razonamiento respecto al base (54,2 % de mediana segun el autor).
- Procesamiento de imagen y texto (`image-text-to-text`): entrada multimodal con vision integrada y `mmproj` adjunto en los packs GSQ-RCO.
- Codigo y matematicas: el track se presenta como "General, Coding & Agents", aunque no se aportan benchmarks en la informacion disponible.
- Tool calling y function calling: no se documenta explicitamente en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: implicito en el track de agentes, sin detalles tecnicos en la informacion disponible.
- Capacidades multilingues: el merge incorpora el parche Multilingual-Fix v3.2 y hay tag `korean`; el conjunto exacto de idiomas no esta disponible.
- Decodificacion especulativa: drafters MTP (`1207` MTP) y DFlash2 incluidos en los packs.
- Correccion de fuga de contexto largo (`langleak-fix`), orientada a mantener coherencia en ventanas extensas.

## Casos de uso

- Atencion al cliente automatizada: con hasta 65 536 tokens de contexto y el parche `langleak-fix`, el modelo puede mantener conversaciones multi-turno largas sin degradacion por fuga de contexto, y el modo de pensamiento reducido baja la latencia por respuesta.
- Generacion de codigo en produccion: el modelo se sirve con `basalt serve` y puede integrarse en pipelines de CI/CD; el drafter DFlash2 con `--spec 4` acelera la generacion autoregresiva, util en tareas de autocompletado y revision de codigo.
- Asistentes sobre documentos con imagenes: al ser `image-text-to-text`, permite extraer y razonar sobre capturas, diagramas o PDF escaneados junto con texto, en un unico modelo.
- Despliegue en estaciones de trabajo con RTX 50: el pack GSQ-RCO-IQ3_XXS cabe en 12-16 GB de VRAM (RTX 5070/5070 Ti/5080), lo que permite ejecutar un MoE de 35B en hardware de consumo con `--kv int8` y `--checkpoint-pool-mib 512`.
- Servicio de alto rendimiento en RTX 5090: con el pack NVFP4-Q8PLE (24-32 GB VRAM + 64 GB RAM) y PLE en RAM del host (`--ple-io ram`), se obtiene la variante de mayor fidelidad dentro del rango de consumo.
- Razonamiento con presupuesto de tokens ajustado: la reduccion mediana del 54,2 % en tokens de pensamiento lo hace adecuado para agentes que encadenan muchas llamadas y donde el coste por token domina.
- Evaluacion e investigacion de cuantizacion: la matriz de cinco packs con hashes SHA-256 y verificacion coseno por seccion sirve como banco de pruebas reproducible para comparar NVFP4, MXFP8 y GSQ-RCO sobre el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de graficas (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) y datos de verificacion de cuantizacion (coseno por seccion, tasas de aprobado 18/18, 19/19 y 20/20), pero no cifras de MMLU, HumanEval, GSM8K ni similares en forma de tabla.

Datos de verificacion reportados por el autor:

| Pack | Secciones verificadas | Metrica reportada |
|---|---|---|
| NVFP4 y NVFP4-Q8PLE | 20/20 PASS | `head_i8` coseno medio 0,998548 |
| MXFP8 | 19/19 PASS | `blk.*` T1 coseno 0,999965-0,999985; `output.weight` coseno 0,999004 |
| GSQ-RCO-IQ3_XXS y GSQ-RCO-IQ3_S | 18/18 PASS | `min_cos = 0,999943` |

## Requisitos de hardware

- VRAM estimada por pack (segun la model card):
  - GSQ-RCO-IQ3_XXS: 29,08 GiB en disco, PLE en IQ4_NL (10,73 GiB), 12-16 GB de VRAM.
  - GSQ-RCO-IQ3_S: 30,01 GiB en disco, PLE en IQ4_NL, 16-24 GB de VRAM.
  - NVFP4: 32,03 GiB en disco, PLE en IQ4_NL, 24-32 GB de VRAM.
  - NVFP4-Q8PLE: 41,56 GiB en disco, PLE en Q8_0 (20,27 GiB), 24-32 GB de VRAM + 64 GB de RAM.
  - MXFP8: 57,63 GiB en disco, PLE en Q8_0, 48 GB+ de VRAM o multi-GPU con descarga al host.
- GPU recomendadas: RTX 5070, 5070 Ti y 5080 para los packs GSQ-RCO; RTX 5090 para NVFP4 y NVFP4-Q8PLE; RTX PRO 6000 o Blackwell de 96 GB para MXFP8. Solo arquitectura sm_120 (Blackwell); no hay soporte documentado para Ampere, Ada ni Hopper en este formato.
- Cabe en GPU de consumo: si, en RTX 5070/5070 Ti/5080 con los packs de 3 bits, y en RTX 5090 con los packs NVFP4.
- Opciones de despliegue: el runtime Basalt (`bin/basalt serve`), con flags `--kv int8`, `--ple-io ram`, `--drafter mtp` o `--drafter dflash`, `--spec 4` y `--checkpoint-pool-mib 512`. El mismo autor publica variantes GGUF (GSQ-RCO y Unsloth UD) y MLX/Splash para Apple Silicon en repositorios separados.
- Latencia y throughput: no disponibles; solo se indica que la decodificacion especulativa con DFlash2 o MTP con `--spec 4` reduce el tiempo por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt | 35B totales / 3B activos | Hasta 65 536 (segun ejemplo de arranque) | Sin benchmarks publicados; verificacion coseno por seccion | Apache 2.0 | Hugging Face, formato Basalt (5 packs) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Referenciado como base del merge |
| Swift-Qwen4-35B-A3B (UkisAI) | 35B totales / 3B activos | No disponible | Reduccion mediana del 54,2 % en tokens de pensamiento (segun el autor) | No disponible | Hugging Face |
| Variantes GGUF del mismo autor (GSQ-RCO / Unsloth UD) | 35B totales / 3B activos | No disponible | Mismo checkpoint, cuantizacion IQ2_S a IQ3_S | Apache 2.0 | Hugging Face, formato GGUF |

No se dispone de datos suficientes para comparar con modelos de otros fabricantes de la misma categoria (MoE de ~35B con vision) porque la informacion proporcionada no incluye sus especificaciones ni resultados.

## Limitaciones y advertencias

- Dependencia de hardware: los packs Basalt estan orientados a NVIDIA Blackwell (sm_120); no hay informacion sobre compatibilidad con GPUs anteriores.
- Formato propietario: requiere el runtime Basalt; no es un checkpoint safetensors estandar ni GGUF, por lo que no funciona directamente en vLLM, llama.cpp, Ollama o TGI. Para esos entornos hay que usar los repositorios GGUF o MLX del mismo autor.
- Sin benchmarks publicados: no hay cifras de MMLU, HumanEval, GSM8K ni evaluaciones de alucinacion en la informacion disponible; las afirmaciones de rendimiento del autor (54,2 % de reduccion de tokens) no vienen acompanadas de tablas verificables.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un riesgo general de los modelos MoE cuantizados a 3 bits, donde la perdida de precision puede afectar a tareas factuales.
- Idiomas: el conjunto exacto de idiomas soportados no esta documentado; el merge se presenta como "Multilingual-Fix" con tag `korean`, pero no hay lista completa ni evaluaciones por idioma.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los LoRA fusionados deben verificarse por separado; la model card no detalla si todos los componentes comparten la misma licencia.
- Contexto: el valor de 65 536 tokens aparece como flag de arranque, no como contexto nativo confirmado; el maximo real no esta disponible.
- Verificacion: las metricas coseno reportadas miden fidelidad de cuantizacion respecto al checkpoint en FP32, no calidad de tareas; no sustituyen a una evaluacion funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- LoRA langleak-fix (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Basalt del base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variantes MLX/Splash: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
