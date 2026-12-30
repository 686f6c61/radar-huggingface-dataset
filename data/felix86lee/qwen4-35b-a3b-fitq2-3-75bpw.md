# felix86lee/Qwen4-35B-A3B-FITQ2-3.75bpw

## Resumen

Qwen4-35B-A3B-FITQ2-3.75bpw es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario felix86lee. Se trata de una cuantizacion de tipo FITQ 2.0 a 3.75 bits por peso (bpw), disenada para ejecutarse de forma nativa en el motor Dolsoe Engine (DS_SM86) v3.3.0 sobre GPUs NVIDIA RTX de la serie 30 (arquitectura sm_86). El modelo base es un MoE (Mixture of Experts) multimodal con capacidad image-text-to-text, orientado a generacion de texto, razonamiento, codigo y matematicas.

El checkpoint ocupa 59,0 GB en el repositorio y declara 25.737.977.224 parametros en los metadatos del Hub. Su principal propuesta de valor es permitir ejecutar un modelo MoE de gran tamano en una unica RTX 3090 de 24 GB con un pico de VRAM medido de 22,11 GiB y una ventana de contexto gestionada con KV cache INT8 de hasta 384K tokens. Incluye un adaptador de gate para coreano (ko_gate_rank1.bin) y soporta decodificacion especulativa mediante un drafter externo (DFlash2).

La relevancia actual del checkpoint radica en que demuestra inferencia local de un MoE multimodal de 35B en hardware consumer de gama alta, con metricas de rendimiento publicadas por el autor (hasta 423,7 tok/s en decodificacion de codigo) y soporte de concurrencia multi-slot. No obstante, la informacion disponible sobre el modelo base y sobre el entrenamiento es muy limitada, y el checkpoint depende de un motor propietario de terceros no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 25.737.977.224 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 384K con KV cache INT8 automatica (variante 3.75 bpw); 256K en la variante 1.75 bpw |
| Tipos de cuantizacion | FITQ 2.0 a 3.75 bpw (checkpoint principal); existe variante hermana a 1.75 bpw |
| Idiomas soportados | no disponible (incluye adaptador de gate para coreano: ko_gate_rank1.bin) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 59,0 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura MoE de tipo qwen4_moe con capacidad multimodal image-text-to-text. El checkpoint aqui descrito es una cuantizacion post-entrenamiento de tipo FITQ 2.0 a 3.75 bits por peso, que reduce el espacio de pesos para encajar en 24 GB de VRAM. El autor no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

Como innovaciones tecnicas del checkpoint destacan: (1) la cuantizacion FITQ 2.0 con un manifiesto (fitq_manifest.json) y verificacion de integridad (.sha256); (2) el soporte de decodificacion especulativa mediante un drafter externo DFlash2 (499 MiB, Apache 2.0); (3) la gestion automatica de KV cache en INT8 que permite contextos de 384K; (4) vision con "Zero-VRAM" (los tensores de vision no consumen VRAM adicional segun el autor); y (5) PLE residente en RAM. El checkpoint incluye un adaptador rank-1 de gate para coreano.

## Capacidades

- Generacion de texto en dominios de prosa, literatura, codigo, JSON, matematicas y razonamiento, con rendimiento medido por el autor en cada uno de esos workloads.
- Procesamiento multimodal image-text-to-text (pipeline declarado en el Hub).
- Razonamiento multi-paso y tareas de matematicas (workloads "math" y "reasoning" medidos en 398,8 y 385,7 tok/s respectivamente).
- Generacion de codigo y JSON estructurado (423,7 y 328,5 tok/s medidos).
- Decodificacion especulativa automatica al proporcionar un drafter DFlash2.
- Concurrencia multi-slot (hasta 4 slots con DS_MAX_RUNNING=4).
- Soporte de coreano mediante adaptador de gate rank-1.
- API compatible con OpenAI en el motor DS_SM86 (/v1) y UI web integrada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking / etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE multimodal en una unica RTX 3090 de 24 GB: el checkpoint cabe con 22,11 GiB de pico de VRAM y 384K de contexto con KV cache INT8, lo que permite desplegar un modelo de 35B en hardware consumer sin necesidad de servidores dedicados.
- Generacion de codigo en pipelines de desarrollo: con 423,7 tok/s en decodificacion de codigo y 328,5 tok/s en JSON, es adecuado para asistentes de codigo locales que necesitan respuestas estructuradas y baja latencia.
- Analisis de documentos largos: la ventana de 384K tokens con KV cache INT8 permite procesar libros, expedientes o repositorios completos en una sola pasada, con un prefill medido de 6.951,6 tok/s a 16K.
- Atencion al cliente automatizada multi-turno: con concurrencia de 4 slots (C=4 a 487,8 tok/s) y TTFT de 88-92 ms con prefijo compartido de 8K, el modelo puede atender varias conversaciones simultaneas con baja latencia inicial.
- Procesamiento de imagenes y texto combinados: el pipeline image-text-to-text permite describir imagenes, extraer informacion de capturas o documentos escaneados y responder preguntas sobre ellas, con vision sin consumo adicional de VRAM segun el autor.
- Razonamiento matematico y analisis tecnico: los workloads de math (398,8 tok/s) y reasoning (385,7 tok/s) lo hacen util para tutoria, resolucion de problemas y analisis de datos estructurados.
- Despliegue en configuracion de doble GPU por pipeline parallel: con una RTX 3090 y una RTX 3060 se obtienen 101,1-102,0 tok/s en modo autorregresivo con reparto automatico de capas (28/12), util para equipos con hardware heterogeneo.
- Extension a 12 GB: la variante hermana de 1.75 bpw (11,39 GiB de pico) permite ejecutar el mismo modelo en una RTX 3060 de 12 GB con 256K de contexto, adecuada para estaciones de trabajo de gama media.

