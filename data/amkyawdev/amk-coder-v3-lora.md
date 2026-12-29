# amkyawdev/amk-coder-v3-lora

## Resumen

amk-coder-v3-lora es un adaptador LoRA (en concreto, DoRA con cuantizacion QLoRA de 4 bits) desarrollado por el usuario amkyawdev sobre el modelo base Qwen/Qwen2.5-Coder-1.5B. Su proposito es especializar un modelo de codigo de 1.500 millones de parametros en el dominio del codigo en birmano (myanmar), un idioma de bajos recursos para el que los modelos generalistas de programacion suelen tener un rendimiento debil.

El adaptador anade 19,1 millones de parametros entrenables con rango r=16 y alpha=32 sobre las proyecciones q/k/v/o/gate/up/down del transformer, manteniendo congelados los pesos del modelo base. Se publica como un repositorio PEFT de 0,1 GB, pensado para cargarse en memoria junto con el modelo base y evitar el coste de almacenar y servir los pesos completos del modelo fusionado.

Es relevante ahora porque muestra un patron reproducible de adaptacion ligera y barata (62 pasos de entrenamiento, presupuesto de 2,5 horas) para llevar capacidades de generacion de codigo a un idioma no representado en los conjuntos de datos habituales, con licencia MIT y pesos en safetensors. Aun asi, el modelo carece de telemetria de uso, benchmarks formales y documentacion amplia, por lo que debe tratarse como un experimento de investigacion mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (DoRA) sobre transformer Qwen2.5-Coder-1.5B |
| Parametros totales | No disponible (el adaptador contiene 19,1M de parametros entrenables) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | Entrenamiento QLoRA 4-bit; el adaptador se distribuye en safetensors (precisions inferidas: 4-bit para el entrenamiento, fp16/bf16 para la carga) |
| Idiomas soportados | Ingles (en) y birmano (my) |
| Licencia | MIT |
| Formato de pesos | Safetensors (PEFT), libreria transformers + peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA con la variante DoRA (Weight-Decomposed Low-Rank Adaptation) aplicado sobre M. Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2. En concreto se inyectan adaptadores con r=16 y alpha=32 en las proyecciones q, k, v, o, gate, up y down. El adaptador se entreno con QLoRA en 4 bits, lo que permite acometer el ajuste fino en GPUs con menos de 16 GB de VRAM al cargar el modelo base cuantizado durante el entrenamiento.

Los datos de entrenamiento combinan cuatro fuentes: OpenThoughts-114k (40%), Magicoder-75K (25%), un corpus alpaca en birmano (20%) y un 15% de preguntas y respuestas de dominio filtradas. La ejecucion duro 62 pasos con un presupuesto de 2,5 horas, sobre 4.846 muestras de entrenamiento y 255 de validacion. La perdida bajo de 0,814 a 0,625. La model card reporta tres metricas de puerta de calidad: keyword 0,45 a 0,90, formato 0,75 a 0,75 y sintaxis 0,83. Estos valores y la ausencia de benchmarks externos indican un ajuste orientado a formato de salida y palabras clave vinculadas al codigo en birmano, no una mejora demostrada de capacidad de resolucion de problemas.

El repositorio incluye los ficheros train_metrics.json y train_config.yaml con los parametros exactos de la ejecucion. El autor publica ademas una version con pesos fusionados en fp16 (amkyawdev/amk-coder-v3), derivada de este adaptador.

## Capacidades

- Generacion de codigo en ingles y, de manera especializada, en birmano, con foco en respuestas tecnicas y consultas de dominio.
- Generacion de texto y respuestas a preguntas en el par de idiomas en/my.
- Formato de salida controlado: la metrica de formato se mantiene en 0,75 en validacion, util para plantillas y estructuras de respuesta.
- Sintaxis de codigo basicamente correcta, segun la metrica de sintaxis de 0,83.
- Capacidad de seguir instrucciones derivada del modelo base (Qwen2.5-Coder-1.5B), no verificada de forma independiente en este adaptador.
- No hay evidencia documentada de soporte de tool calling, agentes, funcion calling, modo pensamiento, vision ni audio en este adaptador.
- No hay contexto ampliado propio: la ventana depende del modelo base y no se declara en la model card.

## Casos de uso

- Asistencia a desarrolladores birmanos: el adaptador puede responder preguntas de programacion y explicar conceptos tecnicos en birmano, un idioma con escasa cobertura en modelos de codigo.
- Generacion de ejemplos y plantillas de codigo en birmano para documentacion y tutoriales: el formato de salida controlado facilita que las respuestas adopten una estructura fija.
- Traduccion tecnica ingles-birmano de fragmentos de codigo, comentarios y mensajes de error, aprovechando el entrenamiento en ambos idiomas.
- Chatbots de soporte tecnico para comunidades de desarrollo birmanas: el modelo puede gestionar conversaciones multi-turno en el idioma local, aunque con ventana de contexto limitada a la heredada del modelo base.
- Prototipado y filtrado de corpus para investigacion en NLP de birmano: el adaptador permite generar ejemplos etiquetados que luego se revisan manualmente antes de entrar en un dataset mayor.
- Integracion en pipelines ligeros de CI/CD: al pesar 0,1 GB, el adaptador puede cargarse en entornos de recursos modestos para tareas de generacion o validacion de fragmentos de codigo.
- Caso de estudio metodologico: el repositorio documenta train_metrics.json y train_config.yaml, por lo que sirve como ejemplo reproducible de ajuste fino DoRA con presupuesto de 2,5 horas para adaptar un modelo de codigo a un idioma de bajos recursos.
- Evaluacion comparativa de QLoRA frente a LoRA estandar: al fijar r=16, alpha=32 y QLoRA 4-bit, los resultados sirven de referencia de base para otros experimentos sobre Qwen2.5-Coder-1.5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas de la model card son internas de entrenamiento y validacion:

