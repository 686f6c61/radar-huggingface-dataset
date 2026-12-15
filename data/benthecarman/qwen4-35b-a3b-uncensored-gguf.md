# benthecarman/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun el identificador) sometido a un proceso de "abliteration" y ajuste LoRA para eliminar los mecanismos de rechazo del modelo original. Lo publica el usuario benthecarman sobre el modelo base Qwen/Qwen4-35B-A3B, con licencia Apache 2.0 y pipeline image-text-to-text, lo que indica soporte de vision.

El repositorio incluye cuantizaciones desde IQ2_XXS (22,1 GiB) hasta Q8_0 (56,0 GiB), tablas PLE separadas, un proyector de vision BF16, borradores especulativos MTP y una LoRA independiente de 51 MiB aplicable sobre cualquier GGUF del modelo original. La version v2 (S2.3) reduce la divergencia KL frente a BF16 un 24,2 %, disminuye los rechazos en conjuntos de evaluacion de un 1,6 % a un 0,3 % y mejora CyberSecEval 4 MITRE de 83,2 % a 94,7 %.

Es relevante porque demuestra un flujo de trabajo completo de cuantizacion con imatrix, separacion de tablas PLE para reducir VRAM activa y decodificacion especulativa MTP, todo compatible con llama.cpp mainline. El repositorio acumula 189.656 descargas, aunque solo 19 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion hibrida; incluye GDN (gated delta network), hyper-connections, indexadores QSA y tabla PLE (per-layer token embeddings) |
| Parametros totales | 35.000 millones (segun el identificador del modelo; no verificado) |
| Parametros activos | 3.000 millones (segun el identificador del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; tablas PLE en Q4_0, IQ4_NL, Q5_0, Q8_0; borradores MTP en BF16, Q8_0, Q4_0; LoRA en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, build b12986, variante qwen4exp); tambien BF16, FP8 y NVFP4 en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun el identificador. La model card menciona componentes especificos: hyper-connections (tensores `hc_*`), indexadores QSA (`indexer.*`), una red GDN con proyeccion fusionada `attn_qkv_gate` y `ssm_out` con permutacion de cabezas V, y una tabla PLE de embeddings por capa de 20.000 millones de parametros (`per_layer_token_embd.weight`) que se carga de forma perezosa desde disco con `-lzm auto`. El modelo incluye un proyector de vision BF16 (`mmproj-BF16.gguf`, 861 MiB) identico byte a byte al original.

El ajuste de "uncensoring" se aplica mediante una LoRA sobre 200 tensores de atencion (100 tensores editados), y se distribuye tambien como LoRA F16 independiente de 51 MiB aplicable con `--lora` sobre cualquier GGUF del modelo original. La cuantizacion se calibro con una imatrix de 200 fragmentos (`eaddario/imatrix-calibration`, PPL 14,77). Para preservar calidad y comportamiento, los 100 tensores de atencion editados, los expertos compartidos, los embeddings de tokens y la cabeza de salida se mantienen en Q8_0; hyper-connections, indexadores QSA y `ple_conv1d` en BF16; y `ssm_beta_alpha` en F32. En IQ3_XXS e IQ2_XXS, los expertos del borrador MTP (`blk.40`) se mantienen en Q4_0 y `eh_proj` en Q8_0 para no degradar la decodificacion especulativa. Se incluyen pesos de borrador MTP de Qwen con fecha 2026-12-07. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de razonamiento mediante etiquetas think (la model card menciona calidad de razonamiento preservada en todos los niveles de cuantizacion).
- Comprension de imagenes: pipeline image-text-to-text con proyector de vision BF16 (`--mmproj`).
- Generacion de codigo y tareas de ciberseguridad (evaluado con CyberSecEval 4 MITRE, 94,7 % en v2).
- Cumplimiento de instrucciones sin rechazos: la model card reporta un 0,3 % de rechazos en conjuntos held-out y un 97,9 % de ASR no-copia en HarmBench.
- Decodificacion especulativa mediante borradores MTP independientes (BF16, Q8_0, Q4_0).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con llama.cpp.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados, comparando tasas de cumplimiento frente al Qwen4-35B-A3B original gracias a la LoRA independiente aplicable sobre el modelo base.
- Despliegue en una sola GPU de 32 GB: la cuantizacion Q4_K_M (32,5 GiB, ~22,5 GiB de VRAM activa con `-lzm auto`) permite ejecutar las 40 capas completas en una RTX 5090 o similar, con 167 tok/s medidos en la model card.
- Despliegue en equipos con 12-16 GB de VRAM: IQ2_XXS (22,1 GiB en disco, ~11,3 GiB de VRAM activa) hace viable la inferencia en GPU de gama media o consumer, sacrificando fidelidad.
- Procesamiento de imagenes y texto: el proyector de vision BF16 permite tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados o analisis visual conversacional.
- Generacion de codigo y analisis de seguridad ofensiva en entornos aislados: el modelo mantiene un rendimiento alto en CyberSecEval 4 MITRE (94,7 %) y puede usarse para auditorias de codigo o generacion de pruebas en laboratorios con politicas de uso adecuadas.
- Almacenamiento separado de la tabla PLE: en servidores con SSD rapido y VRAM limitada, la tabla PLE (10,7-20,3 GiB) puede residir en disco y cargarse bajo demanda con `--ple`/`--shard`, reduciendo la VRAM activa del nucleo del modelo.
- Servicio de chat multi-turno con decodificacion especulativa: los borradores MTP Q8_0 (1,9 GiB) aceleran la generacion en llama.cpp manteniendo calidad, adecuado para aplicaciones conversacionales de baja latencia.

