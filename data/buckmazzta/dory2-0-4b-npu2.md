# buckmazzta/Dory2.0-4B-NPU2

## Resumen

Dory2.0-4B-NPU2 (`v2.0`) es un port nativo para las NPU AMD Ryzen AI XDNA 2 (`aie2p`) del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B, un modelo híbrido de 4.000 millones de parámetros con recurrencia elástica en profundidad y razonamiento. El autor, `buckmazzta`, redistribuye el modelo base en BF16 de NVIDIA cuantizado a Q4NX (3,2 GiB, 774 tensores) junto con un drafter especulativo propio de 341 M de parámetros (dflash2), un motor C++20 bajo licencia MIT y la integración con FastFlowLM v1.0.17.

La propuesta pretende cubrir un hueco concreto: ejecutar un modelo de razonamiento de 4B en silicio NPU de portátiles y mini-PC con Ryzen AI (Strix Point, Strix Halo y Krackan Point) a 5–10 W, sin uso de iGPU ni dGPU. La pieza diferencial es la decodificación especulativa con block-diffusion que comparte el mismo contexto de hardware `dflash2.xclbin` que el verificador de 4B, lo que permite generar 7 tokens candidatos en 8,0 ms sin cambio de overlay en la NPU.

Por su tamaño, su licencia OpenMDW-1.1 y su orientación a tool calling, resulta relevante para desarrolladores que quieren desplegar un modelo de razonamiento con soporte de agentes en dispositivos edge x86 con NPU, evitando la dependencia de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaProduct + atención completa + ReLU², con recurrencia elástica en profundidad (52 capas físicas: 14 de entrada + 24 recurrentes compartidas + 14 de salida) |
| Parametros totales | 4B (modelo base NVIDIA-Nemotron-Labs-Dory2.0-4B); drafter DFlash-2 adicional de 341 M |
| Parametros activos | no disponible (no es MoE; la profundidad se reutiliza por recurrencia elástica) |
| Longitud de contexto | 32.768 tokens (vocabulario del drafter y cabecera podada cubren 32.768 tokens) |
| Tipos de cuantizacion | Q4NX (bloques Q4_K de 32×256 de 4736 bytes en proyecciones pesadas; embeddings, puertas SSM y adaptadores de bucle en BF16 original; normas, conv1d causal y MLP de acondicionamiento en F32 original) |
| Idiomas soportados | Inglés (en) |
| Licencia | openmdw-1.1 (pesos); motor y herramienta de compilación bajo MIT |
| Formato de pesos | Q4NX (`model.q4nx`, 3,2 GiB, 774 tensores), más `dflash/dflash_weight.q4nx` (299,8 MiB, 52 tensores) y `dory2_draft.q4nx` (134,2 MiB, fallback v1.1) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con dos mecanismos principales: capas de Gated DeltaProduct (`'M'`, 23 capas físicas que se convierten en 34 virtuales con `K=2` por recurrencia elástica) y capas de atención completa (`'M*'`). La recurrencia elástica en profundidad reutiliza un bloque de 24 capas compartidas entre la torre de entrada y la de salida, sin duplicar pesos, según el patrón `"M-M-M*-M-M-M*-M-M-M*-M-M-M*-M-M-M*-M-M-M-M*-M-M-M-M-"`. Los datos concretos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

El port añade un drafter `DFlash-2` de 341 M de parámetros destilado específicamente por el autor en las configuraciones `D=3072, NTAP=4, NL=3, H=32, KVH=8, HD=128, FF=4608, G=16, RANK=256, TOPK=16` sobre 11,69 M de trayectorias multidominio y 2.048 trayectorias on-policy. Usa fusión de características a 4 profundidades (`input_13`, `loop0_37`, `loop_last_37`, `output_51`, de 12.288d a 3.072d), convoluciones de bloque agrupadas dinámicas (`G=16`) y un selector de candidatos bilineal de bajo rango (`RANK=256, TOPK=16`). La cabecera del drafter se poda a un vocabulario de 32.768 tokens inglés/código/MCP, cortado zero-copy desde `output.weight` de `model.q4nx`. La cadena de herramientas incluye un empaquetado de único búfer de objetos (`single-BO`) y la persistencia de caché KV de las 3 capas DFlash-2 dentro de `hybrid_engine_state` para aprovechar `flm_prefix_cache` y `--kv-spill-dir`.

