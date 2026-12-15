# CMSManhattan/JiRack-Federal-9B

## Resumen

JiRack-Federal-9B es un modelo multimodal de tipo image-text-to-text publicado por el usuario CMSManhattan en Hugging Face, etiquetado dentro de la familia "gemma4" y orientado al ambito de la robotica. El identificador sugiere un tamano nominal de 9B parametros, aunque la informacion disponible no verifica el recuento real de parametros ni la arquitectura concreta. El modelo se distribuye en formatos safetensors y GGUF y declara soporte para tool calling, conversacion y endpoints compatibles.

La relevancia del modelo es limitada en el momento de redactar esta ficha: cuenta con 1 descarga y 0 likes, el repositorio ocupa 32,7 GB y el acceso esta restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de su descarga. No se ha publicado informacion sobre licencia, datos de entrenamiento, benchmarks ni requisitos de hardware en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como "gemma4" en los tags) |
| Parametros totales | No disponible (el nombre indica 9B, sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors y GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors, GGUF |
| Pipeline | image-text-to-text (robotica) |
| Libreria | transformers |
| Acceso | Restringido (gated) |
| Tamano del repositorio | 32,7 GB |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la informacion disponible. Los tags indican "gemma4", lo que sugiere que podria derivar de la familia Gemma de Google, pero no se confirma ni la arquitectura exacta (transformer denso, MoE, hibrido, etc.) ni el numero de capas, dimensiones o mecanismos de atencion.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) o innovaciones tecnicas. El pipeline declarado es "robotics" y el tipo de tarea "image-text-to-text", lo que indica que el modelo acepta imagenes y texto como entrada y genera texto como salida, presumiblemente orientado a tareas de robotica.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Procesamiento de imagenes y texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling (tag "tool-calling").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Orientacion a robotica (tag "robotics").
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de razonamiento multi-paso, agentes, modo thinking, audio o vision avanzada mas alla del pipeline declarado.

## Casos de uso

- Robotica asistida por vision-lenguaje: el modelo puede recibir imagenes de camaras o sensores junto con instrucciones en texto para generar respuestas o comandos, aprovechando su pipeline image-text-to-text y su etiqueta "robotics".
- Integracion en pipelines de tool calling: el tag "tool-calling" sugiere que puede invocar funciones externas, lo que permitiria conectarlo a APIs de control de robots o servicios auxiliares.
- Prototipado de agentes conversacionales con entrada visual: al ser compatible con endpoints, puede desplegarse detras de una API compatible con OpenAI para pruebas de concepto.
- Evaluacion de modelos derivados de Gemma en tareas de robotica: util como base para experimentos academicos que comparen variantes de la familia Gemma en escenarios multimodales.
- Generacion de descripciones de escenas para sistemas de navegacion: el modelo podria describir imagenes de entorno y alimentar modulos de planificacion.
- Experimentacion con cuantizacion GGUF: al distribuirse en GGUF, permite probar inferencia en CPU o GPU de gama media, aunque no se documentan requisitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El nombre sugiere 9B parametros, pero el recuento no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye en safetensors (compatible con transformers) y GGUF (compatible con llama.cpp y derivados como Ollama), y declara "endpoints_compatible".
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni especificaciones verificadas que permitan comparar este modelo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Recuento de parametros sin verificar: el nombre indica 9B, pero no hay confirmacion oficial.
- Solo ingles declarado: no se garantiza soporte multilingue.
- Sin benchmarks publicados: no hay evidencia de rendimiento frente a alternativas.
- Sin documentacion de arquitectura ni entrenamiento: dificil evaluar sesgos, alucinacion o calidad en produccion.
- Adopcion practicamente nula (1 descarga, 0 likes): no hay comunidad ni soporte documentado.
- El repositorio ocupa 32,7 GB, lo que sugiere pesos de gran tamano, pero no se detalla la composicion.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRack-Federal-9B
