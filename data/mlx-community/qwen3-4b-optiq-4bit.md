# mlx-community/Qwen3-4B-OptiQ-4bit

## Resumen

mlx-community/Qwen3-4B-OptiQ-4bit es una cuantizacion de precision mixta del modelo denso Qwen/Qwen3-4B, publicada por la organizacion mlx-community y construida con el toolkit mlx-optiq, orientado a ejecutar LLMs en local sobre Apple Silicon sin PyTorch ni servicios en la nube. El modelo base es un transformer denso de 4.000 millones de parametros de la familia Qwen3, capaz de alternar entre modo de razonamiento (thinking) y modo directo (non-thinking).

La cuantizacion asigna un ancho de bits distinto por capa: 129 capas a 4 bits y 124 capas a 8 bits, con una division de precision heredada de mini-coder-4b-OptiQ-4bit (misma arquitectura y mismos tamanos de capa) que no se volvio a medir sobre este modelo. El resultado ocupa 3,0 GB en disco y se distribuye en formato safetensors para la libreria mlx, con licencia Apache 2.0 heredada del modelo base.

Su relevancia es practica: permite ejecutar un modelo de 4B con modo de razonamiento en portatiles y equipos con chip Apple Silicon (M1 en adelante) dentro de un presupuesto de memoria reducido, con un endpoint compatible con OpenAI y Anthropic mediante `optiq serve`, y con un archivo `kv_config.json` de cache KV en precision mixta especifico para ese servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3) |
| Parametros totales | 4B (modelo base Qwen/Qwen3-4B; recuento no verificado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Precision mixta OptiQ: 4 bits y 8 bits por capa (129 capas a 4 bits, 124 a 8 bits); etiqueta "4bit" de familia, no media |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx); incluye `kv_config.json` de cache KV en precision mixta |
| Tamano en disco | 3,0 GB |
| Libreria / runtime | mlx, mlx-lm, mlx-optiq |
| Modelo base | Qwen/Qwen3-4B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-4B original, un transformer denso de 4B parametros con capacidad de alternar entre modo de pensamiento (etiquetas think) y modo directo, controlable mediante el parametro `enable_thinking`. La cuantizacion OptiQ elige el ancho de bits por capa en lugar de aplicar una precision uniforme: 129 capas se almacenan a 4 bits y 124 a 8 bits, de modo que las capas mas sensibles conservan mayor fidelidad numerica mientras el grueso del modelo usa 4 bits.

La asignacion de bits no se recalibro para este modelo: se reutilizo la de mini-coder-4b-OptiQ-4bit, con la misma arquitectura y tamanos de capa, segun indica la model card. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de ajuste (RLHF/DPO); esos detalles corresponden al modelo base Qwen/Qwen3-4B y no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con plantilla de chat aplicada mediante `apply_chat_template`.
- Modo de razonamiento (thinking) activable o desactivable con `enable_thinking`; la model card recomienda temperature 0.6, top-p 0.95 y top-k 20 con thinking activado, y temperature 0.7, top-p 0.8 y top-k 20 con thinking desactivado.
- Capacidad multilingue: no disponible en la informacion proporcionada (el modelo base Qwen3 es multilingue, pero la ficha no documenta el conjunto de idiomas).
- Generacion de codigo y matematicas: no hay evaluacion publicada en la informacion disponible; la model card no aporta benchmarks.
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Modo de pensamiento nativo heredado del modelo base (etiquetas think).
- Servidor con API compatible con OpenAI y Anthropic mediante `optiq serve`, con cache KV en precision mixta definida en `kv_config.json`.

## Casos de uso

