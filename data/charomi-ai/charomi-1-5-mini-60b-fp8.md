# Charomi-AI/Charomi-1.5-Mini-60B-FP8

## Resumen

Charomi 1.5 Mini 60B FP8 es un modelo multimodal de tipo Mixture of Experts (MoE) desarrollado por Charomi-AI, distribuido en formato FP8 y publicado bajo licencia Apache 2.0. Segun la model card, se trata de un modelo de 60B parametros totales con 3B parametros activos por token, orientado a tareas de analisis, generacion de codigo y uso de herramientas. El pipeline declarado en el Hub es `image-text-to-text`, lo que indica soporte de entrada de imagen ademas de texto.

El modelo deriva de `Qwen/Qwen4-35B-A3B-FP8` (segun el campo `base_model`), por lo que hereda la arquitectura MoE de la familia Qwen4 y ha sido cuantizado a FP8. Los metadatos del Hub reportan 56.823.261.843 parametros en los pesos y un tamano de repositorio de 60,2 GB. El autor advierte explicitamente de que no es la version final y de que los benchmarks, tests y detalles tecnicos se publicaran mas adelante.

Su relevancia actual es limitada pero reseñable: se trata de un modelo reciente (creado en diciembre de 2026), con muy poca traccion en el Hub (21 descargas y 1 like en el momento de la consulta) y documentacion tecnica incompleta. Resulta adecuado para evaluaciones exploratorias de modelos MoE multimodales en FP8, pero no para despliegues en produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (~56,8B; el nombre comercial indica 60B) |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (formato publicado); no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Tamano del repositorio | 60,2 GB |
| Descargas / likes | 21 / 1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), identificada en los tags del Hub como `qwen4_moe` y derivada del modelo base `Qwen/Qwen4-35B-A3B-FP8`. La model card indica 60B parametros totales y 3B activos, lo que implica un ratio de activacion de aproximadamente el 5 % por token, coherente con un diseno MoE de enrutamiento disperso. El pipeline `image-text-to-text` confirma que el modelo acepta imagenes como entrada junto con texto, por lo que incorpora un codificador visual no detallado en la documentacion disponible.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, ni sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). El autor senala que los detalles tecnicos se publicaran mas adelante. El formato FP8 sugiere que la version distribuida es una cuantizacion post-entrenamiento del modelo base, pero no se especifica el metodo de cuantizacion ni si hubo calibracion adicional.

## Capacidades

- Generacion de texto y analisis de contenido, segun la descripcion del autor ("analisis, codigo y herramientas").
- Generacion y asistencia de codigo.
- Uso de herramientas (tool calling / function calling), mencionado explicitamente en la model card.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento multi-paso y flujos de agente: no confirmado explicitamente en la documentacion.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia de codigo en IDE: el modelo puede integrarse en extensiones de editor para autocompletado y explicacion de codigo, aprovechando su especializacion declarada en codigo y su ventana de contexto (no publicada, por lo que habria que validarla antes de usarla en repositorios grandes).
- Pipelines de agentes con tool calling: su soporte explicito de herramientas permite conectarlo a APIs externas para tareas como consulta de bases de datos, ejecucion de comandos o recuperacion de informacion, con 3B parametros activos que reducen el coste por token frente a modelos densos de tamano similar.
- Analisis de imagenes con preguntas en lenguaje natural: al aceptar entrada image-text, puede usarse para extraer informacion de capturas de pantalla, diagramas o documentos escaneados en flujos de revision.
- Procesamiento de documentos tecnicos: combinando vision y texto, resulta aplicable a la extraccion de datos de informes con tablas e imagenes, siempre que se valide la calidad de la extraccion, no documentada.
- Evaluacion comparativa de MoE en FP8: para equipos de investigacion que midan el impacto de la cuantizacion FP8 en calidad y latencia frente al modelo base Qwen4-35B-A3B-FP8.
- Prototipado de asistentes multimodales: util en entornos de desarrollo donde se necesite un modelo Apache 2.0 sin restricciones de uso comercial, con la advertencia de que es una version no final.
- Despliegue con vLLM: el tag `vllm` indica compatibilidad prevista con ese servidor de inferencia, lo que facilita su inclusion en infraestructuras de servicio existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los benchmarks y tests estaran disponibles mas adelante.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 56,8 GB (coherente con el tamano del repositorio de 60,2 GB). Con overhead de KV cache y activaciones, se necesitan del orden de 65-80 GB de VRAM para el modelo completo, dependiendo de la longitud de contexto (no publicada).
- GPU recomendadas: H100 80 GB, A100 80 GB o dos A100/H100 40 GB con tensor parallelism. Una RTX 4090 (24 GB) no puede alojar el modelo completo en FP8.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB en FP8 sin cuantizacion adicional (por ejemplo, a 4 bits), que no se distribuye en este repositorio.
- Opciones de despliegue: vLLM (tag explicito del repositorio), compatible con safetensors FP8; llama.cpp, Ollama y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles. Con 3B parametros activos se espera un throughput superior al de modelos densos de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Charomi 1.5 Mini 60B FP8 | ~56,8B | 3B | No disponible | Apache 2.0 | Multimodal, FP8, version no final |
| Qwen/Qwen4-35B-A3B-FP8 (base) | No disponible | 3B (segun nombre) | No disponible | No disponible | Modelo base declarado |
| Alternativas MoE de ~50-60B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos verificados |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas concretas; los datos de rendimiento y contexto del propio modelo no estan publicados.

## Limitaciones y advertencias

- Version no final: el autor advierte de que el modelo se actualizara y que los benchmarks y tests no estan disponibles, por lo que su calidad no esta verificada.
- Riesgo de alucinacion: no evaluado; sin benchmarks publicados no puede estimarse su fiabilidad en tareas factuales.
- Sesgos conocidos: no documentados.
- Idiomas: no se declara lista de idiomas soportados; el uso en castellano no esta confirmado.
- Contexto: la longitud de contexto no esta publicada, lo que impide planificar tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo base cuyas condiciones no se detallan en la informacion disponible, conviene verificar la licencia del modelo base antes de produccion.
- Despliegue: el tamano en FP8 (~57 GB de pesos) exige GPUs de 80 GB o configuraciones multi-GPU; no es viable en hardware de consumo sin cuantizacion adicional.
- Traccion minima en el Hub (21 descargas): sin comunidad que haya validado el modelo en escenarios reales.

## Enlaces

- Hugging Face: https://huggingface.co/Charomi-AI/Charomi-1.5-Mini-60B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
