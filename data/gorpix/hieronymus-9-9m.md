# gorpix/Hieronymus-9.9M

## Resumen

Hieronymus-9.9M es un modelo de lenguaje de tipo tiny-LM desarrollado por gorpix, publicado en Hugging Face bajo licencia MIT. Se trata de un transformer con arquitectura "looped" (bloques recurrentes compartidos) de 9,91 millones de parametros activos-densos, complementado con una tabla de lookup de N-gramas de 4 bits (PLE) de 12 MiB y una tabla offline de 41.437 hechos extraidos de Wikidata (`facts99.tsv`). Su objetivo es ofrecer inferencia completamente offline en CPU, sin dependencias de runtime externas ni APIs en la nube.

El modelo destaca por su extremada eficiencia: el paquete distribuido ocupa 21,70 MiB (`hier99.h99`) y funciona tanto en equipos modernos (interfaz web en Rust y CLI a ~100–165 tok/s en un solo hilo de CPU) como en Windows NT 3.51/4.0 con 64 MB de RAM. Incorpora cuantizacion INT8 con entrenamiento cuantizacion-aware (QAT) y una table LM4 de 4 bits, con una paridad numerica frente a PyTorch de ~1,49e-05 en logits.

Es relevante ahora porque demuestra que un modelo por debajo de 10M de parametros densos, con una tabla de lookup como memoria externa, puede superar en una suite de benchmarks neutros a GPT-2 Small (124M) y Pythia-160M (162M), lo que abre la puerta a asistentes locales deterministas con tool calling en hardware muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (bloques recurrentes) + tabla N-gram PLE de 4 bits |
| Parametros totales | 26.687.556 (9.908.020 activos-densos INT8 + 16.775.440 en PLE LM4) |
| Parametros activos | 9,91M (arquitectura densa, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 QAT para pesos densos, LM4 (4 bits) para la tabla PLE; pesos FP32 originales incluidos |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, 26,68M parametros), formato propio `hier99.h99` (21,70 MiB) y tabla `facts99.tsv` (2,96 MiB) |

## Arquitectura y entrenamiento

Hieronymus-9.9M emplea un transformer con bloques compartidos en bucle ("looped transformer"), lo que reduce drasticamente el numero de parametros densos al reutilizar pesos entre iteraciones. A estos 9,91M de parametros densos se les suma una tabla de lookup de N-gramas (N-gram PLE) de 12,00 MiB almacenada en 4 bits, que actua como memoria de contexto estadistico sin incrementar los parametros activos por token. El modelo incorpora una zona de borrador de tool calling delimitada por etiquetas think, donde el modelo emite llamadas a herramientas deterministas.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Como innovaciones destacables, la model card cita: entrenamiento cuantizacion-aware (QAT) INT8 con straight-through estimator (STE) para la tabla LM4, con una evaluacion conversacional ligeramente superior a la version FP32 (54,23 frente a 53,88 Avg4); paridad numerica con PyTorch (diferencia maxima de logits de 1,49e-05 en la implementacion C para Windows NT y 2,28e-05 en la implementacion Rust); y un conjunto de herramientas deterministas (aritmetica racional exacta i128/i64, 41k hechos de Wikidata offline, aritmetica de fechas gregorianas, conversion de bases, notas persistentes, portapapeles, temporizadores y estadisticas del PC en vivo).

## Capacidades

- Generacion de texto autoregresiva en ingles con decodificacion greedy determinista.
- Razonamiento aritmetico exacto: multiplicacion entera, conversion Fahrenheit/Celsius, conversion a hexadecimal, con trazas intermedias dentro de etiquetas think.
- Tool calling determinista integrado: consulta de hechos offline (capitales, monedas historicas), aritmetica de fechas (dia de la semana de una fecha), conversion de bases numericas, gestion de notas persistentes, portapapeles, temporizadores y lectura de memoria libre del PC.
- Memoria multi-turno en sesion CLI (recuerda el nombre del usuario y sus preferencias declaradas en turnos anteriores).
- Reconocimiento de entidades desconocidas y respuesta calibrada ("I'm not sure what Zorblax's capital is") cuando la tabla de hechos no contiene la entidad.
- Capacidad de interpretar tareas implicitas cortas: ARC-Easy, SciQ, PIQA, HellaSwag, bAbI 1 y 15, y juicio gramatical en BLiMP.
- Ejecucion completamente offline sin APIs en la nube ni runtime externo; interfaz web con bloques think colapsables y "tool pills" en tiempo real.
- Portado nativo a Windows NT 3.51/4.0 (ejecutables PE32 Win32: GUI `HIER99NT.EXE` de 99 KiB y CLI `HIER99C.EXE` de 96 KiB).

