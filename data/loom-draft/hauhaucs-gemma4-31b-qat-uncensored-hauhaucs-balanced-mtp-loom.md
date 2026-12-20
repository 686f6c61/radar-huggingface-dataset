# loom-draft/HauhauCS-Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP-loom

## Resumen

`loom-draft/HauhauCS-Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP-loom` es un paquete de despliegue en formato Loom (programas `.loom` y ficha `model.json`) generado por `loom-port` a partir del checkpoint GGUF cuantizado en Q4_K_M `HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP`. No es un modelo entrenado desde cero: es un artefacto de runtime que empaqueta pesos ya existentes para ejecutarlos sobre el stack `hrx-loom` / `hrx-system` en GPUs AMD (ROCm), con foco declarado en Strix Halo.

El modelo subyacente es un Gemma 4 de 31.000 millones de parametros, ajustado (fine-tune) por HauhauCS con entrenamiento cuantizado (QAT) y una variante "uncensored" que relaja las negativas de contenido, mas un sufijo "MTP" que sugiere soporte de multi-token prediction. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida.

Su relevancia es de nicho pero concreta: permite ejecutar un modelo de 31B cuantizado en Q4_K_M sobre hardware AMD integrado (Strix Halo, 85 W) con un rendimiento declarado entre un 4 % y un 41 % superior a llama.cpp ROCm en las metricas medidas por el autor. Es, sin embargo, un runtime en estado de borrador ("draft runtime") que no funciona con versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin compilar desde un commit concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; el paquete es un artefacto de runtime Loom, no una arquitectura nueva) |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no define arquitectura propia: es una compilacion de kernels y programas generada por `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (commit `cffb8e5e85`), que consume el GGUF `Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-Q4_K_M.gguf` sin modificarlo. La generacion se hizo "solo con el generador, sin LLM en el bucle", segun la model card.

Del modelo base se conocen por el nombre tres rasgos: es un Gemma 4 de 31B, ha pasado por QAT (quantization-aware training) para que la cuantizacion Q4_K_M degrade menos la calidad, es un ajuste "uncensored" que reduce los rechazos de contenido, y la variante "MTP" apunta a multi-token prediction. No obstante, la propia model card advierte que el GGUF empaquetado **no incluye cabeza MTP** y que no existe un drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como "n/a" en las mediciones. No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con rendimiento medido hasta 32k tokens de contexto.
- Hasta 4.096 tokens de salida por peticion (limite del preset `max_tokens`).
- Tool calling: no determinado ("not determined" en la tabla de features).
- Razonamiento / thinking: no determinado.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF y sin drafter publicado).
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Muestreo: no determinado.
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Asistente conversacional local sobre GPU AMD integrada: el paquete expone un endpoint OpenAI estandar, de modo que cualquier cliente compatible (SDK de OpenAI, interfaces tipo chat) puede conectarse a `http://127.0.0.1:8080/v1/chat/completions` sin adaptadores propios, con 40.960 tokens de contexto.
- Procesamiento de documentos largos en local: el rendimiento de prefill medido (215,1 tok/s con 32k tokens de documento, 285,3 tok/s con 16k) permite resumir, extraer informacion o responder preguntas sobre documentos extensos en una maquina Strix Halo a 85 W.
- Evaluacion comparativa de motores de inferencia: el paquete incluye `info.json` con throughput bruto, y la model card documenta una metodologia reproducible frente a llama.cpp ROCm `b1412`; es util para ingenieros que comparan backends ROCm frente a Vulkan sobre el mismo GGUF.
- Prototipado de aplicaciones con requisitos de contenido permisivo: al tratarse de una variante "uncensored" del fine-tune de HauhauCS, encaja en escenarios de generacion creativa o investigacion donde los filtros estandar del modelo base resultan demasiado restrictivos, siempre con revision humana en produccion.
- Despliegue en entornos sin GPU NVIDIA: el runtime esta orientado a ROCm/AMD y a Strix Halo, por lo que sirve para equipos con hardware AMD donde no hay acceso a CUDA.
- Base para portar modelos a Loom: al ser un artefacto generado por `loom-port` a partir de un GGUF, sirve como referencia para entender el formato `.loom` y el flujo `loom-fetch` / `loom-serve` antes de portar otros checkpoints.

