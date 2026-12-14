# almostmike/mad-models

## Resumen

Mad Models es un repositorio de pesos en formato ONNX preparados para su ejecución en el navegador mediante Transformers.js. Contiene dos exportaciones: GPT-1 (OpenAI, junio de 2018, 117 millones de parámetros, entrenado sobre BookCorpus) y GPT-2 small (OpenAI, febrero de 2019, 124 millones de parámetros, entrenado sobre WebText). El autor, almostmike, publica estos ficheros como soporte técnico de un pequeño juego web sobre la historia del prompting en el que el usuario conversa con ELIZA (1966), GPT-1 y GPT-2.

El interés técnico del repositorio no reside en los modelos en sí, que son históricos y de capacidad muy limitada, sino en el trabajo de conversión. GPT-1 no tenía hasta ahora una versión ejecutable en navegador y Transformers.js no soporta su arquitectura original; el autor lo ha exportado con caché de clave/valor y la interfaz ONNX de GPT-2, de modo que Transformers.js lo carga como `GPT2LMHeadModel`. Además, ambos modelos usan cuantización de 8 bits solo de pesos (weight-only) con una escala por canal de salida, lo que eleva la coincidencia de siguiente token con precisión completa al 95-96 %, frente al 70-76 % de las exportaciones dinámicas de 8 bits convencionales.

