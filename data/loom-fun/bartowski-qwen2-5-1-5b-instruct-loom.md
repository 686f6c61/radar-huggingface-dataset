# loom-fun/bartowski-Qwen2.5-1.5B-Instruct-loom

## Resumen

`loom-fun/bartowski-Qwen2.5-1.5B-Instruct-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) para el checkpoint GGUF `Qwen2.5-1.5B-Instruct-Q4_K_M.gguf` publicado por bartowski, que a su vez es una cuantizacion del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen. El autor del paquete es `loom-fun`, que lo genera con su flujo de trabajo `loom-skills` para servir el modelo en GPUs AMD concretas: la APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la tarjeta AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo en si es un transformer decoder-only de 1.500 millones de parametros (aproximadamente 1,54B segun la familia Qwen2.5) con una ventana de contexto de 32.768 tokens en su configuracion nativa, afinado para instrucciones. El paquete no modifica los pesos: empaqueta el GGUF Q4_K_M y anade presets de ejecucion optimizados para el runtime Loom (`loom-serve`), de modo que el interes practico esta en el rendimiento en hardware AMD mas que en una mejora del modelo.

La relevancia actual es doble: por un lado, demuestra el rendimiento de Loom frente a llama.cpp en Strix Halo (hasta +38 % en prefill y +35 % en decodificacion agregada con 4 streams), y por otro ofrece una via sencilla de ejecutar un modelo pequeno y con licencia MIT en GPUs AMD integradas o de estacion de trabajo. La licencia del paquete es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), pesos cuantizados GGUF Q4_K_M |
| Parametros totales | 1,5B (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion nativa del modelo base; los presets de Loom usan hasta 32k en las pruebas) |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete) |
| Idiomas soportados | no disponible en la model card del paquete (el modelo base Qwen2.5-Instruct soporta multiples idiomas, entre ellos ingles y chino) |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`); no se distribuyen safetensors |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | `hrx-loom` 0.3.0 (`loom-serve`), instalable con `pipx install "hrx-loom[hf]==0.3.0"` |
| API | Servidor compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions` |
| Descargas en Hugging Face | 53 (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only denso de 1,5B parametros, con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y sesgo QKV, entrenado por Alibaba Qwen sobre un corpus multilingue de varios billones de tokens y posteriormente alineado con instrucciones (SFT y preferencias). La model card de este paquete no documenta el proceso de entrenamiento del modelo base ni el numero exacto de tokens; esa informacion corresponde a la ficha original de Qwen2.5, no a este repositorio.

El paquete Loom no reentrena ni modifica los pesos: parte del GGUF Q4_K_M de bartowski y lo envuelve en programas `.loom` con presets de ejecucion especificos por GPU. La innovacion tecnica esta en el runtime: `loom-serve` ofrece un servidor compatible con OpenAI, usa un pool de memoria fijo (`--pool_backing=fixed`) para evitar crecimiento elastico, y permite espera activa de las finalizaciones de GPU (`completion_spin_ns=4294967295`) para reducir latencia. En las pruebas de la model card no se emplea decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto), y la comparacion con llama.cpp se hace sin ajuste fino de parametros en ninguno de los dos motores.

## Capacidades

- Generacion de texto conversacional multi-turno, con formato de chat (roles user/assistant/system) segun el template de Qwen2.5-Instruct.
- Razonamiento basico y respuesta a instrucciones; el modelo esta afinado con SFT y preferencias.
- Generacion de codigo y matematicas a nivel de modelo pequeno (1,5B), adecuado para tareas sencillas mas que para razonamiento complejo.
- Capacidades multilingues heredadas del modelo base Qwen2.5 (no documentadas en la model card del paquete).
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`), lo que permite integrarlo con clientes y SDK existentes.
- Soporte de multiples streams concurrentes: la model card reporta pruebas con 4 peticiones paralelas.
- No se documentan en el paquete capacidades de vision, audio, tool calling nativo ni modo thinking; no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un portatil o mini-PC con Ryzen AI Max+ 395: el paquete permite servir el modelo en la propia APU con `loom-serve` y consumirlo desde una interfaz compatible con OpenAI, sin depender de la nube.
- Prototipado rapido de aplicaciones de chat: al exponer `/v1/chat/completions`, se puede conectar cualquier cliente OpenAI (LangChain, LlamaIndex, SDK oficial) y validar flujos conversacionales con un modelo de 1,5B antes de escalar a modelos mayores.
- Procesamiento por lotes de documentos cortos en una estacion de trabajo con Radeon AI PRO R9700: el rendimiento de prefill medido (hasta 7.556 tok/s en 1k en Strix Halo) permite procesar prompts de varios miles de tokens con latencia baja.
- Clasificacion y extraccion de informacion estructurada: tareas de resumen, etiquetado o extraccion de entidades sobre textos de hasta 32k tokens, ejecutadas en local con coste marginal cero.
- Evaluacion de infraestructura AMD: el paquete sirve como referencia reproducible para medir el rendimiento de Loom frente a llama.cpp ROCm y Vulkan en Strix Halo y R9700, con metodologia y hashes de medicion publicados.
- Servicio multi-usuario ligero: con 4 streams agregados a 595 tok/s en Strix Halo, puede atender a varios usuarios concurrentes en un entorno de oficina o laboratorio con un modelo pequeno.
- Generacion de codigo asistida en entornos con GPU AMD: para autocompletado o explicacion de fragmentos en un IDE, con la ventaja de ejecucion local y licencia MIT.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento (throughput) de Loom frente a llama.cpp, no benchmarks de calidad (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de calidad en la informacion disponible.

Rendimiento en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), GGUF Q4_K_M:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 167,8 | -1 % | 76 % |
| Decode tok/s, contexto 2k | 148,4 | -4 % | 71 % |
| Decode tok/s, contexto 32k | 85,0 | -6 % | 75 % |
| Prefill tok/s, documento 1k | 7.556,6 | +38 % | 35 % |
| Prefill tok/s, documento 2k | 7.133,9 | +29 % | 34 % |
| Prefill tok/s, documento 8k | 6.178,9 | +34 % | 35 % |
| Prefill tok/s, documento 16k | 4.870,2 | +34 % | 33 % |
| Prefill tok/s, documento 32k | 3.309,7 | +28 % | 30 % |
| 4 streams, decode agregado tok/s | 595,0 | +35 % | 72 % |

