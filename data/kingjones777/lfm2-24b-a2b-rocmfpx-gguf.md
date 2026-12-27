# kingjones777/LFM2-24B-A2B-ROCmFPX-GGUF

## Resumen

LFM2-24B-A2B-ROCmFPX-GGUF es una coleccion de cuantizaciones GGUF del modelo LFM2-24B-A2B de LiquidAI, publicada por el usuario kingjones777 y orientada especificamente a GPUs AMD de arquitectura RDNA 3.5 (gfx1151, Ryzen AI Max+ 395 / Strix Halo). El modelo base es un modelo de mezcla de expertos (MoE) con 23.843.661.440 parametros totales, 64 expertos y aproximadamente 2B parametros activos por token, con una longitud de contexto soportada de 128.000 tokens en el motor de inferencia Super Roc.

La relevancia de esta publicacion reside en el formato de cuantizacion: emplea los tipos ROCmFP4 y ROCmFPX, formatos de 4 y 8 bits disenados para GPUs AMD que no existen en el llama.cpp estandar (que devuelve "invalid ggml type"). Las cuantizaciones se generaron a partir de un GGUF BF16 sin perdida, no mediante recuantizacion de un build de menor precision, y los routers, normas y escalas se mantienen en FP32.

El repositorio ocupa 85,0 GB e incluye cuatro variantes que van desde 12,54 GiB (4,52 bits por peso) hasta 23,26 GiB (8,38 bits por peso), con velocidades de decodificacion medidas de 95,24 a 66,53 tokens por segundo en un Ryzen AI Max+ 395 con 128 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer con capas recurrentes (LFM2); 40 capas, hidden 2048, 64 expertos |
| Parametros totales | 23.843.661.440 |
| Parametros activos | Aproximadamente 2B |
| Longitud de contexto | 128.000 tokens (contexto cargado en la medicion) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso, dos escalas por 32 pesos), ROCmFPX 6 bits (6,5 bits/peso), ROCmFPX 8 bits (8,25 bits/peso), Q8_0 (8,5 bits/peso); routers, normas y escalas en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (tipos ROCmFP4 y ROCmFPX, exclusivos de llama.cpp adaptado por charlie12345/ROCmFPX y Super Roc) |

Tabla de ficheros publicados:

| Fichero | Cuantizacion | Bits/peso medio | Tamano |
|---|---|---|---|
| `LFM2-24B-A2B-Q4_0_ROCMFP4_COHERENT.gguf` | 4 bits | 4,52 | 13,47 GB (12,54 GiB) |
| `LFM2-24B-A2B-Q6_0_ROCMFPX_AGENT.gguf` | mixta 6 y 8 bits | 7,37 | 21,98 GB (20,47 GiB) |
| `LFM2-24B-A2B-Q8_0_ROCMFPX.gguf` | 8 bits | 8,26 | 24,61 GB (22,92 GiB) |
| `LFM2-24B-A2B-Q8_0_ROCMFPX_AGENT.gguf` | 8 bits | 8,38 | 24,97 GB (23,26 GiB) |

## Arquitectura y entrenamiento

El modelo base LFM2-24B-A2B de LiquidAI emplea una arquitectura MoE con 40 capas, dimension oculta de 2048 y 64 expertos, con aproximadamente 2B parametros activos por token sobre un total de 23,84B. La cuantizacion del repositorio conserva la disposicion de capas del original: expertos, capas recurrentes, capas feed-forward y atencion son los cuatro grupos de tensores que se cuantizan por separado, mientras que routers, normas y escalas permanecen en FP32 para no degradar la seleccion de expertos.

