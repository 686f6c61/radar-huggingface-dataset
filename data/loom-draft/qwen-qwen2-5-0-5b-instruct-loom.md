# loom-draft/Qwen-Qwen2.5-0.5B-Instruct-loom

## Resumen

Qwen-Qwen2.5-0.5B-Instruct-loom es un paquete de inferencia en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen2.5-0.5B-Instruct-GGUF` (variante `q4_k_m`). Lo publica el usuario `loom-draft` dentro del ecosistema Loom, un runtime de ejecucion para GPUs AMD basado en ROCm/hrx-system, y se enmarca en el soporte experimental para el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No es un modelo nuevo ni un fine-tune: es un artefacto de despliegue que traduce el GGUF original a programas Loom generados con `loom-port` (sin intervencion de un LLM en el bucle).

El modelo subyacente, Qwen2.5-0.5B-Instruct, es un transformer decoder-only de 0,5 mil millones de parametros desarrollado por Alibaba Qwen, entrenado para seguir instrucciones y con una ventana de contexto de 32.768 tokens. Su interes practico en este paquete es servir como prueba de concepto de Loom sobre hardware AMD integrado: expone una API compatible con `/v1/chat/completions` de OpenAI y permite validar la cadena de generacion de kernels y la fidelidad numerica frente a llama.cpp.

El paquete se publica como runtime en borrador: segun la model card, las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. Ademas, las mediciones de rendimiento y las puertas de correccion para Strix Halo aparecen como "not yet re-measured", por lo que no hay evidencia publicada de rendimiento en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), segun el modelo base |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete distribuye programas Loom y `weights.loom` |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`, `model.json`), derivado de GGUF Q4_K_M |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con `/v1/chat/completions` de OpenAI |
| Runtime | hrx-loom / loom-serve (borrador, commit `c78994a957` de loom-port) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en el modelo: parte del GGUF `qwen2.5-0.5b-instruct-q4_k_m.gguf` del repositorio oficial `Qwen/Qwen2.5-0.5B-Instruct-GGUF` (revision `9217f5d`) y lo compila a programas Loom mediante `loom-port`, un generador que produce kernels y programas ejecutables para ROCm/hrx-system. La model card indica explicitamente que la generacion se hizo "the generator alone, no LLM in the loop", es decir, sin asistencia de un modelo de lenguaje durante la traduccion.

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atencion por ventanas y RoPE, entrenado por Alibaba Qwen con datos multilingues y ajuste por instrucciones. Los detalles concretos de composicion del dataset, numero de tokens de entrenamiento y si hubo RLHF o DPO no aparecen en la informacion proporcionada y se remiten a la documentacion del modelo base. En el plano del runtime, el paquete incluye `llm_config.json` con la configuracion usada para generar los programas, `tokenizer.json` y un fichero `info.json` con mediciones y versiones; las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como no re-medidas para Strix Halo.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y tareas de conocimiento general limitadas por el tamano de 0,5B parametros.
- Generacion de codigo sencillo y respuesta a preguntas factuales, con las limitaciones propias de un modelo de este tamano.
- Soporte de tool calling: marcado como "not determined" en la model card, no confirmado.
- Modo de razonamiento o thinking: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen o audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- API HTTP compatible con OpenAI (`/v1/chat/completions`), con 1 peticion concurrente y hasta 4.096 tokens de salida.
- Muestreo (`temperature`, `top_k`, `seed`, penalizaciones): marcado como "not determined".

## Casos de uso

- Pruebas de integracion de Loom sobre AMD Strix Halo: el paquete sirve para validar que `loom-serve` arranca, carga los programas generados y responde a peticiones OpenAI en un APU Ryzen AI Max+ 395, antes de portar modelos mayores.
- Comparacion de fidelidad numerica frente a llama.cpp: las puertas `golden`, `compare` y `kl` de loom-benchmark estan disenadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF; este paquete es el banco de pruebas mas pequeno para ejecutarlas.
- Chat local de baja latencia en hardware integrado: con 0,5B parametros en Q4_K_M y 32.768 tokens de contexto, es adecuado para asistentes de texto en dispositivos con recursos limitados donde no cabe un modelo mayor.
- Clasificacion y extraccion de informacion en documentos largos: la ventana de 32k tokens permite procesar contratos, informes o articulos completos para resumir o extraer campos, siempre que la precision del modelo de 0,5B sea suficiente para la tarea.
- Prototipado de pipelines de agentes: la API compatible con OpenAI permite conectar el modelo a frameworks de agentes para probar bucles multi-turno, aunque el soporte de tool calling no esta confirmado en la model card.
- Evaluacion de cuantizacion Q4_K_M en un caso controlado: al ser un GGUF estandar con cuantizacion conocida, sirve para medir la degradacion de calidad frente al modelo en f32 en tareas de chat corto.
- Docencia y demostraciones de runtimes alternativos: util para explicar como se compila un GGUF a un formato de ejecucion especifico de GPU (Loom) sin modificar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp para Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion figuran como no re-medidas. Tampoco se aportan datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del modelo base, un GGUF Q4_K_M de 0,5B ocupa del orden de 0,4 GB de pesos, pero el paquete Loom no publica cifras de memoria del runtime.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system y no se documenta soporte para CUDA.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde el commit `c78994a957` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-0.5B-Instruct-loom`), aunque la model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.
- Parametros de ejecucion recomendados en la model card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Qwen2.5-0.5B-Instruct-loom (este) | 0,5B | 32.768 | Loom (desde GGUF Q4_K_M) | MIT | Runtime en borrador para AMD Strix Halo; sin benchmarks publicados |
| Qwen/Qwen2.5-0.5B-Instruct-GGUF | 0,5B | 32.768 | GGUF | MIT (modelo base) | Checkpoint de origen; ejecutable con llama.cpp |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | safetensors | MIT (modelo base) | Pesos originales en precision completa; requiere framework de inferencia estandar |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | GGUF / safetensors | Llama 3.2 Community License | Alternativa de tamano similar con contexto mayor y licencia con restricciones |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: la model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: todas las puertas de loom-benchmark (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, etc.) figuran como no re-medidas para Strix Halo; no hay garantia publicada de paridad con llama.cpp.
- Rendimiento no medido: la model card indica que los resultados frente a llama.cpp "are not yet re-measured".
- Capacidades sin determinar: tool calling y muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con trafico paralelo.
- Tamano del modelo: con 0,5B parametros, la calidad en razonamiento complejo, matematicas y codigo es limitada y el riesgo de alucinacion es alto en preguntas factuales.
- Idiomas soportados no documentados en la ficha; conviene verificar el comportamiento multilingue en el modelo base antes de usarlo en produccion.
- Licencia MIT en este paquete, pero el uso debe respetar tambien las condiciones del modelo base Qwen2.5-0.5B-Instruct.
- Dependencia de hardware: el paquete esta generado para ROCm/hrx-system y el objetivo documentado es AMD Strix Halo; no se documenta funcionamiento en otras GPU.
- El nombre "Loom" puede confundirse con la herramienta de grabacion de pantalla del mismo nombre; los enlaces de la busqueda web no son relevantes para este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-0.5B-Instruct-loom
- Modelo base (GGUF): https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
