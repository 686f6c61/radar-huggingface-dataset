# karwin7664/VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ

## Resumen

VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ es un paquete GGUF cuantizado con el formato propietario VTQ 1.0 (VoltaXceed Quantization) del modelo multimodal Muse-Glimmer-1.5-30B, en su variante sin censura publicada por OpenUncensored y derivada originalmente de meta-models/Muse-Glimmer-1.5-30B. Lo mantiene el usuario de Hugging Face karwin7664 y esta disenado para ejecutarse de forma nativa en GPU Volta (Tesla V100, sm_70) mediante el motor VoltaXceed-Dense, que aprovecha los Tensor Cores FP16 m8n8k4 de esa arquitectura.

El repositorio agrupa en un unico bundle tres niveles de cuantizacion del modelo principal (All-VTQ_T3P5, All-VTQ_T4 y All-VTQ_T5), un borrador especulativo oficial de 5 capas DFlash-2 en VTQ_T4 y un proyector visual mmproj de 50 capas en VTQ_T5 y VTQ_T4. El objetivo es permitir inferencia de un modelo de aproximadamente 30.000 millones de parametros, con vision y decodificacion especulativa, dentro de una unica Tesla V100 de 16 GB sin offload, algo inviable con cuantizaciones convencionales de mayor precision.

Su relevancia actual reside en dos factores: por un lado, la rareza de un stack de cuantizacion e inferencia optimizado especificamente para Volta, una generacion de GPU que sigue siendo abundante en entornos academicos y de alquiler; por otro, la variante uncensored, que elimina el sesgo de rechazo mediante edicion selectiva de matrices sin degradar el MMLU declarado por el autor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language model) con vision tower de 50 capas; cuantizado en formato VTQ 1.0 Quadpair |
| Parametros totales | Aproximadamente 30.000 millones (denominacion del modelo); el Hub declara 2.772.159.744 parametros en los metadatos de pesos completos, cifra que no concuerda con el nombre y no se aclara en la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita; el autor menciona una cache KV INT8 de 32K en sus medidas de memoria |
| Tipos de cuantizacion | VTQ 1.0 GGUF v3 en tres niveles: All-VTQ_T3P5, All-VTQ_T4 (4,125 bits por peso, 22,31 dB de SQNR) y All-VTQ_T5; tambien KV INT8 para la cache |
| Idiomas soportados | Ingles, coreano y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 con cuantizacion vectorial/lattice VTQ 1.0, mas archivos mmproj de vision y un drafter DFlash-2 |

## Arquitectura y entrenamiento

El modelo subyacente es Muse-Glimmer-1.5-30B, un transformer denso con capacidad vision-language y un tower visual de 50 capas. Sobre esa base, OpenUncensored publico una variante uncensored que, segun la model card, edita unicamente 104 matrices self_attn.o_proj y mlp.down_proj, reduciendo las tasas de rechazo de 99/100 a 5/100 sin alterar el MMLU (87,7 % antes y despues) y con una deriva KL de 0,017. El resto de tensores, incluidos el tower visual, los embeddings, lm_head y las capas de normalizacion, se mantienen identicos byte a byte al modelo original, lo que preserva la compatibilidad con el drafter oficial DFlash-2 y el mmproj.

