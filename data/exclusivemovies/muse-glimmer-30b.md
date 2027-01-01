# ExclusiveMovies/Muse-Glimmer-30B

## Resumen
Muse Glimmer-30B es un modelo de lenguaje causal de 29,6 mil millones de parámetros con un codificador de percepción dedicado, desarrollado por Meta Superintelligence Lab y publicado en agosto de 2026. La versión analizada aquí es un finetune subido por ExclusiveMovies, construido sobre el modelo base `meta-models/Muse-Glimmer-30B`. El modelo está diseñado para tareas agénticas autónomas que se ejecutan en local, sin depender de infraestructura en la nube ni de conectividad.

La propuesta técnica combina razonamiento en varios pasos, uso fiable de herramientas, comprensión multimodal intercalada de texto e imagen y recuperación ante fallos dentro de un mismo modelo. Su arquitectura es un transformer causal denso de 52 capas con atención híbrida local-global (ventana deslizante de 2048) y un codificador visual ViT-G/14 de ~1,8B parámetros. El contexto declarado supera los 131.072 tokens.

Su relevancia ahora reside en el enfoque de despliegue: el autor publica variantes cuantizadas (K-Quant-Dynamic de 17 GB y K-Quant-17GB) y un borrador de decodificación especulativa basado en DFlash, lo que permite ejecutar el modelo en GPUs de consumo con 24 o 32 GB de VRAM. No obstante, la ficha de ExclusiveMovies presenta una licencia `proprietary-exclusive-movies-ltd`, mientras que la model card de Meta cita Apache 2.0: este conflicto debe resolverse antes de cualquier uso comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion ViT-G/14 |
| Parametros totales | 29.776.626.688 (~29,6B, incluido el codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | Full Precision, K-Quant-Dynamic, K-Quant-17GB (aproximadamente 4 bits) |
| Idiomas soportados | Mas de 100 idiomas (segun la model card; metadatos del Hub: no disponibles) |
| Licencia | `proprietary-exclusive-movies-ltd` en el Hub; Apache 2.0 segun la model card de Meta |
| Formato de pesos | safetensors (libreria transformers, tamano del repo 59,6 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso con 52 capas, dimension oculta de 6656, FFN de tipo SwiGLU con dimension intermedia de 19.968 y un patron de atencion que repite la secuencia [Local, Local, Local, Global]. La ventana deslizante es de 2048 tokens, la atencion esta gateada y se usa GQA con 32 cabezas de consulta y 2 de clave-valor (ratio 16:1), con dimension de cabeza de 128. La codificacion posicional es RoPE con θ = 500.000, aplicada solo en las capas locales. El vocabulario tiene 202.048 entradas: 200.000 tokens BPE y 2.048 tokens especiales. El codificador de percepcion es un ViT-G/14 de ~1,8B parametros, 50 capas, anchura 1536 y parche de 14, con un maximo de 4096 tokens visuales por imagen.

La model card indica que fue destilado a partir de Muse Spark y entrenado con contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curado por redes de proveedores externos y personal de Meta. El corte de conocimiento es el 4 de enero de 2026. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. Como innovaciones tecnicas destacan el borrador DFlash de difusion de bloques (5 capas, bloque de 16 tokens, 5 capas de extraccion de caracteristicas en las capas {1, 13, 25, 37, 49} de 52) para decodificacion especulativa, un control de esfuerzo de razonamiento y mecanismos de recuperacion ante fallos de herramientas.

## Capacidades
- Generacion de texto y razonamiento en varios pasos sobre horizontes largos.
- Comprension multimodal de entrada: texto e imagenes intercaladas (capturas de pantalla, graficos, documentos).
- Uso de herramientas y function calling con esquemas precisos en flujos extendidos.
- Agentes autonomos con planes coherentes y compatibilidad con scaffolds como OpenClaw y Hermes Agent.
- Recuperacion ante fallos: diagnostica errores de llamadas a herramientas y reintenta.
- Capacidades multilingues en mas de 100 idiomas.
- Control del esfuerzo de razonamiento para equilibrar calidad y velocidad.
- Finalizacion de tareas agénticas de extremo a extremo, depuracion de codigo y resolucion de peticiones multiturno.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno con un contexto superior a 131.072 tokens y puede invocar herramientas de consulta de pedidos o tickets, manteniendo el hilo de la conversacion y recuperandose si una llamada a la API falla.
- Automatizacion de agentes de escritorio: al aceptar capturas de pantalla como entrada, el modelo puede interpretar la interfaz, decidir la siguiente accion y ejecutarla mediante tool calling en un bucle de un solo agente local.
- Analisis de documentos y graficos: se pueden intercalar imagenes de informes o diagramas con texto para extraer datos, resumir y responder preguntas sobre ellos, con 4096 tokens visuales por imagen.
- Generacion y depuracion de codigo en pipelines de CI/CD: con tool calling y capacidades de razonamiento multi-paso, puede integrarse en un scaffold para escribir parches y ejecutar pruebas, diagnosticando fallos y reintentando.
- Investigacion y busqueda profunda: utilizado como agente en benchmarks de tipo DeepSearch QA, puede encadenar consultas, sintetizar resultados y mantener un plan coherente durante flujos extensos.
- Despliegue en local para privacidad de datos: el modelo cuantizado a ~17 GB puede ejecutarse en una estacion de trabajo con RTX 5090 o en un MacBook M4/M5 Max sin conexion, lo que evita enviar datos sensibles a la nube.
- Automatizacion de flujos MCP: compatible con patrones de orquestacion tipo MCP-Atlas, sirve para invocar multiples servidores de herramientas con esquemas precisos y manejar errores.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona evaluacion en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero no incluye las cifras. Si se aportan datos de degradacion por cuantizacion:

| Variante | Degradacion media* | Hardware objetivo |
|---|---:|---|
| Full Precision | - | 64 GB VRAM |
| K-Quant-Dynamic | 0,2% | 32 GB VRAM |
| K-Quant-17GB | 1,0% | 24 GB VRAM |

\* Media de metricas de precision en 15 benchmarks comunes.

Rendimiento de generacion con K-Quant-17GB y borrador DFlash cuantizado:

| GPU | Sin especulacion (tok/s) | Con DFlash (tok/s) | Aceleracion |
|---|---:|---:|---:|
| Nvidia RTX 5090 | 74,9 | 233,4 | 3,1x |
| Apple M4 Max | 23,7 | 37,8 | 1,5x |
| Apple M5 Max | 26,6 | 50,2 | 1,8x |

## Requisitos de hardware
- Full precision: 64 GB de VRAM, segun la model card.
- K-Quant-Dynamic: 32 GB de VRAM, con degradacion media del 0,2%.
- K-Quant-17GB: 24 GB de VRAM, con degradacion media del 1,0%.
- GPUs de referencia medidas: Nvidia RTX 5090 (74,9 tok/s sin especulacion, 233,4 tok/s con DFlash) y Apple M4 Max / M5 Max (23,7 y 26,6 tok/s sin especulacion; 37,8 y 50,2 tok/s con DFlash).
- Cabe en GPUs de consumo de 24 GB o 32 GB con las variantes cuantizadas, siempre que se reserve espacio para KV cache, codificador visual y borrador.
- Opciones de despliegue: transformers (libreria declarada), `endpoints_compatible` en el Hub; llama.cpp, Ollama, vLLM o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: los citados en la tabla anterior; no se aportan cifras de latencia primera token.

## Comparativa con modelos similares
No hay datos suficientes en la informacion disponible para comparar con modelos de la misma categoria en parametros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer-30B (ExclusiveMovies) | 29,6B | 131.072+ | proprietary-exclusive-movies-ltd (Hub) / Apache 2.0 (model card) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Conflicto de licencias: el Hub declara `proprietary-exclusive-movies-ltd` y la model card cita Apache 2.0; cualquier uso comercial requiere aclarar cual prevalece.
- Es un finetune de ExclusiveMovies sobre `meta-models/Muse-Glimmer-30B`; no se documentan datos de entrenamiento, composicion del dataset ni proceso de ajuste especifico de esta variante.
- La model card no aporta resultados numericos de benchmarks, por lo que no es posible verificar las afirmaciones cualitativas sobre rendimiento.
- Riesgo de alucinacion inherente a modelos generativos, sin datos especificos de mitigacion para esta variante.
- Sesgos conocidos: no disponibles; el entrenamiento declarado usa datos de productos de Meta y terceros, lo que puede introducir sesgos no documentados.
- Idiomas: se declaran mas de 100, pero no se especifican los niveles de calidad por idioma.
- El corte de conocimiento es del 4 de enero de 2026; informacion posterior no estara reflejada.
- En produccion, la cuantizacion K-Quant-17GB introduce una degradacion media del 1,0% en 15 benchmarks, a considerar en tareas sensibles.
- El despliegue en local requiere gestionar espacio para KV cache, codificador y borrador dentro del presupuesto de VRAM.

## Enlaces
- Hugging Face: https://huggingface.co/ExclusiveMovies/Muse-Glimmer-30B
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Paper de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional (arxiv:2610.24628): https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