## Benchmarks y rendimiento

Mediciones publicadas en la model card: AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `b1412` con el mismo GGUF y los mismos prompts. Mediana de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 11,4 | +4 % |
| Decode, contexto ~2k | 10,8 | +8 % |
| Decode, contexto ~32k | 9,3 | +8 % |
| Prefill, documento 1k | 369,8 | +41 % |
| Prefill, documento 2k | 379,6 | +35 % |
| Prefill, documento 8k | 341,3 | +24 % |
| Prefill, documento 16k | 285,3 | +17 % |
| Prefill, documento 32k | 215,1 | +8 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`) aparecen como "no evidence" o truncadas en la model card.

## Requisitos de hardware

- Hardware de referencia: AMD Strix Halo (APU con memoria unificada), runner DevLab Dispatch X2-LA03-S01-D04, limite de 85 W.
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 31B ocupa aproximadamente 17-19 GB de pesos, por lo que requiere del orden de 20 GB de memoria accesible por la GPU.
- GPU recomendadas: AMD Strix Halo (unico hardware con mediciones publicadas). No hay datos para A100, H100 ni RTX 4090; el runtime es ROCm, no CUDA.
- Compatibilidad con GPU de consumo: no confirmada; el paquete esta orientado a memoria unificada AMD y no documenta ejecucion en GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde el commit `85a695125d` de `loom-port` con Bazel) y Lemonade (`lemonade pull ...`), aunque Lemonade y `hrx-loom` 0.3.0 publicados no pueden servir este paquete todavia.
- Latencia y throughput: 11,4 tok/s en decode con prompt corto y hasta 379,6 tok/s en prefill con documentos de 2k; el decode cae a 9,3 tok/s con 32k de contexto.
- Opciones de aceleracion: `completion_spin_ns=4294967295` (espera activa de completions GPU, consume CPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 31B | 40.960 tok | 11,4 tok/s decode (Strix Halo, 85 W) | MIT | HF, runtime en borrador |
| GGUF original `HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP` | 31B | no disponible | referencia para Loom | no disponible | HF |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 31B | 65.536 tok (`-c 65536`) | ~4-8 % por debajo de Loom en decode, hasta 41 % por debajo en prefill 1k | MIT (llama.cpp) | ampliamente disponible |

No hay datos de modelos comparables de terceros (por ejemplo, otros 30B en Q4_K_M) en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra un commit concreto de `hrx-system` y no funcionan con `hrx-loom` 0.3.0 publicado ni con Lemonade; hay que compilar `loom-serve` desde el commit indicado.
- Puertas de correctitud sin evidencia: `kernel_tests`, `golden` y `compare` aparecen como no verificadas, por lo que la fidelidad numerica frente a llama.cpp no esta demostrada.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor multi-usuario.
- Sin soporte en Loom de entrada de imagen ni de audio, pese a que el modelo upstream si las tiene.
- Tool calling, razonamiento y muestreo marcados como "not determined": no deben asumirse en produccion sin validacion previa.
- El modelo base es una variante "uncensored": mayor probabilidad de contenido sensible o no filtrado; requiere politicas de moderacion propias.
- Riesgo de alucinacion inherente a un modelo de 31B cuantizado a Q4_K_M; el QAT mitiga la perdida pero no la elimina.
- Idioma: no se documentan idiomas soportados; no hay garantia de calidad en castellano.
- Licencia MIT en el paquete Loom, pero la licencia del checkpoint base no aparece en la informacion disponible; conviene verificarla antes de uso comercial.
- Mediciones de rendimiento con un solo hardware (Strix Halo a 85 W) y con ruido de +-3 % entre sesiones; no extrapolables a otras GPUs.
- Sin cabeza MTP en el GGUF: la decodificacion especulativa no esta disponible pese al sufijo "MTP" del nombre.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP-loom
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de generacion: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 50561996856): https://github.com/loom-fun/loom-port/actions/runs/50561996856
