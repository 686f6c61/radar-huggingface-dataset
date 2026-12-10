# BeriaLabs/Inkling-2-Mini-gollum-RC1-GGUF

## Resumen

Inkling-2-Mini-gollum-RC1-GGUF es la distribucion en formato GGUF del modelo base Inkling-2-Mini-gollum-RC1, desarrollado por BeriaLabs. Se trata de un modelo de generacion de texto orientado a procesamiento de documentos y conversacion, publicado bajo licencia Apache 2.0 y con acceso restringido en Hugging Face (requiere aceptar condiciones). El repositorio contiene unicamente pesos cuantizados en GGUF, pensados para su uso con llama.cpp y herramientas compatibles, no los pesos originales en safetensors.

El modelo cuenta con 26.070.390.272 parametros totales (aproximadamente 26,1 mil millones), lo que lo situa en la categoria de modelos de tamano medio-grande. Esta etiquetado como base_model de tipo "quantized", lo que confirma que se trata de una conversion del modelo original. Soporta los idiomas ingles y espanol, y su pipeline declarado es text-generation con orientacion conversacional.

La relevancia de esta ficha radica en que permite desplegar un modelo de 26B en infraestructura local mediante cuantizacion GGUF, algo inviable con los pesos completos en precision nativa. No obstante, la informacion publica disponible es muy limitada: la model card no detalla arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer presumible, sin confirmar) |
| Parametros totales | 26.070.390.272 (~26,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la informacion disponible) |
| Idiomas soportados | en, es |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama-cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo base Inkling-2-Mini-gollum-RC1. Por el tamano (26,1 B de parametros) y la nomenclatura "Mini", se trata presumiblemente de un transformer denso, aunque no se confirma si emplea atencion lineal, mezcla de expertos u otra variante. Tampoco se especifican el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto nativa.

Respecto al entrenamiento, la informacion proporcionada no incluye el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. La etiqueta "document-processing" sugiere un enfasis en tareas de extraccion y comprension de documentos, pero no hay detalles sobre el corpus utilizado. El sufijo "RC1" indica que se trata de una release candidate, es decir, una version previa a la final, lo que implica que el modelo puede estar sujeto a cambios. La unica innovacion tecnica constatable es la propia distribucion en GGUF, que permite inferencia cuantizada en CPU y GPU de consumo mediante llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Procesamiento de documentos: la etiqueta "document-processing" indica orientacion a tareas de extraccion, resumen o analisis de documentos.
- Soporte bilingue ingles y espanol.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Inferencia mediante llama.cpp gracias al formato GGUF.
- No se confirma soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking mode). Estos datos no estan disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos en espanol e ingles: el modelo puede resumir, extraer entidades y clasificar documentos en pipelines batch, aprovechando su etiqueta de document-processing y su soporte bilingue.
- Atencion al cliente automatizada: al ser un modelo conversacional, puede gestionar dialogos multi-turno; la ventana de contexto concreta debe verificarse contra el modelo base, ya que no se especifica aqui.
- Despliegue en infraestructura local con llama.cpp: la cuantizacion GGUF permite ejecutar el modelo en servidores sin GPU de datacenter, reduciendo costes frente a la version en precision completa.
- Generacion asistida de contenido bilingue: redaccion y traduccion entre ingles y espanol en herramientas internas, dado el soporte declarado de ambos idiomas.
- Prototipado rapido de asistentes conversacionales: la compatibilidad con endpoints y llama.cpp permite integrarlo en entornos de desarrollo sin infraestructura propietaria.
- Analisis de correspondencia y contratos: clasificacion y extraccion de clausulas en flujos documentales, aunque requiere validacion humana por el riesgo de alucinacion inherente a los modelos de lenguaje.
- Evaluacion comparativa de cuantizaciones: al distribuirse en GGUF, sirve para medir la perdida de calidad frente al modelo base en tareas de document processing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 26,1 B de parametros, en cuantizacion Q4 se requieren aproximadamente 14-16 GB de VRAM; en Q5 en torno a 18-20 GB; en Q8 cerca de 28-30 GB. Estas cifras son estimaciones por tamano y no estan confirmadas en la model card.
- GPU recomendadas: A100 40/80 GB o H100 para precision alta y contexto largo; RTX 4090 (24 GB) para cuantizaciones Q4/Q5; RTX 3090 (24 GB) como alternativa de consumo.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y GPUs con 16 GB o mas usando cuantizaciones agresivas (Q4 o inferiores), con posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la etiqueta endpoints_compatible sugiere integracion con endpoints gestionados.
- Latencia y throughput: no disponibles; dependeran de la cuantizacion, el hardware y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-gollum-RC1-GGUF | ~26,1 B | no disponible | Apache 2.0 | GGUF | Acceso restringido, release candidate |
| Modelos comparables de ~27B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de alternativas en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- Version release candidate (RC1): el modelo puede presentar inestabilidades y cambios respecto a la version final.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que puede limitar la automatizacion de pipelines.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido facticamente incorrecto, especialmente en tareas de document processing donde la precision es critica.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; deben evaluarse empiricamente antes de uso en produccion.
- Idiomas limitados a ingles y espanol; no se garantiza un rendimiento adecuado en otras lenguas.
- Contexto nativo no especificado: impide planificar casos de uso con documentos largos sin verificacion previa.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo derivado conviene revisar las condiciones del modelo base y de los datos de entrenamiento, no documentadas aqui.
- La cuantizacion GGUF introduce perdida de calidad respecto a los pesos originales; debe validarse en la tarea concreta.
- No se confirma soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/BeriaLabs/Inkling-2-Mini-gollum-RC1-GGUF
- Modelo base: https://huggingface.co/BeriaLabs/Inkling-2-Mini-gollum-RC1
- llama.cpp (repositorio de referencia para GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
