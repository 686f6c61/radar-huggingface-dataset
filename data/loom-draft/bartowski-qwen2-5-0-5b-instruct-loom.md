# loom-draft/bartowski-Qwen2.5-0.5B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-0.5B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen2.5-0.5B-Instruct-Q4_K_M.gguf` de bartowski. No es un modelo nuevo ni un fine-tuning: es una distribucion precompilada del modelo base de Qwen (0,5 mil millones de parametros, familia Qwen2.5-Instruct) orientada a GPUs AMD concretas, generada con la herramienta `loom-port` sin intervencion de un LLM en el proceso.

El objetivo es ofrecer una via de ejecucion optimizada sobre el runtime Loom de ROCm (`hrx-system`), con presets especificos para el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y para GPUs Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). La relevancia actual es acotada pero tecnica: demuestra el rendimiento de un runtime alternativo frente a llama.cpp ROCm sobre el mismo GGUF, con mejoras de prefill de entre el 18 % y el 44 % en documentos de 2k a 32k tokens, a costa de una caida de decode en contextos largos.

El modelo subyacente es un transformer denso de 0,5B con licencia MIT, pensado para tareas ligeras de generacion de texto, chat y clasificacion en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 32k tokens medidos en benchmarks; contexto nativo de Qwen2.5-0.5B-Instruct no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen2.5-0.5B-Instruct-Q4_K_M.gguf) empaquetado en programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no introduce cambios en la arquitectura ni en los pesos: reutiliza el GGUF `Qwen2.5-0.5B-Instruct-Q4_K_M.gguf` de bartowski, que a su vez es una cuantizacion Q4_K_M del modelo instruct de Qwen2.5 de 0,5B. Se trata, por tanto, de un transformer denso estandar de la familia Qwen2.5, con el post-entrenamiento instructivo original de Qwen (datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF/DPO no se detallan en la informacion proporcionada).

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: los programas `.loom` se generan con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) e incluyen backports de runtime. Se ofrecen dos presets de despliegue, `chat` para Strix Halo (gfx1151) y `chat-16gb` para Radeon gfx1201 con 16 GB, con parametros de slab de memoria (`--state_slab_bytes`, `--weight_slab_bytes`) y un modo de espera activa de finalizaciones GPU (`completion_spin_ns=4294967295`) usado en las mediciones de rendimiento.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (endpoint compatible con `/v1/chat/completions`).
- Razonamiento basico y respuesta a instrucciones, heredados del modelo Qwen2.5-0.5B-Instruct.
- Generacion de codigo y matematicas a nivel de modelo pequeno; no se publican evaluaciones especificas en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo base es solo texto.
- Ejecucion en servidor local con API HTTP compatible con OpenAI (`loom-serve`, puerto 8080).

## Casos de uso

- Asistente de chat local en equipos con APU Strix Halo: el preset `chat` permite servir el modelo con `loom-serve` y consumirlo via API compatible con OpenAI, adecuado para prototipos de asistente personal sin depender de la nube.
- Clasificacion y etiquetado de texto en lote: con 0,5B en Q4_K_M el modelo cabe holgadamente en memoria y puede procesar volumenes altos de documentos cortos en un equipo de sobremesa.
- Procesamiento de documentos largos en GPU Radeon de 16 GB: el preset `chat-16gb` y el prefill medido de hasta 32k tokens (7969,6 tok/s en Strix Halo) lo hacen util para resumir o extraer informacion de prompts extensos.
- Evaluacion comparativa de runtimes AMD: el paquete incluye mediciones frente a llama.cpp ROCm y sirve como banco de pruebas reproducible para medir el rendimiento de Loom en gfx1151 y gfx1201.
- Generacion de codigo asistida en IDE local: al ser un modelo instruct compacto, puede integrarse como autocompletado o generador de fragmentos en entornos con GPU AMD y latencia baja (decode de ~291 tok/s en Strix Halo).
- Chatbot de atencion al cliente de bajo coste: con contexto de hasta 32k tokens medidos y despliegue local, es viable para flujos de preguntas frecuentes o triaje de tickets en infraestructura propia.
- Pruebas de integracion continua de inferencia: el servidor HTTP local permite montar tests automatizados de prompts y respuestas sin coste de API externa.