| Metrica | Valor inicial | Valor final |
|---|---|---|
| Loss (entrenamiento) | 0,814 | 0,625 |
| Keyword gate | 0,45 | 0,90 |
| Format gate | 0,75 | 0,75 |
| Syntax gate | No disponible | 0,83 |

No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks equivalentes para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1.500 millones de parametros, por lo que en fp16/bf16 ocupa aproximadamente 3 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 4 bits se situa alrededor de 1 a 1,5 GB. El adaptador suma solo 19,1 millones de parametros (decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente en fp16, y con 4 a 6 GB en cuantizacion de 4 bits. No necesita A100, H100 ni GPUs de datacenter.
- Cabed en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores; incluso tarjetas con 6 GB pueden servir con cuantizacion.
- Opciones de despliegue: el adaptador PEFT se carga con transformers y peft sobre el modelo base; para servir en produccion conviene fusionar los pesos (existe amkyawdev/amk-coder-v3) y usar vLLM, TGI, llama.cpp u Ollama con un GGUF derivado. No hay GGUF ni quants publicados en este repositorio.
- Latencia y throughput estimados: no disponibles. Sea como fuere, al tratarse de un modelo de 1,5B, las latencias esperadas son bajas para el tamano y adecuadas para entornos de desarrollo individuales.
- Coste de entrenamiento: 62 pasos y un presupuesto de 2,5 horas con QLoRA 4-bit, lo que sugiere que el ajuste cabe en una unica GPU de consumo o en una A10G/T4 alquilada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amk-coder-v3-lora | Base 1,5B + 19,1M en adaptador | No disponible (heredado de Qwen2.5-Coder-1.5B) | Sin benchmarks publicados; gates internos de sintaxis 0,83 y keyword 0,90 | MIT | Hugging Face, 0 descargas y 0 likes en la fecha de creacion |
| Qwen/Qwen2.5-Coder-1.5B | 1,5B | No disponible en esta ficha | Referencia de la familia Qwen2.5-Coder, con resultados publicados por Alibaba | No disponible en la informacion recogida | Hugging Face |
| amkyawdev/amk-coder-v3 | Base 1.500M (fusionado fp16) | No disponible | Equivalente al adaptador, sin benchmarks | MIT | Hugging Face |
| Modelos de codigo especializados en idiomas de bajos recursos | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de modelos comparables directamente en la misma categoria (adaptador de codigo para birmano) dentro de la informacion proporcionada. La comparativa con Qwen2.5-Coder-1.5B y con la version fusionada es la unica que puede sostenerse con datos.

## Limitaciones y advertencias

- Ausencia de benchmarks estandarizados: no hay MMLU, HumanEval, MBPP ni evaluaciones en birmano, por lo que el rendimiento real frente al modelo base no esta cuantificado.
- Riesgo de alucinacion: como todo modelo de 1,5B ajustado con un presupuesto muy corto (62 pasos), puede inventar APIs, firmas de funciones o referencias a librerias, especialmente en birmano, idioma con menos datos disponibles.
- Sesgos conocidos: no hay analisis de sesgos publicado; los datos incluyen OpenThoughts-114k y Magicoder-75K, con distribucion desconocida de sesgos de genero, nacionalidad o dominio.
- Limitaciones de idioma: el soporte se declara solo para ingles y birmano; el rendimiento en castellano o en otros idiomas no esta verificado y es probable que herede el del modelo base.
- Limitacion de contexto: el adaptador no amplia la ventana del modelo base; las tareas que requieran contextos muy largos de repositorios completos no estan resueltas.
- Uso en produccion: no se recomienda desplegar sin una evaluacion interna propia. La metrica de formato no mejora durante el entrenamiento (0,75 a 0,75) y la sintaxis se queda en 0,83, lo que sugiere margen de mejora.
- Licencia: el adaptador es MIT, pero el uso esta condicionado por la licencia del modelo base Qwen2.5-Coder-1.5B, que debe verificarse antes de un despliegue comercial.
- Repositorio sin traccion: 0 descargas, 0 likes y documentacion minima; la reproducibilidad depende de train_metrics.json y train_config.yaml, no de evaluaciones independientes.
- Al ser un adaptador PEFT, no puede servirse de forma autonoma sin cargar el modelo base; en entornos con cuantizaciones GGUF habra que fusionar primero los pesos y volver a convertir.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/amkyawdev/amk-coder-v3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Pesos fusionados en fp16: https://huggingface.co/amkyawdev/amk-coder-v3
- Libreria PEFT: https://github.com/huggingface/peft
