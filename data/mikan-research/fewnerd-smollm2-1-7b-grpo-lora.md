# mikan-research/fewnerd-smollm2-1.7b-grpo-lora

## Resumen

El modelo `mikan-research/fewnerd-smollm2-1.7b-grpo-lora` es un adaptador LoRA de 72 MB entrenado sobre `HuggingFaceTB/SmolLM2-1.7B-Instruct` para una tarea muy concreta: el reconocimiento de entidades nombradas (NER) en ingles y la devolucion del resultado como JSON estructurado. Lo desarrolla Mikan Research, un proyecto de codigo abierto cuyo objetivo es destilar una tarea estrecha desde un modelo grande (Qwen3-30B-A3B) hacia un modelo pequeno que pueda ejecutarse en hardware modesto. La salida clasifica cada entidad en una de ocho categorias: persona, localizacion, organizacion, edificio, obra de arte, producto, evento u otro.

La relevancia del modelo reside en su planteamiento de evaluacion: el autor fijo de antemano una regla de aceptacion (el modelo pequeno pasa si, con un 95 % de confianza, no es mas de 3 puntos peor que el modelo grande) y la aplico sobre un test de 3.000 frases anotadas por personas. El adaptador obtuvo un 38,1 % de coincidencia exacta en JSON frente al 31,9 % del modelo profesor Qwen3-30B-A3B, superando el criterio. La metrica es estricta: una entidad omitida, sobrante o mal tipada invalida toda la respuesta.

El modelo no es un generador de proposito general, sino un componente especializado de extraccion de informacion. Su interes practico esta en ofrecer NER de calidad razonable sin depender de APIs externas, con un consumo de recursos minimo y una licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) con adaptador LoRA y entrenamiento GRPO |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de ~72 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2-1.7B-Instruct; no declarada en la model card) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; existen variantes GGUF 4-bit y w4a16 del mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); variantes GGUF y w4a16 disponibles por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre SmolLM2-1.7B-Instruct, un transformer decoder-only de 1.700 millones de parametros. Solo se entrena el adaptador, no los pesos completos, lo que reduce el coste de entrenamiento y permite ejecutarlo en una unica GPU. La tarea se formula como generacion de texto: dada una frase en ingles, el modelo produce un objeto JSON con la lista de entidades y su tipo.

El entrenamiento sigue un pipeline de destilacion desde Qwen3-30B-A3B. Primero, el modelo profesor etiqueto 12.000 frases de ejemplo, que sirvieron como datos de entrenamiento sin anotacion humana. Despues, el modelo pequeno aprendio a reproducir esas respuestas mediante LoRA. Finalmente se aplico GRPO (Group Relative Policy Optimization): para cada entrada se generaron varias respuestas y se recompensaron las mas proximas a las del profesor, refinando la precision. La evaluacion se realizo sobre un test independiente de 3.000 frases de Few-NERD con anotacion humana, con la regla de aceptacion fijada antes del entrenamiento.

## Capacidades

- Reconocimiento de entidades nombradas en ingles con ocho tipos: persona, localizacion, organizacion, edificio, obra de arte, producto, evento y otro.
- Generacion de salida JSON estructurada que cita cada entidad exactamente como aparece en el texto, apta para indexacion, enlazado o redaccion automatica.
- Extraccion de informacion a partir de una unica frase de entrada.
- Formato conversacional heredado de SmolLM2-1.7B-Instruct (pipeline `text-generation`).
- No soporta tool calling, agentes multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Anonimizacion y redaccion de datos personales: el modelo identifica nombres de personas, organizaciones y localizaciones en textos en ingles para sustituirlos antes de almacenar o compartir documentos, ejecutandose en local sin enviar datos a terceros.
- Indexacion y enlazado de entidades en bases documentales: la salida JSON permite alimentar un motor de busqueda o un grafo de conocimiento con entidades y tipos normalizados.
- Preprocesamiento para pipelines de NLP: como componente barato de extraccion previa antes de tareas mas costosas como resolucion de entidades o analisis de relaciones.
- Procesamiento por lotes en CPU: la variante GGUF de 1,06 GB del mismo autor permite ejecutar el modelo en portatiles o servidores sin GPU para clasificar grandes volumenes de frases.
- Enriquecimiento de contenidos editoriales: deteccion automatica de personas, obras y organizaciones en articulos para generar metadatos y etiquetas.
- Investigacion y experimentacion: al ser un adaptador LoRA sobre un modelo abierto, sirve como punto de partida para reentrenar o ajustar la tarea NER a otros dominios o idiomas.
- Filtrado de textos en aplicaciones de moderacion: identificacion de organizaciones o productos mencionados para clasificacion tematica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Modelo | Test | Metrica | Resultado |
|---|---|---|---|
| fewnerd-smollm2-1.7b-grpo-lora (este modelo) | Few-NERD supervised, test (3.000 frases) | Coincidencia exacta de JSON | 38,1 % |
| Qwen3-30B-A3B (profesor) | Few-NERD supervised, test (3.000 frases) | Coincidencia exacta de JSON | 31,9 % |
| fewnerd-qwen3-0.6b-grpo-lora | Few-NERD supervised, test (3.000 frases) | Coincidencia exacta de JSON | 37,9 % |
| fewnerd-smollm2-1.7b-grpo-gguf | Few-NERD supervised, test (3.000 frases) | Coincidencia exacta de JSON | 38,6 % |
| fewnerd-smollm2-1.7b-grpo-w4a16 | Few-NERD supervised, test (3.000 frases) | Coincidencia exacta de JSON | 35,7 % |