Las cuantizaciones se derivaron de un GGUF BF16 (fuente sin perdida) publicado en `LiquidAI/LFM2-24B-A2B-GGUF`, no de un build de menor precision. Los ficheros no contienen tensores MTP, EAGLE ni nextn, por lo que no hay decodificacion especulativa disponible ni longitud de aceptacion que reportar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con soporte conversacional (pipeline text-generation, tag conversational).
- Modo de razonamiento activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think); en el ejemplo del autor se desactiva con `--think off`.
- Soporte de tool calling y function calling: el autor reporta 7/8 aciertos en llamadas requeridas y 5/8 en modo auto con la cuantizacion Q4_0_ROCMFP4_COHERENT.
- Enrutamiento orientado a agentes en las variantes `_AGENT` (recetas de 6 y 8 bits; la familia de 4 bits no tiene variante AGENT).
- Razonamiento multi-paso y agentes: las variantes AGENT estan pensadas para enrutamiento de tool calls.
- Cache de prompt: en la medicion del turno 2 se reutilizaron 4815 de 4854 tokens de prompt.
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Asistente conversacional local en Strix Halo: con la variante Q4_0_ROCMFP4_COHERENT (12,54 GiB) cabe holgadamente en los 128 GB de un Ryzen AI Max+ 395 y permite cargar 128.000 tokens de contexto, adecuado para sesiones largas en un equipo de sobremesa o portatil sin GPU dedicada.
- Agentes con tool calling en produccion interna: la variante Q6_0_ROCMFPX_AGENT (20,47 GiB) esta disenada para enrutamiento de llamadas a herramientas a 6 bits, con 67,51 tok/s de decodificacion, suficiente para flujos de agente interactivos.
- Generacion de codigo asistida: el autor mide 105,7 tok/s (media de dos prompts de codigo) con la variante de 4 bits, lo que permite autocompletado y generacion de bloques de codigo con latencia baja en un solo equipo.
- Procesamiento de documentos largos: el contexto de 128.000 tokens y el procesamiento de prompt de 1721 tok/s a 8k permiten resumir o consultar documentos extensos en una sola pasada, sin troceado agresivo.
- Evaluacion e investigacion de formatos de cuantizacion AMD: el repositorio sirve para comparar ROCmFP4 (4,5 bits) frente a ROCmFPX de 6 y 8 bits en terminos de fidelidad y velocidad sobre gfx1151.
- Servidor local compatible con OpenAI endpoints: al estar marcado como `endpoints_compatible` y ejecutarse con `superroc serve --served-model-name ...`, puede exponerse a clientes que hablan la API de OpenAI en una red local.
- Integracion con Lemonade: el autor documenta el flujo `lemonade config set llamacpp.rocm_bin=...`, `lemonade pull` y `lemonade chat` para usar el modelo desde esa interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Las unicas metricas disponibles son de inferencia y de correctitud basica:

| Metrica | Valor | Condiciones |
|---|---|---|
| Tiempo de carga | 14 s | Q4_0_ROCMFP4_COHERENT, Strix Halo |
| Prompt tok/s (p1k) | 2193,3 | Super Roc 0.20.1, Ryzen AI Max+ 395, 128 GB |
| Prompt tok/s (p8k) | 1721,0 | idem |
| Generacion tok/s (p1k) | 101,76 | idem |
| Generacion tok/s (p8k) | 84,63 | idem |
| Generacion de codigo tok/s | 105,7 | media de 2 prompts de codigo |
| Tool calls (required / auto) | 7/8 / 5/8 | idem |
| Cache de prompt turno 2 | 4815 / 4854 tokens | idem |
| Contexto cargado | 128.000 tokens | idem |
| Drafter (especulativa) | off | no hay tensores MTP/EAGLE/nextn |

Comparativa de decodificacion entre variantes (mediana de 3, `-ngl 999 -c 4096 -fa on -fit off`, Ryzen AI Max+ 395):

| Fichero | Tamano | bpw | Decode (tok/s) |
|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT | 12,54 GiB | 4,52 | 95,24 |
| Q6_0_ROCMFPX_AGENT | 20,47 GiB | 7,37 | 67,51 |
| Q8_0_ROCMFPX | 22,92 GiB | 8,26 | 67,37 |
| Q8_0_ROCMFPX_AGENT | 23,26 GiB | 8,38 | 66,53 |

Correctitud reportada: 3/3 en todas las cuantizaciones (17x23 = 391, capital de Japon = Tokyo, dias de 2024 = 366, con max_tokens 1024).

