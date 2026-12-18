# loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-i1-loom

## Resumen

Este paquete distribuye el checkpoint GGUF `Huihui-Qwen3.6-35B-A3B-abliterated.i1-Q4_K_M.gguf` (derivado de `mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-i1-GGUF`) en formato Loom, un runtime de inferencia para GPUs AMD (ROCm/hrx-system). Se trata de un modelo de lenguaje de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, en su variante "abliterated" (sin rechazo) y cuantizado a Q4_K_M.

El paquete no contine pesos nuevos: es una envoltura de despliegue (programas `.loom` y un `model.json`) generada con `loom-port` que permite servir el GGUF sin modificarlo en hardware AMD Strix Halo. Su relevancia actual es practica: ofrece un camino de ejecucion para modelos MoE de 35B en GPUs integradas de AMD con mediciones publicadas frente a llama.cpp ROCm.

La licencia declarada es MIT. El idioma y el pipeline no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (derivada de Qwen3.6, segun el nombre del checkpoint) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom usa el preset fijo de esa cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programa `.loom` + `model.json` |
| Tamano del repo | 0,1 GB (solo artefactos Loom; el GGUF completo se descarga aparte) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con capas Mixture-of-Experts: 35B parametros totales con 3B activos por token, lo que reduce el coste de computo por token frente a un modelo denso de tamano equivalente. El checkpoint base es `Huihui-Qwen3.6-35B-A3B-abliterated-i1-GGUF`, un fine-tune "abliterated" (eliminacion de direcciones de rechazo) sobre Qwen3.6-35B-A3B. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

El paquete Loom en si no modifica los pesos: `loom-port` genera kernels y programas `.loom` para ejecutar el GGUF sobre ROCm/hrx-system. La model card indica que el runtime publicado (hrx-loom 0.3.0 y Lemonade) todavia no puede servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port` contra hrx-system `4804a0259e`. No hay cabecera MTP ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto y conversacion multi-turno via API OpenAI-style (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos.
- Salida limitada a 4.096 tokens por respuesta en el preset actual.
- Tool calling: estado "no determinado" en la model card del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el modelo upstream podria soportar etiquetas think, pero no esta verificado en este runtime.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream la soporta.
- Audio: no aplica.
- Multilingue: no documentado en la informacion disponible.
- Concurrencia: solo 1 peticion simultanea en el preset.
- Ajuste de sampling: no determinado.
- Decodificacion especulativa: no aplica (sin drafter ni MTP).

## Casos de uso

- Despliegue local en GPUs AMD Strix Halo: el paquete esta pensado para ejecutar un MoE de 35B en hardware integrado AMD con el runtime Loom, sirviendo una API compatible con OpenAI desde `loom-serve`.
- Sustitucion de llama.cpp ROCm en entornos ROCm: la model card publica comparativas directas con llama.cpp `b1411` sobre el mismo GGUF; util cuando se necesita mayor velocidad de prefill (hasta +19 % en documentos de 2k tokens).
- Procesado de documentos largos de hasta 40k tokens: el contexto de 40.960 tokens permite resumir o extraer informacion de contratos, informes o transcripciones en una sola peticion.
- Evaluacion de modelos "abliterated": util para investigar el efecto de eliminar direcciones de rechazo en un MoE de 35B sin necesidad de reentrenar.
- Prototipado de asistentes conversacionales con Lemonade: integracion mediante `lemonade pull` y consumo de la API local en `127.0.0.1:8080`.
- Experimentacion con cuantizacion Q4_K_M en MoE: permite medir la degradacion de calidad y el rendimiento de una cuantizacion agresiva en un modelo de 35B activando solo 3B por token.
- Benchmarking de runtimes en AMD: el paquete incluye `info.json` con mediciones de throughput y metodologia, util como referencia reproducible para comparar motores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de throughput frente a llama.cpp ROCm, en un AMD Strix Halo con limite de 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 69,2 | -4 % |
| Decode tok/s, contexto 2k | 66,9 | -5 % |
| Decode tok/s, contexto 32k | 49,9 | -14 % |
| Prefill tok/s, documento 1k | 1456,6 | +5 % |
| Prefill tok/s, documento 2k | 1683,4 | +19 % |
| Prefill tok/s, documento 8k | 1735,1 | +18 % |
| Prefill tok/s, documento 16k | 1487,3 | +11 % |
| Prefill tok/s, documento 32k | 1187,4 | +2 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismo runner (DevLab Dispatch X2-LA03-S04-D01) y mismos prompts; Loom con espera activa (`completion_spin_ns=4294967295`); mediana de 3 sesiones; sin tuning en ninguno de los dos motores. Medicion del 2026-12-18. No se calculo el roofline.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un MoE de 35B, lo que situa los pesos en torno a 20 GB, pero la informacion proporcionada no confirma la cifra exacta.
- GPU objetivo: AMD Strix Halo (GPU integrada, 85 W), unico dispositivo con mediciones publicadas.
- Compatibilidad con GPU NVIDIA o consumer GPU: no disponible; el runtime Loom esta orientado a ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port`) o Lemonade (`lemonade pull`), aunque la model card advierte que la version publicada de hrx-loom 0.3.0 y Lemonade aun no sirven estos programas.
- Throughput medido en Strix Halo: 69,2 tok/s de decode en prompt corto, 49,9 tok/s a 32k de contexto, y entre 1187 y 1735 tok/s de prefill segun longitud del documento.
- Latencia: no disponible.
- Concurrencia efectiva: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Huihui-Qwen3.6-35B-A3B-abliterated, Q4_K_M, Loom) | 35B totales / 3B activos | 40.960 tokens | MIT | Runtime Loom en AMD Strix Halo (draft) |
| `mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-i1-GGUF` | 35B totales / 3B activos | no disponible en la informacion | MIT (heredada) | GGUF generico, ejecutable con llama.cpp |
| Qwen3.6-35B-A3B (upstream, sin abliterar) | 35B totales / 3B activos | no disponible en la informacion | no disponible | no disponible en la informacion |

La comparativa se limita a variantes del mismo checkpoint. No hay datos de benchmarks de calidad ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas `.loom` no pueden servirse con hrx-loom 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Modelo "abliterated": la eliminacion de direcciones de rechazo puede aumentar la probabilidad de respuestas daninas o no filtradas; debe evaluarse antes de uso en produccion.
- Riesgo de alucinacion: no evaluado; no hay datos de calidad en la informacion disponible.
- Contexto limitado a 40.960 tokens por peticion y salida maxima de 4.096 tokens en el preset.
- Concurrencia de 1 peticion: no adecuado para cargas con multiples usuarios simultaneos sin escalado.
- Tool calling y modo thinking sin determinar: no se puede asumir soporte en produccion.
- Entrada de imagen no soportada en Loom aunque el modelo upstream la tenga.
- Correctness gates (`kernel_tests`, `golden`, `compare`) sin evidencia publicada: no hay verificacion token a token frente a llama.cpp.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base antes de uso comercial.
- Mediciones de rendimiento realizadas en un unico tipo de hardware (AMD Strix Halo, 85 W); no extrapolables a otras GPUs.
- Idiomas soportados no documentados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-i1-loom
- Checkpoint base GGUF: https://huggingface.co/mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-i1-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50195385871
