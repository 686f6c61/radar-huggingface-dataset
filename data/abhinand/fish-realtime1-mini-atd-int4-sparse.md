# abhinand/Fish-Realtime1-Mini-ATD-INT4-Sparse

## Resumen

Fish-Realtime1-Mini-ATD-INT4-Sparse es una version cuantizada a INT4 y con vocabulario disperso del modelo `fishaudio/realtime1-mini-atd` de Fish Audio, un detector automatico de turno (automatic turn detection, ATD) disenado para pilas de voz full-duplex en tiempo real. El modelo original combina un backbone denso de 4B parametros con un codificador de audio causal en streaming de 0,6B, y esta variante reduce el checkpoint a 2,93 GiB y el uso de VRAM en GPU a unos 4,3-4,5 GiB, permitiendo ejecutar la pila completa dentro de 32 GB de VRAM.

La relevancia de esta ficha radica en que resuelve un cuello de botella practico de los agentes de voz: decidir cuando el usuario ha terminado de hablar sin cortar prematuramente ni esperar en exceso. La cuantizacion mantiene una paridad del 100% (107/107) en decisiones de turno frente al modelo BF16 original sobre el audio de prueba de Fish Audio, con una latencia mediana de 32,1 ms por fragmento de audio de 320 ms (10x tiempo real) en una AMD Radeon AI PRO R9700.

El modelo se distribuye como checkpoint PyTorch puro (`atd_int4_sparse.pt`) con kernel Triton W4A16 para CUDA y ROCm, bajo la Fish Audio Community License 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone denso de 4B (200 capas lineales) + codificador de audio causal en streaming de 0,6B con Gated DeltaNet; tarea de feature-extraction / clasificacion de turno |
| Parametros totales | Aproximadamente 4,6B (4B backbone + 0,6B encoder de audio) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 grupo-128 simetrico empaquetado en uint8 (W4A16) en las 200 capas lineales del backbone; encoder de audio y proyecciones `in_proj_a`/`in_proj_b` en BF16; vocabulario disperso (podado a 19 filas de entrada y 8 filas de salida de turno) |
| Idiomas soportados | No disponible |
| Licencia | Fish Audio Community License 1.1 |
| Formato de pesos | Checkpoint PyTorch (`atd_int4_sparse.pt`), 2,93 GiB |

## Arquitectura y entrenamiento

El modelo base `fishaudio/realtime1-mini-atd` emplea un backbone transformer denso de 4B parametros (200 capas lineales) junto con un codificador de audio causal en streaming de 0,6B que incorpora proyecciones Gated DeltaNet (`in_proj_a`/`in_proj_b`). La tarea es la deteccion automatica de turno: dado un flujo de audio entrante, el modelo predice si el hablante ha terminado su turno, lo que permite a un agente de voz full-duplex decidir cuando responder.

Esta variante de abhinand aplica una cuantizacion W4A16 pura en PyTorch: las 200 capas lineales del backbone usan cuantizacion simetrica de grupo 128 empaquetada en uint8 (`PackedInt4Linear`), mientras que el encoder de audio y las proyecciones Gated DeltaNet permanecen en BF16 sin tocar. Ademas, las tablas `embed_tokens` y `lm_head` (252k tokens, atadas) se podan a las 19 filas de entrada activas y 8 filas de salida de tokens de turno, ahorrando unos 1,20 GiB de VRAM sin perdida de precision. Los buffers no persistentes de RoPE (`inv_freq` y `freqs_cis`) se preservan. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Deteccion automatica de turno (ATD) en audio en streaming, con predicciones por fragmento de 320 ms.
- Procesamiento de audio causal full-duplex, apto para pilas de voz en tiempo real.
- Ejecucion en NVIDIA CUDA (probado en RTX 5090) y AMD ROCm (probado en Radeon AI PRO R9700).
- Kernel Triton W4A16 fusionado para matmul, con fallback a dequantizacion PyTorch si Triton no esta disponible.
- Soporte de grafos HIP en ROCm para reducir latencia.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes multi-paso; el pipeline declarado es `feature-extraction`.

## Casos de uso