La metrica es estricta: cualquier entidad omitida, sobrante o con tipo incorrecto invalida la respuesta completa. El autor senala que las puntuaciones bajas se deben a que las anotaciones humanas siguen reglas detalladas que el modelo solo vio mediante ejemplos, y que los modelos pequenos superan al grande principalmente porque enumeran menos entidades dudosas.

## Requisitos de hardware

- El adaptador LoRA ocupa 72 MB; requiere cargar ademas el modelo base SmolLM2-1.7B-Instruct.
- Inferencia en precision completa (fp16): aproximadamente 3,4 GB de VRAM para el modelo base.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas de VRAM.
- Variante GGUF 4-bit (1,06 GB) ejecutable en CPU con llama.cpp, sin GPU.
- Variante w4a16 (1,23 GB) pensada para servir con vLLM en GPU.
- Despliegue mediante transformers + PEFT para el adaptador, o llama.cpp/Ollama con la variante GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fewnerd-smollm2-1.7b-grpo-lora | 1,7 B (+ LoRA 72 MB) | no disponible | NER destilado, salida JSON | CC BY-SA 4.0 | Hugging Face |
| fewnerd-qwen3-0.6b-grpo-lora | 0,6 B (+ LoRA 40 MB) | no disponible | NER destilado, salida JSON | no disponible | Hugging Face |
| Qwen3-30B-A3B (profesor) | 30 B (MoE) | no disponible | Modelo generalista usado como profesor | no disponible | Hugging Face |
| SmolLM2-1.7B-Instruct (base) | 1,7 B | no disponible | Generacion de texto generalista | no disponible | Hugging Face |

Frente a la variante Qwen3-0.6B, este modelo es mas grande pero logra una puntuacion ligeramente superior (38,1 % frente a 37,9 %) y ofrece una variante GGUF con mejor resultado (38,6 %). Frente al modelo base sin adaptador, anade la capacidad especifica de NER con salida JSON.

## Limitaciones y advertencias

- Solo funciona en ingles; no se declara soporte para otros idiomas.
- La puntuacion de coincidencia exacta es baja en terminos absolutos (38,1 %), aunque supera al profesor en el mismo test; no es adecuada para produccion que exija alta precision sin revision humana.
- Riesgo de alucinacion: puede omitir entidades o asignar tipos incorrectos, invalidando la respuesta completa bajo la metrica estricta.
- Sesgos: al entrenarse sobre respuestas de un modelo profesor, puede heredar sus sesgos de anotacion y de cobertura de entidades.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Requiere cargar el modelo base SmolLM2-1.7B-Instruct ademas del adaptador; no es un modelo autonomo.
- No soporta tool calling, agentes, vision ni audio.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
- Dataset de destilacion: https://huggingface.co/datasets/mikan-research/fewnerd-distill
- Proyecto Mikan: https://github.com/mikan-research/mikan
- Demo Space: https://huggingface.co/spaces/mikan-research/demo
- Variante GGUF: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-gguf
- Variante w4a16: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-w4a16
- Variante Qwen3-0.6B LoRA: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-lora
- Variante Qwen3-0.6B GGUF: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-gguf
- Variante Qwen3-0.6B w4a16: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-w4a16
