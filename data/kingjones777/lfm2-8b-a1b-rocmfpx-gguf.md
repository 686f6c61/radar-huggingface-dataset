# kingjones777/LFM2-8B-A1B-ROCmFPX-GGUF

## Resumen

LFM2-8B-A1B-ROCmFPX-GGUF es una coleccion de cuantizaciones GGUF en formatos ROCmFP4 y ROCmFPX del modelo LiquidAI/LFM2-8B-A1B, publicada por el usuario kingjones777. El modelo base es un transformer MoE de Liquid AI con 8.339.930.560 parametros totales y aproximadamente 1B parametros activos, disenado para generacion de texto en ingles.

La relevancia de esta publicacion radica en que introduce las primeras cuantizaciones ROCmFP4 de LFM2-8B-A1B optimizadas para AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo), con cuatro variantes entre 4,41 GiB y 8,13 GiB que permiten ejecutar el modelo en hardware AMD con memoria unificada. Las cuantizaciones se generaron desde un GGUF BF16 (fuente sin perdida), no como recuantizacion de una build de menor precision.

Requiere un fork especifico de llama.cpp (charlie12345/ROCmFPX) o el motor Super Roc, ya que llama.cpp estandar no reconoce los tipos ROCmFP4/ROCmFPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (24 capas, hidden 2048, 32 expertos) |
| Parametros totales | 8.339.930.560 |
| Parametros activos | ~1B (A1B) |
| Longitud de contexto | 128.000 tokens (medido en Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (Q4_0), ROCmFPX (Q6_0, Q8_0), variantes AGENT |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF |

Variantes publicadas:

| Fichero | ftype | Tamano | bpw | Decode (tok/s, mediana de 3) |
|---|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT | 102 | 4,41 GiB | 4,54 | 146,61 |
| Q6_0_ROCMFPX_AGENT | 114 | 7,14 GiB | 7,35 | 104,09 |
| Q8_0_ROCMFPX | 111 | 8,02 GiB | 8,26 | 102,97 |
| Q8_0_ROCMFPX_AGENT | 115 | 8,13 GiB | 8,37 | 104,31 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 24 capas, dimension oculta de 2048 y 32 expertos, del que se activan aproximadamente 1B parametros por token. La cuantizacion se realizo a partir de un GGUF BF16 (fuente sin perdida) procedente de unsloth/LFM2-8B-A1B-GGUF.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en la model card proporcionada. Tampoco se documentan innovaciones tecnicas del modelo base mas alla de su naturaleza MoE. La model card confirma que no existen tensores MTP, EAGLE ni nextn, por lo que no hay decodificacion especulativa disponible.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento basico y matematicas elementales (verificado: 17x23 = 391, dias en 2024 = 366, capital de Japon = Tokyo, con 3/3 de acierto en las cuatro cuantizaciones).
- Generacion de codigo (medida a 165,9 tok/s de media en dos prompts de codigo).
- Tool calling / function calling: la model card reporta 7/8 en tool calls requeridos y 7/8 en automaticos, aunque no se realizo una evaluacion formal de tool calling.
- Modo thinking: activable por peticion mediante chat_template_kwargs.enable_thinking; desactivado por defecto en el comando de ejemplo.
- Conversacional (tag conversational).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395: ejecutar el modelo con la variante Q4_0_ROCMFP4_COHERENT (4,41 GiB) aprovechando los 128 GB de memoria unificada del chip Strix Halo, con 146,61 tok/s de decodificacion.
- Asistente de codigo en estacion de trabajo AMD: usar la variante Q6_0_ROCMFPX_AGENT para generacion de codigo con routing orientado a tool calls, obteniendo 165,9 tok/s en prompts de codigo.
- Agentes y routing de herramientas: emplear las variantes AGENT (6-bit u 8-bit) que mantienen mas tensores en mayor precision para coherencia en tool calling.
- Despliegue con contexto largo: el modelo carga 128.000 tokens de contexto en Super Roc, adecuado para tareas que requieran ventanas extensas en ingles.
- Integracion via Lemonade: configurar llamacpp.rocm_bin hacia el binario de Super Roc y consumir el modelo con lemonade chat para prototipado rapido.
- Servidor local compatible con API: usar superroc serve en 127.0.0.1:8080 con --served-model-name para exponer el modelo a clientes compatibles con endpoints.
- Evaluacion de cuantizaciones en hardware AMD: comparar las cuatro variantes por tamano y velocidad en pruebas de correccion y generacion.

## Benchmarks y rendimiento

Rendimiento medido en Ryzen AI Max+ 395 (gfx1151, ROCm), Super Roc 0.20.1, una peticion a la vez, 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 1 |
| Prompt tok/s (p1k) | 3750,0 |
| Prompt tok/s (p8k) | 2886,6 |
| Generacion tok/s (p1k) | 160,35 |
| Generacion tok/s (p8k) | 134,17 |
| Generacion de codigo tok/s | 165,9 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 (cached / prompt tokens) | 4833 / 4853 |
| Contexto cargado | 128.000 tokens |
| Drafter | off |

La model card indica explicitamente que no se midio perplejidad, no se hizo A/B de calidad contra el BF16, no se probo contexto largo ni se evaluo formalmente el tool calling.

## Requisitos de hardware

- VRAM/memoria estimada: de 4,41 GiB (Q4_0_ROCMFP4_COHERENT) a 8,13 GiB (Q8_0_ROCMFPX_AGENT).
- GPU objetivo: AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo).
- Preview para otras GPU AMD: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, es posible mantener algunas capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (superroc serve), Lemonade, o llama.cpp fork charlie12345/ROCmFPX. llama.cpp estandar no carga estos ficheros (error "invalid ggml type").
- Throughput medido en Strix Halo: 3750 tok/s de prompt (p1k), 160,35 tok/s de generacion (p1k); 2886,6 y 134,17 tok/s respectivamente a p8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2-8B-A1B (base) | 8,34B totales / ~1B activos | no disponible en la info | lfm1.0 | Hugging Face (LiquidAI) |
| LFM2-8B-A1B-ROCmFPX-GGUF | 8,34B totales / ~1B activos | 128.000 tokens (medido) | lfm1.0 | Hugging Face (kingjones777) |
| Otras cuantizaciones GGUF de LFM2-8B-A1B (p. ej. unsloth BF16) | 8,34B totales / ~1B activos | no disponible | lfm1.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros no cargan en llama.cpp estandar; requieren el fork charlie12345/ROCmFPX o Super Roc.
- No se ha medido perplejidad ni comparacion de calidad A/B frente al BF16.
- No se ha probado contexto largo mas alla de la carga de 128.000 tokens.
- No hay evaluacion formal de tool calling, pese a que las variantes AGENT estan nombradas para ello.
- Sin decodificacion especulativa (no hay tensores MTP/EAGLE/nextn).
- El modelo base solo soporta ingles.
- Licencia lfm1.0 (other): las restricciones de uso comercial se heredan del modelo base y no se detallan en la model card.
- No existe variante AGENT en 4-bit; la familia 4-bit (100-106) carece de variante AGENT.
- Los GGUFs no incluyen output.weight separado (embedding atado); token_embd esta en Q6_K (build 4-bit) y Q8_0 (builds 6/8-bit).
- Las velocidades publicadas corresponden a Strix Halo; no hay datos para otras GPU AMD listadas en el preview.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/LFM2-8B-A1B-ROCmFPX-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2-8B-A1B
- GGUF fuente BF16: https://huggingface.co/unsloth/LFM2-8B-A1B-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue #4 (reportes de otras GPU): https://github.com/kingjones30/superroc/issues/4
