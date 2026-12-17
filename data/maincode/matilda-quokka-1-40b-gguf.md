# Maincode/Matilda-Quokka-1-40B-GGUF

## Resumen

Matilda Quokka 1 40B es un modelo de razonamiento y generacion de texto, solo texto, de aproximadamente 39.100 millones de parametros, desarrollado por Maincode. Esta ficha corresponde a la publicacion en formato GGUF de las versiones cuantizadas del modelo base `Maincode/Matilda-Quokka-1-40B`, pensada para su ejecucion en llama.cpp.

El modelo emplea una arquitectura denominada `quokka`, etiquetada como `retrofit-transformer`, que combina capas de transformer clasico con un componente recurrente (una "Relay layer" almacenada en float32) y un estado recurrente de 224 MiB por secuencia. Esto implica que el modelo consume memoria adicional mas alla del peso de los ficheros: aproximadamente 96 KiB por token de contexto (3 GiB con 32k tokens).

Su relevancia actual radica en que es un modelo de razonamiento de tamano medio-grande con soporte de modo thinking activado por defecto, tool calling y plantilla de chat Jinja embebida, distribuido bajo licencia Apache 2.0. La pega principal es operativa: requiere un build parcheado de llama.cpp con soporte para la arquitectura `quokka`, ya que llama.cpp estandar, Ollama y LM Studio no la reconocen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Quokka (retrofit-transformer con capa Relay recurrente) |
| Parametros totales | 39.098.816.256 (~39,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32.768 tokens (ejemplo de servicio con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); capa Relay siempre en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura `quokka` se describe como un `retrofit-transformer`: un transformer al que se le ha incorporado un mecanismo recurrente adicional (la capa Relay) y un estado recurrente por secuencia. La capa Relay se mantiene en float32 en todas las cuantizaciones, lo que preserva su precision numerica independientemente del nivel de cuantizacion del resto de pesos. El estado recurrente ocupa 224 MiB por secuencia, y el coste de memoria por contexto es de unos 96 KiB por token (3 GiB para una ventana de 32k).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones adicionales como decodificacion especulativa o attention lineal. El modelo esta etiquetado como `reasoning` y soporta un modo thinking activado por defecto, cuyo contenido se devuelve en el campo `reasoning_content` y puede desactivarse por peticion mediante `chat_template_kwargs` con `enable_thinking: false`.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento en modo thinking (activado por defecto), con cadenas de razonamiento extensas.
- Tool calling / function calling: las llamadas se devuelven en el campo `tool_calls`.
- Soporte de agentes y razonamiento multi-paso, derivado del modo thinking y del tool calling.
- Plantilla de chat Jinja embebida en los ficheros GGUF (se activa con `--jinja`).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Vision y audio: no soportados (modelo solo texto).

## Casos de uso

- Razonamiento asistido en entornos de desarrollo: el modelo puede resolver problemas de logica, matematicas y diseno de algoritmos con cadenas de razonamiento largas, aprovechando el modo thinking para tareas que requieren verificacion paso a paso.
- Agentes con tool calling: al devolver las llamadas en `tool_calls` y soportar razonamiento multi-paso, es adecuado para orquestar flujos donde el modelo decide que herramienta invocar y en que orden.
- Atencion al cliente automatizada: con una ventana de hasta 32.768 tokens puede mantener conversaciones multi-turno con contexto extenso, aunque el coste de memoria por token (96 KiB) debe tenerse en cuenta en despliegues de alta concurrencia.
- Generacion de codigo en pipelines: su soporte de tool calling permite integrarlo en flujos de CI/CD o asistentes de codigo que consultan herramientas externas, siempre que se ejecute sobre el build parcheado de llama.cpp.
- Analisis de documentos largos: la ventana de 32k tokens permite procesar informes, contratos o documentacion tecnica en una sola pasada, con la precaucion de que el estado recurrente consume 224 MiB por secuencia.
- Despliegue local en entornos con GPU de consumo: las cuantizaciones Q4_K_M (24,3 GB) y Q5_K_M (28,1 GB) permiten ejecutar el modelo en hardware de gama alta para uso personal o equipos de investigacion, con el coste de memoria adicional descrito.
- Evaluacion comparativa de arquitecturas: al ser un `retrofit-transformer` con componente recurrente, resulta util para investigar el comportamiento de arquitecturas hibridas frente a transformers clasicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad de las cuantizaciones frente a BF16:

| Fichero | Tamano | Perplejidad vs BF16 | Mismo token top que BF16 |
|---|---|---|---|
| Matilda-Quokka-1-40B-Q4_K_M.gguf | 24,3 GB | +1,25% | 94,2% |
| Matilda-Quokka-1-40B-Q5_K_M.gguf | 28,1 GB | no medido | no medido |
| Matilda-Quokka-1-40B-Q6_K.gguf | 32,2 GB | no medido | no medido |
| Matilda-Quokka-1-40B-Q8_0.gguf | 41,6 GB | +0,05% | 98,4% |

Perplejidad medida en WikiText-2 (40 ventanas de 512 tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: segun la cuantizacion, aproximadamente 24,3 GB (Q4_K_M), 28,1 GB (Q5_K_M), 32,2 GB (Q6_K) y 41,6 GB (Q8_0), mas memoria adicional de unos 96 KiB por token de contexto (3 GiB a 32k) y 224 MiB de estado recurrente por secuencia.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, encajan GPUs con 40-80 GB de VRAM (A100 40/80 GB, H100) para las cuantizaciones mayores, y GPUs de 24-32 GB (RTX 4090, A6000) para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: Q4_K_M (24,3 GB) puede ajustarse en una RTX 4090 de 24 GB solo con contexto muy reducido y sin margen para el estado recurrente; en la practica requiere GPUs de mayor VRAM o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp parcheado con la arquitectura `quokka` (parche `llama.cpp/0001-quokka-architecture.patch` contra llama.cpp `b13085`), imagen Docker `maincodehq/matilda-quokka:quokka-1-40b-llama-server-cpu`, y build de Ollama contra el llama.cpp parcheado (en `MaincodeHQ/matilda-quokka`). llama.cpp estandar, Ollama y LM Studio no funcionan sin el parche.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa detallada no esta disponible. A modo de referencia estructural, se puede indicar:

| Aspecto | Matilda-Quokka-1-40B-GGUF | Alternativas de ~40B | Alternativas de ~70B |
|---|---|---|---|
| Parametros | 39,1 B | no disponible | no disponible |
| Contexto | 32.768 tokens | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Formato | GGUF (requiere llama.cpp parcheado) | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere un build parcheado de llama.cpp con la arquitectura `quokka`; llama.cpp estandar, Ollama y LM Studio fallan con `unknown model architecture: 'quokka'`.
- El modo thinking esta activado por defecto y genera cadenas de razonamiento largas; conviene ajustar `max_tokens` o desactivarlo cuando la latencia sea critica.
- Consumo de memoria adicional significativo: unos 96 KiB por token de contexto (3 GiB a 32k) mas 224 MiB de estado recurrente por secuencia, lo que penaliza el despliegue con alta concurrencia.
- La capa Relay se mantiene siempre en float32, por lo que el ahorro de memoria de las cuantizaciones es menor que en un transformer convencional.
- No se especifican idiomas soportados; el rendimiento multilingue es desconocido.
- No hay benchmarks publicados de calidad (MMLU, HumanEval, GSM8K, etc.), por lo que no se puede evaluar su rendimiento frente a alternativas sin pruebas propias.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y el fichero NOTICE incluido en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maincode/Matilda-Quokka-1-40B-GGUF
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Repositorio GitHub (scripts de build, imagenes GPU, build de Ollama): https://github.com/MaincodeHQ/matilda-quokka
- llama.cpp (para aplicar el parche): https://github.com/ggml-org/llama.cpp
- Imagen Docker de llama-server CPU: `maincodehq/matilda-quokka:quokka-1-40b-llama-server-cpu`
