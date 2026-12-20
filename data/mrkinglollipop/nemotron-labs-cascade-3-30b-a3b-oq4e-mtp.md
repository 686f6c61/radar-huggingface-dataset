# MrKingLollipop/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e-MTP

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-oQ4e-MTP es una edicion optimizada para Apple Silicon (MLX/oMLX) del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un transformer hibrido de 31.600 millones de parametros totales con aproximadamente 3.000 millones activos por token. La arquitectura combina 23 capas Mamba-2, 23 capas MoE de 128 expertos con activacion ReLU² y solo 6 capas de atencion GQA, lo que da una ventana de contexto de 1 millon de tokens con un coste de cache KV minimo.

El autor, MrKingLollipop, parte de la cuantizacion mixta 4/8 bits oQ4e de dsif2012 y le injerta una cabeza de decodificacion especulativa Multi-Token Prediction (MTP) de profundidad 3, destilada on-policy con KL contra los estados ocultos del modelo base. El resultado es una mejora de aceptacion especulativa que pasa del 27,8% al 68,0% en profundidad 1 y de 1,36 a 2,40 tokens codiciosos esperados por ciclo, sin modificar ningun peso del tronco. Es relevante para desarrolladores que quieran ejecutar inferencia agentica de codigo en Mac con memoria unificada, manteniendo contexto largo y velocidad de decodificacion alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE + GQA (nemotron_h), 52 capas: 23 Mamba-2, 23 MoE de 128 expertos ReLU², 6 capas GQA |
| Parametros totales | 31,6B (aproximado, segun model card) |
| Parametros activos | ~3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Mixta 4/8 bits (oQ4e), group_size=64; expertos enrutados en 4 bits con imatrix, Mamba-2/atencion/expertos compartidos/embeddings/lm_head en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License Agreement (other) |
| Formato de pesos | safetensors (MLX, oMLX); shard MTP de 717 MB en model-00005-of-00005.safetensors |
| Tamano en disco | 18,3 GiB (con MTP); 17,6 GiB sin MTP |
| Cabezas KV | 2 (solo en las 6 capas de atencion) |
| Vocab size | 131.072 |
| Hidden size | 2.688 |

## Arquitectura y entrenamiento

El tronco es un transformer hibrido nemotron_h: 23 capas Mamba-2 con estado constante, 23 capas MoE con 128 expertos enrutados ReLU² y expertos compartidos, y unicamente 6 capas de atencion GQA con 2 cabezas KV. Esta distribucion hace que solo 6 de las 52 capas generen cache KV; una cache de 66.000 tokens ocupa solo 0,38 GB, lo que permite sostener contexto largo en memoria unificada. La cuantizacion oQ4e preserva precision de 8 bits (group_size=64) en los mezcladores de estado Mamba-2 (in_proj/out_proj), las 6 capas de atencion, todos los expertos compartidos, embeddings y lm_head, mientras que los expertos enrutados se cuantizan a 4 bits calibrados con imatrix.

Sobre esa base se injerta una cabeza MTP de profundidad 3 (mtp.layers.0 con fusion EAGLE y atencion GQA NoPE; mtp.layers.1 con MoE de 128 expertos ReLU² y RMSNorm), tomada de la arquitectura de la cabeza MTP de Nemotron-3.5-Lightning y destilada on-policy con KL contra los estados post-norm_f y los top-64 log-probabilities del profesor, sobre trayectorias agenticas de codigo multi-turno con etiquetas think y tool_call. No se modifica ningun peso del tronco. Ademas, se corrige el chat_template.jinja para que los prefijos multi-turno con etiquetas think coincidan exactamente con la cache de prefijos, evitando re-prefill de miles de tokens de razonamiento en cada turno.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento explicito mediante etiquetas think, preservado entre llamadas a herramientas dentro de un turno.
- Codigo y tareas agenticas (etiquetas tool_call) orientado a flujos tipo OpenCode y Claude Code.
- Tool calling / function calling en bucles agenticos multi-paso.
- Decodificacion especulativa con MTP adaptativo de profundidad 1 a 3 y aceptacion verificada.
- Cache de prefijos exacta al 100% en prefijos multi-turno con etiquetas think.
- Inferencia optimizada en Apple Silicon via MLX/oMLX con kernels Metal fusionados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de codigo en local en Mac: con 18,3 GiB en disco y 19,0 GiB de RAM pico, se puede ejecutar en un Mac con 32 GB o mas; el MTP adaptativo sube la decodificacion a 121,1 tok/s en 1K y 105,6 tok/s en 8K, adecuado para autocompletado y generacion de codigo interactiva.
- Agentes de codigo multi-archivo: la ventana de 1M tokens y una cache KV de solo 0,38 GB para 66K tokens permiten mantener sesiones largas de edicion sobre repositorios completos sin re-prefill, sosteniendo ~90-105 tok/s en contexto profundo.
- Automatizacion de tareas de desarrollo en CI/CD: el soporte de tool calling y multi-step reasoning permite orquestar llamadas a herramientas (tests, linters, git) desde un bucle agentico local.
- Atencion al cliente o soporte tecnico multi-turno: la preservacion de etiquetas think y la cache de prefijos exacta reducen el coste por turno en conversaciones largas con historial extenso.
- Analisis de documentos extensos: la ventana de 1M tokens con atencion limitada a 6 capas hace viable procesar manuales, contratos o codebases completos en una sola pasada en hardware de consumo.
- Prototipado de investigacion en decodificacion especulativa: el shard MTP destilado y los datos de aceptacion (68,0% en d1, 63,4% en d2|d1, 66,1% en d3|d12) sirven como referencia reproducible para experimentos con cabezas especulativas en MLX.
- Despliegue edge en Apple Silicon sin GPU dedicada: el formato MLX y los kernels Metal fusionados permiten servir el modelo en portatiles y estaciones Mac sin infraestructura CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de rendimiento de decodificacion especulativa y de inferencia en Apple Silicon:

