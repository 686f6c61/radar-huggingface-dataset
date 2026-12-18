# loom-draft/mradermacher-B1-9B-loom

## Resumen

`loom-draft/mradermacher-B1-9B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF no modificado `mradermacher/B1-9B-GGUF` (concretamente la cuantizacion `B1-9B.Q4_K_M.gguf`). Lo publica la organizacion `loom-draft` y esta pensado para ejecutarse sobre el runtime Loom de AMD (ROCm/hrx-system) en hardware Strix Halo, es decir, APUs AMD con memoria unificada.

No se trata de un modelo nuevo ni de un fine-tuning: es un artefacto de empaquetado y portado generado con la herramienta `loom-port` (sin LLM en el bucle), orientado a ofrecer una alternativa de inferencia de alto rendimiento frente a llama.cpp ROCm sobre el mismo GGUF. El modelo subyacente es un transformer de 9B parametros en cuantizacion Q4_K_M, con ventana de contexto de 40.960 tokens por peticion y capacidad de entrada de imagen en el modelo original (aunque Loom no la soporta).

Su relevancia es fundamentalmente de infraestructura: demuestra el estado del ecosistema Loom en AMD y publica mediciones reproducibles de throughput (prefill y decode) en runners Strix Halo, con mejoras de hasta el 55 % en prefill frente a la mejor configuracion de llama.cpp. Es un paquete en estado de borrador (draft runtime), no listo para produccion con las versiones publicadas de hrx-loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del GGUF `B1-9B`; detalles de capas y atencion no disponibles) |
| Parametros totales | 9B (segun el nombre del checkpoint `B1-9B`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`) generado desde GGUF Q4_K_M |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base `B1-9B` mas alla de lo inferible del nombre y del pipeline declarado (`image-text-to-text`), que sugiere un modelo multimodal con entrada de imagen. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo subyacente. El autor del paquete Loom tampoco los reproduce.

Lo que si se documenta es la capa de despliegue: los programas `.loom` se generan con `loom-port` (commit `c78994a957`), compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta 1 peticion concurrente, un maximo de 4.096 tokens de salida por defecto (preset `max_tokens`) y no implementa decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto). El modelo original soporta entrada de imagen, pero Loom no la soporta en esta version.

## Capacidades

