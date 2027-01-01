# FastFlowLM/EXAONE-3.5-2.4B-Instruct-NPU2

## Resumen

EXAONE-3.5-2.4B-Instruct-NPU2 es una cuantizacion de 4 bits (Q4_K) de EXAONE-3.5-2.4B-Instruct, un modelo de lenguaje bilingue (ingles y coreano) desarrollado por LG AI Research, adaptada por FastFlowLM para ejecutarse exclusivamente en la NPU XDNA 2 de los procesadores AMD Ryzen AI. El modelo resuelve el problema de desplegar un LLM de 2.400 millones de parametros en el silicio NPU ya presente en portatiles y equipos de escritorio con Ryzen AI, sin necesidad de GPU dedicada ni de recompilar nada.

Arquitectura transformer con 30 capas, tamano oculto de 2560, feed-forward SwiGLU de 7168, 32 cabezas de atencion con 8 cabezas key/value y embeddings compartidos (tied). Admite 32.768 tokens de contexto y genera texto puro (text-in, text-out), sin modo de razonamiento ni tool calling. Es relevante ahora porque forma parte del ecosistema emergente de inferencia local sobre NPU, un nicho en el que los runtimes especializados estan empezando a ofrecer alternativas reales a la inferencia en GPU.

El modelo se distribuye en el formato propietario `q4nx` de FastFlowLM y no es cargable por otros runtimes. La licencia EXAONE AI Model License Agreement 1.1 - NC restringe el uso a investigacion y fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador), 30 capas, hidden size 2560, SwiGLU FFN 7168, 32 cabezas atencion / 8 KV, tied embeddings |
| Parametros totales | 2,4B (2.400 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K (matrices de proyeccion y MLP), Q8_0 (output head), BF16 (embeddings y normas) |
| Idiomas soportados | Ingles, coreano |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (investigacion y uso no comercial) |
| Formato de pesos | `q4nx` (formato propietario de FastFlowLM; no compatible con llama.cpp, GGUF ni otros runtimes) |

## Arquitectura y entrenamiento

El modelo base es EXAONE-3.5-2.4B-Instruct de LG AI Research, un transformer decoder-only de 2,4B parametros con 30 capas, dimension oculta de 2560, feed-forward SwiGLU con dimension intermedia 7168, 32 cabezas de atencion con 8 cabezas key/value (GQA) y embeddings compartidos. La version NPU2 no cambia la arquitectura ni los pesos mas alla de la cuantizacion: las matrices de proyeccion y MLP se cuantizan a 4 bits con Q4_K, la cabeza de salida a 8 bits Q8_0 y los embeddings y normalizaciones permanecen en BF16. La matriz de importancia para el Q4_K proviene de la version GGUF de bartowski.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO) ni innovaciones especificas en atencion o decodificacion. Se sabe que es un modelo instruction-tuned bilingue en ingles y coreano y que no incluye modo de razonamiento ni soporte de tool calling.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento de complejidad moderada en linea con un modelo de 2,4B; los datos de precision frente a BF16 muestran 97,4% de coincidencia top-1 en tareas de razonamiento.
- Generacion de codigo: 96,4% de coincidencia top-1 frente al modelo BF16 en la familia de tareas `code`.
- Seguimiento de instrucciones (instruction following) mediante el ajuste instructivo del modelo base.
- Ventana de contexto de 32.768 tokens para tareas que requieran contexto largo, aunque con degradacion de rendimiento apreciable en la NPU (ver requisitos de hardware).
- No soporta modo de razonamiento explicito (sin etiquetas think ni thinking mode).
- No soporta tool calling ni function calling.
- No soporta capacidades multimodales (vision, audio) ni agentes multi-paso con uso de herramientas.
- Capacidad multilingue limitada a ingles y coreano.

## Casos de uso

