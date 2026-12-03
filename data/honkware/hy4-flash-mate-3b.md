# Honkware/Hy4-Flash-MATE-3b

## Resumen

Hy4-Flash-MATE-3b es una cuantización de 3 bits del modelo base tencent/Hy4-flash-FP8, publicada por Honkware bajo el identificador Honkware/Hy4-Flash-MATE-3b. No se trata de un modelo entrenado desde cero, sino de un checkpoint comprimido mediante el método propietario CPTC-TQIR (trellis quantization con alineamiento analítico de escalas y empaquetado específico para MoE y Engram), que reduce el peso efectivo a 3,00 bits por peso y deja el repositorio en unos 100,14 GB.

El modelo subyacente es un transformer MoE de 219,5 mil millones de parámetros totales con 6,2 mil millones activos por token (512 expertos, top-8 más uno compartido, y un bloque Engram de 63,5 mil millones). Incorpora atención Multi-Head Latent Attention (MLA) con caché KV cuantizada RAQ-MLA de 512 bytes por token, lo que permite manejar contextos de 32K con un consumo de caché muy reducido (unos 0,19 GB en las 12 capas de atención).

Su relevancia práctica está en que hace viable ejecutar un MoE de más de 200 mil millones de parámetros en GPUs de 64-96 GB de VRAM, o incluso en GPUs de consumo de 24-32 GB mediante offload en tres niveles (VRAM/RAM/NVMe). Está pensado para desarrolladores que quieran desplegar el modelo base en hardware modesto sin renunciar a la arquitectura original, aunque el ecosistema de inferencia es propio (librería `mate`) y no estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 42 capas con LatentMoE, MLA (RAQ-MLA), IHC4 y Engram NGQ2 |
| Parámetros totales | 219,5 mil millones |
| Parámetros activos | 6,2 mil millones (512 expertos, top-8 + 1 compartido + Engram de 63,5 mil millones) |
| Longitud de contexto | 32K (configuración de referencia con 32.768 tokens) |
| Tipos de cuantización | CPTC-TQIR trellis de 3 bits (3,00 bpw), profundidad de trellis 10; Engram con GateRQ/NGQ2 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | other (heredada del modelo base; consultar términos de tencent/Hy4-flash-FP8) |
| Formato de pesos | Shards CPTC-TQIR propietarios (`mate-sharded-v1`) más `engram.ngq2`; no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 42 capas que combina LatentMoE con atención Multi-Head Latent Attention. La cuantización MATE preserva la estructura de expertos y el bloque Engram mediante un empaquetado específico (`mate-sharded-v1`) con GateRQ para el Engram y precisión mixta selectiva. La receta de cuantización emplea MSE en el espacio de pesos con alineamiento analítico de escalas y un modo `mse` documentado, reproducible con el comando `mate quantize` sobre el checkpoint FP8 original.

No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) más allá de que el punto de partida es tencent/Hy4-flash-FP8. La innovación técnica destacable está en el runtime: caché KV RAQ-MLA de 512 bytes por token con atención split-K y FWHT fusionada, dispatch MoE Ostinato con offload en tres niveles, decodificación especulativa (MLI / DFly2) con rejection sampling sin pérdida, y kernels CUDA nativos (`trellis_gemv_v3`, `raq_mla`, `ngq2`) para Blackwell, Ada/Hopper y Ampere, además de rutas CPU x86-64/ARM64 vía Mojo 1.2 / MAX 26.7.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento y generación de código (el ejemplo de la model card incluye la escritura de un ring buffer lock-free en C++20).
- Soporte de plantilla de chat con parámetros de muestreo recomendados (temperatura 0,6, top-p 0,95) y modo greedy determinista (temperatura 0,0, top-p 1,0) para verificación exacta de tokens.
- Decodificación especulativa sin pérdida mediante rejection sampling (`--speculative auto`), que acelera la generación manteniendo la identidad de tokens del modelo.
- Servido compatible con las APIs de OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`) a través de `mate run --serve`.
- Ejecución con offload en tres niveles (VRAM/RAM/NVMe) para GPUs de 24-32 GB.
- Soporte de backends en NVIDIA Blackwell, Ada, Hopper y Ampere, además de CPU x86-64 y ARM64.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Despliegue de un MoE de 219,5B en una sola GPU de 80 GB: con 64-96 GB de VRAM residente y contexto de 32K, se puede servir el modelo en una A100 80GB o H100 sin offload, aprovechando los 6,2B parámetros activos para mantener un throughput razonable.
- Inferencia en GPUs de consumo con offload: en una RTX 4090 o RTX 5090 de 24-32 GB, el comando `mate fit hy4-flash --ctx 32768 --vram-gb 24 --ram-gb 64` planifica el reparto VRAM/RAM/NVMe, permitiendo ejecutar el modelo en estaciones de trabajo con 64 GB de RAM.
- Servicio de chat compatible con OpenAI: `mate run --serve --port 8000` expone `/v1/chat/completions`, de modo que aplicaciones existentes que usan el SDK de OpenAI pueden apuntar al endpoint local sin cambios de código.
- Integración con clientes Anthropic: configurando `ANTHROPIC_BASE_URL=http://127.0.0.1:8000`, herramientas que hablan el protocolo de Anthropic pueden usar el modelo como backend local.
- Generación de código en pipelines internos: el modelo responde a prompts de programación (C++20, etc.) y puede integrarse en flujos de revisión o generación de código donde la privacidad exige ejecución on-premise.
- Investigación sobre cuantización extrema: el checkpoint sirve como referencia reproducible para estudiar el impacto de 3,00 bpw en un MoE de gran tamaño, con receta de cuantización documentada y comando de reproducción.
- Evaluación de decodificación especulativa: los hooks MLI/DFly2 y el modo greedy de verificación exacta permiten medir aceleraciones sin degradar la salida del modelo.
- Procesamiento de documentos largos en inglés o chino: la ventana de 32K con caché KV de 512 B/token hace asequible en memoria el análisis de documentos extensos en esos dos idiomas.

