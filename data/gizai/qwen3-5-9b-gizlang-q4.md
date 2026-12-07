# gizai/Qwen3.5-9B-Gizlang-Q4

## Resumen

Qwen3.5-9B-Gizlang-Q4 es una cuantizacion de 4 bits del modelo Qwen/Qwen3.5-9B publicada por el usuario gizai bajo el formato propietario `gizlang.llm.2`. El modelo base combina una arquitectura hibrida: 24 capas de atencion lineal Gated DeltaNet, 8 capas de atencion completa, una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y una torre de vision nativa. La cuantizacion reduce el checkpoint BF16 original de aproximadamente 19 GB a 7,43 GB, con el objetivo declarado de que los pesos y una cache KV de 4 bits de mas de 120K posiciones quepan en una GPU de consumo de 8 GB.

El paquete emplea rotacion de Hadamard y codebooks de 4 bits para las capas lineales, manteniendo la cabeza LM en 6 bits. Se distribuye junto a un runtime propietario (`giz`, binario estatico de 66 MB) que expone APIs compatibles con OpenAI, Anthropic y MCP, y que no requiere Python, PyTorch ni toolkit de CUDA. Esto lo diferencia de las cuantizaciones GGUF/AWQ habituales, que dependen de llama.cpp, vLLM o TGI.

Es relevante porque propone ejecutar un modelo multimodal de ~9B con contexto largo en hardware modesto, a costa de depender de un binario cerrado y de un formato de pesos no estandar. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la ficha se basa exclusivamente en la model card del autor, sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas Gated DeltaNet (atencion lineal) + 8 capas de atencion completa + 1 capa MTP + torre de vision; clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 5.425.826.960 (safetensors); el autor describe el modelo base como 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens segun configuracion; 65.536 recomendado en GPU de 8 GB; 32.768 en ROCm y Apple Silicon |
| Tipos de cuantizacion | Q4 con rotacion de Hadamard y codebook en capas lineales; cabeza LM en 6 bits; cache KV en 4 u 8 bits |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue (segun metadatos) |
| Licencia | Apache-2.0 (pesos); el runtime `giz` es propietario |
| Formato de pesos | `gizlang.llm.2` (safetensors: `model.safetensors` de 6.510.158.272 B y `visual.safetensors` de 912.053.704 B) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida de 32 capas: 24 capas de Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste de contexto largo, y 8 capas de atencion softmax completa. Incorpora una cabeza de Multi-Token Prediction (MTP) que actua como draft model interno para decodificacion especulativa, y una torre de vision que habilita la entrada de imagenes (pipeline `image-text-to-text`). La cuantizacion de gizai aplica rotacion de Hadamard antes de la cuantizacion de 4 bits con codebook, una tecnica que reparte los valores atipicos para reducir el error de cuantizacion, y conserva la cabeza LM en 6 bits.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF/DPO) en la informacion proporcionada. La model card tampoco detalla el proceso de calibracion de la cuantizacion ni los hiperparametros del codebook.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes junto a texto (vision-language), con soporte de imagenes en la API de chat.
- Tool calling y function calling a traves de la API compatible con OpenAI.
- Compatibilidad con agentes: endpoint compatible con Anthropic Messages, lo que permite apuntar Claude Code al servidor local, y soporte de MCP.
- Decodificacion especulativa nativa mediante la cabeza MTP (sin draft model externo).
- Capacidades multilingues en ingles, chino, coreano y japones.
- Gestion de VRAM mediante VMM Sleep (endpoint `/v1/sleep`) para liberar memoria sin destruir los CUDA graphs.
- Servido concurrente con multiples slots (`--slots`) y cache KV configurable en 4 u 8 bits.

## Casos de uso

- Asistente de codigo local con Claude Code: configurando `ANTHROPIC_BASE_URL` hacia el servidor local, el modelo actua como backend de un agente de programacion sin enviar codigo a la nube, lo que encaja en entornos con requisitos de confidencialidad.
- Analisis de documentos con imagenes: la torre de vision y el contexto de hasta 131K tokens permiten procesar capturas, diagramas o PDFs renderizados junto a texto largo en una sola pasada.
- Atencion al cliente automatizada: los multiples slots (`--slots 4` o `16`) y el contexto de 65K-131K permiten mantener conversaciones concurrentes con historial largo en una unica GPU.
- Automatizacion de agentes con MCP: la compatibilidad con MCP y tool calling permite conectar el modelo a servidores de herramientas locales (ficheros, bases de datos, APIs) para flujos multi-paso.
- Inferencia en portatil con GPU de 8 GB: con ~193 tok/s en decodificacion de un solo stream en una RTX 4060 Laptop, es viable para prototipado y demos sin infraestructura dedicada.
- Procesamiento batch de texto multilingue (en/zh/ko/ja): util para clasificacion, resumen o extraccion en pipelines que requieran varios idiomas asiaticos junto a ingles.
- Entornos air-gapped: el runtime declara funcionamiento 100% offline tras la descarga inicial, adecuado para despliegues sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de rendimiento del runtime:

