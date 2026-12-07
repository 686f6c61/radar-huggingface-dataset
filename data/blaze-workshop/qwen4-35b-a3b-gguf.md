# Blaze-Workshop/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts desarrollado originalmente por el equipo Qwen y cuantizado por Blaze-Workshop mediante la herramienta upstream `llama.cpp` con calibracion por matriz de importancia (`imatrix`). El modelo original declara 35B parametros totales con 3B activos por token, aunque el repositorio safetensors asociado reporta 55.518.065.792 parametros reales, una discrepancia que conviene tener en cuenta al planificar el despliegue.

La relevancia de esta publicacion es practica: ofrece builds GGUF que caben y funcionan en hardware de gama baja. Segun la model card, el build IQ4_XS de 29,25 GiB alcanza velocidades de decodificacion de en torno a 22-24 tokens por segundo en un portatil Windows con GTX 1650 de 4 GB de VRAM, 16 GB de DDR4 y un Ryzen 5 5600H, gracias a la combinacion de cuantizacion agresiva, offload parcial y fijacion selectiva de precision en tensores criticos.

El modelo es solo texto en esta release: el proyector de vision (`mmproj`) no se incluye. La licencia es Apache 2.0, lo que facilita el uso comercial. El contexto declarado en los benchmarks alcanza los 16k tokens con KV cache en q8, con margen teorico hasta 78k-79k segun la tabla de headroom del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, con componentes de atencion hibrida (`hc_`, `ssm_beta_alpha`) y embedding por capa (PLE) |
| Parametros totales | 35B declarados en la model card; 55.518.065.792 segun safetensors del repo |
| Parametros activos | 3B |
| Longitud de contexto | 16k verificado en benchmarks; headroom declarado hasta 78k-79k con KV q8 y 132k-133k con KV q4 |
| Tipos de cuantizacion | IQ4_XS (recomendada), Q3_K_M; embd/output en Q8_0, PLE en IQ4_NL, HC/SSM en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `qwen4-imatrix.dat` como fichero de calibracion) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE de 35B totales y 3B activos, con atencion hibrida: los tensores `hc_` y `ssm_beta_alpha` en BF16 sugieren componentes de estado o atencion lineal combinados con atencion clasica, y la presencia de `per_layer_token_embd` (tabla PLE) apunta a un esquema de embeddings por capa. El template Jinja oficial incluye soporte de etiquetas think y un parametro `effort`, lo que indica un modo de razonamiento configurable. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El trabajo de cuantizacion es el aporte diferencial de esta release: se aplico `llama-quantize` con `--imatrix qwen4-imatrix.dat` y fijacion de precision por tensor (`token_embd.weight=q8_0`, `^output.weight=q8_0`, `per_layer_token_embd.weight=iq4_nl`, `hc_=bf16`, `ssm_beta_alpha=bf16`, `ple_conv1d=bf16`) para preservar el razonamiento, la generacion de codigo y la estabilidad de la atencion hibrida. La conversion se hizo sin MTP (multi-token prediction).

## Capacidades

- Generacion de texto conversacional multi-turno con template Jinja oficial embebido.
- Razonamiento configurable mediante etiquetas think y parametro `effort` en el template.
- Generacion de codigo (la cuantizacion declara preservar esta capacidad de forma explicita).
- Razonamiento matematico y de varios pasos (soportado por el modo think, aunque sin benchmarks especificos publicados).
- Solo texto en esta release: sin vision, sin audio y sin `mmproj` incluido.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags).
- Tool calling y function calling: no confirmado de forma explicita en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en portatil de gama media: con IQ4_XS (29,25 GiB) y offload parcial en una GTX 1650 de 4 GB, el modelo genera a ~22-24 t/s, suficiente para autocompletado y revision de parches en local sin depender de la nube.
- Razonamiento con contexto medio en estaciones modestas: el build verificado a 16k tokens con KV q8 permite analizar documentos tecnicos o ficheros de codigo largos manteniendo ~22,5 t/s de decodificacion.
- Servidor local compatible con OpenAI: `kinetrex serve` expone una API local a ~24 t/s, util para prototipar agentes o integrar el modelo en herramientas que ya hablan el protocolo OpenAI.
- Procesamiento por lotes en CPU/GPU mixta: con Q3_K_M (27,47 GiB, 1,78 GiB menos que IQ4_XS) se reduce el espacio en disco y se mantiene la fijacion de precision en tensores criticos, adecuado para pipelines de resumen o clasificacion de texto.
- Desarrollo y evaluacion de prompts con modo think: el parametro `effort` del template permite alternar entre respuestas rapidas y cadenas de razonamiento mas largas, util para comparar calidad frente a coste en tareas de analisis.
- Despliegue en entornos con requisitos de licencia permisiva: Apache 2.0 permite uso comercial interno y redistribucion, lo que encaja en productos que necesitan inferencia local sin ataduras de licencia restrictiva.
- Educacion e investigacion reproducible: el fichero `qwen4-imatrix.dat` y los SHA-256 publicados permiten reproducir la cuantizacion y verificar integridad, util en estudios comparativos de cuantizacion.

