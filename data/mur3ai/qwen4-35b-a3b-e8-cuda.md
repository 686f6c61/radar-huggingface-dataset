# mur3ai/Qwen4-35B-A3B-E8-CUDA

## Resumen

Qwen4-35B-A3B-E8-CUDA es un paquete de pesos precomprimidos del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario mur3ai. No es un modelo entrenado desde cero, sino una cuantizacion agresiva de un Mixture of Experts de 35.000 millones de parametros totales y 3.000 millones activos, orientada a reducir su huella de 111 GB en BF16 hasta un rango de 13,5 a 23,0 GB segun el nivel de calidad elegido.

La propuesta tecnica combina tres piezas: transformada Hadamard rapida (FWHT) con reticula E8 de 8 dimensiones para los tensores del backbone y de los expertos, cuantizacion LDLQ de 2 bits calibrada con 49.000 tokens en ingles, ruso y codigo en los modos de menor tamano, y un runtime CUDA basado en NVRTC (sin necesidad de nvcc) acompanado de decodificacion especulativa nativa mediante un bloque MTP de una capa y una cache KV bifasica llamada PhaseAttn.

Su relevancia practica esta en la eficiencia de memoria: el autor reporta 50-77 tok/s sobre una GPU de consumo de 12 GB, y una cache KV de aproximadamente 2,57 KB por token que permite 128K de contexto en unos 356 MB de VRAM, 256K en 0,70 GB y hasta 1M en 2,76 GB. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y fue publicado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) segun el modelo base Qwen4; el empaquetado incluye backbone de 40 capas, bloque MTP de 1 capa y N-gram PLE de 160M filas |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 128K por defecto con PhaseAttn (356 MB de KV); 256K en 0,70 GB; hasta 1M nativo en 2,76 GB. El contexto nativo del modelo base no se detalla de forma separada |
| Tipos de cuantizacion | Modos progresivos: `3bit` (3b MoE + 3b N-gram), `17gb` (3b MoE + 1.125b N-gram), `16gb` (LDLQ 2b MoE + 2b N-gram), `13gb` (LDLQ 2b MoE + 1.125b N-gram). Backbone en E8-Voronoi 4-bit (4,25 bpp); expertos en E8S+E8R 3-bit (3,25 bpp) o E8S 2-bit LDLQ (2,25 bpp); N-gram en 1,125 bits con reticula esferica E8 de 256 unidades |
| Idiomas soportados | No disponible (la calibracion LDLQ uso 49K tokens en ingles, ruso y codigo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (mas ficheros binarios propios para el N-gram PLE y `tiktoken.model`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B parametros totales y 3B activos. El empaquetado de mur3ai preserva el backbone, los embeddings y el `lm_head` en una representacion E8-Voronoi de 4 bits sin tablas de busqueda (4,25 bits por parametro) junto con normas y routers en BF16 exacto. Los expertos MoE se ofrecen en dos variantes: una version progresiva anidada E8S+E8R de 3 bits sin calibracion, y una version LDLQ de 2 bits por bloques de 8 (block-8 Hessian-LDLQ) calibrada sobre 49.000 tokens en ingles, ruso y codigo. Ademas se incluye un bloque MTP de una capa (0,36 GB) para decodificacion especulativa y un N-gram PLE de 160 millones de filas en dos representaciones (1,125 bits con reticula E8 esferica, o progresiva de 3 bits).

No se indica informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del corpus, ni si hubo RLHF o DPO. El tag `arxiv:2402.04396` sugiere que las tecnicas de cuantizacion E8 se apoyan en un trabajo publicado, pero el detalle de innovaciones declaradas en la model card se limita a FWHT con reticula E8, LDLQ por bloques, decodificacion especulativa MTP y la cache PhaseAttn Biphasic.

## Capacidades

- Generacion de texto autoregresiva en modo estandar, con pipeline `text-generation`.
- Razonamiento y pensamiento: la tarjeta indica que las medidas de rendimiento se tomaron con modo thinking desactivado; no se documenta el comportamiento con thinking activado.
- Codigo: los benchmarks HumanEval del autor reportan entre 78,0% y 92,7% segun modo, lo que evidencia capacidad de generacion de codigo funcional.
- Matematicas: GSM8K entre 95,0% y 97,5% en los cuatro modos.
- Conocimiento general: MMLU entre 74,2% y 82,4%; ARC-Challenge entre 92,2% y 93,4%.
- Decodificacion especulativa integrada mediante bloque MTP de una capa y valor K=2.
- Gestion de contexto largo mediante cache KV bifasica PhaseAttn.
- No se documenta soporte de tool calling, function calling ni modos de agente en la informacion disponible.

## Casos de uso

- Despliegue en estacion de trabajo con GPU de 12 GB: los modos `13gb`, `16gb` y `17gb` caben en una RTX 4080 Laptop de 12 GB con pico de VRAM entre 10,1 y 10,4 GB, permitiendo ejecutar un MoE de 35B en hardware de consumo.
- Asistentes de codigo con contexto largo: los 128K de ventana por defecto y la cache KV de 2,57 KB/token permiten cargar repositorios completos o ficheros extensos sin agotar la VRAM.
- Procesamiento de documentos extensos y analisis multi-documento: el modo de contexto extendido a 256K o 1M habilita tareas de resumen o extraccion sobre corpus que superan la ventana de modelos densos de tamano equivalente.
- Generacion y finalizacion de codigo en IDE: con HumanEval de 85,4% a 92,7% en los modos superiores y velocidad de 71-77 tok/s en los modos LDLQ, es viable para autocompletado interactivo en local.
- Razonamiento matematico asistido: GSM8K de 95,0-97,5% con contexto de 128K para problemas con enunciados largos o cadenas de pasos multiples.
- Prototipado e investigacion con modelos MoE cuantizados: los cuatro modos progresivos permiten medir el compromiso entre PPL (9,53 a 10,82) y tamano de fichero (13,5 a 23,0 GB) sin reentrenar.
- Entornos con RAM limitada: el modo `13gb` (13,84 GB con MTP) cabe en 16 GB de RAM, lo que permite precarga en CPU con intercambio a GPU bajo demanda.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en RTX 4080 Laptop 12 GB con temp=0 (greedy) y thinking OFF; wikitext-2-raw-v1 con 12.264 tokens, ARC-Challenge 256 muestras, MMLU 256 por 12 subjetos, HumanEval 41, GSM8K 40.

| Modo | Tamano | PPL | ARC | MMLU | HumanEval | GSM8K |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 111 GB | ~9,1-9,3 | ~93-95% | ~83-85% | ~90-95% | ~94-96% |
| `3bit` | 22,95 GB | 9,53 | 93,4% | 82,4% | 92,7% | 97,5% |
| `17gb` | 17,51 GB | 9,99 | 93,4% | 80,9% | 85,4% | 97,5% |
| `16gb` | 16,36 GB | 10,27 | 93,0% | 77,0% | 85,4% | 95,0% |
| `13gb` | 13,48 GB | 10,82 | 92,2% | 74,2% | 78,0% | 95,0% |

Nota del autor: en `3bit`, las 38 tareas completadas de HumanEval pasaron sin `AssertionError`; 3 tareas con docstrings largos se truncaron por el limite de `max_new_tokens=320` en los cuatro modos.

| Modo | Metodo | Disco (con MTP) | Ratio | Velocidad de decodificacion | VRAM pico |
|---|---|---:|---:|---:|---:|
| `3bit` | 3b MoE sin datos + NG 3b | 23,31 GB | 4,84x | 51-57 tok/s | 10,1 GB |
| `17gb` | 3b MoE sin datos + NG 1,125b | 17,87 GB | 6,34x | 51-59 tok/s | 10,1 GB |
| `16gb` | LDLQ 2b MoE + NG 2b | 16,72 GB | 6,78x | 72-77 tok/s | 10,3 GB |
| `13gb` | LDLQ 2b MoE + NG 1,125b | 13,84 GB | 8,23x | 71-74 tok/s | 10,4 GB |

## Requisitos de hardware

- GPU minima recomendada: 12 GB de VRAM (el autor reporta 10,1-10,4 GB de pico en los cuatro modos, validado en RTX 4080 Laptop).
- Cabe en GPU de consumo: si, en gama RTX 3080 12 GB, RTX 4070 Ti 12 GB o superior, con overhead para el runtime.
- Memoria de sistema: el modo `13gb` (13,84 GB) cabe en 16 GB de RAM.
- Opciones de despliegue: runtime propio en CUDA basado en NVRTC (repositorio `smurz/qwen4-e8-cuda`), con script `chat_qwen4_e8.py`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, y la libreria declarada en el hub es `custom`.
- Descarga selectiva: es posible bajar solo el perfil deseado (desde 13,8 GB hasta 23,31 GB) en lugar del bundle completo de 35,25 GB, mediante `hf download` con filtros `--include`.
- Latencia y throughput: 51-59 tok/s en modos sin LDLQ y 71-77 tok/s en modos LDLQ (MTP K=2, PhaseAttn 128K por defecto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-E8-CUDA `3bit` | 35B / 3B activos (22,95 GB) | 128K-1M segun PhaseAttn | apache-2.0 | Hugging Face (mur3ai) |
| Qwen4-35B-A3B-E8-CUDA `13gb` | 35B / 3B activos (13,48 GB) | 128K-1M segun PhaseAttn | apache-2.0 | Hugging Face (mur3ai) |

No se han encontrado en la informacion disponible otros modelos comparables de terceros; los datos de referencia son los del propio modelo base BF16 que la ficha incluye. Las diferencias entre variantes son de tamano, calidad (PPL 9,53 a 10,82 frente a ~9,1-9,3 del BF16) y velocidad de decodificacion.

## Limitaciones y advertencias

- Sesgos: no se documentan. Al ser una cuantizacion de Qwen4, los sesgos del modelo base se heredan sin mitigacion adicional.
- Riesgo de alucinacion: no se evalua en la model card. La degradacion de PPL de 9,1-9,3 en BF16 a 10,82 en `13gb` indica perdida medible de calidad, con caida de MMLU de ~83-85% a 74,2% y de HumanEval de ~90-95% a 78,0%.
- Idiomas: la model card no declara idiomas soportados; la calibracion LDLQ cubre ingles, ruso y codigo, por lo que el rendimiento en castellano no esta verificado.
- Licencia: apache-2.0 en la ficha; la licencia del modelo base Qwen4 no se detalla en la informacion disponible y conviene verificarla antes de uso comercial.
- Dependencia de runtime propio: la ejecucion requiere el repositorio `smurz/qwen4-e8-cuda` y CUDA NVRTC; no hay integracion con inferidores estandar.
- Formato propietario: los pesos no son GGUF ni safetensors estandar para el N-gram ni para los expertos E8; no se pueden cargar en llama.cpp, vLLM u Ollama sin trabajo adicional.
- Modelo con 0 descargas y 0 likes: no hay evidencia comunitaria de validacion independiente de los numeros publicados.
- Las cifras de benchmarks corresponden a thinking OFF; no se reporta rendimiento con razonamiento activado.
- La cuantizacion LDLQ de 2 bits se calibro en ingles, ruso y codigo; en dominios distintos puede degradarse por debajo de los valores medidos.

## Enlaces

- Hugging Face: https://huggingface.co/mur3ai/Qwen4-35B-A3B-E8-CUDA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime CUDA: https://github.com/smurz/qwen4-e8-cuda
- Script de benchmarks: https://github.com/smurz/qwen4-e8-cuda/blob/main/run_benchmarks.py
- Script de evaluacion de calidad: https://github.com/smurz/qwen4-e8-cuda/blob/main/eval_ppl_quality.py
- Referencia arXiv en tags: arxiv:2402.04396