## Casos de uso

- Asistente personal de escritorio offline: el modelo corre en un solo hilo de CPU (~100–165 tok/s) y puede responder preguntas sobre capitales, monedas historicas o fechas usando su tabla `facts99.tsv` de 41k entradas, sin enviar trafico a la red.
- Automatizacion de calculo en entornos sin electronica de red: un sistema de punto de venta, etiquetado o contabilidad en una fabrica puede consultar operaciones exactas (`17*23=391`) y conversiones de base con aritmetica racional determinista i128/i64, algo critico cuando no se permite LLM en la nube.
- Agente local de gestion de notas y recordatorios: el modelo emite `[note buy floppy disks]` y conserva notas persistentes entre sesiones, integrable en scripts CLI del sistema operativo.
- Monitorizacion de recursos en hardware legado: emite `[mem=4237 MB free of 32693 MB]` a partir de estadisticas reales del PC, usando el CLI en Windows NT 3.51/4.0 para diagnosticos sin acceso a PowerShell ni MSI.
- Demostracion educativa de arquitecturas eficientes: con 26,68M de parametros totales y pesos FP32 en safetensors, es un sujeto accesible para estudiar looped transformers, QAT y N-gram PLE en cursos de Machine Learning.
- Base para fine-tuning y experimentacion en PyTorch: el repo incluye los pesos en `model.safetensors` para inspeccion, ajuste fino o reexportacion al formato `hier99.h99` con paridad bit-a-bit verificada.
- Juegos y agentes embebidos: el modelo resuelve tareas secuenciales de bAbI (tareas 1 y 15) y mantiene memoria multi-turno en CLI, util para prototipos de agentes con memoria acotada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Tarea | Metrica | Valor |
|---|---|---|---|
| ARC-Easy (subconjunto ASCII de 300 preguntas) | multiple-choice | accuracy (per-byte normalized) | 35,7 |
| SciQ (subconjunto ASCII de 300 preguntas, closed book) | multiple-choice | accuracy (per-byte normalized) | 34,3 |
| bAbI tasks 1 + 15 (50 cada una) | text-generation | accuracy (greedy, gold word en la respuesta) | 50,0 |
| BLiMP (500 pares minimos) | text-classification | accuracy | 81,6 |
| PIQA (subconjunto ASCII de 300 preguntas) | multiple-choice | accuracy (per-byte normalized) | 55,7 |
| HellaSwag (subconjunto ASCII de 300 preguntas) | multiple-choice | accuracy (per-byte normalized) | 39,7 |

Comparativa declarada en la suite "Option 2 neutral 4-benchmark" (Avg4 = media de Fair, BLiMP, PIQA y HellaSwag):

| Modelo | Parametros | Fair (%) | BLiMP (%) | PIQA (%) | HellaSwag (%) | Avg4 |
|---|---:|---:|---:|---:|---:|---:|
| Gemma 3 270M (plain) | 268M (100M non-emb) | 42,6 | 88,2 | 68,3 | 47,0 | 61,52 |
| SmolLM2-135M (plain) | 135M | 44,0 | 89,8 | 65,3 | 44,3 | 60,85 |
| Gemma 3 270M-IT (chat) | 268M | 41,6 | 84,6 | 63,7 | 45,3 | 58,79 |
| SmolLM2-135M-Instruct (chat) | 135M | 40,9 | 82,0 | 66,7 | 44,0 | 58,40 |
| **Hieronymus-9.9M (INT8+LM4 chat)** | 9,91M dense + 12 MiB PLE | 40,0 | 81,6 | 55,7 | 39,7 | 54,23 |
| GPT-2 Small | 124M | 30,0 | 87,6 | 58,3 | 37,3 | 53,30 |
| Pythia-160M | 162M | 27,4 | 81,2 | 60,0 | 39,3 | 51,98 |
| Pythia-70M | 70M | 27,1 | 77,4 | no disponible | no disponible | no disponible |