| Escenario | Hardware | Decodificacion (1 stream) | Prefill / multi-stream | Capacidad KV |
|---|---|---|---|---|
| Q4 + MTP, `--slots 4 --context 65536 --kv 4` | RTX 4060 Laptop 8 GB (sm_89) | ~193 tok/s (MTP, 56% aceptacion) frente a 51 tok/s sin draft | 359 tok/s (c2); 1.532 tok/s (prefill 1K) | 118K-122,5K posiciones |
| ROCm, `--slots 4 --context 32768 --kv 4` | AMD Radeon 8060S (Strix Halo, gfx1151) | ~48 tok/s (greedy) | 886-895 tok/s (prefill 1K) | Contexto UMA completo |

Nota del autor: las cifras se extrapolan de otro modelo con la misma forma de tensores (Ornith-1.5-9B-Gizlang-Q4), por lo que no son mediciones directas de este checkpoint.

## Requisitos de hardware

- VRAM estimada: ~6,5 GB de pesos en GPU (4,4 GB de lineales residentes mas embeddings y vision por niveles) y 1,47 GB libres con 65K de contexto y KV de 4 bits en una GPU de 8 GB.
- GPU recomendadas: RTX 4060 Laptop, RTX 3060 Ti, RTX 4070 Laptop para 8 GB; RTX 4090/A100/H100 para mayor concurrencia (16 slots) y KV de 8 bits con 131K de contexto.
- Cabe en GPU de consumo: si, segun el autor, en tarjetas de 8 GB; tambien en Apple Silicon (Metal) y AMD via ROCm/HIP.
- Opciones de despliegue: exclusivamente el runtime `giz` (via `npm install -g @gizai/cli` o instalador binario). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: ~193 tok/s en decodificacion single-stream con MTP en RTX 4060 Laptop; ~1.532 tok/s de prefill a 1K tokens; ~48 tok/s en Radeon 8060S. Cifras declaradas por el autor, no verificadas de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Gizlang-Q4 | 5,43B (safetensors) | 65K-131K | `gizlang.llm.2` + runtime `giz` propietario | Apache-2.0 (pesos) | HF, 0 descargas |
| Qwen/Qwen3.5-9B (BF16) | ~9B | No disponible en la informacion | safetensors, ecosistema estandar (vLLM, TGI, etc.) | Apache-2.0 | HF |
| Cuantizaciones GGUF/AWQ de modelos ~9B | ~9B | Segun configuracion | GGUF/AWQ + llama.cpp/vLLM | Segun modelo base | Amplia |

No se dispone de datos de benchmarks para comparar calidad frente a alternativas. La diferencia principal frente al checkpoint BF16 es el tamano (7,43 GB frente a ~19 GB) y la dependencia de un runtime cerrado.

## Limitaciones y advertencias

- El runtime de inferencia (`giz`) es un binario propietario, no auditables ni modificable; la garantia de "cero telemetria" se basa en la declaracion del autor y en la verificacion con `strace`, no en codigo abierto.
- El formato `gizlang.llm.2` no es estandar: no hay soporte en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y crea dependencia de un unico proveedor.
- Las cifras de rendimiento se extrapolan de otro modelo con la misma forma de tensores, no se miden directamente sobre este checkpoint.
- El repo registra 0 descargas y 0 likes, y la fecha de creacion (2026-12-07) es posterior a la del conocimiento de referencia; no hay validacion independiente de calidad ni de seguridad.
- No se han publicado resultados de benchmarks de calidad; se desconoce la degradacion introducida por la cuantizacion Q4 con codebook frente al BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de tasa de alucinacion para esta cuantizacion.
- Sesgos: no documentados en la informacion disponible; cabe esperar los del modelo base, no evaluados aqui.
- Idiomas: solo se declaran en, zh, ko, ja y multilingue; el soporte de castellano no esta verificado.
- Licencia: los pesos son Apache-2.0, pero el uso del runtime propietario puede estar sujeto a terminos adicionales no detallados en la model card.
- La cabeza LM en 6 bits y la cache KV en 4 bits pueden afectar a la fidelidad en tareas de razonamiento largo o generacion de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Qwen3.5-9B-Gizlang-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Instalador del runtime: https://gizstack.com/ai/install
- Instalador Windows: https://gizstack.com/ai/install.ps1
- Digests SHA-256 de binarios: https://gizstack.com/ai/releases
- CLI npm: `@gizai/cli`