La capa de cuantizacion es la aportacion tecnica principal. VTQ 1.0 es un cuantizador vectorial/lattice sin calibracion que mapea directamente sobre los Tensor Cores m8n8k4 de Volta. El repositorio incluye el borrador especulativo DFlash-2 VTQ_T4 de 5 capas, que permite verificacion sin perdida y acelera la decodificacion. Segun el autor, All-VTQ_T4 (4,125 bpw) junto con DFlash-2 y una cache KV INT8 de 32K ocupa 14,87 de 15,51 GiB en una Tesla V100 de 16 GB con un 0 % de offload; All-VTQ_T3P5 con el mismo drafter mas el mmproj de vision a 50/50 en VRAM cabe dejando 649,5 MiB libres. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y coreano, con soporte multilingue adicional.
- Comprension de imagenes y generacion de texto condicionada por imagen (pipeline image-text-to-text) mediante el mmproj de 50 capas.
- Razonamiento y conocimiento general: el modelo base declara un 87,7 % en MMLU.
- Decodificacion especulativa sin perdida mediante el drafter DFlash-2 incluido.
- Variante uncensored/abliterated: el autor declara una reduccion de rechazos de 100 a 5 por cada 100 peticiones.
- Ejecucion nativa en GPU Volta (sm_70) y ejecucion portable en Ampere, Turing, Ada y Blackwell segun la tabla de motores compatibles del repositorio.
- Soporte de tool calling, function calling y modo agente: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en Tesla V100 de 16 GB: el bundle All-VTQ_T4 con DFlash-2 y cache KV INT8 de 32K cabe en una unica V100 sin offload (14,87/15,51 GiB), lo que permite desplegar un modelo de 30.000 millones con vision en hardware Volta ya amortizado.
- Despliegue con vision completa en una sola GPU de 16 GB: usando All-VTQ_T3P5 mas el mmproj VTQ_T5 a 50/50 en VRAM y 32K de KV, el autor reporta 649,5 MiB de VRAM libre, adecuado para entornos de investigacion con un solo acelerador.
- Prototipado de agentes con razonamiento imagen-texto en entornos academicos: las V100 de 16 y 32 GB son frecuentes en clusters universitarios; el motor VoltaXceed-Dense ofrece batched serving continuo para servir varias conversaciones simultaneas.
- Evaluacion de cuantizacion en investigacion: la existencia de tres niveles VTQ (T3P5, T4, T5) con checksums SHA-256 permite medir de forma reproducible la relacion calidad/memoria en un mismo modelo y comparar SQNR (22,31 dB en T4).
- Procesamiento de documentos con imagenes en idioma coreano e ingles: el pipeline image-text-to-text y el soporte declarado de en y ko encajan con tareas de extraccion y resumen de contenido visual en entornos bilingues.
- Desarrollo de aplicaciones sin filtros de contenido: la variante uncensored, con edicion limitada a 104 matrices y sin perdida apreciable de MMLU (87,7 % en ambos casos), sirve para proyectos que requieren respuestas sin rechazo en dominios como ficcion, analisis de contenido sensible o red teaming.
- Integracion en pipelines de datos masivos con decodificacion especulativa: DFlash-2 VTQ_T4 de 5 capas acelera la generacion sin perdida, util en tareas de etiquetado y anotacion de volumen alto.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la informacion disponible son los del modelo base y del proceso de edicion uncensored:

| Metrica | Valor | Observaciones |
|---|---|---|
| MMLU (base) | 87,7 % | Cifra declarada por el autor de Muse-Glimmer-1.5-30B |
| MMLU (uncensored) | 87,7 % | Sin variacion tras la edicion de 104 matrices |
| Tasa de rechazo | 99/100 a 5/100 | Reduccion de rechazos por edicion de matrices |
| Deriva KL | 0,017 | Medida de desviacion tras la edicion uncensored |
| SQNR de VTQ_T4 | 22,31 dB | Calidad de cuantizacion a 4,125 bits por peso |
| VRAM All-VTQ_T4 + DFlash-2 + KV INT8 32K | 14,87 / 15,51 GiB | En Tesla V100-SXM2 de 16 GB, 0 % offload |
| VRAM All-VTQ_T3P5 + DFlash-2 + vision 50/50 + KV | 649,5 MiB libres | En una unica V100 de 16 GB |

No se han publicado resultados de HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible. El repo indica que todo artefacto GGUF se verifico en GPU Tesla V100-SXM2-16GB fisicas con sumas SHA-256 en SHA256SUMS.txt, pero no se aportan cifras de throughput o latencia.

## Requisitos de hardware

