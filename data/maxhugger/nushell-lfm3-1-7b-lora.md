# maxhugger/nushell-lfm3-1.7b-lora

## Resumen

`maxhugger/nushell-lfm3-1.7b-lora` es un adaptador LoRA sobre el modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario maxhugger, que convierte una peticion en lenguaje natural en una unica llamada a la herramienta `run_nushell`. El adaptador se ha entrenado con MLX sobre un Mac y esta pensado para que un modelo pequeno de 1.700 millones de parametros genere comandos de Nushell correctos y ejecutables, en lugar de texto libre sobre shell.

La relevancia del proyecto esta en su enfoque de evaluacion: el adaptador se puntua ejecutando las llamadas generadas y comprobando si devuelven el valor de referencia, no comparando texto. Segun la model card, sobre 231 peticiones de cuatro proyectos generados que el modelo nunca vio en entrenamiento, el adaptador acierta el 92,6 % (214 peticiones), frente al 22,1 % de gpt-6-luna (razonamiento desactivado) y el 13,0 % de claude-haiku-5-5, con un tiempo medio de 1,18 segundos por peticion en una sola Mac con MLX.

El adaptador tiene 8,2 millones de parametros entrenables (rango 8, alpha 16) sobre las capas lineales de los 24 bloques del modelo base, y se distribuye en formato safetensors para MLX. La licencia del modelo base es lfm1.0 (etiquetada como "other" en el repo), y el adaptador hereda esas restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer LiquidAI/LFM3-1.7B (adaptador de bajo rango) |
| Parametros totales | 8,2 M en el adaptador; modelo base de 1,7 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) para el modelo base; adaptador con pesos de 2,25 bits por peso en la variante experimental de 2 bits (412 MB para los 24 bloques) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other"; enlace a la licencia del modelo base) |
| Formato de pesos | safetensors (`adapter.safetensors`), libreria MLX; existe build ONNX separada para navegador |

## Arquitectura y entrenamiento

El adaptador aplica LoRA (Hu et al., ICLR 2022, arXiv:2106.09685) sobre todas las capas lineales de los 24 bloques del modelo base LFM3-1.7B, con rango 8, alpha 16 y dropout 0. Se entreno con MLX sobre la build de 8 bits del modelo base, con 825 filas durante 2 epocas (414 actualizaciones), batch de 4, learning rate 2e-4 con warm-up y decaimiento coseno, optimizador AdamW y recorte de gradiente a 1,0. La configuracion se eligio mediante un barrido de rango y learning rate y una ablacion de la ubicacion del adaptador, evaluando cada variante por ejecucion sobre 24 peticiones retenidas.

El dataset `maxhugger/nushell-tool-calls` se genero desde cero. Las peticiones se formatean con un system prompt, un turno de usuario con `Request:`, `Workspace:` y `Files:` (opcionalmente precedido de referencias de sintaxis), la definicion de la herramienta y un turno del asistente iniciado con `<tool_call>`. Ademas del adaptador, el autor experimento con una variante de 2 bits: los pesos base se almacenan a 2,25 bits por peso (412 MB para los 24 bloques, frente a 8 bits), se reentrena bloque a bloque y se destila contra el modelo completo, obteniendo un 82,3 % de acierto (190 de 231) frente al 92,6 % del adaptador de 8 bits; la recuantizacion a 2 bits sin reentrenar da un 0 %.

## Capacidades

- Generacion de llamadas a herramienta: convierte una peticion en lenguaje natural en una unica llamada `run_nushell` bien formada (100 % de llamadas bien formadas en la evaluacion).
- Generacion de comandos de Nushell: listado y busqueda de ficheros, operaciones de texto y tablas, consultas de configuracion y pipelines con recuperacion de errores.
- Tool calling estructurado: el formato de prompt incluye la definicion de la herramienta y un prefijo de asistente con etiquetas de tool call.
- Ejecucion verificable: el modelo esta optimizado para que el comando generado, al ejecutarse, devuelva el valor de referencia.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible; el adaptador se centra exclusivamente en tool calling sobre Nushell.

## Casos de uso

- Automatizacion de tareas de shell en Nushell: un usuario pide "lista lo que hay en etc y damelo como JSON" y el modelo genera la llamada `run_nushell` adecuada; es adecuado porque se entreno especificamente con ese formato y se evaluo ejecutando los comandos.
- Asistentes de terminal integrados en herramientas de desarrollo: el adaptador puede insertarse en un CLI o IDE para traducir peticiones a comandos de Nushell en un workspace concreto, usando el contexto de ficheros (`Workspace:` y `Files:`) que el prompt incluye.
- Busqueda y filtrado de ficheros en proyectos: peticiones de listado y busqueda sobre un checkout de proyecto, con rutas relativas a la raiz del workspace; el modelo conoce ese tipo de peticiones de su dataset.
- Operaciones sobre tablas y texto: transformaciones de datos tabulares y de texto en pipelines de Nushell, un tipo de peticion incluido en el entrenamiento.
- Consulta de configuracion: localizacion de valores en ficheros de configuracion del proyecto (por ejemplo `etc/app.toml`, `etc/flags.json`) mediante comandos de Nushell.
- Pipelines con recuperacion de errores: construccion de pipelines que manejan fallos, uno de los patrones de cadena presentes en el dataset.
- Despliegue en navegador: existe una build ONNX y una demo en Hugging Face Spaces, lo que permite probar el adaptador sin infraestructura local.
- Ejecucion en hardware modesto: al ser un adaptador de 8,2 M sobre un modelo de 1,7 B, puede ejecutarse en una sola Mac con MLX; la variante de 2 bits (412 MB) reduce aun mas los requisitos.