## Benchmarks y rendimiento

El autor publica mediciones de primera parte en el motor DS_SM86 v3.1.0-v3.3.0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica (variante 3.75 bpw, RTX 3090 24 GB) | Valor |
|---|---|
| Decode prose | 264,6 tok/s |
| Decode code | 423,7 tok/s |
| Decode json | 328,5 tok/s |
| Decode random | 191,3 tok/s |
| Decode literature | 226,1 tok/s |
| Decode pattern | 329,1 tok/s |
| Decode math | 398,8 tok/s |
| Decode reasoning | 385,7 tok/s |
| Autorregresivo (AR) | 165,8 tok/s |
| Prefill 16K | 6.951,6 tok/s |
| Hard 130K | 180,7 tok/s decode / 6.798 tok/s prefill |
| Pico de VRAM | 22,11 GiB |
| Contexto con KV INT8 | 384K |

| Metrica adicional | Valor |
|---|---|
| 2-GPU PP (RTX 3090 + RTX 3060) | 11,5 + 5,3 GiB, 28/12 capas, AR 101,1-102,0 tok/s |
| Concurrencia C=2 | 531,1 tok/s |
| Concurrencia C=4 | 487,8 tok/s |
| Concurrencia C=4 con T=0,7 | 448,5 tok/s |
| TTFT con prefijo compartido 8K | 88-92 ms |
| Far Pinned RAM | 7,8K y 1M x 4 PASS |

## Requisitos de hardware

- VRAM estimada: 22,11 GiB de pico para la variante 3.75 bpw; 11,39 GiB para la variante 1.75 bpw.
- GPU recomendadas: RTX 3090 de 24 GB para la variante 3.75 bpw; RTX 3060 de 12 GB para la variante 1.75 bpw; configuracion de doble GPU por pipeline parallel (RTX 3090 + RTX 3060) con 11,5 + 5,3 GiB medidos.
- GPU consumer: si, cabe en RTX 3090 (24 GB) y en RTX 3060 (12 GB con la variante 1.75 bpw). Requiere arquitectura sm_86 (RTX serie 30).
- Opciones de despliegue: exclusivamente Dolsoe Engine (DS_SM86) v3.3.0, con compilacion de cubins sm_86 en Linux (CUDA) o Windows (MSVC + CUDA 12). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 88-92 ms con prefijo compartido de 8K; throughput de 165,8 tok/s en autorregresivo y hasta 531,1 tok/s con concurrencia C=2; prefill de 6.951,6 tok/s a 16K.
- Requiere decodificacion especulativa opcional mediante el drafter DFlash2 (499 MiB, Apache 2.0).
- La vision no consume VRAM adicional segun el autor ("Zero-VRAM Vision"); el PLE reside en RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-3.75bpw (este) | 25.737.977.224 (MoE) | 384K (KV INT8) | Apache-2.0 | DS_SM86 v3.3.0, sm_86 |
| Qwen4-35B-A3B-FITQ2-1.75bpw | no disponible | 256K (KV INT8) | Apache-2.0 | DS_SM86 v3.3.0, sm_86 |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (A3B) | no disponible | no disponible | Ecosistema Qwen estandar |

La comparativa con modelos de otras familias (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada. Las unicas alternativas documentadas son la variante hermana de 1.75 bpw y el modelo base sin cuantizar.

## Limitaciones y advertencias

- Dependencia de un motor propietario: el checkpoint solo se ha verificado en Dolsoe Engine (DS_SM86) v3.3.0 y requiere compilacion de cubins sm_86; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Restriccion de hardware: requiere GPUs NVIDIA sm_86 (RTX serie 30); no se menciona compatibilidad con arquitecturas anteriores o posteriores.
- La cuantizacion a 3.75 bpw implica perdida de precision frente al modelo base; no se publican evaluaciones de degradacion de calidad (perplejidad, benchmarks academicos).
- No se dispone de informacion sobre sesgos, datos de entrenamiento, idiomas soportados ni riesgos de alucinacion del modelo base.
- El adaptador de gate para coreano (ko_gate_rank1.bin) sugiere que el soporte multilingue puede estar sesgado hacia ingles y coreano; el resto de idiomas no esta documentado.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.
- El repo ocupa 59,0 GB, lo que exige espacio en disco considerable ademas de la VRAM.
- La licencia Apache-2.0 permite uso comercial, pero el motor DS_SM86 tiene su propia licencia en el repositorio de GitHub que debe verificarse antes de produccion.
- El rendimiento medido corresponde a workloads sinteticos del autor; no hay evaluaciones independientes.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/felix86lee/Qwen4-35B-A3B-FITQ2-3.75bpw
- Variante hermana 1.75 bpw: https://huggingface.co/felix86lee/Qwen4-35B-A3B-FITQ2-1.75bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
- Motor DS_SM86 (GitHub): https://github.com/Felix-lee86/DS_SM86
