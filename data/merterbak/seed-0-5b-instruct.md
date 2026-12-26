# merterbak/Seed-0.5B-Instruct

## Resumen

Seed-0.5B-Instruct es un modelo de lenguaje conversacional de 0,5 mil millones de parametros, de arquitectura transformer densa y solo decodificador, desarrollado por el usuario merterbak. Se trata de un ajuste fino por instrucciones del modelo base Seed-0.5B, entrenado desde cero con 6.000 millones de tokens en ingles. El ajuste se realizo en dos fases: primero SFT sobre 150.000 conversaciones de Smol-SmolTalk y despues DPO sobre 45.626 pares de preferencias de UltraFeedback.

El modelo resuelve la necesidad de disponer de un LLM conversacional muy pequeno, entrenable y desplegable en hardware de consumo, con fines educativos y de investigacion. Su relevancia radica en que documenta de forma transparente todo el proceso de entrenamiento (desde el preentrenamiento hasta el DPO) y en que su huella de memoria es minima, lo que permite ejecutarlo en GPU de gama media o incluso en CPU.

Conviene tener presente que el preentrenamiento de solo 6.000 millones de tokens es muy inferior al de los LLM de produccion de este tamano (habitualmente entre 600.000 millones y 36 billones de tokens), por lo que su conocimiento factual es limitado y su tendencia a la alucinacion es alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa, solo decodificador |
| Parametros totales | 506.003.456 (aproximadamente 0,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (las secuencias de entrenamiento DPO llegaron a 1.024 tokens) |
| Tipos de cuantizacion | No disponible en la model card (pesos en safetensors, compatibles con cuantizacion posterior) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso solo decodificador de 506 millones de parametros. El preentrenamiento del modelo base Seed-0.5B se realizo desde cero con 6.000 millones de tokens en ingles. El ajuste fino por instrucciones se llevo a cabo con ajuste completo (full finetuning), optimizador AdamW y planificador coseno, en dos etapas consecutivas.

La primera etapa fue SFT sobre 150.000 conversaciones de Smol-SmolTalk (2.000 de validacion), durante 2 epocas, con 9.376 pasos de optimizador, tasa de aprendizaje maxima de 1e-4 y una perdida media de entrenamiento de 1,1383; la perdida se calculo unicamente sobre las respuestas del asistente. La segunda etapa fue DPO sobre 45.626 pares de preferencias de UltraFeedback Binarized (1.484 de validacion), tambien 2 epocas, 2.852 pasos, tasa de aprendizaje maxima de 1e-6, beta de 0,5 y secuencias de hasta 1.024 tokens, con una perdida media de 0,3785. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat.
- Razonamiento basico y respuesta a instrucciones sencillas, afinado mediante SFT y DPO.
- Capacidad limitada de conocimiento factual, dado el bajo numero de tokens de preentrenamiento.
- Soporte de conversaciones multi-turno mediante plantilla de chat.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso avanzado.
- No se documenta modo de pensamiento (etiquetas think), vision, audio ni otras capacidades multimodales.
- Capacidad multilingue no disponible: el modelo esta destinado exclusivamente al ingles.

## Casos de uso

- Prototipado educativo de pipelines de chat: sirve para practicar el uso de plantillas de chat y generacion autoregresiva con `transformers` en un modelo de 0,5B que cabe en cualquier GPU.
- Investigacion sobre tecnicas de alineacion: al documentar SFT y DPO paso a paso, es util como referencia reproducible para estudiar el efecto de cada etapa.
- Despliegue en entornos con recursos muy limitados: su huella de aproximadamente 2 GB en el repositorio permite ejecutarlo en portatiles o equipos sin GPU dedicada para tareas de generacion de texto breve.
- Generacion de respuestas cortas en ingles para tareas de clasificacion o etiquetado ligero mediante prompts, aprovechando su bajo coste de inferencia.
- Banco de pruebas de cuantizacion: al ser un modelo pequeno, es adecuado para comparar formatos cuantizados y medir el impacto en la calidad de las respuestas.
- Evaluacion comparativa con `lm-evaluation-harness`: sirve como linea base de modelos de 0,5B para medir mejoras en nuevas tecnicas de entrenamiento.
- Filtrado y reescritura de texto en ingles en lotes offline, donde la latencia no es critica y el coste por token es minimo.

## Benchmarks y rendimiento

Resultados 0-shot medidos con `lm-evaluation-harness` y plantillas de chat, segun la model card:

| Benchmark | Seed-0.5B-Instruct | Qwen2.5-0.5B-Instruct |
|---|---|---|
| PIQA | 63,6 | 67,3 |
| ARC Easy | 39,9 | 42,1 |
| HellaSwag | 36,1 | 48,5 |
| ARC Challenge | 29,7 | 32,1 |
| IFEval | 25,9 | 31,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16/BF16 (506 millones de parametros); alrededor de 0,5 GB en cuantizacion de 8 bits y unos 0,3 GB en 4 bits, mas la memoria del contexto y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque estas ultimas estan muy sobredimensionadas para el modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (metodo documentado); al estar en safetensors, es convertible a GGUF para llama.cpp u Ollama, aunque no se documenta una conversion oficial. vLLM y TGI no estan documentados en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PIQA | ARC Easy | HellaSwag | ARC Challenge | IFEval | Licencia |
|---|---|---|---|---|---|---|---|---|
| Seed-0.5B-Instruct | 506M | No disponible | 63,6 | 39,9 | 36,1 | 29,7 | 25,9 | Apache 2.0 |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | 67,3 | 42,1 | 48,5 | 32,1 | 31,6 | Apache 2.0 |

Los datos de la model card solo comparan con Qwen2.5-0.5B-Instruct, que supera a Seed-0.5B-Instruct en las cinco metricas reportadas. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento factual limitado: el preentrenamiento con solo 6.000 millones de tokens (frente a los 600.000 millones a 36 billones de los modelos de produccion de este tamano) provoca respuestas imprecisas o incorrectas con frecuencia.
- Riesgo elevado de alucinacion en preguntas factuales, abiertas o que requieran conocimiento actualizado.
- Solo ingles: el preentrenamiento y el ajuste se realizaron con datos en ingles, por lo que no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Longitud de contexto no documentada; las secuencias de entrenamiento DPO se limitaron a 1.024 tokens, lo que sugiere un contexto efectivo corto.
- El modelo usa codigo personalizado (`trust_remote_code=True`), lo que implica ejecutar codigo del repositorio al cargarlo; conviene revisarlo antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor lo publica principalmente con fines educativos, de investigacion y experimentales, y advierte de que no es un modelo de calidad de produccion.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no es adecuado para flujos automatizados que dependan de ellas.
- No hay datos de sesgos publicados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merterbak/Seed-0.5B-Instruct
- Modelo base: https://huggingface.co/merterbak/Seed-0.5B
- Demo (Space): https://huggingface.co/spaces/merterbak/Seed-0.5B-Instruct
- Repositorio GitHub: https://github.com/merterbak/llm-from-scratch
- Dataset Smol-SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback Binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
