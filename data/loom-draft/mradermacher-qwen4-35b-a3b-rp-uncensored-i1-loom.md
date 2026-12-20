# loom-draft/mradermacher-Qwen4-35B-A3B-RP-Uncensored-i1-loom

## Resumen

`loom-draft/mradermacher-Qwen4-35B-A3B-RP-Uncensored-i1-loom` es un paquete de despliegue en formato Loom (ficheros `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Qwen4-35B-A3B-RP-Uncensored.i1-Q4_K_M.gguf`, derivado de `mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF`. No es un modelo entrenado desde cero: es una conversión de un GGUF ya cuantizado a un formato ejecutable por el runtime Loom de ROCm, orientado a GPUs AMD y, segun el autor, al chip Strix Halo.

El modelo subyacente es un Qwen4 de 35B de parametros totales con arquitectura MoE (denominacion A3B, es decir, aproximadamente 3B de parametros activos por token), afinado para roleplay y sin censura ("RP-Uncensored") por mradermacher. El paquete se genero con `loom-port` en modo automatico, sin LLM en el bucle, y declara licencia MIT.

Su relevancia es acotada pero especifica: sirve para evaluar el rendimiento del runtime Loom frente a llama.cpp ROCm en hardware AMD Strix Halo con un GGUF Q4_K_M de 35B MoE. Es un borrador de runtime (draft), no un artefacto listo para produccion, y las puertas de correccion del propio autor aparecen como "no evidence".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (denominacion A3B del modelo base; detalles internos no disponibles) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | ~3B (denominacion A3B; cifra exacta no disponible) |
| Longitud de contexto | 40,960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen4-35B-A3B-RP-Uncensored.i1-Q4_K_M.gguf), empaquetado en programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B de parametros totales y aproximadamente 3B activos por token, segun la nomenclatura A3B. El checkpoint original es un GGUF cuantizado en Q4_K_M producido por mradermacher a partir de un afinado "RP-Uncensored" (roleplay sin censura) sobre Qwen4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` (commit `85a695125d`) genera programas Loom a partir del GGUF sin intervencion de un LLM, y `loom-serve` los ejecuta sobre ROCm. El autor indica que el paquete requiere un build especifico de `loom-serve` desde ese commit de `loom-port`, ya que hrx-loom 0.3.0 publicado y Lemonade todavia no pueden servirlos. El preset usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed`.

## Capacidades

- Generacion de texto conversacional en ingles (el modelo base es un afinado de roleplay; capacidades multilingues no verificadas).
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40,960 tokens por peticion.
- Maximo de 4,096 tokens de salida por defecto (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling / function calling: no determinado en la informacion disponible.
- Razonamiento o modo thinking: no determinado (no se confirma soporte de etiquetas think).
- Decodificacion especulativa: no aplicable (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream la admite.
- Audio: no aplicable.

## Casos de uso

- Evaluacion de runtimes en AMD: comparar Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts en Strix Halo; el autor publica decodificacion de 52.3 tok/s en prompt corto frente a llama.cpp.
- Inferencia local en Strix Halo: servir un MoE de 35B en Q4_K_M en un chip con memoria unificada, con 40,960 tokens de contexto por peticion.
- Roleplay y generacion creativa sin filtros: el afinado RP-Uncensored esta orientado a dialogos de personaje y contenido no censurado, con contexto largo para mantener la coherencia de la conversacion.
- Prototipado de APIs compatibles con OpenAI: integrar `loom-serve` como backend local en herramientas que ya consumen `/v1/chat/completions` mediante `curl` o SDKs estandar.
- Benchmark de prefill en documentos largos: medir el coste de procesar prompts de 1k a 32k tokens (el autor reporta 174.8-179.5 tok/s de prefill, un 82-84 % por debajo de llama.cpp).
- Experimentacion con el ecosistema Loom: validar el flujo `loom-fetch` + `loom-serve` y el empaquetado `.loom` antes de que hrx-loom lo soporte de forma estable.
- Investigacion sobre cuantizacion Q4_K_M en MoE: analizar la calidad de un MoE de 35B con 3B activos cuantizado a 4 bits en tareas de generacion libre.

## Benchmarks y rendimiento

Rendimiento medido por el autor en AMD DevLab Dispatch Strix Halo (limite de 85 W), Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412`, mismo GGUF y mismos prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 52.3 | +13 % |
| Decode, contexto 2k | 51.4 | +12 % |
| Decode, contexto 32k | 50.7 | +17 % |
| Prefill, documento 1k | 179.5 | -82 % |
| Prefill, documento 2k | 178.4 | -83 % |
| Prefill, documento 8k | 177.0 | -84 % |
| Prefill, documento 16k | 175.7 | -84 % |
| Prefill, documento 32k | 174.8 | -84 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin ajuste fino en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; ruido de misma ejecucion de +-3 %. Medido el 2026-12-20 en el runner X2-LA03-S03-D03.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un MoE de 35B, y el benchmark se ejecuta en Strix Halo con memoria unificada, no en una GPU con VRAM dedicada.
- GPU objetivo: AMD Strix Halo (DevLab Dispatch); no hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el runtime es ROCm y el paquete esta orientado a Strix Halo.
- Opciones de despliegue: `loom-serve` desde el commit `85a695125d` de `loom-port` (build con Bazel), `loom-fetch` de `hrx-loom[hf]==0.3.0` para descargar, y Lemonade para `lemonade pull`. hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas todavia.
- Latencia y throughput: 52.3 tok/s de decode en prompt corto y 174.8-179.5 tok/s de prefill segun longitud del documento, con espera activa (`completion_spin_ns=4294967295`) y pool de memoria fijo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/...Qwen4-35B-A3B-RP-Uncensored-i1-loom | 35B totales, ~3B activos (MoE) | 40,960 tokens por peticion | 52.3 tok/s decode, 174.8-179.5 tok/s prefill en Strix Halo | MIT | Paquete Loom (draft) en Hugging Face |
| mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF | 35B totales, ~3B activos (MoE) | no disponible | Referencia de llama.cpp en la misma medicion | MIT (segun este paquete) | GGUF en Hugging Face |
| llama.cpp ROCm b1412 con el mismo GGUF | 35B totales, ~3B activos (MoE) | 65,536 configurado en el benchmark | Decode ~12-17 % inferior; prefill ~82-84 % superior | MIT | Runtime open source |

## Limitaciones y advertencias

- Es un borrador de runtime: los programas se generaron contra un commit concreto de `hrx-system` y requieren un build manual de `loom-serve`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven.
- Puertas de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card; no hay garantia de equivalencia numerica con llama.cpp.
- Prefill muy lento: entre un 82 % y un 84 % por debajo de llama.cpp en documentos de 1k a 32k tokens, lo que penaliza cargas con prompts largos.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4,096 tokens por defecto.
- Sin soporte de imagen en Loom, aunque el modelo upstream lo admite; tool calling y modo thinking sin determinar.
- El afinado "RP-Uncensored" reduce los filtros de contenido: riesgo de generar material inapropiado y sesgos no evaluados.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de calidad publicados.
- Idiomas soportados no documentados; el modelo base es de origen Qwen, pero no se confirma el multilingue.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base y del afinado antes de uso comercial.
- Mediciones realizadas en un unico tipo de hardware (Strix Halo, 85 W) y con ruido de +-3 %; no extrapolables a otras GPUs.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen4-35B-A3B-RP-Uncensored-i1-loom
- GGUF base: https://huggingface.co/mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50612782583
