# gizai/Qwen3.5-9B-Gizlang-Q4

## Resumen

Qwen3.5-9B-Gizlang-Q4 es una distribucion cuantizada del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario gizai dentro de su ecosistema Gizlang. El paquete empaqueta los pesos originales en formato propietario `gizlang.llm.2` con cuantizacion de 4 bits en las capas lineales (rotacion de Hadamard con codebook) y cabecera LM en 6 bits, reduciendo el checkpoint BF16 de aproximadamente 19 GB a 7,43 GB. El objetivo declarado es ejecutar el modelo completo, incluida la torre de vision y el cabezal de decodificacion especulativa MTP, en una unica GPU de consumo de 8 GB de VRAM.

El modelo base combina una arquitectura hibrida con 24 capas de atencion lineal Gated DeltaNet y 8 capas de atencion completa, ademas de una torre de vision nativa y un cabezal Multi-Token Prediction para decodificacion especulativa. La ficha tecnica del autor cifra en 6.510.158.272 bytes el fichero `model.safetensors` y en 912.053.704 bytes el `visual.safetensors`, si bien el recuento real de parametros reportado por Hugging Face para el repositorio es de 5.425.826.960 parametros totales, un dato que conviene contrastar antes de dimensionar despliegues.

Su relevancia actual radica en la propuesta de inferencia sin Python, sin PyTorch y sin toolkit CUDA, mediante un binario nativo cerrado (`@giz/llm`) con toolchain de compilacion, runtime e IR de kernels publicados bajo Apache-2.0. El modelo se distribuye con licencia Apache-2.0 y soporte declarado de APIs compatibles con OpenAI, Anthropic y MCP, lo que facilita su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet (atencion lineal) + 8 capas de atencion completa + torre de vision + cabezal MTP |
| Parametros totales | 5.425.826.960 (segun Hugging Face); el autor declara 6.510.158.272 bytes de pesos en `model.safetensors` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens configurados por defecto; hasta 131.072 con `--kv 8` en GPUs de 12-24 GB; 32.768 en ROCm y Metal |
| Tipos de cuantizacion | 4 bits en capas lineales (Hadamard-rotated codebook), 6 bits en cabecera LM; KV cache en 4 u 8 bits |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete propietario `gizlang.llm.2` (no safetensors estandar ni GGUF); el repo incluye ficheros safetensors de origen |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida que intercala 24 capas de atencion lineal Gated DeltaNet con 8 capas de atencion softmax completa, una configuracion orientada a reducir el coste de memoria de la KV cache en contextos largos. Incorpora ademas una torre de vision nativa que habilita la modalidad image-text-to-text y un cabezal Multi-Token Prediction (MTP) que actua como draft model interno para decodificacion especulativa. La cuantizacion aplicada por gizai rota las matrices con transformadas de Hadamard antes de aplicar un codebook de 4 bits, tecnica pensada para preservar la calidad numerica en cuantizaciones agresivas.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO u otras) del modelo original en la informacion proporcionada. El autor tampoco documenta el proceso de calibracion de la cuantizacion ni los datos empleados para construir el codebook. La innovacion tecnica destacable del paquete es la integracion del MTP y de la torre de vision dentro de un unico artefacto de 7,43 GB, con decodificacion especulativa activada de forma nativa.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 65.536 tokens por defecto.
- Razonamiento y respuesta a instrucciones, con soporte declarado de modo de razonamiento en la API compatible con OpenAI.
- Comprension de imagenes: la pipeline es image-text-to-text y el paquete incluye la torre de vision (`visual.safetensors`).
- Tool calling y function calling a traves de la API compatible con OpenAI Chat Completions.
- Integracion con agentes mediante el protocolo MCP (Model Context Protocol).
- Decodificacion especulativa nativa mediante el cabezal MTP, con tasas de aceptacion declaradas del 56 % en el hardware de referencia.
- Soporte multilingue en ingles, chino, coreano, japones y otros idiomas.
- Compatibilidad con la API de Anthropic, lo que permite su uso como backend en herramientas tipo Claude Code.
- Gestion de suspension de maquina virtual (VMM Sleep) para liberar recursos entre peticiones.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial largo gracias a los 65.536 tokens de contexto por defecto, suficientes para incorporar manuales de producto y transcripciones previas sin truncar.
- Asistente de codigo en local: la API compatible con OpenAI permite conectarlo a extensiones de IDE y pipelines de CI/CD mediante tool calling, con la ventaja de que no requiere enviar codigo a servicios externos.
- Procesamiento de documentos con imagenes: al combinar torre de vision y contexto largo, resulta adecuado para extraer informacion de capturas, diagramas o formularios escaneados junto con texto de soporte.
- Agentes autonomos con MCP: la integracion nativa con Model Context Protocol facilita conectar el modelo a servidores de herramientas (ficheros, bases de datos, APIs) en flujos de varios pasos.
- Despliegue en estaciones de trabajo con GPU de consumo: con 7,43 GB de pesos, cabe en tarjetas de 8 GB como la RTX 4060 Laptop, lo que permite prototipar en portatiles sin acceso a cluster.
- Traduccion y asistencia multilingue: el soporte de ingles, chino, coreano y japones lo hace util para equipos que gestionan documentacion en varios idiomas asiaticos.
- Inferencia por lotes en el borde: el binario nativo sin dependencias de Python simplifica el empaquetado en contenedores ligeros y entornos con restricciones de instalacion.