## Benchmarks y rendimiento

Calidad (IQ4_XS):

| Metrica | Valor |
|---|---|
| WikiText-2 perplexity | 8,2430 +/- 0,40481 (chunks 12, contexto 512) |
| Comparativa citada | Mejor que ISTA-DASLab/GSQ-RCO-IQ3_XXS (8,2865, 37,30 GB) |

Rendimiento en hardware de referencia (AMD Ryzen 5 5600H, 16 GB DDR4, GTX 1650 4 GB, NVMe PCIe Gen 3, Windows 11):

| Configuracion | Decodificacion | Prompt eval | VRAM | Lectura SSD/token |
|---|---|---|---|---|
| ctx 4096, kv f16 | 22,61 t/s (44,2 ms/tok) | 12,09 t/s | 3.111 MiB | 21 MiB/tok |
| ctx 16384, kv q8 | 22,54 t/s (44,4 ms/tok) | 11,16 t/s | 3.254 MiB | 21 MiB/tok |
| ConPTY 4k q8 | 24,7 t/s | no disponible | no disponible | no disponible |
| ConPTY 16k q8 | 24,6 t/s | no disponible | no disponible | no disponible |
| Warm serve | 24,14-24,71 t/s | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el build IQ4_XS ocupa 29,25 GiB en disco y se ejecuta con solo ~3,1-3,3 GiB de VRAM reales gracias al offload parcial a RAM y SSD; se requiere al menos 16 GB de RAM del sistema.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM puede servir como acelerador parcial (verificado con GTX 1650); para carga completa en VRAM hacen falta GPUs con 24-32 GB (RTX 3090/4090, A100 40 GB, H100).
- Consumer GPU: si, cabe en GPUs de gama de entrada (GTX 1650 4 GB) con offload; en RTX 3060 12 GB o RTX 4060 Ti 16 GB se puede aumentar `-ngl` y mejorar el throughput.
- Opciones de despliegue: `llama.cpp` (requiere build con soporte Qwen4 y `--jinja`), KineT-rex (Windows, instaladores en HF), servidor local compatible con OpenAI via `kinetrex serve`. vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: ~44 ms por token en la referencia de 4 GB VRAM; entre 22 y 25 t/s segun modo (cold bench, ConPTY o warm serve); prompt eval de 11-12 t/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (este) | 35B totales / 3B activos | 16k verificado, hasta ~79k con KV q8 | Apache 2.0 | GGUF | Cuantizacion imatrix con precision fijada por tensor |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar; incluye vision si se anade mmproj |
| ISTA-DASLab/GSQ-RCO-IQ3_XXS | no disponible | no disponible | no disponible | GGUF | Referencia de perplexity citada: 8,2865 (peor que este IQ4_XS) |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: la model card declara 35B totales, pero el safetensors del repo reporta 55,5B; conviene verificar el conteo real antes de dimensionar infraestructura.
- Solo texto: no incluye `mmproj`, por lo que no hay capacidades de vision en esta release (el autor sugiere que podria anadirse mas adelante).
- Idiomas no declarados: no hay lista oficial de idiomas soportados; el rendimiento multilingue es incierto.
- Riesgo de alucinacion: inherente a los modelos generativos; el modo think y el parametro `effort` no eliminan este riesgo.
- Cuantizacion agresiva: IQ4_XS y Q3_K_M pueden degradar tareas sensibles aunque la perplexity se mantenga; Q3_K_M es aun mas compacto y potencialmente menos fiel.
- Dependencia de herramientas: requiere un build de `llama.cpp` con soporte Qwen4 y usar `--jinja` para que el template se renderice correctamente; sin ello el formato de razonamiento puede romperse.
- Rendimiento dependiente de SSD: la lectura de 21 MiB por token implica que un SSD NVMe es practicamente obligatorio para sostener los ~22 t/s reportados.
- Tool calling no confirmado: no hay evidencia explicita de soporte de function calling en la informacion disponible.
- Sesgos: no se han documentado sesgos especificos en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Blaze-Workshop/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web e interactivos de benchmarks: https://kinet-rex.pages.dev/
- Instaladores Windows (KineT-rex): https://huggingface.co/Blaze-Workshop/KineT-rex
- Documentacion, benchmarks e issues: https://github.com/Blaze-Workshop/KineT-rex-Docs
