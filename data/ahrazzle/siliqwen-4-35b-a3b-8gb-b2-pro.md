# ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro

## Resumen

SiliQwen-4-35B-A3B-8GB-B2-Pro es una derivacion cuantizada de forma agresiva del modelo MoE Qwen4-35B-A3B, publicada por ahrazzle (Moissanite Labs / Foundation-0). El objetivo declarado es comprimir los 103,41 GiB de pesos BF16 del modelo original a un archivo de 14,67 GiB (7,05x de compresion) para que pueda cargarse y ejecutarse dentro de una GPU de consumo con 8 GiB de VRAM.

La receta combina cuantizacion en retícula estratificada por capas (2,125 o 4,125 bits segun el grupo de tensores, 8,25 bits para routers y embeddings), un plegado de blanqueado `GL(128)^16` sobre los embeddings por capa, equilibrado de escala `PostTrain-KN`, y un sidecar LoRA de rango 16 de solo 10,66 MiB que recupera buena parte de la calidad perdida. El resultado tiene una tasa efectiva de 2,2696 bits por peso y una perplejidad en WikiText-2 de 10,700 frente a 10,339 del profesor BF16.

Es relevante como experimento de inferencia en bits extremadamente bajos y de envolturas de memoria reducidas, no como modelo listo para uso interactivo: el motor incluido es un dequantizador de referencia en PyTorch puro, sin kernel CUDA fusionado, y la decodificacion ronda los 0,15 tok/s en el portatil de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (base Qwen4-35B-A3B) con Per-Layer Embeddings (PLE) |
| Parametros totales | 55,52B en texto empaquetado (56,82B totales upstream; 35,04B nucleo MoE/denso + 20,48B `layers.1.ple`; 1,305B de `vit_vision` y `mtp_head` excluidos) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K o 128K (requiere reducir expertos residentes en GPU de 184 a 168 o 160) |
| Tipos de cuantizacion | Retícula estratificada: 8,25 bits (routers, token embedding), 4,125 bits (proyecciones densas), 2,125 bits (expertos enrutados y tabla n-gram), normalizacion exacta; tasa efectiva 2,2696 bpw; formato `.slqw v4` |
| Idiomas soportados | en, zh, ar, multilingue |
| Licencia | Apache 2.0 (heredada de Qwen4-35B-A3B) |
| Formato de pesos | `.slqw v4` (archivo empaquetado propio, 15.750.568.344 B / 14,67 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE hibrido con 35,04B de parametros en el nucleo de texto y 20,48B adicionales en embeddings por capa (PLE) de tipo n-gram, lo que eleva el total de texto empaquetado a 55,52B. Sobre esa base, la derivacion aplica una receta de cuantizacion estratificada: cada grupo de tensores recibe un codec distinto en lugar de un ancho de bits global. Los routers y el token embedding se mantienen a 8,25 bits, las proyecciones densas a 4,125 bits, los expertos enrutados y la tabla n-gram a 2,125 bits, y los pesos de normalizacion exactos.

Las innovaciones tecnicas documentadas incluyen un plegado de blanqueado `GL(128)^16` sobre los embeddings por capa (cambio de base lineal por cabeza, exacto, para facilitar la cuantizacion), cuantizacion en retícula `D4_SHIFT256 + H64` tras rotacion de Hadamard (bloques de 4 dimensiones ajustados a 256 puntos de retícula D4 desplazados, con error de ida y vuelta de 0,0), equilibrado de escala `PostTrain-KN` con 5.518.080 grados de libertad diagonales, y un sidecar LoRA de rango 16 (K=1) de 10,66 MiB destilado por divergencia KL del profesor, que sube la perplejidad en validacion de 15,521 a 10,700. El despliegue usa colocacion de expertos por frecuencia Zipf: 184 de 256 expertos enrutados por capa residen en GPU y 72 en frio se mapean desde RAM del host, con una tasa de acierto del 98,13% en calibracion.

## Capacidades

- Generacion de texto y conversacion multilingue (en, zh, ar y otros idiomas del modelo base).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, degradados por la cuantizacion a 2,2696 bpw.
- Capacidad multimodal (`vit_vision`) y `mtp_head` presentes en el upstream pero excluidos de esta derivacion.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Motor de inferencia propio en PyTorch puro con dequantizacion de referencia; sin kernel CUDA fusionado.

## Casos de uso

- Investigacion en cuantizacion de bits extremadamente bajos: el modelo sirve como banco de pruebas reproducible para evaluar recetas de retícula D4, plegado de blanqueado y sidecars LoRA de recuperacion, con metricas de perplejidad y KL publicadas.
- Validacion de envolturas de memoria en GPU de 8 GiB: permite medir el pico de VRAM (7,1561 GiB asignados en una RTX 3080 Laptop) y el reparto de expertos entre GPU y RAM del host con 31 GiB de memoria.
- Estudio de colocacion de expertos MoE: la estrategia Zipf-hot (184 residentes / 72 en frio, 98,13% de acierto) es un caso concreto para analizar politicas de offload en modelos MoE.
- Pruebas de contexto largo en hardware limitado: con 64K o 128K de contexto, el modelo obliga a reducir expertos residentes a 168 o 160, lo que sirve para caracterizar el compromiso entre ventana y memoria.
- Desarrollo de kernels CUDA: al no existir kernel fusionado, el modelo es un objetivo de referencia para implementar y verificar aceleracion de decodificacion en `.slqw v4`.
- Evaluacion de sidecars de recuperacion: el LoRA de rango 16 de 10,66 MiB permite estudiar cuanto de la perdida por redondeo se recupera con una fraccion minima del tamano del modelo.

## Benchmarks y rendimiento

| Metrica | SiliQwen-4-35B-A3B-8GB-B2-Pro | Profesor BF16 |
|---|---|---|
| Perplejidad WikiText-2 (held-out) | 10,700 | 10,339 |
| Diferencia NLL | +0,0344 (+3,50%) | referencia |
| Perplejidad en validacion (zero-shot) | 15,521 | no disponible |
| Perplejidad en validacion (con LoRA) | 10,700 | no disponible |
| Tasa efectiva | 2,2696 bpw | 16 bpw |
| Tamano | 14,67 GiB (7,05x) | 103,41 GiB |
| Prefill | 3,79 tok/s | no disponible |
| Decodificacion | 0,15 tok/s | no disponible |
| Pico de VRAM | 7,1561 GiB asignados | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7,1561 GiB asignados en el pico, medido en una RTX 3080 Laptop con 7,7087 GiB utilizables por CUDA.
- RAM del host: 31 GiB necesarios para los expertos en frio mapeados en memoria.
- GPU recomendadas: GPU NVIDIA de 8 GiB como minimo segun el autor; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en una RTX 3080 Laptop de 8 GiB, con el limite de expertos residentes ajustado segun el contexto (184 por defecto, 168 para 64K, 160 para 128K).
- Opciones de despliegue: motor propio `siliqwen` (formato `.slqw v4`, libreria `custom-cuda`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,79 tok/s en prefill y 0,15 tok/s en decodificacion en el portatil de referencia.
- Presupuestos auxiliares documentados: 5.845 B/tok para KV en `packed_q5` y 110,02 MiB para recurrente y scratch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WT2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen-4-35B-A3B-8GB-B2-Pro | 55,52B texto empaquetado (2,27 bpw) | 64K/128K | 10,700 | Apache 2.0 | Hugging Face, motor propio |
| Qwen4-35B-A3B (BF16) | 56,82B totales | no disponible | 10,339 | Apache 2.0 | Hugging Face |
| Alternativas de cuantizacion estandar (GGUF, AWQ, GPTQ) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Velocidad no apta para uso interactivo: 0,15 tok/s en decodificacion con el motor de referencia en PyTorch puro, sin kernel CUDA fusionado.
- Perdida de calidad medible: +0,0344 de NLL (+3,50%) en WikiText-2 frente al profesor BF16; la perplejidad en validacion sin el sidecar LoRA es de 15,521.
- Requiere 31 GiB de RAM del host ademas de la GPU de 8 GiB, lo que limita su portabilidad a equipos con esa memoria.
- El contexto de 64K o 128K obliga a reducir expertos residentes en GPU (168 o 160), con el impacto de rendimiento correspondiente.
- El formato `.slqw v4` y la libreria `custom-cuda` son propios; no hay integracion documentada con ecosistemas de inferencia estandar.
- El modelo excluye `vit_vision` y `mtp_head`, por lo que no conserva las capacidades multimodales ni de prediccion multi-token del upstream.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 heredada: permite uso comercial, pero las condiciones exactas deben verificarse en el archivo LICENSE del modelo base.
- El autor lo declara explicitamente para investigacion sobre inferencia en bits extremadamente bajos, no para uso interactivo.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro
- Coleccion Siliquant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- Dataset PLE y TokenPage: https://huggingface.co/datasets/ahrazzle/qwen4-linguistic-tokenpage-ple
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliqwen
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
