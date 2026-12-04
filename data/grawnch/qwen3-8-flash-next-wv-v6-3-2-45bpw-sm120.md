# Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120

## Resumen

Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120 es una cuantizacion extrema del modelo Qwen/Qwen3.8-Flash-Next, un transformer MoE hibrido de 180.000 millones de parametros publicado por el equipo Qwen. La version que nos ocupa la firma el usuario independiente Grawnch y aplica su pipeline propietario WV-v6.3 con destilacion E2E de etapa 3, comprimiendo los pesos hasta 2,45 bits por peso (bpw). El resultado son 42,97 GB de pesos en GPU y 71,77 GB en total, incluyendo el modulo PLE en Q4_0 y un drafter especulativo DFlash2 autocontenido.

El modelo base combina 48 capas hibridas de tipo GDN y QSA, 512 expertos enrutados mas uno compartido y un esquema de 4 flujos mHC. La cuantizacion se construye desde los pesos BF16 originales mediante VQ-4096 en 4D para expertos calientes, VQ8 de 4 cosets para expertos frios, un preludio L00..L07 a 3,00 bpw o mas, SVD Top-24 y un lm_head PQ-1 en BF16 puro. Se anade una epoca de destilacion global de 524.000 tokens contra el profesor BF16 sin coste adicional de memoria.

La relevancia de esta ficha es doble: por un lado documenta el estado del arte en cuantizacion agresiva de modelos MoE de gran tamano (el autor reporta una KLD de 0,176124 frente al BF16, un 43,6 % mejor que su version anterior WV-v6); por otro, demuestra que un modelo de 180B puede ejecutarse en una unica GPU Blackwell de 96 GB con decodificacion especulativa a mas de 300 tok/s. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (48 capas GDN/QSA, 512 expertos enrutados + 1 compartido, 4 flujos mHC) |
| Parametros totales | 180B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K verificado en prefill; 16,7K validado en needle recall |
| Tipos de cuantizacion | 2,45 bpw (WV-v6.3); PLE en Q4_0; lm_head en BF16 (PQ-1) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE hibrido con 48 capas que alternan mecanismos GDN (probablemente una variante de attention lineal o gated delta network) y QSA (attention con algun esquema de compresion de KV). Dispone de 512 expertos enrutados mas un experto compartido, y una organizacion de 4 flujos mHC (multi-head composition o similar). El modelo original se distribuye en BF16 y suma 180.000 millones de parametros.

La version WV-v6.3 no reentrena el modelo: reconstruye los pesos desde BF16 aplicando un esquema de cuantizacion por capas y por tipo de experto. Los expertos "calientes" usan VQ-4096 en 4 dimensiones, los "frios" usan VQ8 de 4 cosets, el preludio (capas L00 a L07) se mantiene a 3,00 bpw o mas, y se aplica SVD Top-24 y un lm_head PQ-1 en BF16 puro. Sobre esa base se ejecuta una epoca de destilacion E2E global de 524.000 tokens contra el profesor BF16 para compensar la perdida de fidelidad, sin incrementar el coste de inferencia. El autor reporta que el resultado iguala o supera en KLD a la cuantizacion UD-Q2_0 de Unsloth con un tamano notablemente inferior.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation y tag conversational).
- Razonamiento y matematicas: el autor reporta una KLD de 0,036284 y un 92,62 % de acuerdo top-1 en el conjunto SelfGen_MathCode.
- Generacion de codigo: incluido en el conjunto de evaluacion SelfGen_MathCode y con throughput medido especificamente en tareas de codigo (280,2 tok/s).
- Generacion de JSON estructurado: medido en el benchmark de decodificacion especulativa (341,8 tok/s).
- Decodificacion especulativa autocontenida mediante DFlash2, que acelera la inferencia sin necesidad de un modelo borrador externo.
- Soporte de contexto largo: needle recall verificado a 16,7K tokens (3/3 PASS) y prefill medido hasta 32K.
- Capacidades de agente y tool calling: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline declarado es exclusivamente text-generation.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue de un modelo de 180B en una unica GPU Blackwell de 96 GB: gracias a los 42,97 GB de pesos en GPU, cabe en una RTX PRO 6000 96GB y permite servir un MoE de gran escala sin infraestructura multi-GPU.
- Inferencia de baja latencia en produccion: con decodificacion especulativa DFlash2 se alcanzan 311,50 tok/s de media en B=1 (hasta 408,7 tok/s en generacion de 512 tokens), adecuado para asistentes interactivos.
- Servicio por lotes de alto throughput: el bucle especulativo en C++ con B=16 alcanza 1.003,19 tok/s agregados, apropiado para pipelines de generacion masiva (resumen, clasificacion, extraccion).
- Generacion de codigo y completado en IDE: el modelo mantiene un 92,62 % de acuerdo top-1 en MathCode y 280,2 tok/s en tareas de codigo, lo que lo hace viable para autocompletado y generacion de funciones en entornos de desarrollo.
- Procesamiento de documentos largos: con 16,7K tokens de contexto verificado en needle recall y prefill a 6.969 tok/s en esa longitud, sirve para analisis de contratos, informes o articulos extensos.
- Generacion de JSON y salidas estructuradas: los 341,8 tok/s medidos en JSON permiten usarlo como backend de extraccion de datos y rellenado de formularios en pipelines automatizados.
- Razonamiento matematico asistido: los 389,4 tok/s en tareas de matematicas y la baja KLD en ese dominio lo hacen adecuado para tutoria o verificacion de calculos.
- Prototipado en GPU consumer: el autor simula un escenario en RTX 5090 de 32 GiB con DMA hibrido y 96,5 % de hit, obteniendo 284,9 tok/s en matematicas y 162,3 tok/s en prosa, lo que abre la puerta a estaciones de trabajo de gama alta.