- Asistente conversacional local en portatil con Ryzen AI: el modelo se ejecuta completamente sobre la NPU XDNA 2 sin GPU dedicada, con 32k de contexto para mantener conversaciones multi-turno en ingles o coreano.
- Prototipado de aplicaciones de IA en el borde (edge AI): desarrolladores que quieran validar flujos de generacion de texto en dispositivos AMD Ryzen AI antes de escalar a modelos mayores o a inferencia en la nube.
- Generacion de codigo asistida en IDE en entornos sin GPU: la coincidencia del 96,4% frente al BF16 en tareas de codigo permite sustituciones y autocompletado basicos con baja latencia (hasta 32,4 tokens/s en decodificacion a 1k de contexto).
- Resumen y clasificacion de documentos en coreano o ingles: con 32.768 tokens de contexto el modelo puede procesar informes, correos o articulos extendidos localmente, evitando enviar datos sensibles a servicios externos.
- Chat interno de I+D: dado que la licencia es solo para investigacion y uso no comercial, el escenario natural es el uso dentro de equipos de investigacion que evaluen inferencia sobre NPU sin coste de licencia comercial.
- Benchmarking y validacion de cuantizacion: el modelo sirve para comparar perdida de precision de Q4_K frente a BF16 en arquitecturas Ryzen AI, usando las metricas de KL divergence y top-1 match publicadas.
- Educacion y demos offline: ejecucion en aula o demostraciones en ferias sin conexion a internet ni hardware GPU, gracias a la inferencia integrada en la NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad respecto al modelo BF16 y de velocidad en NPU:

Fidelidad frente a BF16 (teacher-forced, coincidencia top-1 y divergencia KL con top-20 logprobs):

| Familia de tarea | Posiciones | KL vs BF16 | Top-1 match |
|---|---:|---:|---:|
| sweep | 493 | 0,065 | 85,2% |
| chat | 219 | 0,052 | 90,9% |
| reason | 1.819 | 0,017 | 97,4% |
| code | 384 | 0,023 | 96,4% |
| tools | 275 | 0,016 | 97,8% |
| long | 192 | 0,053 | 89,6% |
| multi | 187 | 0,042 | 92,0% |
| **Total** | **3.569** | **0,029** | **94,5%** |

Rendimiento en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB DRAM), Ubuntu 24.04, FastFlowLM 1.0.18 dev, `flm bench` media de 3 ejecuciones:

| Contexto | 1k | 2k | 4k | 8k | 16k | 32k |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tokens/s) | 4.050 | 4.071 | 3.456 | 2.736 | 1.925 | 1.115 |
| Decode (tokens/s) | 32,4 | 30,6 | 27,8 | 23,5 | 17,9 | 12,2 |

## Requisitos de hardware