## Benchmarks y rendimiento

La model card incluye una tabla de calidad evaluada sobre `wikitext-2-raw-v1:test` (seq_len=2048) frente al checkpoint FP8 base, pero los valores de perplejidad (WT-2 PPL), KLD y Top-1 aparecen como guiones ("-") para la variante 3b. No se han publicado resultados numéricos de benchmarks en la información disponible.

| Variante | bpw | Tamaño | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 3b | 3,00 | 100,14 GB | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM mínima residente: 64-96 GB para contexto de 32K sin offload.
- VRAM con offload: 24-32 GB en GPUs como L4, RTX 4090 o RTX 5090, apoyándose en RAM (64 GB recomendados) y NVMe.
- Desglose de memoria a 32K: 58,71 GB de pesos cuantizados más Engram NGQ2, y unos 0,19 GB de caché KV MLA latente (512 B/token por capa de atención, 12 capas).
- GPUs recomendadas: A100 80GB y H100 para ejecución residente; RTX 4090/5090 y L4 para el modo con offload.
- Backends soportados: CUDA nativo en Blackwell (`sm_120a`), Ada/Hopper (`sm_89`/`sm_90`) y Ampere (`sm_80`/`sm_86`); CPU x86-64 y ARM64 con AVX-512 VNNI, AVX2 o NEON mediante Mojo 1.2 / MAX 26.7.
- Opciones de despliegue: la librería propietaria `mate` (`pip install mate-llm[hf]`), con `mate run` para lanzamiento y `mate run --serve` para servidor HTTP compatible con OpenAI y Anthropic. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de esta cuantización, por lo que la comparación se limita a características estructurales. Se compara con el checkpoint FP8 original y con la referencia de cuantizaciones de gran tamaño en el ecosistema abierto.

| Modelo | Parámetros | Contexto | bpw / tamaño | Licencia | Formato |
|---|---|---|---|---|---|
| Hy4-Flash-MATE-3b | 219,5B totales / 6,2B activos | 32K | 3,00 bpw / 100,14 GB | other | mate-sharded-v1 |
| tencent/Hy4-flash-FP8 (base) | 219,5B totales / 6,2B activos | no disponible | FP8 / no disponible | other | FP8 |
| Cuantizaciones GGUF de MoE grandes | variable | variable | 4-8 bpw típico | variable | GGUF |

No se conocen alternativas directas de 3 bits para este mismo modelo base en la información disponible.

## Limitaciones y advertencias

- La licencia es "other" y se hereda del modelo base tencent/Hy4-flash-FP8; es imprescindible revisar los términos del modelo original antes de cualquier uso comercial.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- El formato de pesos es propietario (`mate-sharded-v1` con shards CPTC-TQIR y `engram.ngq2`), no safetensors ni GGUF estándar, lo que impide usarlo con vLLM, llama.cpp, Ollama o TGI.
- El runtime depende de la librería `mate` y de kernels CUDA específicos; la portabilidad a otros stacks de inferencia no está garantizada.
- La cuantización a 3,00 bpw puede degradar la calidad respecto al FP8 base; la model card no publica métricas de perplejidad, KLD ni Top-1, por lo que no es posible cuantificar esa pérdida.
- No se documentan sesgos conocidos ni tasas de alucinación; como todo modelo de lenguaje, existe riesgo de alucinación, especialmente en dominios especializados.
- El modo con offload en 24-32 GB depende del ancho de banda de RAM y NVMe, con latencias potencialmente altas en generación de tokens.
- El repositorio ocupa 107,5 GB, lo que exige espacio en disco considerable además de la RAM para el offload.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Hy4-Flash-MATE-3b
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Repositorio del motor MATE: https://github.com/Honkware/mate-llm
- Colección de cuantizaciones MATE: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Resultados de evaluación: https://huggingface.co/Honkware/Hy4-Flash-MATE-3b/blob/main/eval.json