## Benchmarks y rendimiento

Calidad frente a BF16 (16.376 tokens no vistos, runtime v22.9.0, sm_120a):

| Metrica | WV-v6.3 2,45 bpw + E2E | WV-v6 2,45 bpw | Unsloth UD-Q2_0 |
|---|---:|---:|---:|
| Tamano GPU / total con PLE | 42,97 GB / 71,77 GB | 50,74 GB / 79,54 GB | ~70+ GB |
| KLD All_Val_16384 | 0,176124 (-43,6 % vs v6) | 0,312510 | 0,194990 |
| PPL All_Val_16384 (BF16 = 2,8962) | 2,9672 (dPPL +0,0710) | no disponible | no disponible |
| Acuerdo top-1 | 88,01 % | no disponible | no disponible |
| KLD / top-1 WT2_2048 | 0,274454 / 86,33 % | no disponible | no disponible |
| KLD / dPPL External_HeldOut | 0,119304 / -0,2406 | no disponible | no disponible |
| KLD / top-1 SelfGen_MathCode | 0,036284 / 92,62 % | no disponible | no disponible |

Rendimiento en RTX PRO 6000 96GB (sm_120a, runtime v22.9.0):

| Benchmark | Medido |
|---|---|
| Paridad greedy (96 pasos) | 96/96 PASS |
| Decode B=1 con CUDA Graph | 119,26 tok/s (46,84 GiB VRAM residente) |
| Decode especulativo DFlash2 B=1 | 311,50 tok/s de media (Math 389,4; 512-tok 408,7; JSON 341,8; Code 280,2; Prose 234,6) |
| Bucle especulativo C++ B=16 | 1.003,19 tok/s agregados |
| Prefill TC (2K / 8K / 16,7K / 32K) | 5.826 / 7.209 / 6.969 / 7.058 tok/s |
| Needle recall a 16,7K | 3/3 PASS |
| Simulacion RTX 5090 32 GiB con DMA hibrido (96,5 % hit) | Math 284,9; Code 221,0; Prose 162,3 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 42,97 GB para los pesos en GPU; 46,84 GiB residentes medidos durante el decode; 71,77 GB en total si se cargan los 28,80 GB del PLE en Q4_0 en el mismo dispositivo.
- GPU recomendadas: RTX PRO 6000 96GB (Blackwell, sm_120a) es la plataforma de referencia validada. El runtime soporta tambien sm_86 (Ampere) y sm_89 (Ada Lovelace) en Linux y Windows.
- GPU consumer: el autor simula un escenario en RTX 5090 de 32 GiB con DMA hibrido y 96,5 % de hit, alcanzando 162,3 a 284,9 tok/s segun tarea. No se garantiza que quepa integramente en 32 GiB sin ese esquema de offload.
- Opciones de despliegue: runtime propietario wv_runtime v1.5.3 (instalable via wheel desde Grawnch/wv-runtime-binaries), con CLI `python -m wv_runtime.serve --model ... --max-seq 8192`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 119,26 tok/s en decode plano B=1; 311,50 tok/s medios con especulacion DFlash2; 1.003,19 tok/s agregados en B=16; prefill de 5.826 a 7.209 tok/s entre 2K y 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | KLD (All_Val_16384) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| WV-v6.3 2,45 bpw (este) | 180B (MoE) | 42,97 GB GPU / 71,77 GB total | 0,176124 | Apache 2.0 | Hugging Face (Grawnch) |
| WV-v6 2,45 bpw | 180B (MoE) | 50,74 GB GPU / 79,54 GB total | 0,312510 | Apache 2.0 | Hugging Face (Grawnch) |
| Unsloth UD-Q2_0 | 180B (MoE) | ~70+ GB | 0,194990 | Apache 2.0 | Hugging Face (Unsloth) |
| Qwen3.8-Flash-Next BF16 | 180B (MoE) | no disponible | 0 (referencia) | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- La cuantizacion a 2,45 bpw introduce degradacion medible: PPL de 2,9672 frente a 2,8962 del BF16 (dPPL +0,0710) y un 88,01 % de acuerdo top-1, lo que implica que aproximadamente uno de cada ocho tokens difiere del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y el autor es un particular, no el equipo Qwen. No hay validacion independiente de las cifras reportadas.
- El despliegue depende de un runtime propietario (wv_runtime) distribuido como wheel desde un repositorio del mismo autor; no hay soporte documentado para ecosistemas estandar como vLLM, llama.cpp u Ollama.
- El rendimiento reportado se ha medido en sm_120a (Blackwell). En sm_86 y sm_89 el runtime esta soportado pero no se publican cifras de throughput ni de calidad.
- El escenario de RTX 5090 de 32 GiB es una simulacion con DMA hibrido, no una medicion real en ese hardware.
- No se dispone de informacion sobre sesgos, idiomas soportados ni capacidades de tool calling o agentes; no debe asumirse su disponibilidad en produccion.
- Riesgo de alucinacion: inherente al modelo base y potencialmente agravado por la cuantizacion agresiva; conviene validar salidas en dominios criticos.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el runtime propietario puede tener condiciones propias no detalladas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Binarios del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Wheel del instalador: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/wheels/wv_runtime_installer-1.5.3-py3-none-any.whl
