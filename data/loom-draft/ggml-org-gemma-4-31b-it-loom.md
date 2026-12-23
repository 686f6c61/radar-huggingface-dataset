# loom-draft/ggml-org-gemma-4-31B-it-loom

## Resumen

`loom-draft/ggml-org-gemma-4-31B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/gemma-4-31B-it-GGUF`, en su variante cuantizada Q8_0. El autor, `loom-draft`, lo publica como borrador para el runtime Loom sobre GPUs AMD, concretamente orientado a Strix Halo (APUs con memoria unificada), y lo genera con la herramienta `loom-port` sin intervención de un LLM en el bucle.

El modelo subyacente es Gemma 4 31B en version instruct (`it`), un transformer denso de 31.000 millones de parametros. El aporte de este repositorio no es el modelo en si, sino el empaquetado y la medicion de rendimiento frente a llama.cpp ROCm sobre el mismo GGUF: el autor reporta entre +1 % y +28 % de mejora en prefill segun la longitud del documento, y empate practico en decodificacion (6,6 tok/s en prompt corto, 5,7 tok/s con 32k de contexto).

Es relevante ahora porque documenta una alternativa de runtime para hardware AMD con memoria unificada, un nicho donde las opciones de inferencia son escasas y donde el prefill de contextos largos suele ser el cuello de botella. No obstante, el propio autor lo etiqueta como draft runtime: no es servible con versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin compilar desde un commit concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 4 31B instruct; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 31B (segun el nombre del checkpoint `gemma-4-31B-it`) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q8_0 (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en el repo y en la model card) |
| Formato de pesos | GGUF (`gemma-4-31B-it-Q8_0.gguf`) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,1 GB |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `http://127.0.0.1:8080` |
| Descargas / likes | 94 descargas, 0 likes |
| Creado / actualizado | 2026-12-15 / 2026-12-20 |

## Arquitectura y entrenamiento