- Asistente de codigo local en un Mac: cargar el modelo con `mlx_lm.load` y `generate` para autocompletar y explicar fragmentos de codigo sin salida a la red, aprovechando los 3,0 GB en disco como unico requisito de almacenamiento.
- Chat de escritorio con razonamiento desactivable: ofrecer una interfaz donde el usuario elija entre respuestas rapidas (thinking desactivado, temperature 0.7) y respuestas con traza de razonamiento (thinking activado, temperature 0.6).
- Endpoint compatible con OpenAI en red local: levantar `optiq serve --model mlx-community/Qwen3-4B-OptiQ-4bit` para que clientes que hablan la API de OpenAI o Anthropic consuman el modelo desde otra aplicacion del mismo equipo o de la red local.
- Prototipado de aplicaciones de IA sin GPU dedicada: validar prompts, plantillas de chat y bucles de generacion en un portatil Apple Silicon antes de escalar a un modelo mayor o a infraestructura en la nube.
- Generacion de texto y resumenes en local para documentos sensibles: el procesamiento ocurre integramente en el dispositivo, sin llamadas a APIs externas, lo que es adecuado para borradores y analisis con contenido que no debe salir del equipo.
- Clasificacion y extraccion de informacion con modo thinking: usar el modo de razonamiento para tareas de extraccion estructurada y verificacion de respuestas, y el modo directo para lotes masivos donde prima la velocidad.
- Evaluacion comparativa de cuantizaciones: servir como referencia para medir la perdida de calidad frente al Qwen3-4B original en tareas concretas del propio flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas frente al modelo base Qwen/Qwen3-4B, y tampoco se ha medido de nuevo la asignacion de bits sobre este modelo.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repo ocupa 3,0 GB en pesos safetensors; a eso hay que anadir la cache KV. No se da una cifra oficial de memoria total, por lo que la cifra precisa es no disponible.
- GPU recomendadas: chips Apple Silicon con memoria unificada (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El modelo esta disenado para MLX y no para GPU NVIDIA.
- Equipos consumer: si, cabe con holgura en la mayoria de Macs con 8 GB o mas de memoria unificada, al ocupar 3,0 GB en disco para los pesos.
- Opciones de despliegue: `mlx-optiq` sobre `mlx-lm` (Python) y `optiq serve` para endpoint local compatible con OpenAI y Anthropic. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, al no ser un formato GGUF ni un checkpoint de PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-community/Qwen3-4B-OptiQ-4bit | 4B (denso) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, formato mlx |
| Qwen/Qwen3-4B (base) | 4B (denso) | No disponible en la informacion proporcionada | No disponible | Apache 2.0 | Hugging Face, safetensors |
| mlx-community/mini-coder-4b-OptiQ-4bit | 4B (denso) | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face, formato mlx |

La comparativa entre cuantizacion y modelo base no puede cerrarse en terminos de rendimiento porque no hay evaluaciones publicadas para ninguna de las dos referencias en la informacion disponible. La diferencia verificable es de formato y despliegue: el OptiQ 4-bit ocupa 3,0 GB con precision mixta por capa y se ejecuta en MLX, mientras que el checkpoint original esta pensado para runtimes de PyTorch.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce perdida de precision numerica frente al modelo base; no se ha medido la degradacion en benchmarks en la informacion disponible, por lo que conviene validar la tarea concreta antes de llevar el modelo a produccion.
- La asignacion de bits se reutilizo de mini-coder-4b-OptiQ-4bit sin medirla de nuevo sobre Qwen3-4B, segun la propia model card; el desglose por capa puede no ser optimo para este modelo.
- La etiqueta "4bit" identifica la familia de cuantizacion, no una media de 4 bits: el modelo mezcla capas a 4 y a 8 bits.
- Riesgo de alucinacion: al tratarse de un modelo de 4B de lenguaje natural, no hay datos publicados en la ficha que acoten su tasa de alucinacion; no hay informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion bajo los terminos de la licencia del modelo base; no se documentan restricciones adicionales en la informacion proporcionada.
- Idiomas soportados: no disponibles en la ficha; no asuma cobertura multilingue sin verificar.
- Contexto maximo: no disponible en la informacion proporcionada; no disene flujos de ventana larga sin comprobar la longitud de contexto efectiva.
- Portabilidad: los pesos estan en formato MLX y requieren Apple Silicon; no son cargables directamente por vLLM, llama.cpp, Ollama o TGI.
- Las configuraciones de muestreo recomendadas (temperature, top-p, top-k) difieren segun el modo thinking; usar los valores del otro modo puede degradar la calidad de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen3-4B-OptiQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Quant de referencia para la asignacion de bits: https://huggingface.co/mlx-community/mini-coder-4b-OptiQ-4bit
- Web del proyecto: https://mlx-optiq.com/
- Listado de quants OptiQ: https://mlx-optiq.com/models
- Documentacion: https://mlx-optiq.com/docs/
