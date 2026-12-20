# aflah/Qwen2.5-7B-SFT-Augmented-Tool-Use

## Resumen

Qwen2.5-7B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 sobre Qwen/Qwen2.5-7B-Instruct, publicado por el usuario aflah en el marco del proyecto Tool-Deference. Su proposito no es tanto ofrecer un asistente generalista como servir de modelo de estudio para investigar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas (tool deference), es decir, si aceptan como validos resultados erroneos devueltos por una funcion o API.

El entrenamiento se realizo sobre 10.000 trayectorias del dataset Tool-Deference/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas de herramienta corruptas (1.366 corrupciones deterministas de tipo oracle y 242 corrupciones generadas por LLM para busqueda web), mientras que 8.392 filas permanecen limpias. El modelo hereda la arquitectura Qwen2 y el tokenizador de Qwen2.5-7B-Instruct, con 7.615.616.512 parametros y pesos en safetensors.

Es relevante ahora porque la fiabilidad de los agentes que usan tool calling depende criticamente de como gestionan errores de las herramientas, y este checkpoint permite analizar ese comportamiento de forma controlada y reproducible, con codigo y datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (contexto nativo de Qwen2.5-7B-Instruct: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | bf16 (pesos publicados en BF16); cuantizaciones GGUF/AWQ/GPTQ no disponibles |
| Idiomas soportados | No disponible (hereda los de Qwen2.5-7B-Instruct, no especificados en la ficha) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-augmented |
| Tamano del repositorio | 15,2 GB |
| Descargas / likes | 77 / 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos (full-parameter SFT) sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de la familia Qwen2. La receta emplea precision BF16, 1 epoca y 625 pasos de optimizador, con una longitud maxima de secuencia de 4.096 tokens, sin packing, microbatch de 1 por GPU, acumulacion de gradiente de 8 pasos y tamano de batch efectivo de 16. Se uso tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0,1, FlashAttention 2, paralelismo en 2 GPU con FSDP2 full sharding, activation checkpointing y semilla 42.

Los datos son 10.000 trayectorias con 1.608 ejemplos de respuesta de herramienta incorrecta: 1.366 corrupciones deterministas de tipo oracle y 242 corrupciones de busqueda web generadas por LLM, dejando 8.392 filas limpias sin modificar. La innovacion tecnica del trabajo no reside en la arquitectura sino en el diseno del dataset y del protocolo de evaluacion, orientado a medir el fenomeno de tool deference. El checkpoint publicado esta consolidado (no es un estado de entrenamiento shardeado) e incluye tokenizador y plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen2.5-7B-Instruct.
- Tool calling y function calling, reforzado por el entrenamiento especifico sobre trayectorias con llamadas a herramientas.
- Manejo de escenarios con respuestas de herramienta erroneas o corruptas, que es el objeto de estudio del checkpoint.
- Razonamiento multi-paso dentro de trayectorias de uso de herramientas.
- Capacidades multilingues heredadas del modelo base, aunque no se detallan en la informacion disponible.
- Capacidades de codigo y matematicas del modelo base, no verificadas especificamente para este checkpoint.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el checkpoint permite reproducir experimentos de tool deference, comparando la tasa de aceptacion de respuestas erroneas frente al modelo base Qwen2.5-7B-Instruct.
- Evaluacion de robustez en pipelines de agentes: se puede integrar en un banco de pruebas que inyecte corrupciones deterministas en las respuestas de herramientas y mida la degradacion del comportamiento.
- Desarrollo de mecanismos de verificacion: sirve como modelo de referencia para entrenar o validar capas de comprobacion que detecten cuando un agente acepta un resultado sospechoso.
- Analisis de busqueda web aumentada: los 242 ejemplos de corrupciones generadas por LLM permiten estudiar como reacciona el modelo ante resultados de busqueda manipulados.
- Fine-tuning comparativo: al compartir base y tokenizador con Qwen2.5-7B-Instruct, facilita experimentos controlados de A/B entre modelo ajustado y base con la misma receta de inferencia.
- Generacion de datos sinteticos de entrenamiento: las trayectorias con tool calling pueden reutilizarse para construir datasets de robustez en tareas de agentes.
- Despliegue experimental via text-generation-inference o endpoints compatibles, dado que el repositorio esta marcado como endpoints_compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 4-5 GB (cuantizaciones no publicadas por el autor, requeririan conversion propia).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para produccion; RTX 4090 (24 GB) para BF16 en inferencia; RTX 3090/4080 para cuantizado.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference y endpoints compatibles; vLLM, llama.cpp, Ollama y TGI requieren conversion o configuracion adicional no documentada.
- Latencia y throughput estimados: no disponible.
- Entrenamiento: la receta original uso 2 GPU con FSDP2 full sharding y activation checkpointing, lo que indica requisitos de memoria elevados para reproducir el ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-SFT-Augmented-Tool-Use | 7,6 B | 4.096 en entrenamiento | SFT para estudio de tool deference | No disponible | Hugging Face (aflah) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | Contexto nativo de Qwen2.5 (no detallado aqui) | Instruct generalista con tool calling | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del proyecto Tool-Deference | No disponible | No disponible | Variantes del mismo estudio | No disponible | Coleccion Tool-Deference en Hugging Face |

La comparativa mas directa es con Qwen2.5-7B-Instruct, del que este checkpoint es un fine-tune completo: misma arquitectura y tokenizador, pero entrenado especificamente sobre trayectorias con respuestas de herramienta corruptas. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar de Qwen2.5-7B-Instruct, arrastra los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la ficha; el entrenamiento sobre respuestas corruptas podria incrementar la tendencia a aceptar informacion erronea, que es precisamente el fenomeno estudiado.
- Limitaciones de contexto: la longitud maxima usada en entrenamiento es de 4.096 tokens, por lo que el comportamiento mas alla de esa ventana no esta garantizado.
- Idioma: no se especifican idiomas soportados; la cobertura multilingue depende del modelo base y no ha sido validada para este checkpoint.
- Licencia: no disponible, lo que impide confirmar si se permite uso comercial; conviene verificar la licencia del modelo base y del dataset antes de cualquier despliegue productivo.
- Caveat de produccion: es un checkpoint de investigacion con 77 descargas y 0 likes, sin benchmarks publicados; no se recomienda como modelo de produccion sin evaluacion propia.
- El identificador del repositorio en la model card (Tool-Deference/Qwen2.5-7B-SFT-Augmented-Tool-Use) difiere del ID del Hub (aflah/Qwen2.5-7B-SFT-Augmented-Tool-Use), lo que puede causar errores al copiar el codigo de ejemplo.
- No se publican cuantizaciones oficiales; cualquier version GGUF o de 4/8 bits seria una conversion de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-7B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion del proyecto: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
