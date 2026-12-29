# mlx-community/Inkling-2-Mini-Base-OptiQ-4bit

## Resumen
`Inkling-2-Mini-Base-OptiQ-4bit` es una cuantizacion mixta en precision OptiQ del checkpoint base `thinkingmachines/Inkling-2-Mini-Base`, publicada por la comunidad `mlx-community`. El modelo original es un transformer con arquitectura de mezcla de expertos (MoE) y diseno de capas en bucle ("looped transformer"), pensado para investigacion y ajuste fino. Esta version de 4 bits ocupa 17,7 GB en disco y esta orientada a ejecucion local en Apple Silicon mediante MLX y el toolkit mlx-optiq, sin PyTorch ni dependencias de nube.

La relevancia de esta publicacion radica en que la arquitectura del modelo original no es soportada aun por `mlx-lm`, por lo que OptiQ actua como capa de registro de arquitectura y sidecars que permite cargarla. La asignacion de bits es mixta y por capas: 83 capas en 4 bits y 95 en 8 bits, con los expertos enrutados tal y como los distribuye Thinking Machines, ya cuantizados. Es un modelo base, no un modelo de chat: hay que alimentarlo con texto a continuar y realizarle un ajuste fino para obtener capacidades de seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE looped-transformer (`inkling2_loop`) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits mixto OptiQ (83 capas a 4 bits, 95 capas a 8 bits; expertos enrutados ya cuantizados por el autor original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca `mlx`, cuantizacion OptiQ) |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Inkling 2 Mini de Thinking Machines y emplea una arquitectura de mezcla de expertos combinada con un diseno de capas en bucle (looped transformer), identificada internamente como `inkling2_loop`. Las capas en bucle reutilizan bloques repetidamente, lo que reduce el crecimiento de parametros frente a un apilamiento tradicional de capas. Los expertos enrutados se distribuyen ya cuantizados desde el checkpoint original y OptiQ los conserva sin modificar. El resto de capas se cuantiza de forma selectiva: 83 a 4 bits y 95 a 8 bits, configuracion reutilizada de `Inkling-2-Mini-OptiQ-4bit` por compartir arquitectura y tamanos de capa, sin volver a medir en este modelo.

No se dispone en la informacion proporcionada de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni de innovaciones tecnicas adicionales declaradas por el autor. Tampoco se detalla la estrategia exacta de decodificacion ni variantes de atencion. La cuantizacion OptiQ funciona en dos fases: por un lado, un registro de la arquitectura para que `mlx-lm` pueda instanciarla; por otro, la carga de sidecars con la asignacion de precision por capa. El proceso se ejecuta sobre MLX, el framework de Apple Silicon.

## Capacidades
- Generacion de texto autoregresiva en modo continuacion (modelo base).
- Ajuste fino (fine-tuning) para obtener modelos orientados a instrucciones o tareas especificas.
- Inferencia local en Apple Silicon mediante MLX, sin necesidad de GPU NVIDIA ni servicios en la nube.
- Servidor compatible con las APIs de OpenAI y Anthropic mediante `optiq serve`.
- Ejecucion a traves de la libreria `mlx-lm` tras registrar la arquitectura con el paquete `optiq`.
- Soporte de cuantizacion mixta por capa (4 y 8 bits) para equilibrar tamano y calidad.
- Capacidades de razonamiento, codigo, matematicas, vision o audio no disponibles: la model card no las describe.
- Soporte de tool calling, function calling y agentes no disponible.