## Capacidades

- Generación de texto y razonamiento en inglés con modo de recurrencia elástica ajustable en profundidad (`K`).
- Soporte de tool calling y function calling, con rendimiento medido de 52,6 tok/s (`K=2`) y 66,1 tok/s (`K=1`) en tool calls MCP.
- Generación de código y razonamiento sobre código de sistemas (Rust, según las métricas de 22,8 y 26,8 tok/s).
- Decodificación especulativa nativa en NPU con block-diffusion (hasta 2,46 tokens aceptados por verificación, tasa de acierto de posición 0 del 67,2 %).
- Ejecución 100 % en NPU XDNA 2, con 0 % de uso de iGPU/dGPU y consumo declarado de 5–10 W.
- Soporte de contexto largo de hasta 32.768 tokens con persistencia de caché de prefijo.

## Casos de uso

- **Asistente de código con tool calling en portátil Ryzen AI:** el modelo puede integrarse como backend local de un cliente de IDE o de un agente que invoque herramientas MCP, aprovechando el rendimiento medido de 52,6 tok/s en tool calls a 5–10 W sin GPU.
- **Agentes multi-paso en dispositivos edge:** la combinación de tool calling, 32K de contexto y decodificación especulativa permite ejecutar flujos de razonamiento con varias llamadas a herramientas en mini-PC o portátiles, manteniendo el estado conversacional mediante `flm_prefix_cache`.
- **Automatización de tareas sobre código Rust/Python/TypeScript/SQL:** el drafter está destilado sobre un vocabulario podado de código de 32.768 tokens, lo que reduce el coste de generación en pipelines de generación de tests, migraciones y explicación de código.
- **Atención al cliente local con contexto medio:** el contexto de 32K y la persistencia KV permiten mantener conversaciones multi-turno sobre documentación o historial de tickets, ejecutando todo en NPU para evitar el envío de datos a la nube.
- **Prototipado de razonamiento en placas con Ryzen AI:** desarrolladores que necesitan comparar `K=1` y `K=2` para ajustar latencia frente a calidad pueden usar este port como referencia de integración con FastFlowLM.
- **Evaluación de decodificación especulativa en hardware x86:** al compartir `dflash2.xclbin` entre drafter y verificador, el repositorio sirve como banco de pruebas para estudiar la ganancia de block-diffusion frente a drafters de bloques clásicos (fallback `dory2_draft.q4nx`).
- **Servidor de inferencia en mini-PC sin GPU:** desplegando con el motor C++20 incluido en `flm-extension/`, es posible servir un modelo de 4B en modo conversacional a través de la interfaz `AutoModel` de FastFlowLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes en la model card). Los únicos datos de rendimiento medidos son de velocidad y calidad de la decodificación especulativa:

| Metrica | K=2 | K=1 |
|---|---|---|
| Throughput en tool calls MCP | 52,6 tok/s | 66,1 tok/s |
| Throughput en código de sistemas Rust | 22,8 tok/s | 26,8 tok/s |
| Consumo declarado | 5–10 W | 5–10 W |
| Uso de iGPU/dGPU | 0 % | 0 % |

| Metrica del drafter DFlash-2 | Valor |
|---|---|
| Tokens aceptados por verificación | 2,46 (1,46 adicionales sobre la base) |
| Tasa de acierto en posición 0 | 67,2 % |
| Tiempo de pasada de 7 tokens en NPU | 8,0 ms (≈9,5× más rápido que CPU AVX-512 de 12 hilos) |
| Cobertura del vocabulario podado (EN/código/tool, 32K) | 99,28 % |
| Cambio de overlay xclbin | 0,00 ms |

## Requisitos de hardware

