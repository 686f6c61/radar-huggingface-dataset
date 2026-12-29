# Kype720184/Corydoras-1-3B-GGUF

## Resumen

Corydoras-1-3B-GGUF es la version cuantizada en formato GGUF del modelo Corydoras-1-3B, un ajuste fino (finetune) de SmolLM 3 de 3B de parametros publicado por el usuario Kype720184, que se identifica como parte del colectivo Yukmo. El autor lo presenta como el primer finetune de su serie "Corydoras 1", orientado a uso conversacional y preparado para su ejecucion con llama.cpp (la propia model card lo etiqueta con `llama.cpp`, `llama-cpp` y `unsloth`, lo que sugiere un flujo de entrenamiento con Unsloth y exportacion a GGUF).

El modelo parte de SmolLM 3 3B, una arquitectura transformer pequena de aproximadamente 3.075 millones de parametros, y se distribuye con licencia AGPL-3.0. Su relevancia practica es limitada: se trata de un experimento comunitario de autor muy joven, sin documentacion tecnica sobre datos de entrenamiento, sin benchmarks publicados y sin un pipeline declarado en Hugging Face, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

La informacion disponible es muy escasa: la model card apenas describe el esfuerzo de finetuning y enlaza a la version no cuantizada del modelo. No se detallan idiomas soportados, tamano de contexto, tipos de cuantizacion incluidos ni hiperparametros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM 3 3B; detalles no disponibles) |
| Parametros totales | 3.075.098.624 (3,07B) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas; repositorio de 12,9 GB) |
| Idiomas soportados | no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (generado para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de SmolLM 3 3B, un transformer denso de 3.075 millones de parametros. La model card no aporta detalles sobre la arquitectura interna (numero de capas, atencion, dimension de embeddings) ni sobre si el finetuning fue completo o mediante LoRA/QLoRA; la presencia de la etiqueta `unsloth` apunta a un flujo de entrenamiento optimizado con Unsloth, pero no se especifica.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas. El autor describe el proceso como un "very short finetuning" realizado por Kype720184.

## Capacidades

- Generacion de texto conversacional (la unica capacidad explicitamente declarada en las etiquetas del repositorio: `conversational`).
- Hereda las capacidades de SmolLM 3 3B (razonamiento basico, codigo, matematicas), aunque no hay evaluacion publicada que confirme su calidad tras el finetuning.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con llama.cpp.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado local de asistentes conversacionales: al distribuirse en GGUF y caber en equipos de consumo, permite montar un chatbot basico con llama.cpp u Ollama en un portatil para pruebas de concepto sin coste de API.
- Educacion y aprendizaje sobre finetuning: por su origen comunitario y su tamano reducido, sirve como ejemplo practico de como ajustar SmolLM 3 con Unsloth y exportar a GGUF, util para quien quiera replicar el flujo.
- Pruebas de integracion con servidores compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere que puede cargarse en servidores de inferencia (vLLM, llama.cpp server, etc.) para validar pipelines de despliegue.
- Generacion de texto offline en entornos sin conexion: un modelo de 3B cuantizado a 4-8 bits se ejecuta en CPU con llama.cpp, adecuado para demos de texto generativo en entornos air-gapped.
- Evaluacion comparativa de finetunes pequenos: investigadores pueden utilizarlo como punto de partida para medir el efecto de finetunes comunitarios frente al SmolLM 3 original en tareas conversacionales.
- Base para experimentos posteriores: al ser el primer modelo de la serie Corydoras, puede servir como linea base en estudios sobre adaptacion de modelos pequenos a dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (3,07B parametros), orientativamente entre 2 y 3 GB en cuantizacion 4 bits y entre 6 y 7 GB en 8 bits, aunque el repositorio de 12,9 GB sugiere que contiene varias cuantizaciones o pesos en mayor precision.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4090) deberia poder ejecutarlo en cuantizaciones bajas.
- Cabe en GPU de consumo: previsiblemente si, en cuantizaciones 4-8 bits, aunque no hay datos oficiales confirmados.
- Opciones de despliegue: llama.cpp (explicitamente etiquetado), llama-cpp-python, Ollama o servidores compatibles con GGUF; la etiqueta `endpoints_compatible` indica compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Corydoras-1-3B-GGUF | 3,07B | no disponible | AGPL-3.0 | Hugging Face, formato GGUF |
| SmolLM 3 3B (base) | ~3B | no disponible en la informacion | no disponible | Hugging Face |
| Otros finetunes de 3B en GGUF | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento, ya que Corydoras-1-3B-GGUF no publica benchmarks y la informacion proporcionada no incluye metricas del SmolLM 3 3B base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un finetune conversacional sin dataset publicado, el origen y posible sesgo de los datos de ajuste son desconocidos.
- Riesgo de alucinacion: no cuantificado; los modelos de 3B tienen una capacidad limitada de verificacion factual, y el finetuning corto puede degradar las capacidades del modelo base.
- Limitaciones de contexto o idioma: no disponibles; la model card destaca que el autor es un grupo de dos adolescentes de 13 anos, lo que reduce la garantia de calidad y documentacion tecnica.
- Restricciones de licencia: AGPL-3.0 es una licencia copyleft fuerte; cualquier obra derivada distribuida o servicio en red basado en el modelo debe cumplir las obligaciones de la AGPL (compartir el codigo fuente), lo que puede ser problemático para uso comercial propietario.
- Caveats para produccion: sin benchmarks, sin pruebas de seguridad, sin pipeline declarado y con 0 descargas y 0 likes en el momento de la consulta; no se recomienda su uso en produccion sin una evaluacion propia y exhaustiva.
- El repositorio ocupa 12,9 GB para 3,07B parametros, lo que sugiere la inclusion de multiples cuantizaciones o pesos redundantes; conviene revisar el contenido antes de descargar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Kype720184/Corydoras-1-3B-GGUF
- Version no cuantizada: https://huggingface.co/Kype720184/Corydoras-1-3B
- Web del autor (Yukmo): https://www.yukmo.com
- SmolLM 3 (modelo base): no disponible en la informacion proporcionada