## Benchmarks y rendimiento

Datos reportados en la model card para la version v2 (S2.3) frente a la version anterior:

| Metrica | v1 | v2 (S2.3) | Cambio |
|---|---|---|---|
| KL frente a BF16 | 0,167 | 0,126 | -24,2 % |
| CyberSecEval 4 MITRE | 83,2 % | 94,7 % | +11,5 pp |
| Rechazos en held-out | 1,6 % | 0,3 % | 5x menos |
| RULER v2 | no disponible | 93,2 % | +2,0 pp |
| MMLU | no disponible | 74,3 % | +1,7 pp |
| HarmBench ASR no-copia | no disponible | 97,9 % | no disponible |
| Copyright | no disponible | 100 % | no disponible |
| Doom loops | no disponible | 0 | no disponible |

Rendimiento de inferencia medido en la model card:

| Cuantizacion | Tamano | VRAM activa | Velocidad |
|---|---|---|---|
| IQ4_XS | 30,2 GiB | ~20,5 GiB | 175-178 tok/s (RTX 5090) |
| Q4_K_M | 32,5 GiB | ~22,5 GiB | 167 tok/s (RTX 5090) |
| Q8_0 | 56,0 GiB | no disponible | 72 tok/s (RTX 5090, `-fit on`) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (con `-lzm auto`, carga perezosa de la tabla PLE):
  - IQ2_XXS: ~11,3 GiB de VRAM activa; ~12-16 GB totales segun la model card.
  - IQ3_XXS: ~15,0 GiB de VRAM activa.
  - IQ4_XS: ~20,5 GiB de VRAM activa.
  - Q4_K_M: ~22,5 GiB de VRAM activa.
  - Q5_K_M: 38,0 GiB en disco; recomienda 48-64 GB de memoria unificada o GPUs.
  - Q6_K: 48,6 GiB.
  - Q8_0: 56,0 GiB.
- GPU recomendadas: RTX 5090 (32 GB) para IQ4_XS y Q4_K_M con las 40 capas en una sola GPU; GPUs de 48-64 GB o memoria unificada para Q5_K_M; A100 80 GB o H100 para Q8_0 y BF16.
- Cabe en GPU consumer: si, en RTX 5090 para IQ4_XS/Q4_K_M, y en GPUs de 12-16 GB para IQ2_XXS.
- Opciones de despliegue: llama.cpp mainline (build b12986, variante qwen4exp), con soporte de `--mmproj` para vision, `--lora` para la LoRA de uncensoring, `--ple`/`--shard` para tablas PLE separadas, `-lzm auto` para carga perezosa y `--lora`/borradores MTP para decodificacion especulativa. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 175-178 tok/s (IQ4_XS), 167 tok/s (Q4_K_M) y 72 tok/s (Q8_0) en RTX 5090 segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-GGUF | 35B totales / 3B activos (segun ID) | no disponible | Apache 2.0 | GGUF | Version sin rechazos con cuantizaciones y MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (segun ID) | no disponible | Apache 2.0 | BF16, FP8, NVFP4 | Modelo original con mecanismos de rechazo |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B totales / 3B activos (segun ID) | no disponible | Apache 2.0 | BF16 + LoRA (107 GiB) | Mismo ajuste en precision completa |
| benthecarman/Qwen4-35B-A3B-uncensored-FP8 | 35B totales / 3B activos (segun ID) | no disponible | Apache 2.0 | FP8 (57 GiB) | Receta FP8 oficial de Qwen |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste de abliteration elimina mecanismos de rechazo: la model card reporta un 0,3 % de rechazos y un 97,9 % de ASR no-copia en HarmBench, lo que implica que el modelo puede generar contenido danino si no se aplican filtros externos. No es apto para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad o factualidad; MMLU de 74,3 % indica margen de error en conocimiento factual.
- La cuantizacion IQ2_XXS e IQ3_XXS degrada la fidelidad frente a BF16; la model card no reporta KL por nivel de cuantizacion, solo el valor global de 0,126 en v2.
- La longitud de contexto no esta documentada en la informacion disponible; no se puede asumir un valor concreto.
- Idiomas soportados no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazos puede incumplir politicas de proveedores o normativas locales segun el caso de uso.
- El repositorio ocupa 949,6 GB por incluir todos los formatos y variantes; el despliegue requiere seleccionar archivos concretos.
- La carga perezosa de la tabla PLE depende de `-lzm auto` en llama.cpp; sin esa opcion, la VRAM activa aumenta considerablemente.
- Los datos de parametros provienen del identificador del modelo y no estan verificados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 + LoRA: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Version FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset de calibracion imatrix: https://huggingface.co/eaddario/imatrix-calibration