Metodologia: Loom comparado con llama.cpp ROCm `llamacpp-rocm/b1374` y llama.cpp Vulkan `llamacpp-vulkan/b12211`, mismo GGUF, mismos prompts, mediana de 6 sesiones (4 en el caso de 4 streams). Las mediciones de Loom son del 2026-12-01 y las de llama.cpp del 2026-11-13, en runners AMD DevLab Dispatch del mismo tipo pero jobs distintos. El roofline se calcula para Strix Halo a 216 GB/s y 59 TFLOP/s. La model card no incluye la tabla completa de Radeon AI PRO R9700 (gfx1201) en el fragmento disponible; los datos de esa GPU no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un modelo de 1,5B ocupa aproximadamente 1,0-1,1 GB en disco y en memoria; el pool de Loom se reserva por adelantado con `--pool_backing=fixed`, por lo que la huella es fija y predecible.
- GPU soportadas oficialmente por el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se documentan otras GPU en la model card.
- GPU de consumo: al ser un modelo de 1,5B en Q4_K_M, cabria en cualquier GPU consumer con 2 GB o mas de VRAM (RTX 3060, RTX 4060, RX 7600, etc.), pero el paquete Loom solo trae presets para las GPU AMD indicadas; para otras GPU habria que usar llama.cpp u otro runtime con el GGUF original.
- Opciones de despliegue: `loom-serve` (runtime Loom, `hrx-loom[hf]==0.3.0`), Lemonade (`lemonade pull loom-fun/bartowski-Qwen2.5-1.5B-Instruct-loom`) y, como alternativa, llama.cpp con el GGUF de bartowski. No se documenta soporte de vLLM, TGI ni Ollama en este paquete.
- Latencia y throughput: en Strix Halo, 167,8 tok/s de decode con prompt corto y 7.556,6 tok/s de prefill con 1k tokens; con 4 streams concurrentes, 595 tok/s agregados. En R9700 no se dispone de cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (este paquete, Loom) | 1,5B | 32k | MIT | GGUF Q4_K_M + Loom | Optimizado para Strix Halo y R9700; API OpenAI; sin benchmarks de calidad en la ficha |
| Qwen2.5-1.5B-Instruct (bartowski GGUF) | 1,5B | 32k | MIT (modelo base) | GGUF, multiples cuantizaciones | Mismo modelo sin empaquetar; compatible con llama.cpp, Ollama y otros runtimes |
| Llama 3.2 1B Instruct | 1,2B | 128k | Llama 3.2 Community License | safetensors, GGUF | Contexto mayor y ecosistema amplio; licencia con restricciones para uso comercial a gran escala |
| Gemma 2 2B Instruct | 2,6B | 8k | Gemma Terms of Use | safetensors, GGUF | Algo mas grande, contexto menor; requiere aceptar terminos de uso |

La comparacion de rendimiento de calidad entre estos modelos no esta disponible en la informacion proporcionada; solo se dispone de cifras de throughput de Loom frente a llama.cpp para este modelo concreto.

## Limitaciones y advertencias

- Modelo pequeno (1,5B): propenso a errores en razonamiento complejo, matematicas avanzadas y generacion de codigo de larga extension; no es adecuado como sustituto de modelos de 7B o superiores en tareas exigentes.
- Riesgo de alucinacion inherente a los modelos de lenguaje; mayor en un modelo de este tamano y sin mecanismos de verificacion externos.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales en BF16/FP16; el impacto exacto en calidad no se documenta en la model card.
- El paquete solo incluye presets para Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); en otras GPU AMD o NVIDIA no se garantiza el funcionamiento con `loom-serve`.
- La model card no documenta los idiomas soportados del modelo empaquetado; el soporte multilingue se hereda del modelo base pero no esta verificado en esta ficha.
- No se documentan capacidades de tool calling, agentes o modo thinking en este paquete; no asumirlas en produccion sin verificar.
- La licencia MIT aplica al paquete y al modelo base Qwen2.5-1.5B-Instruct; conviene revisar los terminos de Qwen para usos comerciales especificos, aunque la ficha declara MIT.
- Las cifras de rendimiento provienen de mediciones en runners de laboratorio con metodologia concreta (espera activa, pool fijo); el rendimiento en produccion puede diferir.
- El paquete tiene muy pocas descargas (53) y ningun "like" en el momento de la consulta; no hay evidencia de uso extendido en produccion.
- Los resultados de busqueda web proporcionados corresponden a la herramienta de grabacion de video Loom, no al runtime AMD Loom; no se han usado como fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/bartowski-Qwen2.5-1.5B-Instruct-loom
- Modelo base GGUF (bartowski): https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de inferencia): https://lemonade-server.ai/docs/guide/install/
- Run de medicion de Loom (DevLab Dispatch 46556620690): https://github.com/loom-fun/loom-skills/actions/runs/46556620690
- Run de medicion de llama.cpp (DevLab Dispatch 43392598780): https://github.com/loom-fun/loom-skills/actions/runs/43392598780/job/131775918651