| Metrica | Plain oQ4e (sin MTP) | oQ4e-MTP (Adaptive 1..3 + Fused Metal) |
|---|---:|---:|
| Tamano en disco | 17,6 GiB | 18,3 GiB |
| RAM pico | 18,3 GiB | 19,0 GiB |
| Decode 1K | 112,6 tok/s | 121,1 tok/s |
| Decode 8K | 69,7 tok/s | 105,6 tok/s |
| Prefill 8K | 2.764 tok/s | 4.195 tok/s |
| Aceptacion d1 | 27,8% | 68,0% |
| Aceptacion d2\|d1 | 22,5% | 63,4% |
| Aceptacion d3\|d12 | 26,7% | 66,1% |
| Tokens codiciosos esperados/ciclo | 1,36 | 2,40 |

Medido en un Mac con 128 GB M5 Max con oMLX.

## Requisitos de hardware

- RAM pico en inferencia: 19,0 GiB con MTP (18,3 GiB sin MTP); requiere al menos 24-32 GB de memoria unificada para margen de sistema.
- GPU recomendadas: Apple Silicon con memoria unificada (medido en M5 Max de 128 GB); no es un formato CUDA, por lo que no aplica a A100, H100 ni RTX 4090 en su forma actual.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA consumer en formato MLX.
- Opciones de despliegue: MLX y oMLX (libreria declarada: mlx); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 121,1 tok/s en decode 1K, 105,6 tok/s en decode 8K y 4.195 tok/s en prefill 8K con MTP activado; ~90-105+ tok/s en contexto largo.
- Cache KV: 0,38 GB para 66.000 tokens (solo 6 capas de atencion con 2 cabezas KV).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-oQ4e-MTP | 31,6B totales / ~3B activos | 1M | Mixta 4/8 bits, MLX | NVIDIA Open Model License | Hugging Face (este repo) |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ4e | 31,6B totales / ~3B activos | 1M | Mixta 4/8 bits, MLX | NVIDIA Open Model License | Hugging Face (dsif2012) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,6B totales / ~3B activos | 1M | Pesos originales (formato no disponible) | NVIDIA Open Model License | Hugging Face (NVIDIA) |

La diferencia principal frente a las otras dos variantes es el injerto de la cabeza MTP destilada y la correccion del chat_template para cache de prefijos exacta, que mejora la aceptacion especulativa y el throughput en contexto largo sin alterar los pesos del tronco. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia NVIDIA Open Model License Agreement: revisar sus condiciones antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Formato exclusivo MLX/oMLX: no es directamente ejecutable en CUDA ni en ecosistemas como vLLM o llama.cpp sin conversion.
- La cuantizacion 4 bits en expertos enrutados puede degradar calidad frente a los pesos originales en tareas sensibles; no se reportan evaluaciones de calidad tras cuantizar.
- La cabeza MTP se destilo sobre trayectorias agenticas de codigo con etiquetas think y tool_call; su aceptacion fuera de ese dominio no esta verificada.
- La model card recomienda muestreo (temperature=1.0, top_p=0.95) y desaconseja decodificacion codiciosa (temperature=0.0); usar greedy puede degradar la calidad.
- Idiomas soportados no disponibles: no hay garantia documentada de cobertura multilingue.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de robustez en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion independiente.
- Requiere preservar las etiquetas think entre llamadas a herramientas (preserve_thinking=true) para mantener el comportamiento esperado en bucles agenticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrKingLollipop/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e-MTP
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Cuantizacion oQ4e de origen: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
