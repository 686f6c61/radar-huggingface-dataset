# loom-fun/unsloth-Llama-3.2-3B-Instruct-loom

## Resumen

`loom-fun/unsloth-Llama-3.2-3B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Llama-3.2-3B-Instruct-Q4_K_M.gguf` de Unsloth, derivado a su vez del modelo Llama 3.2 3B Instruct de Meta. No se trata de un modelo nuevo ni de un fine-tuning: el autor, loom-fun, no altera los pesos, sino que genera un artefacto optimizado para ejecutar ese GGUF sobre GPUs AMD concretas mediante el runtime `loom-serve` del ecosistema Loom (repositorio `ROCm/hrx-system`).

El interes del paquete es de infraestructura, no de modelado. Loom proporciona un servidor compatible con la API de chat completions de OpenAI (`/v1/chat/completions`) y publica mediciones comparativas frente a llama.cpp en dos aceleradores AMD: el SoC Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU Radeon AI PRO R9700 (gfx1201, 32 GB). En Strix Halo, el autor reporta 96,4 tok/s de decodificación en prompt corto (+7 % frente al mejor llama.cpp) y 3863,8 tok/s de prefill con documento de 1k tokens (+47 %).

El modelo subyacente es un transformer denso de 3,21 mil millones de parametros con ventana de contexto de 128k tokens, cuantizado en Q4_K_M y distribuido con licencia MIT. El paquete esta pensado para desarrolladores que despliegan inferencia local en hardware AMD y quieren una alternativa medida a llama.cpp, no para quienes buscan capacidades nuevas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, decoder-only), empaquetado como programa Loom sobre GGUF |
| Parametros totales | 3,21 mil millones (modelo base Llama 3.2 3B Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 000 tokens (modelo base); el preset medido usa 65 536 tokens en llama.cpp ROCm y 36 864/147 456 en Vulkan |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado); otras cuantizaciones del base no incluidas en este paquete |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Llama 3.2 declara 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado en artefactos `.loom` + `model.json` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | `hrx-loom[hf]==0.3.0` (`loom-serve`), integrable con Lemonade |
| API expuesta | Endpoint compatible con OpenAI chat completions en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B Instruct, un transformer decoder-only denso de Meta con 3,21 mil millones de parametros, atención por grupos (GQA) y ventana de contexto de 128k tokens. Fue entrenado por Meta con datos públicos y ajustado con preferencias humanas (RLHF/DPO) para seguir instrucciones y conversar; el paquete Loom no modifica ni reentrena esos pesos, solo los empaqueta.

La innovacion tecnica de este artefacto esta en el runtime, no en el modelo. Loom compila el grafo de inferencia para el backend AMD objetivo, precarga un pool de memoria fijo (`--pool_backing=fixed`) y permite espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que es la configuracion usada en las mediciones. El autor documenta que no se aplica decodificacion especulativa porque el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto. Las cifras de rendimiento se obtuvieron sin barrido de ajuste en ninguno de los dos motores, con el preset por defecto de Loom y los valores por defecto de llama.cpp mas los argumentos de servidor indicados.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct.
- Razonamiento basico y respuesta a instrucciones; sin modo de pensamiento explicito.
- Generacion de codigo y matematicas a nivel de modelo de 3B (capacidad limitada frente a modelos mayores).
- Soporte de tool calling / function calling heredado del modelo base Llama 3.2 Instruct.
- Capacidades multilingues segun el modelo base (8 idiomas oficiales), no verificadas en este paquete.
- Servicio via API compatible con OpenAI (`/v1/chat/completions`), lo que permite integrarlo con clientes existentes.
- Multiplexacion de peticiones: el autor mide 4 streams concurrentes con 343,8 tok/s agregados en Strix Halo.
- No incluye vision, audio ni decodificacion especulativa.

## Casos de uso

