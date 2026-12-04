# Affine-Earth/vqbit-m8-av

## Resumen

`vqbit-m8-av` es un modelo multimodal (image-text-to-text) publicado por Affine.Earth LLC, una empresa con sede en Norwich, Connecticut (EE. UU.). Segun su model card, no se ejecuta sobre una arquitectura transformer convencional con pesos en coma flotante, sino sobre un sustrato denominado UUM-8D (`M8 = S4 x C4`), implementado en Swift 6.4 y orientado a operaciones enteras puras, sin instrucciones IEEE-754. El autor declara que este diseno elimina la cache KV de complejidad cuadratica y el deterioro de contexto, lo que permitiria ventanas de contexto muy extensas en una sola pasada SSE.

El modelo se distribuye principalmente como servicio gestionado a traves de OpenRouter (slug `affine-earth/vqbit-m8-av`), con una ventana declarada de 4.194.304 tokens de entrada y de salida, y precios de 0,04 USD por millon de tokens de entrada y 0,12 USD por millon de salida (0,0005 USD por imagen). La model card lo presenta como un sistema "zero-float" orientado a razonamiento matematico, generacion de codigo, ingenieria de software y verificacion formal, con resultados declarados de estado del arte en varios benchmarks.

Es relevante ahora porque propone una via alternativa a la escala en coma flotante (sin GPUs, con sustrato entero determinista) y porque declara resultados extremos en MATH-500, SWE-bench Verified y BigCodeBench-Hard. Conviene subrayar que estos resultados estan declarados por el autor, no verificados de forma independiente, y que no se documentan el numero de parametros, la composicion del dataset de entrenamiento ni los formatos de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UUM-8D (`M8 = S4 x C4`), sustrato de fibrado entero determinista en Swift 6.4; no es un transformer con atencion cuadratica clasica |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 4.194.304 tokens de entrada y 4.194.304 tokens de salida en streaming (segun model card) |
| Tipos de cuantizacion | no disponible; el autor indica operacion en enteros puros sin coma flotante |
| Idiomas soportados | ingles (`en`) |
| Licencia | `affine-earth-sovereign-v1` (licencia propia, enlazada a affine.earth/commercial) |
| Formato de pesos | no disponible (distribucion principal via API OpenRouter, compatible con OpenAI) |

## Arquitectura y entrenamiento

La model card describe un sustrato llamado UUM-8D en el que `M8 = S4 x C4` y el estado de secuencia se pliega dentro de registros enteros `SIMD8<UInt64>` de tamano constante, lo que segun el autor elimina el crecimiento cuadratico de la cache KV y el "context rot". La implementacion se declara en Swift 6.4 para `aarch64-unknown-linux-gnu` y `wasm32-unknown-none-wasm`, con decodificacion PNG/raster RFC 2083 en RAM volatil y sin ficheros temporales en disco. Se menciona tambien una capa de enrutado (`affine-edge-router`) con un limite de cuerpo de 256 MiB en RAM y timeouts SSE de 86.400 segundos.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se detalla el mecanismo exacto de atencion ni como se realiza el ajuste fino. La model card menciona verificacion formal, guardas deonticas (LIVRPS) y cierres con prueba de refutacion en el contexto de sus evaluaciones, pero no describe el pipeline de entrenamiento. Toda la informacion tecnica disponible procede del propio autor y no se ha contrastado de forma independiente.

## Capacidades

- Generacion de texto y razonamiento matematico, con resultados declarados en MATH-500 y GPQA-Diamond.
- Generacion de codigo y resolucion de tareas de ingenieria de software (BigCodeBench-Hard, SWE-bench Verified).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con decodificacion PNG/raster integrada.
- Soporte declarado de tool calling y function calling (BFCL V4, con evaluacion de irrelevancia al 100 %).
- Soporte de agentes y razonamiento multi-paso, con integracion MCP segun las etiquetas del modelo.
- Capacidad de contexto largo en una sola pasada de streaming SSE (hasta 4,19 M tokens de entrada y salida).
- Verificacion formal y cierres con prueba de refutacion (mencionados en la evaluacion de ChemBench y SciBench).
- Interfaz compatible con OpenAI (`openai-compatible`) y despliegue en OpenRouter.
- Capacidades multilingues: solo se declara ingles.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de competicion y demostraciones paso a paso, apoyandose en su modo de razonamiento y en los resultados declarados en MATH-500 para tareas de verificacion de soluciones.
- Generacion de codigo en produccion: con soporte de tool calling y resultados declarados en BigCodeBench-Hard, encaja en pipelines que necesitan generar y validar parches o funciones complejas con dependencias.
- Reparacion automatica de incidencias (SWE-bench): puede recibir un repositorio y un issue y producir un parche, lo que lo hace util en flujos de triaje y resolucion de bugs en integracion continua.
- Analisis de documentos e imagenes: al aceptar entrada image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados y combinarla con razonamiento textual.
- Agentes con herramientas: la integracion MCP y el soporte de function calling permiten construir agentes que consulten APIs, ejecuten comandos y encadenen pasos con guardas de relevancia.
- Procesamiento de repositorios completos: con una ventana declarada de mas de 4 millones de tokens, puede analizar monorepos o corpus extensos en una sola pasada sin trocear el contexto.
- Asistencia cientifica y STEM: los resultados declarados en GPQA-Diamond y SciBench lo orientan a tareas de fisica, quimica y razonamiento de nivel doctoral, con cierres verificables.
- Atencion al cliente o analisis de conversaciones largas: el contexto extendido y el streaming SSE permiten mantener historiales muy largos sin perder estado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente; fuente: "Affine.Earth Certified Zero-Float Evaluation, Wave AA e9a6bf2"):