- **Silicio obligatorio:** NPU AMD Ryzen AI XDNA 2 (`aie2p`), en procesadores Strix Point, Strix Halo y Krackan Point.
- **VRAM/RAM:** el paquete Q4NX ocupa 3,2 GiB en disco y memoria; el drafter añade 299,8 MiB (`dflash_weight.q4nx`) o 134,2 MiB si se usa el fallback `v1.1`. La memoria efectiva en NPU depende del búfer asignado por FastFlowLM, no disponible.
- **GPU dedicada:** no es necesaria; la model card indica 0 % de uso de iGPU/dGPU.
- **Consumo:** 5–10 W medidos en la propia NPU.
- **Software:** ROCm/FastFlowLM v1.0.17 o superior, con backend `dory2` y el motor `libdory2_npu.so` incluido en `flm-extension/`.
- **Opciones de despliegue:** FastFlowLM con el motor incluido; motores genéricos como vLLM, Ollama, llama.cpp o TGI no están soportados para este port (no se mencionan en la información proporcionada).
- **Latencia y throughput:** 8,0 ms por pasada de borrador de 7 tokens en NPU; 52,6 tok/s (tool calling) y 22,8 tok/s (código Rust) con `K=2`; 66,1 y 26,8 tok/s con `K=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B-NPU2 (`v2.0`) | 4B + drafter 341M | 32.768 tokens | 52,6 tok/s (tool calls, K=2) en XDNA 2 | openmdw-1.1 (pesos) y MIT (motor) | Hugging Face, requiere FastFlowLM v1.0.17 |
| NVIDIA-Nemotron-Labs-Dory2.0-4B (BF16) | 4B | no disponible | no disponible | no disponible | Hugging Face |
| Dory2.0-4B-NPU2 `v1.1` (`Hexa-BlockDraft`) | 4B + drafter menor | 32.768 tokens | 79,4 % de cobertura de vocabulario; inferior a `v2.0` | openmdw-1.1 | Incluido como fallback en este mismo repositorio |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Idioma:** el modelo base solo declara inglés; el vocabulario podado del drafter es inglés/código/tool, con 0 % de tokens CJK/Hangul. No debe esperarse buen rendimiento en castellano ni en otros idiomas distintos del inglés.
- **Hardware:** el port está ligado a NPU AMD Ryzen AI XDNA 2 (`aie2p`); no funciona en GPU NVIDIA, AMD RX ni CPU sin el motor adecuado. La referencia a `nvidia` en las etiquetas corresponde al modelo base, no a compatibilidad de ejecución.
- **Requiere FastFlowLM v1.0.17:** la versión estándar no incluye backend `dory2`, por lo que hay que compilar o desplegar el motor incluido en `flm-extension/`. El propio paquete empaqueta el motor C++20 y la herramienta de compilación DFlash-2.
- **Calidad de la decodificación especulativa:** los 2,46 tokens por verificación y la tasa de acierto del 67,2 % en posición 0 son medias medidas por el autor; en dominios distintos del vocabulario podado (por ejemplo, textos no ingleses o código con muchas librerías de dominio), el rendimiento puede degradarse hacia la tasa base. Existe fallback con `DORY2_DFLASH=0`.
- **Riesgo de alucinación:** no hay datos publicados de evaluaciones de alucinación ni de pruebas de calidad; al ser un modelo de 4B, debe validarse antes de uso en producción.
- **Licencia OpenMDW-1.1:** es una licencia "other" con términos específicos; conviene revisar el texto en `https://openmdw.ai/license/1-1/` antes de uso comercial. El motor y la herramienta de conversión son MIT.
- **Datos de entrenamiento no disponibles:** no se detalla la composición del dataset ni si hubo RLHF/DPO, lo que dificulta auditar sesgos o alineamiento.
- **Advertencias en el modelo base:** la model card no documenta sesgos conocidos del modelo de NVIDIA. Debe considerarse no disponible esa información.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/buckmazzta/Dory2.0-4B-NPU2
- Modelo base NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio ROCm/FastFlowLM: https://github.com/ROCm/FastFlowLM
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Paper referenciado (arXiv:2610.12582): https://arxiv.org/abs/2610.12582