## Benchmarks y rendimiento

Rendimiento medido en AMD Strix Halo (gfx1151) a 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (mediana de 6 sesiones, medido el 2026-12-19):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 291,1 | -2 % |
| Decode tok/s, contexto 2k | 280,1 | -4 % |
| Decode tok/s, contexto 32k | 111,5 | -34 % |
| Prefill tok/s, documento 1k | 17784,0 | +19 % |
| Prefill tok/s, documento 2k | 17928,3 | +18 % |
| Prefill tok/s, documento 8k | 15647,8 | +25 % |
| Prefill tok/s, documento 16k | 12402,2 | +44 % |
| Prefill tok/s, documento 32k | 7969,6 | +43 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento para Radeon gfx1201 (RX 9070 XT, RX 9070) aparecen truncados en la model card y no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de 0,5B ocupa del orden de cientos de MB; el preset `chat-16gb` fija un presupuesto de memoria de 15.000.000.000 bytes (~15 GB) con slabs de 4 MiB para estado y 64 MiB para pesos.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). No se mencionan GPUs NVIDIA ni otras AMD.
- GPU de consumo: si, el modelo cabe en cualquier GPU moderna; el paquete esta restringido a las arquitecturas AMD indicadas por el runtime Loom.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de loom-port porque la version publicada hrx-loom 0.3.0 y Lemonade aun no sirven estos programas), `loom-fetch` para descargar el preset, y Lemonade como cliente (`lemonade pull loom-draft/bartowski-Qwen2.5-0.5B-Instruct-loom`).
- Latencia y throughput: decode de 291,1 tok/s en prompt corto y 111,5 tok/s a 32k de contexto; prefill de 17784 tok/s en 1k y 7969,6 tok/s en 32k, medidos en Strix Halo a 85 W con espera activa (`completion_spin_ns=4294967295`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-loom (este) | 0,5B | hasta 32k medidos | MIT | GGUF empaquetado en `.loom`, solo AMD Strix Halo y gfx1201 | Runtime Loom; prefill +18 % a +44 % vs llama.cpp ROCm, decode -34 % a 32k |
| Qwen2.5-0.5B-Instruct (GGUF de bartowski) | 0,5B | el del modelo base | MIT | GGUF generico, multiplataforma | Mismo checkpoint; ejecutable con llama.cpp, Ollama, etc. |
| Qwen2.5-1.5B-Instruct | 1,5B | el del modelo base | MIT | GGUF y safetensors | Mayor calidad a cambio de mas memoria y menor velocidad |
| Llama 3.2 1B Instruct | 1B | el del modelo base | licencia Llama | GGUF y safetensors | Alternativa de tamano similar; licencia mas restrictiva |

## Limitaciones y advertencias

- Es un runtime en borrador: los programas provienen de loom-port `85a695125d` con backports; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Compatibilidad de hardware muy restringida: solo Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB; no hay soporte documentado para NVIDIA u otras GPUs.
- El modelo base de 0,5B tiene capacidad limitada de razonamiento, conocimiento factual y seguimiento de instrucciones complejas; el riesgo de alucinacion es alto en preguntas abiertas.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales en BF16/FP16.
- Idiomas soportados no documentados en la informacion disponible; el comportamiento multilingue no esta verificado.
- El decode cae un 34 % frente a llama.cpp ROCm a 32k de contexto, por lo que en contextos largos el rendimiento de generacion es peor que la alternativa.
- La licencia MIT del paquete cubre el empaquetado; el modelo base Qwen2.5-0.5B-Instruct tambien es MIT, pero conviene verificar los terminos de Qwen para usos comerciales.
- Las mediciones se hicieron en runners de AMD DevLab con diferencias entre sesiones y sin barrido de ajuste en ninguno de los dos motores; la reproducibilidad exacta no esta garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-0.5B-Instruct-loom
- Modelo base (GGUF de bartowski): https://huggingface.co/bartowski/Qwen2.5-0.5B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (GitHub Actions): https://github.com/loom-fun/loom-port/actions/runs/50534101064
