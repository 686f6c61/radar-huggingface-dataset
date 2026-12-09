# loom-fun/ggml-org-Qwen3-14B-loom

## Resumen

Qwen3-14B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3-14B-Q4_K_M.gguf` del repositorio `ggml-org/Qwen3-14B-GGUF`. Lo publica el colectivo loom-fun dentro del ecosistema Loom, un stack de inferencia orientado a GPUs AMD (ROCm) que incluye el runtime `loom-serve` y la herramienta de distribucion `loom-fetch`. No es un modelo nuevo ni un fine-tune: los pesos son los de Qwen3-14B en cuantizacion Q4_K_M, con licencia MIT.

El objetivo del paquete es ofrecer un preset listo para ejecutar Qwen3-14B sobre hardware AMD de gama consumer y profesional: el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB). La model card documenta comparativas de rendimiento frente a llama.cpp (ROCm y Vulkan) sobre el mismo GGUF, con mejoras notables en prefill (hasta +81 % en documentos de 32k) y paridad o ligera ventaja en decode.

Su relevancia es practica: demuestra que un modelo denso de 14B en Q4_K_M puede servirse a ~25 tok/s de decode en un APU con memoria unificada y a velocidades de prefill superiores a 1.000 tok/s en documentos de 2k tokens, sin reentrenamiento ni conversion de pesos. Para desarrolladores que trabajan con ROCm y quieren una ruta de despliegue reproducible, el paquete elimina la friccion de configurar llama.cpp manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B, segun el modelo base) |
| Parametros totales | 14 mil millones (14B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens medidos en la comparativa; el modelo base Qwen3-14B soporta hasta 32.768 nativos (ampliable, no confirmado en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como preset Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: reutiliza el checkpoint `Qwen3-14B-Q4_K_M.gguf` de `ggml-org/Qwen3-14B-GGUF`, que es la version cuantizada a 4 bits (Q4_K_M) del modelo Qwen3-14B de Alibaba. Qwen3-14B es un transformer denso de 14 mil millones de parametros con atencion por cabezas de consulta agrupadas (GQA) y modo de razonamiento opcional activable mediante plantilla de chat. La model card de este paquete no detalla la composicion del dataset de entrenamiento ni si hubo RLHF o DPO; esa informacion corresponderia a la model card original de Qwen3-14B, no incluida aqui.

La innovacion tecnica del paquete es el runtime Loom: `loom-serve` con backend AMDGPU (ROCm), con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye presets especificos por dispositivo (Strix Halo y R9700) y se distribuye via `loom-fetch` o mediante Lemonade (`lemonade pull`). La comparativa de la model card indica que no hay cabecera MTP (multi-token prediction) en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en el formato OpenAI Chat Completions (`/v1/chat/completions`).
- Razonamiento opcional con etiquetas think, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Capacidades heredadas de Qwen3-14B: codigo, matematicas, razonamiento logico y respuesta a instrucciones (segun el modelo base; no verificadas de forma independiente en esta ficha).
- Servicio HTTP compatible con la API de OpenAI, lo que facilita la integracion con clientes existentes.
- Soporte de multiples flujos concurrentes: la model card reporta 4 streams con 95,4 tok/s agregados en Strix Halo.
- Procesamiento de prompts largos: prefill medido con documentos de hasta 32k tokens.
- Tool calling y function calling: no confirmado en la informacion proporcionada para este paquete concreto (depende del modelo base y de la plantilla de chat).
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un APU Strix Halo: el paquete permite servir Qwen3-14B en Q4_K_M con ~25 tok/s de decode y contexto de hasta 32k tokens, adecuado para un asistente personal que corre en el propio equipo sin GPU dedicada.
- Procesamiento de documentos largos en local: el prefill de 1.035 tok/s en documentos de 2k y 600 tok/s en 32k hace viable resumir o extraer informacion de contratos, informes o articulos extensos en un solo paso.
- Generacion de codigo asistida en estaciones de trabajo AMD: con 14B de parametros y contexto de 32k, el modelo puede completar funciones, explicar repositorios y generar tests; la API compatible con OpenAI permite integrarlo en editores y plugins.
- Backend de chatbot para equipos pequenos: los 4 streams agregados a 95,4 tok/s permiten atender varias sesiones concurrentes en un unico nodo R9700 o Strix Halo sin cluster.
- Prototipado de agentes multi-paso: el modo de razonamiento opcional (etiquetas think) y la ventana de 32k permiten encadenar pasos de planificacion y ejecucion en local antes de escalar a produccion.
- Evaluacion comparativa de runtimes en ROCm: el paquete incluye benchmarks reproducibles frente a llama.cpp, util para equipos que necesitan decidir entre motores de inferencia sobre hardware AMD.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y del checkpoint facilita su uso comercial sin restricciones adicionales.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom frente al mejor llama.cpp (ROCm b1374 o Vulkan b12211):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 25,3 | +3 % | 100 % |
| Decode tok/s, contexto 2k | 23,6 | +2 % | 97 % |
| Decode tok/s, contexto 32k | 15,2 | -1 % | 97 % |
| Prefill tok/s, documento 1k | 999,4 | +45 % | 45 % |
| Prefill tok/s, documento 2k | 1.035,5 | +50 % | 48 % |
| Prefill tok/s, documento 8k | 902,3 | +55 % | 45 % |
| Prefill tok/s, documento 16k | 737,8 | +58 % | 41 % |
| Prefill tok/s, documento 32k | 600,2 | +81 % | 40 % |
| 4 streams, decode agregado tok/s | 95,4 | +16 % | 99 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

La model card incluye una segunda tabla para Radeon AI PRO R9700 (gfx1201, 32 GB) que queda truncada en la informacion disponible; no se reproducen sus valores. El roofline se estima con 216 GB/s de ancho de banda efectivo y 59 TFLOP/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un modelo de 14B ocupa aproximadamente 8-9 GB en disco y en memoria; el paquete esta pensado para GPUs con al menos 16 GB, y se ha validado en R9700 de 32 GB y en Strix Halo con memoria unificada.
- GPUs validadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documenta soporte para NVIDIA ni para otras GPUs AMD en esta ficha.
- GPU consumer: si, en el sentido de que Strix Halo es un APU de consumo; en GPUs dedicadas de consumo AMD no hay validacion documentada.
- Opciones de despliegue: `loom-serve` (runtime propio, via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descarga, Lemonade (`lemonade pull loom-fun/ggml-org-Qwen3-14B-loom`). Tambien es posible usar el GGUF subyacente con llama.cpp, aunque el paquete no lo configura.
- Latencia y throughput: decode de 25,3 tok/s (prompt corto) y 15,2 tok/s a 32k de contexto en Strix Halo; prefill de 600-1.035 tok/s segun longitud; 95,4 tok/s agregados con 4 streams. En R9700 los valores no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3-14B-loom (este paquete) | 14B | 32k medido | MIT | GGUF Q4_K_M + runtime Loom | Optimizado para AMD ROCm (Strix Halo, R9700) |
| Qwen3-14B (original, Alibaba) | 14B | 32k nativo | Apache 2.0 (segun el modelo base) | Safetensors, GGUF, multiples runtimes | Referencia de calidad; sin preset AMD especifico |
| ggml-org/Qwen3-14B-GGUF | 14B | 32k | MIT (segun el repo base) | GGUF para llama.cpp | Mismo checkpoint; sin optimizaciones Loom |
| Llama 3.1 8B | 8B | 128k | Llama 3.1 Community License | Safetensors, GGUF | Menor tamano, contexto mayor, licencia mas restrictiva |

La comparativa se limita a alternativas del mismo tamano o tarea; no se dispone de datos de benchmarks de calidad para comparar rendimiento cognitivo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: cualquier limitacion de Qwen3-14B (sesgos, alucinaciones, conocimiento con fecha de corte) se hereda sin cambios.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo en BF16; no se documenta la degradacion concreta en benchmarks de calidad.
- La decodificacion especulativa no esta disponible (sin cabecera MTP ni drafter publicado), lo que limita el throughput maximo de decode.
- El soporte esta restringido a hardware AMD concreto (gfx1151 y gfx1201); no hay validacion en NVIDIA, otras GPUs AMD ni CPU.
- La model card no detalla los idiomas soportados ni confirma tool calling para este paquete; conviene verificar ambas capacidades antes de usarlo en produccion.
- El rendimiento reportado se midio en runners de AMD DevLab con fechas distintas para Loom y llama.cpp (2026-12-01 y 2026-11-13), por lo que las comparaciones entre sesiones tienen ruido de +-3 %.
- El paquete tiene 53 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- La licencia MIT es permisiva y permite uso comercial, pero el usuario debe verificar la licencia del modelo base Qwen3-14B si redistribuye los pesos.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/ggml-org-Qwen3-14B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-14B-GGUF
- Repositorio del runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmarks Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46569162703
- Run de benchmarks llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43392598780/job/131775918465