- Generacion de texto conversacional via API OpenAI-style (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, lo que permite documentos largos y conversaciones multi-turno extensas.
- Entrada de imagen: el modelo upstream la soporta, pero Loom no la implementa en este paquete.
- Tool calling / function calling: estado no determinado en la model card.
- Razonamiento / modo thinking: estado no determinado.
- Sampling: estado no determinado.
- Decodificacion especulativa: no aplicable (no hay drafter).
- Entrada/salida de audio: no aplicable.
- Concurrencia: limitada a 1 peticion simultanea en el preset publicado.
- Capacidades multilingues: no disponibles (no se declaran idiomas).

## Casos de uso

- Evaluacion de rendimiento de Loom frente a llama.cpp en AMD Strix Halo: el paquete incluye mediciones reproducibles (decode y prefill a distintas longitudes de contexto) y sirve como referencia para comparar motores de inferencia sobre el mismo GGUF.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.244,5 tok/s a 32k, es adecuado para resumir o extraer informacion de documentos extensos en equipos con APU Strix Halo.
- Asistente conversacional en estacion de trabajo AMD: la API compatible con OpenAI permite integrarlo en clientes existentes (por ejemplo, con `lemonade pull`) sin adaptar el codigo de aplicacion.
- Prototipado de pipelines de inferencia sobre ROCm: util para desarrolladores que quieran validar hrx-loom y el formato `.loom` antes de adoptar el runtime en produccion.
- Benchmarking de cuantizacion Q4_K_M en memoria unificada: permite medir el equilibrio entre calidad y throughput de un 9B cuantizado a 4 bits en Strix Halo a 85 W.
- Pruebas de integracion de API local: el endpoint `/v1/chat/completions` con `curl` facilita tests de humo en CI o scripts de evaluacion.
- Base para portar otros GGUF a Loom: el flujo `loom-port` documentado en esta ficha es replicable para otros checkpoints de la misma familia.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD DevLab Dispatch Strix Halo (85 W), comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1411` sobre el mismo GGUF y los mismos prompts. Medianas de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 39,6 | +1 % |
| Decode, contexto 2k | 38,7 | +0 % |
| Decode, contexto 32k | 32,5 | +0 % |
| Prefill, documento 1k | 1.597,1 | +55 % |
| Prefill, documento 2k | 1.634,1 | +52 % |
| Prefill, documento 8k | 1.561,0 | +44 % |
| Prefill, documento 16k | 1.461,5 | +40 % |
| Prefill, documento 32k | 1.244,5 | +30 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa | No aplicable | No aplicable |

Notas de metodologia: llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de tuning en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; ruido de misma ejecucion ±3 %; roofline no calculado. Medicion del 2026-12-17 en runner X2-LA03-S03-D06.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un 9B en Q4_K_M ocupa del orden de 5-6 GB de pesos, pero el paquete esta orientado a memoria unificada de APU, no a GPU discreta.
- Hardware objetivo: AMD Strix Halo (APU con memoria unificada), validado en runners AMD DevLab Dispatch a 85 W.
- GPU discretas (A100, H100, RTX 4090): no se documenta soporte; el runtime Loom de esta ficha es ROCm/hrx-system y el paquete esta etiquetado `strix-halo`.
- Consumer GPU: no se indica compatibilidad con GPUs de consumo NVIDIA; el foco es AMD.
- Despliegue: `lemonade pull loom-draft/mradermacher-B1-9B-loom` o `loom-serve` via `pipx install "hrx-loom[hf]==0.3.0"` con `loom-fetch` y `loom-serve --device=amdgpu://... --pool_backing=fixed`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Throughput: 39,6 tok/s en decode corto, 32,5 tok/s a 32k de contexto, 1.244-1.634 tok/s en prefill segun longitud (ver tabla de benchmarks).
- Concurrencia: 1 peticion simultanea en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-B1-9B-loom` | 9B (Q4_K_M) | 40.960 | Decode ~39 tok/s, prefill ~1.600 tok/s en Strix Halo | MIT | Paquete Loom (draft runtime) |
| `mradermacher/B1-9B-GGUF` | 9B (Q4_K_M) | No disponible | Base del paquete; sin mediciones propias en esta ficha | No disponible | GGUF en Hugging Face |
| llama.cpp ROCm `b1411` sobre el mismo GGUF | 9B (Q4_K_M) | 65.536 configurado (`-c 65536`) | Decode similar (±0-1 %), prefill 30-55 % inferior | MIT (llama.cpp) | Runtime estable |

No se dispone de comparativas con otros modelos de 9B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas `.loom` provienen de un commit de `loom-port` (`c78994a957`) no incluido en hrx-loom 0.3.0 ni en Lemonade; hay que compilar `loom-serve` manualmente.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Entrada de imagen no soportada por Loom aunque el modelo upstream si la tenga.
- Tool calling, razonamiento/thinking y sampling: estado no determinado.
- Concurrencia limitada a 1 peticion; no apto para cargas con multiples usuarios simultaneos sin escalado externo.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Sesgos y alucinaciones: no se documentan sesgos conocidos del modelo base en la informacion disponible; el riesgo de alucinacion es el habitual en modelos de 9B cuantizados a 4 bits y no se ha evaluado.
- Idiomas: no se declaran idiomas soportados.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes ROCm/hrx-system y de un runtime en estado draft.
- Repo de 0,0 GB: el tamano declarado no refleja los pesos reales; conviene verificar la descarga antes de desplegar.
- Mediciones en hardware concreto (Strix Halo, 85 W); el rendimiento en otras configuraciones no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-B1-9B-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/B1-9B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50180220131
- `info.json` con datos brutos de throughput: incluido en el repositorio de Hugging Face del paquete.
