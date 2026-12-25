# changh95/cosmos3-edge-base-p150

## Resumen

`cosmos3-edge-base-p150` es un paquete de megakernel persistente y modular, desarrollado por changh95, que implementa el modelo de robotica y world-action model NVIDIA Cosmos3-Edge sobre el acelerador Tenstorrent Blackhole (`p150` y QuietBox 2 `p300c`). El repositorio no contiene pesos: es una capa de compilacion y ejecucion en `tt-metal`/`ttnn` que descarga en tiempo de ejecucion los pesos originales desde NVIDIA Cosmos3-Edge y los ejecuta mediante programas de dispositivo persistentes reutilizados desde trazas de Metal.

El paquete organiza la inferencia en tres etapas: un codificador VAE 2D en dispositivo (192x320 a 10x20x48, unos 4,1 ms frente a unos 120 ms en CPU del host), una ruta de comprension visual-lenguaje de 28 capas Nemotron-3 Dense con embeddings de 131.072 vocabulario y 2.048 dimensiones, y un bucle persistente de eliminacion de ruido con flow matching que combina el VAE, tokens de accion de dominio 5 y una ruta de generacion de 28 capas sobre 9 filas de generacion, con solucionadores ODE UniPC o Euler en fp32.

Es relevante porque demuestra inferencia cerrada de un world-action model de robotica en hardware Tenstorrent, fuera del ecosistema GPU de NVIDIA, con latencias en el entorno de 15 ms por paso de denoising y 174 ms para 30 pasos en un solo chip Blackhole, y con una tasa de exito del 95,0% (19/20) en la simulacion cerrada LIBERO-Spatial. El paquete tiene un digest de kernel concreto (`59cc107f90cdd2b4`) y fecha de creacion en diciembre de 2026, lo que lo situa como un port experimental y muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM) multimodal con VAE 2D Wan2.2, ruta de comprension Nemotron-3 Dense de 28 capas y ruta de generacion Nemotron-3 Dense de 28 capas; flow matching con ODE UniPC/Euler |
| Parametros totales | No disponible (los pesos se descargan de `nvidia/Cosmos3-Edge`; el repo tiene 0,0 GB) |
| Parametros activos | No aplica (rutas densas, no MoE) |
| Longitud de contexto | No disponible como contexto textual generico; presupuestos de tokens de comprension de 128, 192, 224 o 256, con 9 filas de generacion y 288 filas alineadas a tile (256 video + 32 accion) |
| Tipos de cuantizacion | bfp8 para QKV/O/UP/DOWN, cache KV de prefijo y bancos de difusion; fp32 para el paso ODE UniPC/Euler y el ruido de video/accion |
| Idiomas soportados | No disponible (la condicion es una caption de tarea Cosmos3 en JSON; no se declaran idiomas) |
| Licencia | other (sin detalle adicional en la informacion disponible) |
| Formato de pesos | Pesos descargados en tiempo de ejecucion desde `nvidia/Cosmos3-Edge`; programas de dispositivo `ttnn.generic_op` compilados desde trazas de Metal; repo empaquetado con libreria lerobot |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Cosmos3-Edge, un world-action model orientado a robotica. Este repositorio no entrena un modelo nuevo: es un port que descompone la inferencia en tres programas de dispositivo persistentes reutilizados desde trazas de Metal. La etapa 0 (`C3E_VAE_ENC`) ejecuta en dispositivo un codificador VAE 2D estilo Wan2.2 que transforma la entrada de 192x320 en una rejilla latente de 10x20x48, con `TILE_LAYOUT` alineado a filas, desplazamiento FPU asociativo, multicast bfp8 en 8 bancos y patchify 2x2 en sitio dentro de `x_vid[0..49]`.

