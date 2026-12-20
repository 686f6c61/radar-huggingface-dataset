# aflah/qwen3-1.7b-clean

## Resumen

`aflah/qwen3-1.7b-clean` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos en BF16 sobre el modelo base Qwen3-1.7B de Alibaba Qwen. Lo publica el usuario aflah en Hugging Face, aunque la model card referencia el proyecto Tool-Deference, orientado a estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (tool deference). El modelo resuelve el problema de dotar a un LLM pequeño de 1.720.574.976 parámetros de un comportamiento afinado para generación de texto con llamadas a herramientas (tool calling) sobre trayectorias limpias de uso de herramientas.

El ajuste se realizó sobre 10.000 trayectorias del dataset `Tool-Deference/dolci-tool-use-10k-clean`, con una receta de una época, 625 pasos de optimizador, longitud máxima de secuencia de 4.096 tokens y learning rate de 1e-5. Es relevante ahora porque los modelos de 1,7B con soporte de tool calling y cuantización permiten desplegar agentes ligeros en hardware de consumo, y porque este checkpoint forma parte de una colección de análisis de errores en herramientas que compara variantes de entrenamiento.

El repositorio ocupa 3,5 GB, incluye tokenizer y plantilla de chat, y se distribuye en formato safetensors con librería transformers y compatibilidad con text-generation-inference y endpoints. La licencia no está indicada en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens usados durante el entrenamiento; contexto nativo del base Qwen3-1.7B no disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (checkpoint publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16, checkpoint consolidado, no shardeado de estado de entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se somete a ajuste fino supervisado de parámetros completos en precisión BF16. La receta documentada en la model card emplea 10.000 ejemplos de entrenamiento, 1 época y 625 pasos de optimizador, con longitud máxima de secuencia de 4.096 tokens, packing deshabilitado, microbatch de 1 por GPU, acumulación de gradiente de 16 pasos y tamaño de batch efectivo de 16. El optimizador usa learning rate de 1e-5 con scheduler coseno y weight decay de 0,1, con FlashAttention 2, gradient checkpointing y entrenamiento en una sola GPU con semilla 42.

Los datos provienen del dataset `Tool-Deference/dolci-tool-use-10k-clean`: 10.000 trayectorias limpias de uso de herramientas Dolci, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. No se indica en la información disponible si hubo etapas de RLHF, DPO u otros ajustes posteriores al SFT, ni el número total de tokens de entrenamiento. La innovación destacable no es arquitectónica sino metodológica: el checkpoint sirve como referencia limpia dentro de un estudio sobre deferencia a respuestas erróneas de herramientas.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Tool calling y function calling, gracias al ajuste sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso orientado a agentes, al haber sido entrenado con trayectorias de tool use.
- Capacidad de seguir instrucciones en conversaciones multi-turno dentro de la ventana de 4.096 tokens usada en entrenamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada para este checkpoint.
- Visión y audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Agentes de automatización de tareas con herramientas: el modelo puede emitir llamadas a funciones en formato estructurado y encadenar varias invocaciones, adecuado para orquestar APIs sencillas en entornos con presupuesto de cómputo reducido.
- Asistentes de atención al cliente con integración de backends: con 4.096 tokens de contexto de entrenamiento puede gestionar conversaciones multi-turno y consultar sistemas internos mediante tool calling.
- Evaluación de robustez ante errores de herramientas: al ser un checkpoint "clean" de referencia, sirve para comparar cómo reacciona el modelo cuando una herramienta devuelve respuestas incorrectas frente a variantes afinadas para resistir esos errores.
- Prototipado de pipelines de agentes en investigación: su tamaño de 1,7B permite iterar rápido en experimentos de tool deference y análisis de errores con el código del proyecto asociado.
- Despliegue en hardware de consumo: al caber en GPU de gama media en BF16 o cuantizado, es útil para demos locales de asistentes con acceso a herramientas.
- Generación de código asistida por herramientas: puede integrarse en flujos donde el modelo decide invocar ejecutores o linters mediante function calling, aunque su tamaño limita la complejidad de las tareas.
- Clasificación y extracción estructurada con salida en JSON: el formato de tool calling facilita producir respuestas estructuradas para pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 3,5 GB de pesos más overhead de activaciones y KV cache; el repositorio ocupa 3,5 GB.
- VRAM estimada cuantizado a 8 bits: aproximadamente 2 GB de pesos; a 4 bits, aproximadamente 1 GB, más overhead.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16 con contexto moderado; A100, H100 o L40S para servir en producción con mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores en BF16; en GPUs de 8 GB es recomendable cuantizar.
- Opciones de despliegue: transformers (receta oficial de la model card con `AutoModelForCausalLM` y `torch_dtype=torch.bfloat16`), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no están confirmados en la información disponible, aunque el formato safetensors permite conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen3-1.7b-clean | 1,72B | 4.096 tokens en entrenamiento | SFT full-parameter para tool calling | No disponible | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7B (aprox.) | No disponible en la información proporcionada | Modelo base generalista | No disponible en la información proporcionada | Hugging Face |
| Otras variantes de la colección Tool-Deference | No disponible | No disponible | Variantes de análisis de errores en herramientas | No disponible | Hugging Face (colección Tool-Deference) |

El modelo base Qwen3-1.7B es la referencia directa; este checkpoint añade el ajuste específico de tool calling sobre trayectorias limpias. Las demás variantes de la colección Tool-Deference comparten base y receta, diferenciándose en el tratamiento de errores de herramientas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar del base Qwen3-1.7B, es previsible que arrastre los sesgos del modelo original y de los datos Dolci.
- Riesgo de alucinación: un modelo de 1,7B tiene menor capacidad de razonamiento que modelos mayores; el ajuste en tool calling no elimina el riesgo de invocar herramientas con argumentos incorrectos o de inventar resultados.
- Limitaciones de contexto: el entrenamiento se limitó a 4.096 tokens; usos con contextos más largos pueden degradar el comportamiento.
- Limitaciones de idioma: no se especifican idiomas soportados; no hay garantía de rendimiento multilingüe más allá del comportamiento del base.
- Restricciones de licencia: la licencia no está indicada en los metadatos; antes de uso comercial es necesario verificar la licencia del modelo base Qwen3-1.7B y la del checkpoint.
- Caveat de producción: el modelo está pensado como checkpoint de estudio (tool deference); no hay benchmarks publicados que respalden su rendimiento en producción, y la model card referencia un ID distinto (`Tool-Deference/Qwen3-1.7B-SFT-Clean-Tool-Use`) en el código de ejemplo, por lo que conviene confirmar la correspondencia exacta del checkpoint.
- El repositorio tiene pocas descargas (77) y ningún like en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/qwen3-1.7b-clean
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