## Benchmarks y rendimiento

Evaluacion sobre 231 peticiones retenidas de cuatro proyectos generados no vistos en entrenamiento. Una llamada es correcta solo si al ejecutarla devuelve el valor de referencia exacto.

| Modelo | Bien formadas | Se ejecutan | Devuelven el valor de referencia | Intervalo 95 % | Segundos por peticion |
|---|---|---|---|---|---|
| LFM3 1.7B con este adaptador | 100 % | 98 % | 92,6 % (214) | 88,5–95,4 % | 1,18 |
| gpt-6-luna (razonamiento off) | 100 % | 74 % | 22,1 % (51) | 17,2–27,9 % | 2,05 |
| claude-haiku-5-5 | 100 % | 90 % | 13,0 % (30) | 9,3–17,9 % | 1,10 |

El modelo base sin entrenar acierta el 8 % de las 40 peticiones sobre las que se ejecuto (3 de 40); el adaptador acierta el 95 % de esas mismas 40. Los tiempos no son comparables directamente: el adaptador se mide generando en una sola Mac con MLX, mientras que los otros modelos son peticiones completas a un endpoint alojado. En la variante de 2 bits, el adaptador acierta 190 de 231 (82,3 %).

## Requisitos de hardware

- VRAM estimada: el modelo base en 8 bits (MLX) mas el adaptador de 8,2 M; la variante de 2 bits ocupa 412 MB para los 24 bloques, lo que permite ejecucion en hardware muy limitado.
- GPU recomendadas: no se especifican; el autor entreno y evaluo en una sola Mac con MLX (Apple Silicon).
- Cabe en GPU consumer: si, al tratarse de un modelo de 1,7 B en 8 bits o 2 bits; se espera que quepa en GPUs consumer con suficiente memoria para el modelo base cuantizado.
- Opciones de despliegue: MLX (`mlx_vlm` con el cargador `nushell_lfm.lora`), build ONNX para navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: 1,18 segundos por peticion de media en la evaluacion del autor (generacion en una Mac con MLX), no directamente comparable con endpoints alojados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LFM3 1.7B + LoRA) | 8,2 M sobre 1,7 B | no disponible | 92,6 % (214/231) | lfm1.0 | Hugging Face (MLX) y build ONNX |
| gpt-6-luna (razonamiento off) | no disponible | no disponible | 22,1 % (51/231) | no disponible | endpoint alojado |
| claude-haiku-5-5 | no disponible | no disponible | 13,0 % (30/231) | no disponible | endpoint alojado |
| LFM3 1.7B sin adaptador | 1,7 B | no disponible | 8 % (3/40) | lfm1.0 | Hugging Face |

La comparacion se limita a la tarea concreta de generar llamadas `run_nushell`; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Limitaciones y advertencias

- Alcance limitado al dataset: el adaptador conoce los tipos de peticion de su dataset (listado y busqueda de ficheros, operaciones de texto y tablas, consultas de configuracion, pipelines con recuperacion). SQL, dataframes y agentes multi-paso quedan fuera de alcance.
- Generalizacion parcial: los proyectos retenidos comparten patrones de cadena con el entrenamiento; la puntuacion corresponde a un tipo de peticion conocido en un proyecto no visto.
- Riesgo de ejecucion insegura: los comandos generados deben ejecutarse en un entorno donde no puedan causar dano; el repositorio los ejecuta en una copia desechable del proyecto.
- Alucinacion: no se documentan tasas de alucinacion fuera de la tarea evaluada; el 98 % de llamadas que se ejecutan deja un 2 % que no llega a ejecutarse correctamente.
- Licencia: el modelo base usa la licencia lfm1.0, etiquetada como "other"; es necesario revisar sus terminos antes de uso comercial.
- Idiomas: no se especifican los idiomas soportados.
- Formato: el adaptador esta en formato MLX; para otros runtimes hay que recurrir a la build ONNX o a conversiones no documentadas.
- Variante de 2 bits: los pesos de 2 bits no estan subidos todavia y su acierto baja al 82,3 %; la recuantizacion sin reentrenar da un 0 %.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxhugger/nushell-lfm3-1.7b-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Codigo, notebook y proceso: https://github.com/maxtheman/nushell-lfm
- Build ONNX para navegador: https://huggingface.co/maxhugger/nushell-lfm3-1.7b-onnx
- Dataset: https://huggingface.co/datasets/maxhugger/nushell-tool-calls
- Demo en navegador: https://huggingface.co/spaces/maxhugger/nushell-lfm-demo
- Nushell en WebAssembly: https://huggingface.co/spaces/maxhugger/nu-wasm
- Paper LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Nushell: https://github.com/nushell/nushell