- Despliegue local en hardware AMD: usar `loom-serve` sobre Strix Halo o R9700 para servir el modelo en una estacion de trabajo sin depender de CUDA; el paquete ya incluye los comandos exactos por GPU.
- Asistente de chat interno: el endpoint compatible con OpenAI permite conectar interfaces tipo ChatGPT o clientes propios sin adaptadores, con contexto suficiente para conversaciones largas.
- Procesamiento de documentos medianos: el prefill de 3863,8 tok/s a 1k tokens y 1797,1 tok/s a 32k tokens en Strix Halo hace viable resumir o extraer informacion de documentos de decenas de miles de tokens.
- Generacion de codigo asistida en editor: el modelo base soporta instrucciones y tool calling; con 3B y Q4_K_M la latencia es baja y el coste de memoria reducido, adecuado para autocompletado o explicaciones de fragmentos.
- Benchmarking de runtimes AMD: usar el paquete como referencia reproducible para comparar Loom frente a llama.cpp ROCm/Vulkan con el mismo GGUF y los mismos prompts.
- Prototipado de agentes simples: pese a las limitaciones de un 3B, permite validar bucles de tool calling y multi-step reasoning antes de migrar a modelos mayores.
- Educacion e investigacion: ejecutar un Llama 3.2 Instruct cuantizado en un solo equipo AMD para experimentos de prompting y evaluacion.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Strix Halo (gfx1151), mediana de 3 sesiones (4 streams: mediana de 2), Loom frente al mejor llama.cpp:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 96,4 | +7 % | 90 % |
| Decode tok/s, contexto 2k | 83,8 | +6 % | 87 % |
| Decode tok/s, contexto 32k | 37,6 | +7 % | 99 % |
| Prefill tok/s, documento 1k | 3863,8 | +47 % | 38 % |
| Prefill tok/s, documento 2k | 3884,4 | +51 % | 39 % |
| Prefill tok/s, documento 8k | 3321,1 | +59 % | 39 % |
| Prefill tok/s, documento 16k | 2384,8 | +50 % | 34 % |
| Prefill tok/s, documento 32k | 1797,1 | +67 % | 34 % |
| 4 streams, decode agregado tok/s | 343,8 | +25 % | 91 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

El roofline se calcula para este GGUF en Strix Halo a 216 GB/s y 59 TFLOP/s. Las mediciones de llama.cpp son del 13-11-2026 (run 43392598780) y las de Loom del 01-12-2026 (run 46554514909); no se remedio llama.cpp para este paquete. La seccion de benchmarks para Radeon AI PRO R9700 aparece truncada en la informacion disponible, por lo que no se reproducen sus cifras. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un GGUF Q4_K_M de 3B ocupa aproximadamente 2 GB de pesos; el pool de memoria de Loom se reserva por adelantado segun el preset, por lo que el consumo real depende del contexto configurado.
- GPU validadas por el autor: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- Hardware no validado: no hay datos para GPUs NVIDIA, otras Radeon o CPUs sin GPU; el paquete esta orientado a los dos aceleradores AMD citados.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el paquete y `loom-serve` para servir; tambien via Lemonade con `lemonade pull loom-fun/unsloth-Llama-3.2-3B-Instruct-loom`.
- Throughput medido: 96,4 tok/s de decode en prompt corto y 343,8 tok/s agregados con 4 streams en Strix Halo; latencia de prefill de 3863,8 tok/s a 1k tokens.
- Opciones alternativas de despliegue (llama.cpp, vLLM, Ollama, TGI) no estan cubiertas por este paquete, aunque el GGUF base puede usarse con llama.cpp segun los propios datos comparativos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| loom-fun/unsloth-Llama-3.2-3B-Instruct-loom | 3,21B | 128k (preset 64k) | MIT | `.loom` + GGUF Q4_K_M, `loom-serve` | Optimizado para AMD Strix Halo y R9700; +6-7 % decode y +47-67 % prefill frente a llama.cpp |
| Llama-3.2-3B-Instruct (Meta) | 3,21B | 128k | Llama 3.2 Community License | safetensors, GGUF | Modelo original; licencia con restricciones de uso comercial y de usuarios mensuales |
| unsloth/Llama-3.2-3B-Instruct-GGUF | 3,21B | 128k | MIT (según el paquete) | GGUF | Checkpoint base empaquetado, sin optimizacion de runtime |
| Qwen2.5-3B-Instruct | 3,09B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con contexto menor; no evaluada en esta informacion |

No se dispone de comparativas de calidad (benchmarks academicos) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no modifica el modelo: hereda todos los sesgos y limitaciones de Llama 3.2 3B Instruct, incluido el riesgo de alucinacion propio de un modelo de 3B.
- Solo esta validado en dos aceleradores AMD concretos; en otro hardware el rendimiento y la compatibilidad no estan garantizados.
- Las cifras de rendimiento provienen de un unico entorno (DevLab Dispatch) con sesiones distintas para Loom y llama.cpp; el propio autor advierte que los runners difieren entre sesiones y que no se re-midio llama.cpp para este paquete.
- La licencia del paquete es MIT, pero el modelo base Llama 3.2 esta sujeto a la Llama 3.2 Community License de Meta, que impone restricciones de uso comercial y de escala de usuarios; conviene verificar la compatibilidad antes de un despliegue en produccion.
- No hay decodificacion especulativa disponible para este modelo exacto.
- La seccion de benchmarks para R9700 esta incompleta en la informacion disponible.
- El modelo tiene 3B parametros: no es adecuado para tareas de razonamiento complejo, matemáticas avanzadas o generacion de codigo de alta exigencia sin supervision.
- El endpoint expuesto no documenta autenticacion ni limites de concurrencia mas alla de los 4 streams medidos.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/unsloth-Llama-3.2-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-GGUF
- Runtime Loom: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion Loom: https://github.com/loom-fun/loom-skills/actions/runs/46554514909
- Run de medicion llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43392598780/job/131775918588
