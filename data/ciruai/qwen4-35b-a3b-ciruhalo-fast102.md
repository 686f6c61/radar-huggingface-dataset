# ciruai/Qwen4-35B-A3B-CiruHalo-Fast102

## Resumen

Qwen4-35B-A3B-CiruHalo-Fast102 es una cuantización GGUF optimizada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario ciruai y orientada específicamente a la aceleración por hardware en GPUs integradas AMD Strix Halo (gfx1151, Radeon 8060S). El paquete combina pesos cuantizados con un runtime propio (hrx-loom 0.3.0) y kernels escritos a mano para decodificación y prefill sobre RDNA3, con el objetivo de exprimir el ancho de banda de memoria unificada de plataformas como el Ryzen AI Max+ 395 con 128 GB.

La relevancia de esta ficha es doble: por un lado demuestra que es viable servir un modelo de gran tamaño (55.518 millones de parámetros reales en safetensors, pese al nombre "35B-A3B" que hace referencia a los parámetros activos del MoE) en hardware de consumo integrado; por otro, documenta con detalle métricas de rendimiento (tok/s, prefill, divergencia KL frente a BF16) que permiten evaluar el coste de calidad de la cuantización.

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con licencia Apache 2.0. Esta edición Fast102 prioriza velocidad y huella reducida (42,53 GB de pesos objetivo) frente a la edición Ultra del mismo autor, que apuesta por mayor fidelidad numérica a costa de tamaño (59,10 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con capas GDN (gated delta network) y QSA (atención selectiva cuantizada), según los kernels referenciados en la model card |
| Parámetros totales | 55.518.065.792 (dato real de safetensors) |
| Parámetros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | 262.144 tokens por petición (preset `chat` del paquete); prefill en chunks de 16.384 tokens |
| Tipos de cuantización | 160 tensores H32+IQ4_NL (120 MoE + 30 GDN QKVZ + 10 QSA Q) y embeddings PLE exactos en Q8_0; draft MTP-3 en Q8_0; proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos objetivo 42,53 GB), más draft MTP-3 (2,01 GB) y proyector de visión (0,90 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base y no se reproduce aquí. Lo que sí documenta la ficha es la estructura de capas que la cuantización toca: capas MoE, capas GDN con proyecciones QKVZ y capas QSA con proyección Q, lo que sugiere una arquitectura híbrida con mecanismos de atención selectiva y redes de estado recurrente (gated delta networks) junto a la mezcla de expertos.

La innovación técnica de este paquete no está en el entrenamiento sino en la inferencia: los kernels `qwen4_moe_decode_coal`, `q8_decode_sk8`, `qwen4_moe_s4_0ulp`, `hyperconnection_s4`, `gdn_commit_fused`, `qsa_select_decode` y `qsa_attention_decode` están escritos a mano para RDNA3, con un microkernel WMMA `g4_le4` de una sola pasada para la decodificación de atención H32+IQ4_NL. Se emplea decodificación especulativa con un draft MTP-3 (multi-token prediction de 3 tokens) y un stack de prefill con `prefill_capacity=16384` y `gdn_chunk_card` para el prefill troceado de las capas GDN. El paquete usa `--pool_backing=fixed` con 8 slots concurrentes.

## Capacidades

- Generación de texto conversacional multi-turno, con un preset que configura 262.144 tokens de contexto por petición y un techo de salida de 65.536 tokens.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Capacidad de visión: el paquete incluye un proyector de visión BF16 de 0,90 GB, lo que indica soporte multimodal de imagen.
- Decodificación especulativa con draft MTP-3 integrada en el runtime, que acelera la generación sin cambiar el modelo objetivo.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integración con clientes existentes.
- Concurrencia de hasta 8 streams simultáneos con agregación de throughput documentada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD Strix Halo: con 262.144 tokens de contexto por petición y 8 slots concurrentes, el modelo puede atender conversaciones multi-turno largas en un equipo de sobremesa con 128 GB de memoria unificada, sin GPU dedicada.
- Procesamiento de documentos extensos: el prefill a 16K alcanza 3.725,3 tok/s y a 32K se mantiene en 3.699,5 tok/s, lo que permite ingerir contratos, informes o bases de código de decenas de miles de tokens en segundos antes de generar la respuesta.
- Servicio de inferencia para pequeños equipos: los 304,4–314,4 tok/s agregados en ocho streams concurrentes permiten servir a varios usuarios simultáneos desde una única máquina, con latencia por stream en torno a 38 tok/s.
- Generación de código asistida en local: el modelo base Qwen4 está orientado a tareas de código y razonamiento; el paquete expone una API compatible con OpenAI, de modo que se puede conectar a extensiones de editor o pipelines de CI/CD que consuman ese formato.
- Análisis de imágenes con descripción textual: el proyector de visión BF16 incluido permite pasar imágenes al modelo para tareas de captioning, extracción de información o respuesta a preguntas visuales.
- Evaluación comparativa de cuantizaciones: el paquete publica `results.json` con métricas de acuerdo top-1 frente a BF16, divergencia KL y perplejidad, lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de IQ4_NL frente a Q8_0 en un MoE.
- Prototipado de agentes con contexto largo: el techo de salida de 65.536 tokens y el contexto de 262.144 tokens permiten cadenas de razonamiento extensas o resúmenes jerárquicos de corpus grandes en una sola llamada.

## Benchmarks y rendimiento

Los datos publicados corresponden a un GMKtec EVO-X2 (Ryzen AI Max+ 395, Radeon 8060S, 128 GB de memoria unificada) con `hrx-loom 0.3.0`, TDP de 120 W y decodificación especulativa MTP-3. La calidad se midió frente a logits BF16 compartidos sobre dos fragmentos de 4.096 tokens de WikiText-2.

| Métrica | Fast102 | Ultra | Loom default |
|---|---:|---:|---:|
| Acuerdo top-1 con BF16 ↑ | 89,497% | 94,455% | 88,056% |
| Divergencia KL media ↓ | 0,060319 | 0,016871 | 0,080361 |
| Perplejidad (BF16: 7,245450) ↓ | 7,300323 | 7,250937 | 7,391541 |
| Prefill a ~1K tokens (tok/s) | 2.974,4 | 2.562,7 | 2.370,6 |
| Prefill a ~2K tokens (tok/s) | 3.273,1 | 3.052,9 | 2.611,8 |
| Prefill a ~8K tokens (tok/s) | 3.457,8 | 3.575,9 | 2.445,1 |
| Prefill a ~16K tokens (tok/s) | 3.725,3 | 3.661,7 | 2.674,0 |
| Prefill a ~32K tokens (tok/s) | 3.699,5 | 3.666,8 | 2.574,4 |
| Generación corta, 300 tokens (tok/s) | 97,26 | 77,73 | 84,87 |
| Generación tras ~2K de entrada (tok/s) | 96,50 | 75,73 | 92,59 |
| Generación tras ~32K de entrada (tok/s) | 89,91 | 74,35 | 79,23 |
| Generación agregada en 8 streams (tok/s) | 304,4–314,4 | 233,3–239,3 | no disponible |
| Tamaño GGUF objetivo (GB decimales) | 42,53 | 59,10 | 36,01 |

El prefill a 16K mejora un 43,4% respecto a la línea base con 8K fijo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el paquete completo requiere al menos 42,53 GB para los pesos objetivo, más 2,01 GB del draft MTP-3 y 0,90 GB del proyector de visión; en la práctica se recomienda un sistema con 64 GB o más de memoria unificada. El autor documenta `--pool_backing=elastic --memory_bytes=98000000000` como tope físico alternativo.
- GPU soportadas: AMD Strix Halo con gfx1151 (Radeon 8060S). El runtime exige x86-64, glibc 2.39 o superior y Python 3.12 o superior. No se documenta soporte para NVIDIA, Apple Silicon ni otras GPUs AMD.
- GPU de consumo: sí cabe en un equipo integrado de gama alta como el Ryzen AI Max+ 395 con 128 GB; no cabe en GPUs de consumo discretas con 24 GB o menos.
- Opciones de despliegue: `hrx-loom 0.3.0` con `loom-serve`, que expone una API compatible con OpenAI en `127.0.0.1:8080`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 97,26 tok/s en generación corta de un solo stream, 89,91 tok/s tras 32K de entrada, 3.725,3 tok/s de prefill a 16K y 304,4–314,4 tok/s agregados en ocho streams, todo medido a 120 W de TDP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-CiruHalo-Fast102 | 55,5B totales / 3B activos | 262.144 tokens | GGUF | Apache 2.0 | Cuantización IQ4_NL optimizada para Strix Halo |
| Qwen4-35B-A3B-CiruHalo-Ultra | 55,5B totales / 3B activos | 262.144 tokens | GGUF | Apache 2.0 | Cuantización Q8_0 de mayor fidelidad, mismo hardware |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Pesos originales sin cuantizar |
| Loom default (4K elástico) | 55,5B totales / 3B activos | no disponible | GGUF | Apache 2.0 | Configuración de referencia del runtime Loom |

La comparación relevante es interna a la familia CiruHalo: Fast102 ofrece mayor throughput y menor huella que Ultra, a costa de peor acuerdo top-1 (89,497% frente a 94,455%) y mayor divergencia KL (0,060319 frente a 0,016871). No se dispone de comparación con cuantizaciones de otros autores sobre el mismo modelo base.

## Limitaciones y advertencias

- La cuantización IQ4_NL introduce degradación medible: el acuerdo top-1 con BF16 es del 89,497% y la perplejidad sube de 7,245450 a 7,300323, lo que puede afectar a tareas sensibles a la fidelidad numérica.
- El paquete está atado a un hardware concreto (AMD Strix Halo, gfx1151) y a un runtime concreto (`hrx-loom 0.3.0`); no es portable a otras plataformas sin trabajo adicional.
- La model card no documenta sesgos conocidos, idiomas soportados ni comportamiento frente a alucinaciones; esos riesgos se heredan del modelo base y deben evaluarse por separado.
- El nombre "35B-A3B" no coincide con el recuento real de safetensors (55.518.065.792 parámetros); conviene usar el dato real para dimensionar memoria.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen4-35B-A3B y de los componentes de terceros citados (kernels de AMD Rama, Cinderblade y Loom Fun).
- Las métricas de rendimiento se obtuvieron en una única máquina y con una configuración de energía concreta (120 W); no deben extrapolarse a otros equipos.
- No se documenta soporte de tool calling, agentes multi-paso ni multilingüismo, por lo que no deben asumirse en producción sin validación previa.
- El contexto anunciado de 262.144 tokens por petición no está validado en la información disponible con pruebas de recuperación a esa longitud.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ciruai/Qwen4-35B-A3B-CiruHalo-Fast102)
- [Benchmark completo en AMD](https://llm.ciru.ai/research/qwen4-35b-ciru-ultra/)
- [Datos medidos (results.json)](./results.json)
- [Edición Ciru Ultra](https://huggingface.co/ciruai/Qwen4-35B-A3B-CiruHaloUltra)
- [Checkpoint base Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb)
- [Paquete AMD Rama c69b](https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom/tree/c69b59dc)
- [Runtime Loom en PyPI](https://pypi.org/project/hrx-loom/0.3.0/)
