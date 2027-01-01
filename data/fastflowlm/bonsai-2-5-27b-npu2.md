# FastFlowLM/Bonsai-2.5-27B-NPU2

## Resumen

Bonsai-2.5-27B-NPU2 es un paquete de pesos precompilados para la NPU AMD XDNA2 de Ryzen AI, publicado por FastFlowLM el 29 de diciembre de 2026. Se deriva de forma sin perdida del modelo Ternary-Bonsai-2.5-27B-GGUF de prism-ml (archivo Ternary-Bonsai-2.5-27B-PQ2_0.gguf, licencia Apache-2.0) y esta pensado para ejecutarse exclusivamente en el runtime FastFlowLM (FLM) version 1.0.18 o superior sobre hardware AMD Ryzen AI con NPU XDNA2.

El modelo base pertenece a la familia Qwen3.5-27B y emplea una arquitectura hibrida DeltaNet + GQA de 64 capas, con cuantizacion ternaria nativa de 2 bits (`PQ2_0`) y rotaciones de Walsh-Hadamard, sometida a verificacion de ida y vuelta en las 918 tensores. Su interes inmediato es que permite ejecutar un modelo de 27B parametros completamente en local sobre la NPU de un portatil o mini-PC con Ryzen AI Max+ PRO 395, con un consumo de memoria de aproximadamente 9,4 GB de RSS a 32K de contexto y sin GPU dedicada.

El objetivo de esta publicacion es ofrecer una ruta de despliegue out-of-the-box en NPU: un solo comando (`flm run bonsai2.5:27b` o `flm serve bonsai2.5:27b`) expone un servidor compatible con la API de OpenAI, con razonamiento conmutable, tool calling y cache de prefijos hibrida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida DeltaNet + GQA, 64 capas (familia Qwen3.5-27B) |
| Parametros totales | 27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K por defecto; hasta 64K soportados |
| Tipos de cuantizacion | PQ2_0 (pesos ternarios nativos de 2 bits con rotaciones de Walsh-Hadamard) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos empaquetados para NPU XDNA2 (`npu2`); el modelo base se distribuye en GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen3.5-27B, con 64 capas que combinan DeltaNet (mecanismo de atencion lineal) y atencion GQA. La innovacion central de esta variante es la cuantizacion ternaria nativa de 2 bits PQ2_0, aplicada con rotaciones de Walsh-Hadamard para reducir el error de cuantizacion; el autor indica que la conversion se ha verificado sin perdida en los 918 tensores del modelo base. FastFlowLM ha reempaquetado esos pesos para el formato `npu2` de la NPU XDNA2, de modo que la inferencia se ejecuta directamente sobre la unidad de procesamiento neuronal.

La model card no proporciona datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset) ni detalla si hubo fases de RLHF, DPO u otro ajuste por preferencias, ni el procedimiento de destilacion o cuantizacion ternaria empleado originalmente. Tampoco describe innovaciones adicionales de entrenamiento; las caracteristicas destacadas en la publicacion son de inferencia: razonamiento conmutable mediante etiquetas think con niveles `low`, `medium`, `high` y `xhigh`, tool calling compatible con OpenAI y cache de prefijos hibrida.

## Capacidades

- Generacion de texto conversacional de proposito general con el modelo base Qwen3.5-27B.
- Modo de razonamiento conmutable mediante etiquetas think, con niveles `low`, `medium`, `high` y `xhigh`, que permite ajustar el coste de tokens de pensamiento.
- Tool calling y function calling con interfaz compatible con OpenAI.
- Razonamiento en varios pasos mediante el modo de pensamiento y la conversacion multi-turno.
- Contexto largo: 32K tokens por defecto y hasta 64K.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision ni audio en esta publicacion; las etiquetas del repositorio se limitan a `text-generation` y `qwen3_5_text`.

## Casos de uso

- Asistente local en portatiles Ryzen AI: ejecutar un modelo de 27B en la NPU con unos 9,4 GB de RSS y 32K de contexto mediante `flm run bonsai2.5:27b`, sin GPU dedicada ni conexion a la nube.
- Chatbot interno o de atencion al cliente en entornos de oficina: levantar un servidor con `flm serve bonsai2.5:27b` que expone una API compatible con OpenAI y encaja con clientes existentes sin reescribir integraciones.
- Generacion de codigo asistida en local: usar el endpoint OpenAI-compatible desde editores o extensiones de IDE, con tool calling para ejecutar pruebas o consultar repositorios en contexto largo.
- Agentes multi-paso en el borde: el tool calling y el modo de razonamiento con etiquetas think permiten encadenar llamadas a herramientas locales (ficheros, shell, APIs internas) sin salir del equipo.
- Procesamiento de documentos largos en privacidad: analisis de contratos, informes o expedientes de decenas de miles de tokens gracias a la ventana de 32K-64K y a la cache de prefijos hibrida para conversaciones repetidas sobre el mismo documento.
- Laboratorio de investigacion sobre cuantizacion ternaria: el paquete permite evaluar PQ2_0 frente a otros esquemas de cuantizacion en un entorno controlado, con metricas de prefill y decode reproducibles.
- Inferencia de baja latencia en dispositivos: portatiles o mini-PC con NPU XDNA2 para prototipos de asistentes de voz o formularios, aunque el throughput de decode (4,39-6,44 tok/s) limita su uso a tareas no interactivas en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas de rendimiento de inferencia medidas con `flm bench bonsai2.5:27b -c 32768` en una plataforma AMD Ryzen AI Max+ PRO 395 (XDNA2, FLM v1.0.18, Ubuntu 24.04 XRT, 2 iteraciones, modo de energia Performance):

