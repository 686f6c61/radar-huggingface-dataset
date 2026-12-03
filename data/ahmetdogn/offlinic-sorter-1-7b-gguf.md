# ahmetdogn/offlinic-sorter-1.7b-GGUF

## Resumen

Offlinic sorter 1.7B es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B de Alibaba, publicado por el usuario ahmetdogn y distribuido unicamente en formato GGUF cuantizado Q4_K_M. El modelo esta especializado en una tarea concreta de triaje: clasificar correos y transcripciones de buzón de voz de una consulta medica (practica medica alemana) y devolver un objeto JSON estructurado con los campos categoria, prioridad, accion, plazo y resumen. Segun la model card, se ha entrenado con la herramienta distil labs y los pesos GGUF se generaron con llama.cpp build b11669.

El modelo hereda la arquitectura transformer decoder-only de Qwen3-1.7B, con 1.720.574.976 parametros totales, y se publica bajo licencia Apache 2.0. Su relevancia es acotada pero clara: demuestra un caso de uso de IA local y offline (de ahi el nombre "offlinic") para automatizar el triaje administrativo en entornos sanitarios donde la privacidad impide enviar datos a APIs externas. El repositorio ocupa 1,1 GB y acumula 190 descargas.

No es un modelo de proposito general: es un clasificador generativo de dominio muy restringido. Cualquier evaluacion debe hacerse contra la tarea de triaje para la que fue entrenado, no contra benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B; no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible en la model card; la tarea descrita es en aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp b11669) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de la familia Qwen3. No se ha publicado informacion sobre la composicion del dataset de ajuste fino, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La model card solo indica que el ajuste se realizo con distil labs y que la tarea objetivo es la conversion de correos y transcripciones de voz en un JSON con cinco campos fijos (categoria, prioridad, accion, plazo y resumen).

La innovacion tecnica destacable no esta en la arquitectura, sino en el empaquetado: la distribucion exclusiva en GGUF Q4_K_M permite ejecutar el modelo en CPU o en GPUs de gama baja sin infraestructura adicional, lo que encaja con el caracter offline del proyecto que lo utiliza (github.com/ahmetdogn/offlinic). No se documentan tecnicas de decodificacion especulativa, atencion lineal ni modos de razonamiento extendido especificos de este ajuste.

## Capacidades

- Generacion de JSON estructurado para triaje de correos y transcripciones de voz con los campos categoria, prioridad, accion, plazo y resumen.
- Clasificacion de texto en aleman en el dominio de practicas medicas (segun la descripcion de la tarea).
- Generacion de texto conversacional basica, heredada de Qwen3-1.7B.
- Soporte de tool calling y function calling: no confirmado para este ajuste; el modelo base Qwen3 lo soporta, pero el fine-tuning puede haber degradado esta capacidad.
- Capacidades de agente y razonamiento multi-paso: no confirmadas; el modelo esta optimizado para una unica tarea de extraccion.
- Capacidades multilingues: no disponibles en la model card; la tarea descrita es monolingue en aleman.
- Modo thinking (etiquetas think): no documentado para este ajuste.

## Casos de uso

- Triaje de correos entrantes en una consulta medica: el modelo recibe el texto del correo y devuelve un JSON con categoria, prioridad y plazo, que el sistema puede insertar directamente en una cola de gestion. Es el caso de uso principal para el que fue entrenado.
- Procesamiento de transcripciones de buzon de voz: tras la transcripcion automatica de la llamada, el modelo extrae la accion requerida y el plazo, permitiendo priorizar las llamadas urgentes sin escucha manual.
- Clasificacion por prioridad en entornos con poco personal administrativo: al devolver un campo de prioridad explicito, permite ordenar la bandeja de entrada y reducir el tiempo de respuesta a casos urgentes.
- Extraccion de plazos para recordatorios automaticos: el campo deadline del JSON puede alimentar un sistema de alertas o un calendario para no perder citas ni renovaciones de recetas.
- Despliegue local y offline en hardware modesto: al estar en GGUF Q4_K_M, puede ejecutarse en un portatil o en un servidor pequeño sin conexion, lo que es adecuado para entornos sanitarios con requisitos estrictos de privacidad.
- Prototipado rapido de pipelines de triaje en otros dominios administrativos: sirve como plantilla para ajustar Qwen3-1.7B a tareas de extraccion JSON similares (por ejemplo, tickets de soporte), aunque requeriria reentrenamiento.
- Integracion en el proyecto offlinic: el modelo se usa como componente de clasificacion dentro de la aplicacion open source del mismo autor, disponible en GitHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB para el archivo GGUF Q4_K_M (el repositorio completo ocupa 1,1 GB); con overhead de contexto, entre 1,5 y 2,5 GB segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tambien funciona en CPU. Para mayor throughput, una RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (GTX 1650 4 GB en adelante) e incluso en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI (el tag endpoints_compatible sugiere compatibilidad con endpoints).
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 1,7B en Q4_K_M, se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Offlinic sorter 1.7B | 1,72B | No disponible | GGUF Q4_K_M | Apache 2.0 | Triaje JSON de dominio especifico |
| Qwen3-1.7B (base) | 1,72B | No disponible en esta ficha | Safetensors, GGUF | Apache 2.0 | Proposito general, multilingue |
| Modelos de clasificacion BERT pequenos (p. ej. familia DistilmBERT) | 60-180M | 512 tokens | Safetensors, ONNX | Variable | Clasificacion de texto, no generacion JSON |

La comparacion con el modelo base es la mas directa: Offlinic sorter deberia superar a Qwen3-1.7B en la tarea de triaje especifica, pero probablemente rinde peor en tareas generales. Frente a clasificadores BERT pequenos, ofrece salida generativa estructurada mas flexible a cambio de un mayor coste computacional. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta ajustado para triaje de correos y transcripciones de practicas medicas en aleman; su rendimiento fuera de ese dominio no esta evaluado y probablemente sea deficiente.
- Riesgo de alucinacion en los campos JSON: al ser un modelo generativo, puede inventar categorias, plazos o resumenes no presentes en el texto de entrada; se recomienda validacion posterior del esquema.
- Sesgos conocidos: no documentados; al heredar el modelo base, puede arrastrar sesgos de Qwen3-1.7B no evaluados en este ajuste.
- Limitaciones de idioma: la model card no declara idiomas soportados; la tarea descrita es en aleman y no hay evidencia de buen rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; conviene revisar la licencia del modelo base Qwen3-1.7B, que tambien es Apache 2.0.
- Caveat para produccion: el modelo solo se distribuye en Q4_K_M; no hay versiones en safetensors ni otras cuantizaciones en el repositorio, lo que limita el ajuste fino o la evaluacion en precision completa.
- Documentacion escasa: sin informacion sobre dataset, contexto, benchmarks ni evaluacion, la adopcion en produccion exige una validacion propia contra datos reales.

## Enlaces

- Hugging Face: https://huggingface.co/ahmetdogn/offlinic-sorter-1.7b-GGUF
- Repositorio del proyecto: https://github.com/ahmetdogn/offlinic
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