## Requisitos de hardware

- VRAM o memoria unificada estimada: de 12,54 GiB (Q4_0_ROCMFP4_COHERENT) a 23,26 GiB (Q8_0_ROCMFPX_AGENT) solo para pesos; hay que anadir la cache KV para el contexto elegido, que con 128.000 tokens cargados es sustancial.
- GPU objetivo: AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo) con 128 GB de memoria unificada, donde se midieron todas las cifras.
- Otras GPUs AMD en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante el build AMD Preview 1 de Super Roc. No hay velocidades publicadas para esos chips.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden quedar en memoria de sistema a menor velocidad.
- No cabe en GPUs consumer de NVIDIA con el stack descrito: los tipos ROCmFP4 y ROCmFPX solo existen en el fork charlie12345/ROCmFPX y en Super Roc; el llama.cpp estandar devuelve "invalid ggml type".
- Motores de despliegue: Super Roc (motor local para Strix Halo) y el fork ROCmFPX de llama.cpp; integracion con Lemonade via `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`. vLLM, Ollama o TGI no soportan estos tipos de cuantizacion segun la informacion disponible.
- Latencia y throughput: 2193,3 tok/s de prompt a 1k y 101,76 tok/s de generacion con la variante de 4 bits; 67,51 tok/s de generacion con la variante Q6 AGENT. Medido con una sola peticion simultanea en una maquina en reposo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-24B-A2B-ROCmFPX-GGUF | 23,84B totales, ~2B activos (MoE) | 128.000 tokens | 95,24 tok/s decode (4 bits) en Strix Halo; sin benchmarks publicados | lfm1.0 | Hugging Face, requiere Super Roc o fork ROCmFPX |
| LiquidAI/LFM2-24B-A2B (base, BF16) | 23,84B totales, ~2B activos | no disponible en la informacion | no disponible | lfm1.0 | Hugging Face |
| LiquidAI/LFM2-24B-A2B-GGUF (GGUF oficial) | 23,84B totales, ~2B activos | no disponible en la informacion | no disponible | lfm1.0 | Hugging Face, compatible con llama.cpp estandar |

No se dispone de datos de benchmarks ni de velocidad para los dos modelos de referencia oficiales en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y compatibilidad de motor.

## Limitaciones y advertencias

- No funciona con llama.cpp estandar ni con las ordenes autogeneradas por Hugging Face; devuelve "invalid ggml type". Requiere el fork ROCmFPX o Super Roc.
- La etiqueta de cuantizacion de Hugging Face puede no reflejar el formato real de los tensores, porque la plataforma no conoce los tipos ROCmFP4 y ROCmFPX; los datos fiables son los de las cabeceras de fichero.
- Solo soporta ingles de forma declarada.
- No hay decodificacion especulativa disponible (sin tensores MTP, EAGLE ni nextn), lo que limita el techo de velocidad.
- Tool calling con modo auto: solo 5/8 aciertos frente a 7/8 en modo requerido con la variante de 4 bits, lo que desaconseja depender de la deteccion automatica de herramientas en produccion.
- Las recetas `_AGENT` solo existen en 6 y 8 bits; no hay variante AGENT de 4 bits, de modo que quien priorice velocidad y necesite enrutamiento de agentes debe asumir un salto de tamano y una caida de unos 28 tok/s.
- La licencia lfm1.0 (license: other) no es de codigo abierto estandar; es necesario revisar sus condiciones antes de uso comercial.
- Las velocidades publicadas corresponden a un Ryzen AI Max+ 395 con 128 GB, una peticion a la vez y con el drafter desactivado; no hay datos de concurrencia ni de otros chips.
- Riesgo de alucinacion tipico de modelos generativos: no hay datos de evaluacion de fidelidad ni de tasas de error publicados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/LFM2-24B-A2B-ROCmFPX-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2-24B-A2B
- GGUF BF16 de origen: https://huggingface.co/LiquidAI/LFM2-24B-A2B-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Guia de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Incidencias de otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