Los resultados del autor indican que la variante INT8+LM4 supera a la FP32 en evaluacion conversacional (54,23 frente a 53,88 Avg4) y queda por encima de GPT-2 Small y Pythia-160M en el agregado.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. El modelo se ejecuta en CPU; el paquete `hier99.h99` ocupa 21,70 MiB y la tabla `facts99.tsv` 2,96 MiB.
- Memoria RAM estimada: ~41 MiB de working set en la build nativa de Windows NT para maquinas con 64 MB de RAM. En equipos modernos el CLI Rust no indica cifra explicita.
- GPU recomendadas: no aplica; no se publican builds CUDA ni ROCm. Los pesos FP32 en safetensors pueden cargarse en PyTorch y ejecutarse en GPU si el usuario lo necesita, pero no es el escenario de diseno.
- Compatibilidad consumer GPU: el modelo no requiere consumer GPU; corre en CPU de un solo hilo a ~100–165 tok/s.
- Opciones de despliegue: runtime propio en Rust (`modern/`) con interfaz web y CLI, y ejecutables nativos Win32 para Windows NT 3.51/4.0 (`winnt/`). No se menciona soporte en llamacpp, vLLM, Ollama ni TGI en la informacion disponible; el formato `hier99.h99` es propio.
- Latencia y throughput: ~102–165 tok/s en inferencia CPU monohilo (arquitectura Rust) y ~41 tok/s en Windows NT segun la model card (cifra aproximada declarada en el texto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Avg4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hieronymus-9.9M | 9,91M dense + 12 MiB PLE (26,68M total) | no disponible | 54,23 | MIT | Hugging Face (repo 0,1 GB) |
| GPT-2 Small | 124M | 1.024 tokens (referencia) | 53,30 | MIT | Amplicamente disponible |
| Pythia-160M | 162M | 2.048 tokens (referencia) | 51,98 | Apache 2.0 | EleutherAI / HF |
| SmolLM2-135M-Instruct | 135M | no especificado en la info | 58,40 | no disponible en la info | HF |
| Gemma 3 270M-IT | 268M (100M non-emb) | no especificado en la info | 58,79 | no disponible en la info | HF (gated) |

Hieronymus compite por debajo de los 10M de parametros densos; en Avg4 queda 7,05 puntos por debajo de Gemma 3 270M-IT y 4,17 por debajo de SmolLM2-135M-Instruct, pero por encima de GPT-2 Small y Pythia-160M.

## Limitaciones y advertencias

- Solo soporta ingles. No se declara capacidad multilingue.
- La longitud de contexto no esta disponible; el modelo se ha disenado para tareas cortas (bAbI, ARC, BLiMP con prompts de hasta 240 caracteres), por lo que conversaciones largas o documentos extensos pueden degradar la coherencia.
- Riesgo de alucinacion alto en entidades fuera de `facts99.tsv`: el modelo declara "I'm not sure" en casos conocidos, pero no hay garantia sistematica. La respuesta correcta depende de la recuperacion exacta del set de 41k hechos.
- Resultados de benchmarks declarados por el autor y marcados como `verified: false`; no hay validacion independiente.
- Las metricas per-byte normalized y greedy pueden no ser comparables a evaluaciones estandar en modelos de mayor tamanos; la ventana de contexto no aparece documentada.
- El despliegue recomendado es en el runtime propio (Rust o Win32 C); para PyTorch/safetensors no se publican scripts ni configuracion de arquitectura completos en la informacion disponible (no se lista `config.json` en el repo).
- El paquete `hier99.h99` es propietario; no se declara interoperabilidad con llama.cpp, vLLM ni TGI.
- Para Windows NT 3.51/4.0, el binario PE32 subsystem 3.10 esta verificado frente a exports de NT, pero no se indican pruebas fuera de ese entorno.
- La licencia MIT permite uso comercial, pero el repo se publica sin ningun conteo de descargas ni likes, por lo que conviene auditar el codigo de los runtimes antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gorpix/Hieronymus-9.9M
- Model card y resultados detallados: https://huggingface.co/gorpix/Hieronymus-9.9M#benchmarks
- Dataset ARC (referencia): https://huggingface.co/datasets/allenai/ai2_arc
- Dataset SciQ (referencia): https://huggingface.co/datasets/allenai/sciq
- Dataset bAbI (referencia): https://huggingface.co/datasets/facebook/babi_qa
- Dataset BLiMP (referencia): https://huggingface.co/datasets/nyu-mll/blimp
- Dataset PIQA (referencia): https://huggingface.co/datasets/ybisk/piqa
- Dataset HellaSwag (referencia): https://huggingface.co/datasets/Rowan/hellaswag