Se trata, por tanto, de un artefacto didáctico y de preservación, no de un modelo para producción. No hay información sobre pipeline, idiomas soportados ni resultados de benchmarks más allá de las métricas de fidelidad de cuantización reportadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-1 y GPT-2 small) |
| Parametros totales | 117 M (GPT-1) y 124 M (GPT-2 small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (GPT-1 y GPT-2 small originales: 512 tokens) |
| Tipos de cuantizacion | 8 bits solo de pesos (weight-only), una escala por canal de salida, embeddings escalados por dimension, matematicas en precision completa |
| Idiomas soportados | no disponible (los modelos originales se entrenaron predominantemente en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con Transformers.js) |

## Arquitectura y entrenamiento

Ambos modelos son transformers decoder-only con atención multi-cabeza estándar. GPT-1 (Radford et al., 2018) se preentrenó sobre BookCorpus con 117 millones de parámetros; GPT-2 small (Radford et al., 2019) se preentrenó sobre WebText con 124 millones de parámetros. No se dispone de detalles adicionales sobre número de tokens, composición exacta del dataset ni fases de ajuste (RLHF/DPO) en la información proporcionada.

La innovación técnica del repositorio está en la exportación. GPT-1 se ha convertido a ONNX con caché de clave/valor y la interfaz de entrada/salida de GPT-2, lo que permite cargarlo en Transformers.js como `GPT2LMHeadModel` pese a que la librería no soporta su arquitectura nativa. Los logits resultantes coinciden con la implementación de referencia `OpenAIGPTLMHeadModel` de Hugging Face con un error máximo de 9e-5. La cuantización de 8 bits aplicada es weight-only, con una escala por canal de salida y matemáticas en precisión completa, lo que según el autor eleva la coincidencia de siguiente token con el modelo sin cuantizar al 96 % en GPT-1 y al 95 % en GPT-2 small.

## Capacidades

- Generación de texto autorregresiva con decodificación por siguiente token.
- Continuación de texto y conversación de turnos cortos, suficiente para el juego interactivo que motivó la publicación.
- Ejecución íntegra en el navegador del cliente mediante Transformers.js y ONNX Runtime Web, sin backend.
- Carga con caché de clave/valor, lo que evita recomputar el prefijo en cada paso de generación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües explícitas; los modelos originales son de facto predominantemente anglófonos.
- No hay modo thinking, visión ni audio.

## Casos de uso

- Demo educativa sobre la historia de la IA: el repositorio se diseñó para alimentar el juego Mad Models, donde el visitante conversa con GPT-1 y GPT-2 en el navegador y percibe de primera mano sus limitaciones frente a modelos actuales.
- Enseñanza de arquitecturas transformer: sirve para ilustrar en clase cómo funciona la generación autorregresiva y la caché de clave/valor con modelos pequeños que caben en cualquier equipo.
- Prototipado de aplicaciones web sin backend: cualquier demo de Transformers.js que necesite un modelo causal de juguete puede usar estos pesos con `AutoModelForCausalLM.from_pretrained(id, { subfolder: 'gpt2', dtype: 'q8' })`.
- Pruebas de compatibilidad de ONNX Runtime Web: útil para validar pipelines de cuantización y de ejecución en navegador antes de portar modelos mayores.
- Referencia de conversión GPT-1 a ONNX: los scripts de `tools/models` del repositorio de GitHub documentan el proceso de exportación con caché de clave/valor y pueden reutilizarse para otros modelos sin soporte nativo en Transformers.js.
- Experimentos de fidelidad de cuantización: el repositorio publica mediciones de coincidencia de siguiente token que sirven como caso de estudio para comparar estrategias de cuantización de 8 bits.
- Arte generativo y juegos narrativos ligeros: la generación de texto corta y el tamaño reducido (117-128 MB) permiten incorporar continuaciones de texto en experiencias interactivas sin coste de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor solo reporta métricas de fidelidad de la cuantización:

| Metrica | GPT-1 | GPT-2 small |
|---|---|---|
| Tamano del fichero | 117 MB | 128 MB |
| Coincidencia de siguiente token con precision completa | 96 % | 95 % |
| Coincidencia de siguiente token con cuantizacion dinamica de 8 bits estandar | 70-76 % (referencia del autor) | 70-76 % (referencia del autor) |
| Error maximo de logits frente a la referencia de Hugging Face | 9e-5 | no disponible |

## Requisitos de hardware

- Inferencia en navegador: los pesos cuantizados a 8 bits ocupan 117 MB (GPT-1) y 128 MB (GPT-2 small), por lo que caben holgadamente en memoria de cualquier dispositivo con un navegador moderno.
- GPU dedicada: no es necesaria; el modelo está pensado para ejecutarse con WebGPU o WASM a través de ONNX Runtime Web.
- GPU de consumo: cualquier GPU integrada o dedicada reciente puede ejecutar estos modelos; no se requiere una RTX 4090 ni similar.
- Despliegue en servidor: al ser ONNX, puede servirse con ONNX Runtime, pero no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos ficheros concretos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mad Models (GPT-1) | 117 M | no disponible | ONNX (Transformers.js) | MIT | Hugging Face, ejecutable en navegador |
| Mad Models (GPT-2 small) | 124 M | no disponible | ONNX (Transformers.js) | MIT | Hugging Face, ejecutable en navegador |
| openai-community/openai-gpt | 117 M | 512 tokens | PyTorch (safetensors) | MIT | Hugging Face, requiere Python |
| openai-community/gpt2 | 124 M | 1024 tokens | PyTorch (safetensors) | MIT | Hugging Face, requiere Python |
| Xenova/gpt2 | 124 M | 1024 tokens | ONNX | MIT | Hugging Face, ejecutable en navegador |

La comparativa se limita a las variantes de los mismos modelos originales, ya que no se han proporcionado datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Capacidad lingüística muy limitada: son modelos de 2018 y 2019 con 117-124 millones de parámetros; la coherencia se rompe a partir de unas pocas decenas de tokens y no siguen instrucciones.
- Sesgos conocidos: los modelos originales se entrenaron con BookCorpus y WebText, corpus con sesgos de género, raza y cultura documentados en la literatura; el repositorio no añade mitigaciones.
- Riesgo de alucinación y de texto ofensivo: al ser modelos de continuación de texto sin ajuste por instrucciones, pueden generar contenido incoherente, falso o inapropiado sin filtro.
- Idiomas: no se documenta soporte multilingüe; el comportamiento fuera del inglés es impredecible.
- Contexto: la información proporcionada no especifica la longitud de contexto de estas exportaciones; los originales están limitados a 512 tokens (GPT-1) y 1024 tokens (GPT-2 small).
- Licencia: MIT, permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre los datos de entrenamiento originales.
- Producción: no apto para aplicaciones reales de atención al cliente, generación de código ni agentes; su uso previsto es educativo y de demostración.
- Fidelidad de cuantización: aunque la coincidencia de siguiente token es del 95-96 %, no es del 100 %; para usos que requieran reproducibilidad exacta debe usarse la versión sin cuantizar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/almostmike/mad-models
- Juego Mad Models: https://almostmike.github.io/mad-models/
- Scripts de conversión y mediciones: https://github.com/almostmike/mad-models/tree/main/tools/models
- Modelo original GPT-1: https://huggingface.co/openai-community/openai-gpt
- Modelo original GPT-2: https://huggingface.co/openai-community/gpt2
- Exportación ONNX de referencia de GPT-2: https://huggingface.co/Xenova/gpt2
- Paper de GPT-1 (Radford et al., 2018): no disponible en la informacion proporcionada
- Paper de GPT-2 (Radford et al., 2019): no disponible en la informacion proporcionada