| Longitud de contexto | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|
| 1k | 89,6 | 6,44 |
| 2k | 85,5 | 6,35 |
| 4k | 84,6 | 6,17 |
| 8k | 85,2 | 5,83 |
| 16k | 83,8 | 5,26 |
| 32k | 74,2 | 4,39 |

## Requisitos de hardware

- Hardware imprescindible: NPU AMD XDNA2 (Ryzen AI), con FLM 1.0.18 o superior. El repositorio almacena 7,3 GB de pesos, pero la carga en memoria citada es de ~9,4 GB RSS a 32K de contexto.
- Plataforma de referencia: AMD Ryzen AI Max+ PRO 395 con los datos de throughput anteriores.
- No cabe en GPU convencionales (NVIDIA, AMD Radeon) ni en CPU con vLLM, llama.cpp, Ollama o TGI: el formato `npu2` esta pensado solo para la NPU XDNA2 y el runtime FLM.
- Opciones de despliegue documentadas: `flm run bonsai2.5:27b` para CLI interactivo y `flm serve bonsai2.5:27b` para servidor compatible con OpenAI.
- Latencia y throughput: 4,39-6,44 tok/s en decode y 74,2-89,6 tok/s en prefill segun la longitud de contexto (tabla anterior).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bonsai-2.5-27B-NPU2 (FastFlowLM) | 27B | 32K (hasta 64K) | PQ2_0 ternaria 2 bits, formato `npu2` | 4,39-6,44 tok/s decode; 74,2-89,6 tok/s prefill en Ryzen AI Max+ PRO 395 | Apache-2.0 | NPU XDNA2 + FLM >= 1.0.18 |
| Ternary-Bonsai-2.5-27B-GGUF (prism-ml) | 27B | no disponible | PQ2_0 en GGUF | no disponible | Apache-2.0 | GGUF generico (runtime no detallado) |
| Otros modelos de ~27B para NPU XDNA2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de informacion sobre el propio modelo y su origen; no se han encontrado datos verificables de alternativas equivalentes en NPU XDNA2 en la busqueda realizada.

## Limitaciones y advertencias

- Dependencia total de plataforma: requiere NPU AMD XDNA2 y FastFlowLM >= 1.0.18; no es portable a otras arquitecturas ni runtimes de inferencia.
- Throughput bajo: 4,39-6,44 tok/s en decode limita la interactividad en respuestas largas y el uso en produccion de tiempo real.
- Rendimiento en calidad no verificado: no hay benchmarks publicados de MMLU, HumanEval ni similares, ni comparaciones frente a modelos equivalentes.
- Cuantizacion ternaria agresiva: aunque la conversion se verifica sin perdida en todos los tensores, los pesos de 2 bits implican perdida de precision frente al modelo original de 27B; el impacto real en tareas exigentes no esta cuantificado.
- Idiomas no indicados: la model card no lista idiomas soportados; se desconoce el rendimiento en castellano.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad; como modelo generativo presenta riesgo de alucinacion, mas acusado en el modo de razonamiento de bajo nivel.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de la licencia; hay que revisar `LICENSE` y `NOTICE.txt` en el repositorio.
- Contexto de 64K: soportado, pero las metricas publicadas solo llegan a 32K y el rendimiento cae a 4,39 tok/s en decode a esa longitud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FastFlowLM/Bonsai-2.5-27B-NPU2
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Web oficial de FastFlowLM: https://fastflowlm.com/
- Documentacion de FastFlowLM: https://fastflowlm.com/docs/
- Repositorio GitHub de FastFlowLM: https://github.com/ROCm/FastFlowLM
- Releases de FastFlowLM: https://github.com/ROCm/FastFlowLM/releases
- Articulo externo sobre FastFlowLM y NPU Ryzen AI: https://lecompute.fr/edge-ai/fastflowlm-amd-npu-ryzen-ai/