El objeto publicado es un artefacto de despliegue, no un entrenamiento nuevo. Los pesos son el GGUF Q8_0 original de `ggml-org/gemma-4-31B-it-GGUF`, sin modificar; `loom-port` (commit `85a695125d`) genera kernels y programas `.loom` a partir de ese checkpoint contra ROCm/hrx-system (`cffb8e5e85`), con backports de runtime propios. La model card indica explicitamente que la generacion se hizo con la herramienta sola, sin LLM en el bucle.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre fases de RLHF o DPO del modelo base. Tampoco se documentan innovaciones de arquitectura interna (atencion lineal, decodificacion especulativa, cabezas MTP): de hecho, la metodologia de benchmarks senala que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como no aplicable en las mediciones.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset Loom, suficiente para documentos largos y conversaciones multi-turno extensas.
- Capacidad multimodal del modelo upstream (imagen y audio): el modelo base la tiene, pero Loom no la soporta y la model card la marca como no disponible en este paquete.
- Tool calling / function calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; el campo `reasoning effort` figura como no aplicable.
- Muestreo (`sampling`): estado "no determinado".
- Concurrencia: limitada a 1 peticion simultanea en el preset publicado.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 327,8 tok/s en documentos de 1k y 198,4 tok/s en documentos de 32k, el modelo es adecuado para resumir, extraer datos o responder preguntas sobre contratos, informes o expedientes sin salir del equipo.
- Asistente conversacional multi-turno en estacion de trabajo AMD: la ventana de 40k permite mantener historiales largos; la decodificacion de 6,6 tok/s es lenta pero suficiente para uso interactivo no intensivo.
- Analisis de codigo y revision de repositorios: el contexto largo admite volcar varios ficheros o un diff completo; el modelo base Gemma 4 31B instruct es el encargado de la generacion, aunque el paquete no verifica tool calling.
- Evaluacion comparativa de runtimes en hardware AMD: el propio repositorio sirve como banco de pruebas reproducible (job de DevLab Dispatch 50556087627) para medir Loom frente a llama.cpp ROCm en Strix Halo a 85 W.
- Prototipado de pipelines RAG locales: indexacion y generacion sobre corpus privados en una APU con memoria unificada, evitando el coste de GPU dedicada, siempre que el throughput de decodificacion bajo contexto largo (5,7 tok/s a 32k) sea aceptable.
- Investigacion sobre empaquetado de modelos GGUF en formatos alternativos: el repo documenta el flujo `loom-fetch` + `loom-serve` y la generacion con `loom-port`, util para quien quiera portar otros checkpoints.
- Inferencia por lotes de baja concurrencia: con 1 slot y 4.096 tokens de salida maxima, encaja en tareas de generacion unica (resumenes, clasificacion con justificacion) ejecutadas en serie.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismos prompts y mismos argumentos de servidor (`-ngl 99 -cram 0 -c 65536 -np 1`). Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 6,6 | +0 % |
| Decode tok/s, contexto 2k | 6,4 | +3 % |
| Decode tok/s, contexto 32k | 5,7 | +0 % |
| Prefill tok/s, documento 1k | 327,8 | +28 % |
| Prefill tok/s, documento 2k | 344,5 | +26 % |
| Prefill tok/s, documento 8k | 306,5 | +14 % |
| Prefill tok/s, documento 16k | 259,8 | +8 % |
| Prefill tok/s, documento 32k | 198,4 | +1 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Notas de metodologia: el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`; los margenes dentro de +-3 % se consideran empate. No se calculo roofline. No se aplico tuning a ninguno de los dos motores. No hay datos de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

Estado de correccion del paquete segun la model card: `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" (no se han superado ni fallado, simplemente no hay resultados publicados).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 31B parametros en Q8_0 (aproximadamente 8 bits por peso) el peso del modelo ronda los 31 GB, por lo que se necesita memoria unificada o VRAM de al menos ese orden mas el espacio para el pool de contexto; el preset usa `--pool_backing=fixed`, que reserva el pool por adelantado.
- Hardware objetivo declarado: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch a 85 W de limite de potencia. No se documentan resultados en GPUs dedicadas.
- GPU recomendadas: no disponible. Por tamano, encajaria en GPUs con 32 GB o mas (por ejemplo A100 40/80 GB, H100, RTX 5090), pero no hay mediciones publicadas en esas plataformas.
- Consumer GPU: no hay datos; el unico hardware validado es Strix Halo.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/ggml-org-gemma-4-31B-it-loom`). Advertencia: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Argumentos recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed`.
- Latencia y throughput: 6,6 tok/s de decodificacion en prompt corto, 5,7 tok/s a 32k; prefill de 327,8 tok/s a 1k y 198,4 tok/s a 32k. Con 1 slot concurrente, el throughput agregado coincide con el de un unico stream.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-gemma-4-31B-it-loom` | 31B | 40.960 tokens (preset Loom) | 6,6 tok/s decode; 327,8 tok/s prefill 1k en Strix Halo | MIT | GGUF + paquete Loom; runtime en estado draft |
| `ggml-org/gemma-4-31B-it-GGUF` (modelo base) | 31B | 65.536 tokens en la comparativa (`-c 65536`) | Referencia: Loom lo supera en prefill (+1 % a +28 %) y empata en decode | MIT | GGUF estandar; sirve con llama.cpp, Ollama y similares |
| llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF | 31B | 65.536 tokens | Base de comparacion; empate en decode, hasta 28 % por debajo en prefill 1k | MIT (del modelo) | Runtime maduro y ampliamente soportado |

No se dispone de comparativas con otros modelos de 30B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el paquete no es servible con hrx-loom 0.3.0 ni con Lemonade publicados; requiere compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: las cuatro puertas de calidad (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin resultados, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens: restringe el uso en produccion con varios usuarios.
- Sin vision ni audio: el modelo upstream soporta imagen y audio, pero Loom no, por lo que estas capacidades se pierden en este paquete.
- Tool calling, razonamiento y muestreo sin determinar: no conviene asumir soporte de function calling ni de modo thinking en produccion.
- Decodificacion lenta: 5,7 a 6,6 tok/s en Strix Halo a 85 W; inadecuado para aplicaciones con requisitos de baja latencia o alto throughput.
- Hardware validado unico: solo Strix Halo; no hay mediciones en GPUs dedicadas ni en CPU.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los del modelo base Gemma 4 31B instruct, no documentados aqui.
- Idiomas: no disponibles en la informacion proporcionada.
- Licencia MIT declarada en el repo; el modelo base es de Google y su licencia original no se detalla en la informacion proporcionada, por lo que conviene verificar las condiciones del checkpoint `ggml-org/gemma-4-31B-it-GGUF` antes de uso comercial.
- Los resultados de rendimiento son del autor, en runners que cambian entre sesiones y sin tuning; los margenes dentro de +-3 % se consideran empate.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-4-31B-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-4-31B-it-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50556087627

Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video) y a la marca de ropa Loom, sin relacion con este runtime; se han descartado.