La etapa 1 (`C3E_PREFIX`) aplica embeddings de tokens de 131.072 x 2.048 y la ruta de comprension Nemotron-3 Dense de 28 capas con H=2048, I=9216, 16 cabezas de consulta, 8 de clave-valor y dimension de cabeza 128. Usa reparto West/East 50/50 en 8 bancos, activaciones 100% residentes en L1, RMSNorm fusionada, MLP con `ReLU^2`, M-RoPE 3D doble (`K_und` y `k_norm_und_for_gen`) y FlashAttn causal en una pasada con `rt=2` y `ROW_MOP`, generando 28 caches bfp8 consolidados de prefijo. La etapa 2 (`C3E_GEN_DENOISE`) ejecuta el bucle de flow matching sobre 99 nucleos de computo, con `vae2llm`, `action2llm` de dominio 5, embeddings de modalidad y timestep enmascarado, cache KV de prefijo en L1 y FlashAttn bidireccional conjunta sobre `[PT | 9]`. No se dispone de datos de entrenamiento (tokens, composicion del dataset ni uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion condicionada de video y acciones roboticas mediante denoising por flow matching con 1 a 32 pasos y solucionadores UniPC o Euler.
- Comprension visual-lenguaje de dos camaras (vista de agente y vista de muneca) con presupuestos de tokens de 128 a 256.
- Politica de control cerrado para manipulacion robotica: genera acciones a partir de imagenes RGB y una caption de tarea en JSON.
- Muestreo reproducible con semilla en direcciones fijas de ruido fp32 de video y accion.
- Parametros en tiempo de ejecucion ajustables sin recompilar: numero de pasos, sampler, desplazamiento de flujo (`sampling_shift`) y `dt` personalizado.
- Soporte de rejilla escalable de 11x10 o 12x10 trabajadores Tensix y fidelidades de matriz y atencion HiFi2/HiFi3.
- No se documentan tool calling, function calling, agentes multi-paso ni capacidades de audio en la informacion disponible.

## Casos de uso

- Politica de manipulacion en simulacion: integrada en MuJoCo `libero_spatial` con evaluacion cerrada sobre un chip Blackhole, donde alcanza 19/20 (95,0%) de exito y 170,33 ms de mediana por llamada de politica.
- Control de robot de bajo presupuesto energetico: el paquete evita GPU NVIDIA y ejecuta el world-action model completo en una placa Tenstorrent Blackhole `p150` o QuietBox 2 `p300c`, con entrada de dos camaras y salida de acciones.
- Bucle de inferencia de tiempo real con menos pasos: usar 1 paso (`p128_g288_n1_full`, 15,10 ms medianos) permite ciclos de control de decenas de hercios a costa de fidelidad de generacion.
- Ajuste de calidad frente a latencia en produccion: conmutando entre `unipc` y `euler`, entre 1 y 32 pasos y entre HiFi2 y HiFi3 se calibra la precision sin recompilar el megakernel.
- Evaluacion de ports alternativos de modelos de robotica: sirve como referencia de implementacion multi-etapa con VAE, prefijo y generacion persistente en trazas de Metal para quien portar otros WAM a Tenstorrent.
- Investigacion en generacion video-accion acoplada: la atencion bidireccional conjunta sobre `[PT | 9]` permite estudiar la interaccion entre tokens de prefijo y filas de generacion en flujo, con rejilla de 288 filas alineada a tile.
- Servidor de inferencia local: el repositorio incluye un servidor FastAPI (`code/server/app.py`) que descarga pesos de Hugging Face Hub al cache local y expone la politica por peticion.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado |
|---|---|
| LIBERO-Spatial, tasa de exito cerrada | 19/20 (95,0%); IC Wilson al 95% [76,4%, 99,1%] |
| Latencia de politica, mediana | 170,33 ms (p10 169,85 ms, p90 170,90 ms; 148 llamadas) |
| Latencia E2E, mediana | 173,09 ms (p10 172,64 ms, p90 173,79 ms) |
| VAE encoder en dispositivo | Unos 4,1 ms frente a unos 120 ms en CPU del host |

Latencia por preset en un chip Blackhole con rejilla 11x10 (mediana de replay; p10 y p90 en la model card):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| `p128_g288_n1_full` | 15,10 ms | 15,08 ms | 15,12 ms |
| `p192_g288_n1_full` | 15,38 ms | 15,35 ms | 15,42 ms |
| `p224_g288_n1_full` | 15,50 ms | 15,45 ms | 15,53 ms |
| `p256_g288_n1_full` | 15,67 ms | 15,64 ms | 15,71 ms |
| `p192_g288_n1_gen` | 9,72 ms | 9,69 ms | 9,75 ms |
| `p128_g288_n10_full` | 63,82 ms | 63,77 ms | 63,92 ms |
| `p192_g288_n10_full` | 64,61 ms | 64,56 ms | 64,78 ms |
| `p224_g288_n10_full` | 65,07 ms | 65,00 ms | 65,11 ms |
| `p256_g288_n10_full` | 65,59 ms | 65,47 ms | 65,65 ms |
| `p192_g288_n10_gen` | 59,05 ms | 58,99 ms | 59,13 ms |
| `p128_g288_n30_full` | 172,10 ms | 171,96 ms | 172,24 ms |
| `p192_g288_n30_full` | 174,17 ms | 173,87 ms | 174,44 ms |
| `p224_g288_n30_full` | 174,94 ms | 174,69 ms | 175,10 ms |
| `p256_g288_n30_full` | 176,29 ms | 176,04 ms | 176,62 ms |
| `p192_g288_n30_gen` | 168,45 ms | 168,31 ms | 168,81 ms |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent Blackhole `p150` o QuietBox 2 `p300c`; no se documenta soporte para GPU NVIDIA, AMD ni CPU pura.
- Rejilla de trabajadores compilada: 11x10 (escalable Tensix) o 12x10 (ethernet); 99 nucleos de computo usados en la etapa de generacion y todos los nucleos de la rejilla en la fase completa.
- Memoria: activaciones 100% residentes en L1 y cache KV de prefijo bfp8 repartida en L1 entre bancos West y East; la model card no indica capacidad de DRAM ni VRAM requerida.
- Pesos: se descargan de Hugging Face Hub en el primer arranque; se necesita espacio local y conectividad al Hub.
- Despliegue: servidor FastAPI incluido (`code/server/app.py`) sobre el entorno `tt-lerobot` (`scripts/tt_env.sh 1chip 0`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: de 15,10 ms con 1 paso a 176,29 ms con 30 pasos por peticion completa en una rejilla 11x10; no se proporciona throughput agregado ni consumo energetico.

## Comparativa con modelos similares

| Modelo | Funcion | Hardware objetivo | Contexto / presupuesto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `changh95/cosmos3-edge-base-p150` | Port de Cosmos3-Edge como megakernel | Tenstorrent Blackhole p150 y p300c | 128-256 tokens de comprension; 288 filas de generacion | 95,0% en LIBERO-Spatial; 170,33 ms medianos | other |
| `nvidia/Cosmos3-Edge` | World-action model base de NVIDIA | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible |
| `lerobot/Cosmos3-Edge-Policy-LIBERO` | Politica afinada para LIBERO | No disponible en la informacion | No disponible | 95,0% en LIBERO-Spatial segun esta model card | No disponible |

No se dispone de datos verificables de otros world-action models comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: sin descarga previa de `nvidia/Cosmos3-Edge` desde Hugging Face Hub y sin el entorno `tt-lerobot` no hay ejecucion posible.
- Derivado de NVIDIA Cosmos3-Edge, por lo que la licencia efectiva es "other" y puede imponer restricciones adicionales al uso comercial; no se detalla el texto de la licencia en la informacion disponible.
- Requiere compilacion de parametros fijos (rejilla de trabajadores, numero de camaras, presupuestos de tokens, filas de generacion, fidelidades HiFi2/HiFi3); cambiar cualquiera de ellos exige reconstruir trazas o binarios.
- El digest de kernel `59cc107f90cdd2b4` vincula la latencia medida a una compilacion concreta; otra compilacion o version de `tt-metal` puede dar cifras distintas.
- La ficha registra 0 descargas y 0 likes y fue creada el 22 de diciembre de 2026: proyecto experimental, sin versionado ni soporte documentado.
- El modelo genera video y acciones; no se documentan garantias de seguridad fisica para robot real, ni sesgos, ni riesgo de alucinacion, ni cobertura multilingue en la informacion disponible.
- La tasa de exito de 19/20 corresponde a simulacion MuJoCo `libero_spatial`, no a un entorno fisico.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/cosmos3-edge-base-p150
- Modelo base NVIDIA Cosmos3-Edge: https://huggingface.co/nvidia/Cosmos3-Edge
- Pesos de la demo LIBERO: https://huggingface.co/lerobot/Cosmos3-Edge-Policy-LIBERO
- Paper: https://arxiv.org/abs/2501.03575
- Port `tt-lerobot`: https://github.com/changh95/tt-lerobot
- Video demo: https://huggingface.co/changh95/cosmos3-edge-base-p150/resolve/main/demo/cosmos3_edge_libero_spatial.mp4
- Poster demo: https://huggingface.co/changh95/cosmos3-edge-base-p150/resolve/main/demo/cosmos3_edge_libero_spatial_poster.png
- Manifiesto de metricas: https://huggingface.co/changh95/cosmos3-edge-base-p150/blob/main/demo/manifest.json
- Documentacion de la demo: https://huggingface.co/changh95/cosmos3-edge-base-p150/blob/main/demo/README.md
