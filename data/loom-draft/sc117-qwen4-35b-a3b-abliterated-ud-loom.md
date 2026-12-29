# loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom

## Resumen

SC117-Qwen4-35B-A3B-abliterated-UD-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor loom-draft a partir del checkpoint GGUF sin modificar SC117/Qwen4-35B-A3B-abliterated-UD-GGUF en su variante de cuantizacion UD-Q4_K_XL. El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con 3.000 millones activos (arquitectura MoE, segun la nomenclatura del identificador), sometido a un proceso de abliteration que elimina los mecanismos de rechazo del modelo original. El paquete esta pensado para ejecutarse sobre aceleradores AMD mediante el runtime hrx-loom (Loom) y el stack ROCm/hrx-system, con especial foco en APUs AMD Strix Halo.

Su relevancia actual es doble. Por un lado, ofrece una via de inferencia optimizada para GPUs y APUs AMD fuera del ecosistema CUDA, con un rendimiento de decodificacion medido ligeramente superior a llama.cpp ROCm en contextos largos (hasta +13 % a 32k tokens). Por otro lado, el paquete llega marcado como runtime en borrador: requiere compilar `loom-serve` desde un commit concreto de loom-port y las puertas de correccion (kernel_tests, golden, compare, kl) no muestran evidencias de validacion, por lo que debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (nomenclatura Qwen4-35B-A3B; detalles internos no disponibles) |
| Parametros totales | 35.000 millones (segun identificador) |
| Parametros activos | 3.000 millones (segun identificador, A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unico formato publicado en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas Loom (`.loom`) con `model.json` |
| Modelo base | SC117/Qwen4-35B-A3B-abliterated-UD-GGUF |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun el identificador `Qwen4-35B-A3B`. La variante `abliterated` procede de eliminar o neutralizar las direcciones de activacion responsables del comportamiento de rechazo del modelo original, una tecnica habitual en la comunidad para producir modelos sin filtros de contenido. El paquete objeto de esta ficha no reentrena pesos: solo convierte el GGUF `UD-Q4_K_XL` (dividido en dos ficheros `00001-of-00002` y `00002-of-00002`) a programas Loom mediante la herramienta loom-port, sin bucle de LLM intermedio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento en el modelo base ni en la version abliterada. Tampoco se documentan innovaciones como decodificacion especulativa: el benchmark indica explicitamente que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa figura como no aplicable. El runtime Loom si incorpora un modelo de ejecucion propio sobre ROCm, con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con decodificacion medida a 32k tokens sin degradacion apreciable del throughput (45,4 tok/s frente a 46,9 tok/s en prompt corto).
- Razonamiento, codigo y matematicas: no determinado en la informacion disponible.
- Tool calling / function calling: no determinado (`not determined` en la model card).
- Modo de razonamiento / thinking y control de esfuerzo de razonamiento: no determinados.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si dispone de esa capacidad.
- Entrada o salida de audio: no determinado.
- Capacidades multilingues: no disponibles (idiomas del modelo no declarados).
- Parametros de muestreo: no determinados.

## Casos de uso

- Asistente conversacional local en APUs AMD Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y ofrece la API OpenAI, de modo que puede conectarse a clientes existentes (Chatbox, LibreChat, SDK de OpenAI) sin adaptaciones.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un throughput de prefill medido de unos 248-253 tok/s de forma estable entre 1k y 32k tokens, es adecuado para resumir contratos, informes o codigo de varias decenas de miles de tokens en una sola peticion.
- Analisis de codigo en repositorios medianos: la ventana de 40k tokens permite cargar ficheros completos y conversaciones multi-turno sobre un mismo repositorio; el limite de 4.096 tokens de salida del preset acota las generaciones largas.
- Prototipado de agentes y automatizacion de flujos: el modelo activa solo 3.000 millones de parametros por token, lo que reduce el coste por token en cargas de un solo flujo; conviene validar antes el soporte real de tool calling, marcado como no determinado.
- Evaluacion experimental de runtimes AMD: el paquete sirve como banco de pruebas reproducible en DevLab Dispatch (runners Strix Halo a 85 W) para comparar Loom frente a llama.cpp ROCm con el mismo GGUF.
- Generacion de texto sin restricciones de contenido: al ser una variante abliterated, se usa en entornos de investigacion o red teaming donde se requiere que el modelo no rechace peticiones sensibles; requiere revision legal y etica antes de produccion.
- Chat offline en estaciones de trabajo Linux con GPU AMD: el despliegue se hace con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`, sin dependencia del ecosistema CUDA.

## Benchmarks y rendimiento

Benchmark del paquete Loom frente a la mejor implementacion de llama.cpp ROCm (build `llamacpp-rocm/b1421`) sobre el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W. Valores medianos de 3 sesiones; margen dentro de +-3 % considerado empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 46,9 | +9 % |
| Decodificacion tok/s, contexto 2k | 45,9 | +7 % |
| Decodificacion tok/s, contexto 32k | 45,4 | +13 % |
| Prefill tok/s, documento 1k | 248,8 | -76 % |
| Prefill tok/s, documento 2k | 249,9 | -78 % |
| Prefill tok/s, documento 8k | 247,3 | -79 % |
| Prefill tok/s, documento 16k | 253,0 | -78 % |
| Prefill tok/s, documento 32k | 253,0 | -78 % |
| 4 streams, decodificacion agregada | no registrado | no registrado |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El GGUF es UD-Q4_K_XL de un modelo de 35.000 millones de parametros; a ~4-4,5 bits efectivos por peso se situaria en el entorno de los 18-22 GB de pesos, cifra estimada no confirmada por el autor del paquete.
- GPU objetivo declarada: AMD Strix Halo (APU con memoria unificada), runner DevLab Dispatch X2-LA03-S01-D07 a 85 W.
- Cabe en GPU de consumo: no confirmado; requiere el runtime hrx-loom sobre `amdgpu://`, no hay soporte documentado para GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` de hrx-loom 0.3.0 (con backports del commit `85a695125d` de loom-port, a construir con Bazel) y Lemonade (`lemonade pull loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom`). llama.cpp, vLLM, Ollama o TGI podrian servir el GGUF base SC117/Qwen4-35B-A3B-abliterated-UD-GGUF, pero no el paquete Loom como tal.
- Throughput medido: 45,4-46,9 tok/s de decodificacion y 247-253 tok/s de prefill en Strix Halo a 85 W.
- Latencia: no disponible.
- Concurrencia maxima: 1 peticion simultanea.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion proporcionada. La unica referencia explicita es el propio GGUF base y la implementacion llama.cpp ROCm frente a la que se mide:

| Alternativa | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paquete Loom (este modelo) | 35B totales / 3B activos | 40.960 tokens | Decodificacion +7 % a +13 %; prefill -76 % a -79 % vs llama.cpp ROCm | MIT | Hugging Face (loom-draft) |
| GGUF base SC117/Qwen4-35B-A3B-abliterated-UD-GGUF en llama.cpp ROCm | 35B totales / 3B activos | no disponible | Referencia | MIT (heredada del paquete) | Hugging Face (SC117) |

## Limitaciones y advertencias

- Runtime en borrador: el paquete se genero con loom-port `85a695125d` contra ROCm/hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. Es necesario compilar `loom-serve` desde ese commit con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Sin validacion de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay comparacion token a token frente a la referencia de llama.cpp.
- Variante abliterated: la eliminacion de los comportamientos de rechazo elimina las salvaguardas del modelo. Riesgo alto de generar contenido danino, ilegal o inseguro sin filtros; no apta para aplicaciones de cara al publico sin moderacion adicional.
- Licencia MIT: permisiva, sin restricciones de uso comercial, pero el uso responsable recae en el desplegador.
- Sin datos de idiomas: no se puede garantizar calidad multilingue; asumir comportamiento dominante en ingles y chino por la familia Qwen, sin confirmacion documental.
- Capacidades clave sin determinar: tool calling, modo de razonamiento, audio y parametros de muestreo figuran como "not determined", por lo que no deben asumirse en produccion.
- Sin vision en Loom: aunque el modelo original la soporta, el runtime Loom no admite entrada de imagen.
- Concurrencia limitada a 1 peticion simultanea y 4.096 tokens de salida por defecto.
- Margen de mejora en prefill: Loom es entre un 76 % y un 79 % mas lento que llama.cpp ROCm en procesamiento de prompts, lo que penaliza cargas con documentos muy grandes.
- Sesgos conocidos: no disponibles, aunque un modelo abliterated carece de los mecanismos habituales de mitigacion de sesgos aplicados en la fase de alineamiento.
- Riesgo de alucinacion: no cuantificado; sin benchmarks de calidad publicados.

## Enlaces

- [Hugging Face: loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom](https://huggingface.co/loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom)
- [Modelo base en Hugging Face: SC117/Qwen4-35B-A3B-abliterated-UD-GGUF](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF)
- [Repositorio ROCm/hrx-system (runtime Loom)](https://github.com/ROCm/hrx-system)
- [Repositorio loom-port (generador del paquete)](https://github.com/loom-fun/loom-port)
- [Commit de loom-port usado para el paquete](https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f)
- [Web del ecosistema Loom](https://loom-fun.github.io/loom-dev/)
- [Documentacion e instalacion de Lemonade](https://lemonade-server.ai/docs/guide/install/)
- [Run de DevLab Dispatch con las mediciones](https://github.com/loom-fun/loom-port/actions/runs/52451673558)
- [Fichero info.json con throughput y metodologia](https://huggingface.co/loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom/blob/main/info.json)
