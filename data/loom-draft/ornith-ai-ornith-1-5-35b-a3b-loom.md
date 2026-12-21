# loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom

## Resumen

Ornith-1.5-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, publicado por el usuario ornith-ai en Hugging Face. El paquete reseñado aqui, loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom, no es el modelo original, sino una conversion del checkpoint GGUF Q4_K_M (Ornith-1.5-35B-Q4_K_M.gguf) a un paquete ejecutable `.loom` para el runtime AMD Loom, orientado a aceleradores integrados Strix Halo de AMD.

La relevancia de este repositorio es de infraestructura mas que de modelado: demuestra que un GGUF sin modificar puede portarse al runtime Loom mediante la herramienta loom-port, sin bucle de LLM en la generacion, y ejecutarse con mejoras medidas de entre el 5 % y el 19 % en throughput frente a llama.cpp ROCm en el mismo hardware. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de contexto de 40.960 tokens por peticion y una concurrencia de una sola peticion simultanea.

Se trata de un borrador de runtime: los programas generados dependen de una revision concreta de loom-port y hrx-system que no esta incluida en hrx-loom 0.3.0 ni en Lemonade, por lo que su despliegue requiere compilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); arquitectura interna del transformer no disponible |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 0,1 GB |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B-GGUF |
| Concurrencia | 1 peticion simultanea |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture of Experts con 35B parametros totales y 3B activos, lo que en la practica implica que cada token activa una fraccion pequena de la red y reduce el coste computacional por token frente a un modelo denso del mismo tamano. No se dispone de informacion sobre el numero de expertos, el numero de capas, la dimension de atencion, el mecanismo de enrutamiento ni la funcion de perdida empleada en el entrenamiento.

Tampoco hay datos publicados en la informacion disponible sobre el corpus de entrenamiento (numero de tokens, composicion del dataset), ni sobre si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. El paquete Loom no introduce cambios en los pesos: es una recompilacion del GGUF Q4_K_M original a programas ejecutables para el runtime de AMD. La innovacion tecnica destacable esta en el runtime, no en el modelo: Loom genera kernels especificos para el dispositivo y ofrece un modo de espera activa (`completion_spin_ns=4294967295`) y asignacion fija de memoria (`--pool_backing=fixed`) para reducir latencia en Strix Halo. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Capacidad de razonamiento y modo thinking: no determinada en la informacion disponible.
- Tool calling / function calling: no determinado.
- Uso como agente y razonamiento multi-paso: no determinado.
- Capacidades multilingues: no disponible.
- Entrada de imagen: **no soportada en Loom**, aunque el modelo original si la soporta segun la model card.
- Entrada y salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).
- Ventana de contexto de 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida.
- Concurrencia limitada a una peticion simultanea.

## Casos de uso