## Casos de uso
- Experimentacion en investigacion sobre arquitecturas MoE con capas en bucle: el modelo base permite reproducir y analizar el comportamiento de esta familia sin depender de infraestructura de nube, gracias a su ejecucion local en Apple Silicon.
- Ajuste fino para adaptacion a dominios especificos: al ser un modelo base, se presta a SFT o DPO posterior sobre datos propios en tareas de continuacion, clasificacion o generacion especializada.
- Desarrollo de prototipos en local para equipos con Mac: 17,7 GB de pesos encajan en Mac con memoria unificada de 32 GB en adelante, lo que facilita iterar sin costes de GPU.
- Evaluacion de cuantizacion: comparar la calidad de la cuantizacion OptiQ mixta frente al checkpoint original o frente a variantes de `llama.cpp` en tareas de continuacion de texto.
- Despliegue de un endpoint interno compatible con OpenAI y Anthropic para pruebas de integracion con SDK existentes, usando `optiq serve`.
- Investigacion sobre eficiencia de arquitecturas looped-transformer: comparar coste computacional y calidad frente a transformers densos de tamano comparable.
- Formacion de equipos en tecnicas de cuantizacion MLX: el flujo `pip install mlx-optiq` y carga con `mlx_lm.load` se usa como ejemplo reproducible de cuantizacion y servicio local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada para inferencia: el checkpoint ocupa 17,7 GB en disco; se recomienda disponer de al menos 20-24 GB de memoria para cargar el modelo y ejecutar inferencia con margen. En Mac, 32 GB de memoria unificada es el minimo practico; 64 GB deja margen para contexto amplio y otras aplicaciones.
- GPU recomendadas: hardware Apple Silicon (M-series). La biblioteca MLX no ejecuta sobre GPU NVIDIA. En Mac se recomienda una M2 Pro/Max o superior con al menos 32 GB; M3 Max o M4 Max para mejor rendimiento.
- Cabe en consumer GPU: no en NVIDIA consumer con MLX; la carga requiere Apple Silicon o portar el checkpoint a otro runtime compatible con la arquitectura (no disponible en la informacion).
- Opciones de despliegue: `mlx-lm` + `optiq` para inferencia programatica; `optiq serve` para endpoint compatible con OpenAI y Anthropic. `vLLM`, `llama.cpp`, `Ollama` y `TGI` no estan soportados segun la model card (mlx-lm no soporta aun la arquitectura sin OptiQ y no se mencionan otros runtimes).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Base-OptiQ-4bit | no disponible (17,7 GB en disco) | no disponible | Apache 2.0 | MLX + OptiQ | Hugging Face |
| thinkingmachines/Inkling-2-Mini-Base (original) | no disponible | no disponible | Apache 2.0 | segun autor | Hugging Face |
| mlx-community/Inkling-2-Mini-OptiQ-4bit | no disponible | no disponible | Apache 2.0 | MLX + OptiQ | Hugging Face |

No se dispone en la informacion proporcionada de datos de comparacion con modelos de la misma categoria (tamano o tarea) que incluyan contexto, rendimiento o requisitos de ejecucion detallados.

## Limitaciones y advertencias
- Es un modelo base: no sigue instrucciones de conversacion; debe usarse con continuacion de texto o ajustarse con SFT/DPO.
- La cuantizacion mixta introduce degradacion de calidad respecto al checkpoint original; no se han publicado evaluaciones comparativas en la informacion disponible.
- La asignacion de bits se reutilizo de `Inkling-2-Mini-OptiQ-4bit` y no se midio de nuevo en este modelo, por lo que la eleccion puede no ser optima para este checkpoint concreto.
- La arquitectura requiere el paquete `optiq`; sin el, `mlx-lm` no carga el modelo.
- Los expertos enrutados se conservan tal y como los entrega Thinking Machines y estan pre-cuantizados por el autor; el bit-width efectivo de esos expertos no se detalla en la informacion disponible.
- Lenguajes soportados, sesgos y riesgos de alucinacion: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero el modelo base original debe verificarse por si incorpora terminos adicionales no reflejados en la model card cuantizada.
- No se ofrecen resultados de benchmarks que respalden el rendimiento esperado.
- El soporte en MLX depende de Apple Silicon; en otras plataformas no es directamente ejecutable con este runtime.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mlx-community/Inkling-2-Mini-Base-OptiQ-4bit
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Variante equivalente para chat: https://huggingface.co/mlx-community/Inkling-2-Mini-OptiQ-4bit
- Web del proyecto OptiQ: https://mlx-optiq.com/
- Todos los quants OptiQ: https://mlx-optiq.com/models
- Documentacion de OptiQ: https://mlx-optiq.com/docs/