## Benchmarks y rendimiento

El autor publica mediciones de throughput de su runtime, no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos de rendimiento declarados:

| Hardware | Configuracion | Decodificacion mono-stream | Multi-stream / prefill | Capacidad KV |
|---|---|---:|---:|---:|
| NVIDIA RTX 4060 Laptop (8 GB, sm_89) | `--slots 4 --context 65536 --kv 4` | ~193 tok/s (MTP, 56 % aceptacion) frente a 51 tok/s sin draft | 359 tok/s (c2); 1.532 tok/s (prefill 1K) | 118K-122,5K posiciones |
| AMD Radeon 8060S (Strix Halo, gfx1151, ROCm) | `--slots 4 --context 32768 --kv 4` | ~48 tok/s (greedy) | 886-895 tok/s (prefill 1K) | Contexto completo en UMA |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras de throughput anteriores corresponden al runtime Gizlang y no son directamente comparables con implementaciones en vLLM o llama.cpp.

## Requisitos de hardware

- VRAM estimada: 7,43 GB de pesos; el autor indica 4,4 GB residentes en GPU para capas lineales con embeddings y vision en niveles separados, dejando 1,47 GB libres en una GPU de 8 GB con KV de 4 bits.
- GPU de 8 GB: RTX 4060 Laptop, RTX 3060 Ti, RTX 4070 Laptop; contexto de 65.536 tokens y KV de 4 bits.
- GPU de 12-24 GB: permite 16 slots concurrentes, contexto de 131.072 tokens y KV de 8 bits.
- AMD ROCm/HIP: soportado en Strix Halo (gfx1151) con contexto de 32.768 tokens.
- Apple Silicon: soporte Metal con contexto de 32.768 tokens.
- Despliegue: exclusivamente mediante el runtime Gizlang (`giz serve` o `giz ai chat`), instalable via npm (`@gizai/cli`) o binario directo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de la seccion anterior; las cifras son del autor y dependen de la tasa de aceptacion del MTP segun el dominio del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Gizlang-Q4 | 5.425.826.960 (reportado) | 65.536-131.072 | `gizlang.llm.2`, solo runtime Gizlang | Apache-2.0 | Hugging Face (53 descargas) |
| Qwen/Qwen3.5-9B (base) | No disponible en la informacion | No disponible | Safetensors BF16, ecosistema estandar | Apache-2.0 | Hugging Face |
| Ornith-1.5-9B-Gizlang-Q4 | Misma forma de tensores segun el autor | 65.536 | `gizlang.llm.2` | No disponible | Hugging Face |

La comparativa se limita al modelo base y a otra distribucion del mismo autor, ya que no se han proporcionado datos de benchmarks ni especificaciones de alternativas de terceros que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El formato de pesos es propietario (`gizlang.llm.2`) y solo puede ejecutarse con el runtime cerrado `@giz/llm`; no es portable a vLLM, llama.cpp, Ollama ni transformers.
- El binario de inferencia es de codigo cerrado aunque gratuito; solo el compilador, runtime e IR de kernels son Apache-2.0. Esto introduce dependencia de un proveedor unico para produccion.
- Existe una discrepancia entre el recuento de parametros de Hugging Face (5.425.826.960) y el tamano de fichero declarado por el autor (6.510.158.272 bytes); conviene verificar el artefacto antes de dimensionar infraestructura.
- No se han publicado resultados de benchmarks de calidad; las cifras de rendimiento son de throughput y proceden del propio autor.
- La cuantizacion a 4 bits puede degradar tareas sensibles a precision numerica, como matematicas complejas o generacion de codigo con dependencias sutiles.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- El soporte de idiomas declarado no incluye el espanol de forma explicita; el rendimiento en castellano no esta verificado.
- Las mediciones de rendimiento se realizaron con una arquitectura de referencia distinta (Ornith-1.5-9B) con la misma forma de tensores, segun reconoce el autor, por lo que las cifras son extrapolaciones.
- El modelo se publico en diciembre de 2026 y cuenta con 53 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Qwen3.5-9B-Gizlang-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del toolchain Gizlang: https://github.com/gizai/gizlang
- Servicio de inferencia del autor: https://giz.ai
- Documentacion de inferencia: https://gizstack.com/inference
- Manifiestos de release: https://gizstack.com/api/releases
- Paquetes firmados: https://gizstack.com/packages