- Servicio de chat local en Strix Halo: el paquete expone un endpoint `/v1/chat/completions` que se puede consumir con un `curl` o cualquier cliente compatible con OpenAI, lo que permite desplegar un asistente conversacional en un equipo con GPU integrada AMD sin depender de la nube. El limite de 40.960 tokens de contexto cubre conversaciones largas y documentos extensos.
- Procesamiento de documentos largos en local: con 32k tokens de contexto medidos en prefill a 1.193,8 tok/s, el modelo es adecuado para tareas de resumen, extraccion o preguntas sobre documentos de hasta decenas de miles de tokens en un solo equipo.
- Benchmarking de runtimes de inferencia: el repositorio incluye una metodologia reproducible contra llama.cpp ROCm b1412 en runners DevLab Dispatch, util para evaluar el rendimiento de Loom frente a llama.cpp en el mismo hardware y con el mismo GGUF.
- Prototipado de agentes: aunque el soporte de tool calling no esta determinado, la API compatible con OpenAI permite integrar el modelo en frameworks de agentes que esperen ese contrato, siempre que se valide empiricamente el comportamiento de llamadas a herramientas.
- Generacion de codigo y matematicas: al ser un MoE de 35B con 3B activos, ofrece un equilibrio entre calidad y coste computacional para tareas de programacion en entornos con recursos limitados; no obstante, no hay benchmarks publicados que confirmen su rendimiento en HumanEval o GSM8K.
- Evaluacion de cuantizacion Q4_K_M: el paquete sirve como referencia para medir el impacto de la cuantizacion Q4_K_M en calidad y velocidad dentro del ecosistema Loom, comparando con el checkpoint GGUF original.
- Investigacion sobre portabilidad de GGUF: el flujo `loom-port` sin LLM en el bucle permite estudiar como se traducen operadores de un GGUF a kernels especificos de dispositivo, un caso de uso relevante para ingenieria de compiladores de ML.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D02), limite de potencia 85 W, Linux, hrx-loom `loom-serve` desde loom-port `85a695125d` (hrx-system `cffb8e5`), frente a llama.cpp ROCm `llamacpp-rocm/b1412` con los mismos prompts y el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 78,0 | +8 % |
| Decode tok/s, contexto 2k | 75,4 | +7 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 1.438,4 | +11 % |
| Prefill tok/s, documento 2k | 1.632,1 | +19 % |
| Prefill tok/s, documento 8k | 1.656,1 | +16 % |
| Prefill tok/s, documento 16k | 1.444,5 | +11 % |
| Prefill tok/s, documento 32k | 1.193,8 | +5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: valores medianos de 3 sesiones (cada sesion, mediana de sus muestras: 4 muestras para decode_2k, una muestra para el resto). Loom se cronometra desde el cliente y llama.cpp desde su servidor. Argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ninguno de los dos motores. Un margen dentro de +-3 % se considera empate. Roofline no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 35B parametros, y el paquete ocupa 0,1 GB en el repositorio (los pesos se descargan aparte con `loom-fetch`).
- GPU objetivo: AMD Strix Halo (acelerador integrado), medido en runners DevLab Dispatch a 85 W.
- Compatibilidad con GPU de consumo: no hay datos para RTX 4090, A100, H100 ni otras GPU; el runtime Loom esta orientado a AMD y usa el backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde loom-port `85a695125d`), Lemonade (`lemonade pull loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom`), y llama.cpp ROCm como referencia. vLLM, Ollama y TGI no estan soportados en la informacion disponible.
- Latencia y throughput: decode de 78,0 tok/s con prompt corto y 75,4 tok/s con contexto de 2k; prefill entre 1.193,8 y 1.656,1 tok/s segun longitud del documento.
- Concurrencia: una sola peticion simultanea; el rendimiento con 4 streams no fue medido.
- Ajustes recomendados: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B (Loom, este paquete) | 35B | 3B | 40.960 | MIT | `.loom` + GGUF Q4_K_M | Runtime AMD Loom, borrador |
| Ornith-1.5-35B-A3B-GGUF (original) | 35B | 3B | no disponible | MIT | GGUF | Checkpoint base sin modificar |
| llama.cpp ROCm b1412 con el mismo GGUF | 35B | 3B | 65.536 (configurado con `-c 65536`) | MIT | GGUF | Referencia de rendimiento; entre 5 % y 19 % mas lento en las metricas medidas |

No se dispone de datos de calidad (benchmarks) para comparar con otros modelos MoE de tamano similar como Mixtral o Qwen-MoE, por lo que la comparativa se limita a variantes del mismo modelo y al motor de inferencia.

## Limitaciones y advertencias

- **Estado de borrador del runtime**: los programas `.loom` provienen de loom-port `85a695125d` y hrx-system `cffb8e5e85`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde el commit indicado con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- **Sin evidencia de correccion**: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay verificacion publicada de que los kernels generados coincidan con las implementaciones de referencia ni con las probabilidades exactas del modelo.
- **Capacidades sin determinar**: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no deben asumirse en produccion sin validacion empirica.
- **Sin vision en Loom**: aunque el modelo original soporta entrada de imagen, el runtime Loom no la soporta.
- **Concurrencia de 1**: el preset limita a una peticion simultanea, lo que descarta cargas de trabajo con multiples usuarios concurrentes sin cambios en la configuracion.
- **Contexto efectivo**: la ventana es de 40.960 tokens por peticion, inferior a los 65.536 usados en la comparativa con llama.cpp.
- **Sin decodificacion especulativa**: no hay MTP head en el GGUF ni drafter publicado, por lo que no se puede acelerar la decodificacion por esa via.
- **Idiomas**: no se especifican los idiomas soportados; no hay garantia de calidad en castellano.
- **Sesgos y alucinacion**: no hay informacion publicada sobre sesgos, datos de entrenamiento ni tasas de alucinacion; al desconocerse el corpus, no se puede evaluar su comportamiento en dominios sensibles.
- **Licencia MIT**: permite uso comercial, pero al ser un paquete derivado conviene revisar tambien las condiciones del checkpoint base y de las dependencias del runtime.
- **Rendimiento dependiente del hardware**: las cifras se midieron en Strix Halo a 85 W con runners DevLab Dispatch; no son extrapolables a otras GPU ni a otros limites de potencia.
- **Repositorio de 0,1 GB**: el paquete no incluye los pesos completos; es necesario descargarlos con `loom-fetch`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50623500687): https://github.com/loom-fun/loom-port/actions/runs/50623500687