- Agentes de voz full-duplex: el modelo decide cuando el usuario ha terminado de hablar para que el agente responda sin cortes prematuros ni silencios excesivos, con 32,1 ms de latencia mediana por fragmento de 320 ms.
- Atencion al cliente telefonica automatizada: integrado en un servidor de voz, gestiona la alternancia de turnos en conversaciones multi-turno con baja latencia (10x tiempo real).
- Asistentes de voz en local: al ocupar solo 4,3-4,5 GiB de VRAM, cabe en GPUs de consumo y en estaciones con 32 GB, permitiendo despliegues on-premise sin depender de la nube.
- Pipelines de transcripcion con diarizacion: la deteccion de turno complementa sistemas ASR para segmentar intervenciones de hablantes en reuniones o llamadas.
- Robots e interfaces fisicas: la deteccion de fin de turno en tiempo real es util para robots conversacionales que deben reaccionar rapidamente a comandos hablados.
- Evaluacion de modelos de voz: como checkpoint de referencia cuantizado con paridad del 100% frente a BF16, sirve para validar pipelines de cuantizacion y servidores de inferencia (Triton W4A16, ROCm/CUDA).
- Prototipado de servidores de inferencia: el servidor `atd_quant_server.py` de `parley-voice-agent` permite desplegar el modelo con compilacion automatica del kernel Triton en CUDA y ROCm.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Paridad de decisiones de turno vs BF16 (`sample_multiturn.wav`) | 107/107 (100,0%) decodificadas; 106/107 en bruto |
| Latencia mediana por fragmento de 320 ms (Radeon AI PRO R9700, kernel Triton W4A16 + HIP graphs) | 32,1 ms (10x tiempo real) |
| Tamano del checkpoint | 2,93 GiB (`atd_int4_sparse.pt`) |
| VRAM en GPU en ejecucion | Aproximadamente 4,3-4,5 GiB |
| Ahorro de VRAM por poda de vocabulario | Aproximadamente 1,20 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las metricas anteriores son las reportadas por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3-4,5 GiB en GPU con el checkpoint INT4 disperso; el checkpoint en disco ocupa 2,93 GiB.
- GPU recomendadas: NVIDIA RTX 5090 (probada), AMD Radeon AI PRO R9700 (probada); cualquier GPU con al menos 8 GB de VRAM deberia poder alojar el modelo, aunque no se han publicado pruebas en otras tarjetas.
- Cabe en GPU de consumo: si, el uso de VRAM reportado (4,3-4,5 GiB) esta dentro del rango de GPUs de consumo modernas; no hay pruebas publicadas en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: servidor `duplex/atd_quant_server.py` del repositorio `parley-voice-agent` con `--load-quant atd_int4_sparse.pt`; kernel Triton W4A16 compilado automaticamente en CUDA y ROCm, con fallback a dequantizacion PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 32,1 ms medianos por fragmento de 320 ms en Radeon AI PRO R9700 (10x tiempo real); no hay datos de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish-Realtime1-Mini-ATD-INT4-Sparse | ~4,6B (4B + 0,6B) | No disponible | PyTorch INT4 disperso (2,93 GiB) | Fish Audio Community License 1.1 | Hugging Face (52 descargas) |
| fishaudio/realtime1-mini-atd (base) | ~4,6B (4B + 0,6B) | No disponible | BF16 | Fish Audio Community License 1.1 | Hugging Face |
| Otros detectores de turno (p. ej. modelos VAD/ATD genericos) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base BF16, frente al cual esta variante mantiene paridad del 100% en decisiones de turno con una reduccion de VRAM a 4,3-4,5 GiB.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el modelo es un clasificador de turno, no un generador de texto; el riesgo se limita a falsos positivos o negativos en la deteccion de fin de turno.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; la evaluacion de paridad se hizo sobre un unico archivo de audio (`sample_multiturn.wav`), por lo que la generalizacion a otros dominios o acentos no esta verificada.
- Restricciones de licencia: la Fish Audio Community License 1.1 es una licencia "other" con terminos comunitarios; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Caveats para produccion: el checkpoint requiere codigo personalizado (`custom_code`) y el servidor del repositorio `parley-voice-agent`; el rendimiento solo esta medido en RTX 5090 y Radeon AI PRO R9700. La cuantizacion W4A16 depende de Triton; sin el, se usa dequantizacion PyTorch con mayor latencia. El vocabulario esta podado a 19 filas de entrada y 8 de salida, por lo que el modelo no puede usarse para tareas fuera de la deteccion de turno.
- El modelo tiene 52 descargas y 0 likes en Hugging Face, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/abhinand/Fish-Realtime1-Mini-ATD-INT4-Sparse
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-atd
- Repositorio del servidor y UI de voz: https://github.com/abhinand5/parley-voice-agent
- Coleccion de checkpoints full-duplex: https://huggingface.co/collections/abhinand/fish-audio-realtime1-mini-32gb-full-duplex-6b21175e6ed2a6141d6a768a