- Requiere una NPU AMD Ryzen AI basada en XDNA 2. No se ejecuta en GPU NVIDIA, GPU AMD Radeon generica ni CPU en este formato.
- La prueba de rendimiento publicada se realizo en un AMD Ryzen AI MAX+ PRO 395 (Strix Halo) con 128 GB de DRAM; el modelo ocupa aproximadamente 2 GB, por lo que cabe en configuraciones con mucha menos memoria.
- No se han publicado requisitos minimos de VRAM ni de RAM distintos de los del equipo de prueba.
- Software: runtime FastFlowLM (FLM) version 1.0.18 o superior, que es la primera release que soporta este modelo. Comandos de uso: `flm run exaone3.5:2.4b` o `flm serve exaone3.5:2.4b`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: los pesos estan en `q4nx`, formato propietario de FLM.
- Latencia y throughput: prefill entre 4.071 y 1.115 tokens/s y decodificacion entre 32,4 y 12,2 tokens/s segun el contexto elegido (de 1k a 32k), medidos en el equipo de referencia.
- Existe una version alternativa en 8 bits mas fiel al BF16: `EXAONE-3.5-2.4B-Instruct-Q80-NPU2` (`exaone3.5-q80:2.4b`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion | Notas |
|---|---|---|---|---|---|
| EXAONE-3.5-2.4B-Instruct-NPU2 (este) | 2,4B | 32.768 | EXAONE 1.1 - NC (solo investigacion, no comercial) | FastFlowLM en NPU AMD Ryzen AI XDNA 2 | Formato `q4nx`, no portable |
| LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct (base) | 2,4B | 32.768 | EXAONE 1.1 - NC | Cualquier runtime transformer (vLLM, TGI, etc.) en GPU/CPU | Pesos BF16, sin cuantizar |
| FastFlowLM/EXAONE-3.5-2.4B-Instruct-Q80-NPU2 | 2,4B | 32.768 | EXAONE 1.1 - NC | FastFlowLM en NPU AMD Ryzen AI XDNA 2 | Cuantizacion 8 bits, mayor fidelidad frente a BF16 y mayor tamano |
| bartowski/EXAONE-3.5-2.4B-Instruct-GGUF | 2,4B | 32.768 | EXAONE 1.1 - NC | llama.cpp / Ollama y otros runtimes GGUF | Permite cuantizaciones Q4_K, Q5_K, Q8_0 etc. |

No se dispone en la informacion proporcionada de comparativas con modelos de otros proveedores (Llama, Qwen, Mistral) del mismo tamano.

## Limitaciones y advertencias

- Licencia EXAONE AI Model License Agreement 1.1 - NC: prohibido el uso comercial. Solo investigacion y fines no comerciales. Leer el archivo LICENSE antes de distribuir o usar los pesos.
- Formato propietario `q4nx`: los pesos no son cargables en llama.cpp, vLLM, Ollama, TGI ni otros runtimes. Solo funciona con FastFlowLM.
- Requiere hardware AMD Ryzen AI (XDNA 2) y version de FLM 1.0.18 o superior; no funciona en equipos sin esa NPU.
- Sin tool calling, sin modo de razonamiento y sin capacidades multimodales; limitaciones relevantes para agentes y pipelines complejos.
- Solo dos idiomas: ingles y coreano. No hay soporte documentado de espanol.
- Riesgo de alucinacion inherente a un modelo de 2,4B y a la cuantizacion Q4_K; la coincidencia top-1 frente al BF16 cae al 85,2% en la familia `sweep` y al 89,6% en `long`.
- La ventana de 32k esta soportada, pero la decodificacion cae a 12,2 tokens/s a 32k y el prefill a 1.115 tokens/s, lo que puede hacer impractico el uso intensivo con contextos largos.
- El modelo base de LG AI Research no publica en esta ficha datos de sesgos, composicion del dataset ni evaluaciones de seguridad; se recomienda revisar la model card del modelo base antes de usarlo en produccion.
- Este modelo es una derivacion de terceros (FastFlowLM) no oficial del modelo base; la calidad de la cuantizacion y del formato depende del autor.
- La informacion disponible no incluye detalles de alineacion (RLHF/DPO) ni de datos de entrenamiento, lo que limita la evaluacion de riesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/EXAONE-3.5-2.4B-Instruct-NPU2
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct
- Version 8 bits: https://huggingface.co/FastFlowLM/EXAONE-3.5-2.4B-Instruct-Q80-NPU2
- GGUF de bartowski (matriz de importancia): https://huggingface.co/bartowski/EXAONE-3.5-2.4B-Instruct-GGUF
- FastFlowLM (web oficial): https://fastflowlm.com/
- FastFlowLM (documentacion): https://fastflowlm.com/docs/
- Guia de EXAONE en FastFlowLM: https://fastflowlm.com/docs/models/exaone/
- Benchmarks de EXAONE 3.5 en FastFlowLM: https://fastflowlm.com/docs/benchmarks/exaone3.5_results/
- Repositorio GitHub de FastFlowLM: https://github.com/ROCm/FastFlowLM
- Releases de FastFlowLM: https://github.com/ROCm/FastFlowLM/releases
- Articulo de LeCompute sobre FastFlowLM: https://lecompute.fr/edge-ai/fastflowlm-amd-npu-ryzen-ai/
