# loom-draft/ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom

## Resumen

ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF` (cuantizacion Q4_K_M). Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar un modelo de 27B parametros al runtime Loom de AMD, orientado a aceleradores Strix Halo (APU con memoria unificada) mediante ROCm/hrx-system.

El paquete se genera con la herramienta `loom-port` (commit `85a695125d`) sin intervencion de un LLM en el bucle, y expone un endpoint compatible con la API de OpenAI (`/v1/chat/completions`). Su relevancia radica en que demuestra la ejecucion de un modelo de 27B en cuantizacion Q4_K_M sobre hardware AMD de consumo con un rendimiento de decodificacion de 13,3 tokens/s y prefill de hasta 535,6 tokens/s en documentos de 1k tokens, superando a llama.cpp ROCm en prefill entre un 25 % y un 56 % en contextos de 1k a 16k.

Es un artefacto en estado de borrador (draft runtime): requiere compilar `loom-serve` desde el commit de loom-port porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; familia Qwen3, detalles de arquitectura no confirmados en la informacion) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Backend | Loom (hrx-loom / loom-serve) sobre ROCm, dispositivo AMD Strix Halo |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es un port del checkpoint GGUF `Qwen3.8-27B-Omnimerge-v6-Q4_K_M.gguf` publicado por `ManniX-ITA`. El sufijo "Omnimerge" sugiere un merge de modelos de la familia Qwen3 de 27B y el sufijo "MTP" sugiere soporte de Multi-Token Prediction, pero la informacion disponible no confirma ni la arquitectura interna exacta ni si el checkpoint incluye cabeza MTP funcional. De hecho, la model card indica explicitamente que el GGUF servido no tiene cabeza MTP y que no hay drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

La innovacion tecnica del artefacto es el propio runtime: `loom-port` compila el grafo del modelo a programas `.loom` ejecutables por `loom-serve` sobre ROCm/hrx-system, con opciones de espera activa de completions en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset Loom.
- Salida de hasta 4.096 tokens por respuesta.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no determinado (la model card lo marca como "not determined").
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplica.
- Muestreo (parametros de sampling): no determinado.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint OpenAI, por lo que cualquier cliente compatible (SDK de OpenAI, interfaces tipo chat) puede conectarse sin cambios de codigo. Adecuado para entornos donde no se quiere depender de la nube.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 496 tokens/s en documentos de 8k y 433 tokens/s en 16k, el modelo es util para resumir, extraer datos o responder preguntas sobre contratos, informes o documentacion tecnica de decenas de miles de tokens.
- Evaluacion comparativa de runtimes en AMD: el paquete incluye benchmarks reproducibles frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con la misma GPU, el mismo GGUF y las mismas prompts, lo que lo convierte en un banco de pruebas para medir el rendimiento de Loom frente a llama.cpp en Strix Halo.
- Prototipado de pipelines RAG locales: la combinacion de contexto de 40k, prefill rapido y API OpenAI permite montar un RAG sobre corpus internos sin salir del equipo, usando el modelo como generador final tras la recuperacion.
- Generacion de codigo asistida en IDE local: con 27B parametros y cuantizacion Q4_K_M, el modelo puede servir autocompletado y explicacion de codigo en un entorno de desarrollo, siempre que se acepte la concurrencia de 1 peticion y la latencia de decodificacion de ~13 tokens/s.
- Validacion de despliegues en memoria unificada: util para equipos que quieren verificar que un modelo de 27B en Q4_K_M cabe y funciona en una APU Strix Halo con 85 W de limite de potencia antes de pasar a produccion.
- Investigacion sobre portabilidad de GGUF a runtimes alternativos: el flujo `loom-port` + `loom-serve` sirve como referencia para portar otros checkpoints GGUF a Loom y comparar su comportamiento numerico con llama.cpp.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner, mismas prompts y sin ajuste fino de parametros en ningun motor:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,3 | +2 % |
| Decode tok/s, contexto 2k | 13,1 | +2 % |
| Decode tok/s, contexto 32k | 10,9 | -4 % |
| Prefill tok/s, documento 1k | 535,6 | +56 % |
| Prefill tok/s, documento 2k | 533,2 | +50 % |
| Prefill tok/s, documento 8k | 496,0 | +39 % |
| Prefill tok/s, documento 16k | 433,2 | +25 % |
| Prefill tok/s, documento 32k | 304,9 | -4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Notas de metodologia: valores mediana de 3 sesiones (mediana de 4 muestras para `decode_2k`, una muestra para el resto); margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. Sin drafting en ningun motor. Argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-20 en runner X2-LA03-S03-D03, Linux, hrx-loom `loom-serve` de loom-port `85a695125d` (hrx-system `cffb8e5`). Roofline no calculado.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un modelo de 27B en Q4_K_M ocupa aproximadamente 15-17 GB de pesos; la model card no publica la cifra exacta de memoria del preset.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), unico dispositivo sobre el que se han publicado mediciones (runners DevLab Dispatch, limite de 85 W).
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo con memoria unificada; no hay datos de ejecucion en GPUs NVIDIA consumer.
- Opciones de despliegue: `loom-serve` compilado desde el commit `85a695125d` de loom-port, o Lemonade (`lemonade pull loom-draft/ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Latencia y throughput estimados: decode de 13,3 tokens/s en prompt corto, 13,1 en 2k y 10,9 en 32k; prefill de 535,6 tokens/s en 1k, 496,0 en 8k y 304,9 en 32k. Concurrencia de 1 peticion.
- Ajustes recomendados en la model card: `completion_spin_ns=4294967295` (espera activa de completions en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom | 27B | 40.960 tokens (preset Loom) | Decode 13,3 tok/s, prefill 535,6 tok/s en Strix Halo a 85 W | MIT | Paquete Loom en HF, requiere `loom-serve` de borrador |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF (checkpoint base) | 27B | 65.536 tokens en llama.cpp segun los argumentos usados | Referencia de la comparativa; Loom lo supera en prefill (+25 % a +56 %) y empata en decode | no disponible en la informacion | GGUF publico en HF |
| llama.cpp ROCm `llamacpp-rocm/b1412` sirviendo el mismo GGUF | 27B | 65.536 tokens (`-c 65536`) | Base de comparacion; mejor en decode a 32k (+4 %) y prefill a 32k (+4 %) | no disponible | Runtime open source |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas `.loom` se generaron con loom-port `85a695125d` y requieren compilar `loom-serve` desde ese mismo commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven todavia.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay validacion publicada de que los kernels generados coincidan con la implementacion de referencia de llama.cpp.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP funcional y no hay drafter publicado, por lo que no se puede acelerar la decodificacion con drafting.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe el uso en produccion con varios usuarios.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la soporta.
- Tool calling, modo thinking, esfuerzo de razonamiento y parametros de muestreo no estan determinados.
- Riesgo de alucinacion: no evaluado en la informacion disponible; no hay benchmarks de calidad publicados.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Licencia MIT declarada en el paquete, pero el modelo base tiene su propia licencia no detallada en la informacion; conviene verificar la del checkpoint original antes de uso comercial.
- Rendimiento medido unicamente en Strix Halo a 85 W con un preset concreto; no hay datos para otras GPUs ni para configuraciones de mayor potencia.
- El margen frente a llama.cpp en decode y en contexto de 32k esta dentro del ruido de medicion (±3 %), por lo que no debe interpretarse como ventaja.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom
- Checkpoint base GGUF: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50585577757
- `info.json` con throughput y fuentes de medicion: https://huggingface.co/loom-draft/ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom/blob/main/info.json