- VRAM para All-VTQ_T4 con DFlash-2 y KV INT8 de 32K: 14,87 de 15,51 GiB, es decir, cabe integramente en una Tesla V100 de 16 GB sin offload.
- VRAM para All-VTQ_T3P5 con DFlash-2, vision mmproj VTQ_T5 a 50/50 y KV de 32K: 649,5 MiB libres en una V100 de 16 GB.
- GPU objetivo principal: Tesla V100 de 16 GB o 32 GB, tanto en configuracion simple como en 2x NVLink con paralelismo de tensor TP=2.
- GPU compatibles segun la tabla del autor: Turing (Quadro RTX 6000/8000, 2080 Ti, T4, sm_75), Ampere (A100, CMP 170HX, RTX 30, sm_80/sm_86), Ada (RTX 40, L40S, RTX 6000 Ada, sm_89) y Blackwell (RTX PRO 6000, RTX 50, DGX Spark, sm_120a/121a).
- Cabe en GPU de consumo: no se documenta en la informacion disponible muestras en GPU consumer; las RTX 30 y 40 aparecen como compatibles en los motores pero sin cifras de VRAM ni de rendimiento.
- Opciones de despliegue: VoltaXceed-Dense (vxd), CUDAXceed (hub unificado), TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense y BlackwellXceed-Dense; el autor menciona serving con continuous batching. No se indican soporte de vLLM, llama.cpp, Ollama ni TGI. El cuantizador es VTQ, un formato propio no compatible con motores GGUF convencionales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este artefacto ni de modelos comparables con la misma cuantizacion VTQ en la informacion proporcionada. A nivel de identidad del modelo, la ultima fila resume la relacion entre el artefacto y sus predecesores.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| karwin7664/VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ | Denominacion 30B; metadatos 2,77B | 32K por la cache KV INT8 citada | Apache 2.0 | HF, 4.799 descargas, 0 likes | Bundle VTQ con DFlash-2, mmproj y tres niveles de cuantizacion; exclusivo para motores Xceed |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B segun su denominacion | No disponible | No especificada | HF | Modelo base uncensored, MMLU 87,7 %, 99/100 a 5/100 rechazos |
| meta-models/Muse-Glimmer-1.5-30B | 30B segun su denominacion | No disponible | No especificada | HF | Modelo original; tower visual de 50 capas y drafter DFlash-2 compatibles byte a byte |
| Modelos densos de 27-32B multimodal en GGUF convencional | 27-32B | 32K-128K (segun modelo) | Variables | Amplia (llama.cpp, vLLM) | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Variante uncensored/abliterated: elimina la mayor parte del sesgo de rechazo por edicion de 104 matrices. Aunque el autor reporta una deriva KL de 0,017 y MMLU identico, esta edicion puede eliminar barreras de seguridad y aumentar las respuestas problematicas en dominios sensibles; no es aconsejable en aplicaciones orientadas al publico sin filtros externos.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad, HaluEval ni datasets similares. Como en todo modelo de 30B, la alucinacion sigue siendo un riesgo relevante.
- Cobertura idiomatica: la model card y los metadatos solo declaran con certeza ingles y coreano, ademas de una etiqueta generica de multilingue. El uso en castellano no esta documentado y no se garantiza su calidad.
- Dependencia de motor: el formato VTQ 1.0 y la libreria voltaxceed-dense no son compatibles con llama.cpp, Ollama, vLLM ni TGI convencionales, lo que limita la portabilidad a la familia de motores Xceed del autor del repositorio.
- Perfil de mantenimiento: el repositorio tiene 0 likes y lo mantiene un autor individual (karwin7664); la continuidad del proyecto y de su ecosistema de motores depende de un solo desarrollador.
- Discrepancia en parametros: el nombre del modelo indica 30B pero los metadatos del Hub declaran 2.772.159.744 parametros en pesos completos; la电容 cifra no se aclara en la documentacion y debe tratarse con cautela al planificar recursos.
- Requisito de VRAM: los numeros citados (14,87/15,51 GiB) son para una Tesla V100 de 16 GB; no hay cifras publicadas para otras GPUs, por lo que en A100, RTX 4090 o similares el consumo real puede variar.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los avisos y atribuciones del modelo base y del ecosistema Xceed; conviene revisar los terminos del motor VoltaXceed-Dense por separado.
- Ausencia de benchmarks verificables: no hay resultados de HumanEval, GSM8K, MT-Bench ni evaluaciones especificas de la vision tower, por lo que la calidad final tras combinar la edicion uncensored y la cuantizacion VTQ no esta cuantificada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de meta-models: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Configuracion interactiva y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del ecosistema: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X del proyecto: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Fork para Turing: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork para Ampere: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork para Ada: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork para Blackwell: https://github.com/wjsghk7664/BlackwellXceed-Dense