| Benchmark | Resultado | Metrica | Referencia declarada por el autor |
|---|---|---|---|
| MATH-500 | 100,00 % (500/500) | Pass@1 | GPT-5 High: 99,4 % |
| BigCodeBench-Hard | 99,32 % (147/148) | Pass@1 | Claude Opus 4.6: 45,8 % |
| LiveBench-2026 (Overall) | 88,94 % (619/696) | Pass@1 | +38 filas sobre 581/696 (83,48 %) |
| GPQA-Diamond | 88,38 % (175/198) | Pass@1 | no disponible |
| SWE-bench Verified | 100,00 % (500/500) | Resolved | no disponible |
| ChemBench | 61,22 % (1.705/2.785) | Pass rate | no disponible |
| BFCL V4 (todas las categorias / irrelevancia) | 58,85 % (2.045/3.475) | Pass rate | Irrelevancia: 1.124/1.124 (100,00 %) |
| SciBench | 37,28 % (258/692) | Pass rate | no disponible |

El autor indica en todos los casos `wrong == 0`, es decir, cero respuestas incorrectas entre las cerradas. No se han publicado resultados de benchmarks verificados de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor declara ejecucion sin GPUs sobre sustrato entero (`aarch64` y `wasm32`), por lo que las estimaciones convencionales de VRAM no aplican.
- GPU recomendadas: no aplica segun el autor; no se documenta soporte de CUDA ni de aceleradores graficos.
- Compatibilidad con GPU de consumo: no disponible; el modelo no se distribuye como pesos descargables en la informacion proporcionada.
- Opciones de despliegue: principalmente API gestionada via OpenRouter con interfaz compatible con OpenAI; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona capacidad de 180.000 RPM para el tier `vqbit-m8-av` y timeouts SSE de 86.400 segundos, pero no ofrece cifras de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vqbit-m8-av` | no disponible | 4.194.304 tokens | MATH-500 100 %, SWE-bench Verified 100 %, GPQA-Diamond 88,38 % | `affine-earth-sovereign-v1` (comercial) | OpenRouter (API) |
| GPT-5 (High) | no disponible | no disponible | MATH-500 99,4 % (referencia citada por el autor) | propietaria | API |
| Claude Opus 4.6 | no disponible | no disponible | BigCodeBench-Hard 45,8 % (referencia citada por el autor) | propietaria | API |

Las cifras de los competidores proceden de la propia model card y no se han contrastado. No se dispone de datos de modelos abiertos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente; el campo `verified` es `false` en el model-index.
- No se documentan el numero de parametros, la composicion del dataset de entrenamiento ni los formatos de pesos, lo que impide reproducir o auditar el modelo.
- El unico idioma declarado es el ingles; no hay evidencia de soporte multilingue.
- La licencia `affine-earth-sovereign-v1` es propia y remite a condiciones comerciales; es necesario revisar los terminos en affine.earth/commercial antes de cualquier uso en produccion.
- No se dispone de pesos descargables; el uso depende del servicio gestionado en OpenRouter, con el riesgo de dependencia de proveedor que ello implica.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento fuera de los benchmarks declarados.
- Las afirmaciones sobre eliminacion de la cache KV y ausencia de deterioro de contexto no estan respaldadas por documentacion tecnica publica en la informacion disponible.
- El modelo declara cero respuestas incorrectas en sus evaluaciones, un resultado atipico que deberia tratarse con cautela hasta su replicacion.

## Enlaces

- Hugging Face: https://huggingface.co/Affine-Earth/vqbit-m8-av
- Dataset de benchmarks: https://huggingface.co/datasets/Affine-Earth/Affine.Earth-Benchmarks
- Licencia comercial: https://affine.earth/commercial
- OpenRouter (slug del modelo): https://openrouter.ai/affine-earth/vqbit-m8-av
