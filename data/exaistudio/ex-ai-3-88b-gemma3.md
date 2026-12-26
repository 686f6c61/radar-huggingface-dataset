# EXAiStudio/EX-AI-3.88B-Gemma3

## Resumen

EX-AI-3.88B-Gemma3 es un ajuste fino mediante LoRA del modelo google/gemma-3-4b-it, desarrollado por EXAiStudio con datos propietarios elaborados por NT Ai (unas 2.700 muestras). El modelo busca mejorar la fluidez en persa (farsi), el seguimiento de instrucciones, la conciencia cultural iraní de nivel intermedio y la reduccion de alucinaciones, conservando las capacidades multilingues heredadas de Gemma 3.

El nombre hace referencia al recuento efectivo de parametros del modelo base (unos 3,88B, aunque Google lo comercializa como 4B). La arquitectura es la de Gemma 3: transformer decoder-only con GQA y RoPE, con una ventana de contexto de 128.000 tokens heredada del modelo base.

Su relevancia practica radica en que se distribuye unicamente en cuantizacion GGUF Q4_K_M, pensada para despliegue en hardware de consumo (GPU de gama media y Apple Silicon), lo que facilita la inferencia local en ollama o llama.cpp con un requisito de memoria contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA y RoPE (Gemma 3) |
| Parametros totales | 3,88B (recuento efectivo del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M unicamente |
| Idiomas soportados | Multilingue (heredado de Gemma 3; mas de 140 idiomas en el preentrenamiento), foco principal en persa |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer decoder-only de la familia Gemma 3 con atencion por consultas agrupadas (GQA) y embeddings posicionales rotatorios (RoPE). Sobre ese modelo base se ha aplicado un adaptador LoRA entrenado con un conjunto de datos propietario de aproximadamente 2.700 muestras elaborado por NT Ai por encargo de EXAiStudio.

El entrenamiento se centro en cinco objetivos declarados: mejorar la calidad y fluidez del persa, reforzar el seguimiento de instrucciones en tareas estructuradas, introducir conciencia cultural iraní de nivel intermedio (costumbres, expresiones y referencias culturales) y reducir las alucinaciones. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se utilizaron tecnicas de RLHF o DPO adicionales durante el ajuste.

## Capacidades

- Generacion de texto conversacional en persa, ingles y otros idiomas heredados del modelo base.
- Seguimiento de instrucciones estructuradas.
- Generacion y reescritura de contenido en persa.
- Generacion de contenido culturalmente informado para el contexto iraní (costumbres, expresiones, referencias).
- Comunicacion y comparacion multilingue, con cobertura potencial amplia aunque sin garantia de calidad uniforme por idioma.
- Reduccion declarada de la tasa de alucinacion respecto al base, como objetivo de entrenamiento.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Asistentes conversacionales en persa: el modelo fue ajustado especificamente para fluidez en farsi y puede gestionar conversaciones multi-turno con una context window de 128.000 tokens.
- Generacion y reescritura de contenido en persa: redaccion, parafraseo y correccion de textos con mejor calidad linguistica que el modelo base en ese idioma.
- Contenido culturalmente adaptado para audiencias iraníes: textos que requieren referencias a costumbres, expresiones y contexto cultural local.
- Atencion al cliente en entornos multilingues con foco persistente: aprovechando la ventana de contexto de 128.000 tokens para mantener historial extenso de conversacion.
- Despliegue local en hardware de consumo: la cuantizacion Q4_K_M unica esta orientada a ejecucion en GPUs de gama media y Apple Silicon mediante llama.cpp u ollama.
- Tareas de traduccion y comprension multilingue de bajo y medio recurso: cobertura amplia de idiomas heredada de Gemma 3, con calidad variable segun idioma.
- Pipelines experimentales de evaluacion de reduccion de alucinaciones: modelo util para comparar tasas de alucinacion frente al base en tareas de instruccion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion Q4_K_M sobre 3,88B de parametros se espera un peso de fichero considerablemente inferior al repo de 2,5 GB, pero la informacion no detalla la cifra exacta.
- GPU recomendadas: el autor indica despliegue viable en hardware de consumo compatible, incluidas GPUs de gama media y Apple Silicon.
- Cabe en GPU de consumo: si, segun la model card, en GPUs de gama media con Q4_K_M; no se enumeran modelos concretos (RTX 4090, A100, H100, etc.) en la informacion disponible.
- Opciones de despliegue: llama.cpp, ollama (mencionados en tags); endpoints compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Formato |
|---|---|---|---|---|---|
| EX-AI-3.88B-Gemma3 | 3,88B | 128.000 | Persa y cultura iraní | Gemma Terms of Use | GGUF Q4_K_M |
| google/gemma-3-4b-it | 3,88B | 128.000 | Multilingue general | Gemma Terms of Use | Safetensors y otros |
| Otros ajustes de Gemma 3 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo se diferencia del base google/gemma-3-4b-it por el ajuste LoRA hacia persa y cultura iraní, pero hereda su arquitectura, contexto y licencia, y solo se ofrece en un formato cuantizado concreto.

## Limitaciones y advertencias

- La reduccion de alucinaciones es un objetivo de entrenamiento, no una garantia: el modelo puede seguir alucinando y sus respuestas no son necesariamente correctas.
- La cobertura de idiomas no equivale a calidad uniforme: el rendimiento puede variar mucho segun idioma, dialecto, sistema de escritura y tarea. El foco es el persa; el resto de idiomas hereda calidad variable del base.
- No se han publicado benchmarks que respalden las mejoras declaradas.
- El dataset de ajuste es pequeno (unas 2.700 muestras), lo que limita el alcance de la mejora y puede introducir sesgos concretos del dominio; no se aporta informacion sobre sesgos conocidos.
- La licencia Gemma Terms of Use impone condiciones al uso comercial y a la redistribucion derivadas del modelo base; conviene revisarlas antes de produccion.
- Solo existe cuantizacion GGUF Q4_K_M; no hay disponibles versiones en full precision, safetensors ni otros esquemas de cuantizacion.
- Algunos datos etiquetados en la model card (por ejemplo, ciertas lenguas regionales) parecen capacidades heredadas del preentrenamiento e ilustrativas, no verificadas individualmente por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-3.88B-Gemma3
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de la licencia Gemma: https://ai.google.dev/gemma/terms
