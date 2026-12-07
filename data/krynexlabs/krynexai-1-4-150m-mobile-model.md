# KrynexLabs/KrynexAI-1.4-150M-Mobile-Model

## Resumen

KrynexAI 1.4 es un modelo de lenguaje causal de tipo decoder-only, con arquitectura basada en Llama y aproximadamente 150 millones de parametros (134.515.008 reales segun los pesos en safetensors), desarrollado por KrynexLabs. Esta disenado para generacion de texto de alta eficiencia, inferencia rapida y despliegue en dispositivos, con un peso de aproximadamente 270 MB en bfloat16. Se distribuye bajo licencia Apache 2.0 y deriva de HuggingFaceTB/SmolLM2-135M.

El modelo se presenta como una alternativa ligera para entornos con recursos muy limitados: moviles, navegadores (via transformers.js), sistemas embebidos y aplicaciones de borde. Su ventana de contexto declarada es de 8.192 tokens, un valor notable para su tamano, y ofrece pesos en safetensors, GGUF y ONNX, lo que facilita su integracion en distintos runtimes de inferencia.

La relevancia actual del modelo reside en la creciente demanda de SLM (small language models) para tareas locales, privacidad por diseno y coste de inferencia minimo. No obstante, conviene senalar que la propia model card advierte de que aproximadamente la mitad de los archivos del repositorio no fueron modificados respecto al modelo base, por lo que parte del contenido puede no reflejar el estado real del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Llama |
| Parametros totales | 134.515.008 (~150M nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas), ONNX; pesos en bfloat16/fp16 |
| Idiomas soportados | en (declarado); la model card lista en, fr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de estilo Llama, con atencion causal estandar y sin innovaciones declaradas como atencion lineal, SSM o mezcla de expertos. Segun la model card, fue entrenado sobre una mezcla de datos web, codigo y contenido educativo de escala multi-billon de tokens, aunque no se especifican el numero exacto de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El modelo base es HuggingFaceTB.SmolLM2-135M, lo que sugiere un ajuste o continuacion de entrenamiento sobre dicha base.

No se documentan tecnicas de decodificacion especulativa, atencion lineal ni optimizaciones de inferencia mas alla de la cuantizacion y la exportacion a ONNX y GGUF. La model card incluye una advertencia explicita de que aproximadamente la mitad de los archivos originales se dejaron sin cambios, por lo que la trazabilidad del entrenamiento y de los artefactos publicados es limitada.

## Capacidades

- Generacion de texto causal en ingles, con soporte declarado tambien para frances y chino.
- Razonamiento basico y respuesta a preguntas de sentido comun a nivel de modelo pequeno.
- Procesamiento general de texto y continuacion de prompts.
- Conversacion multi-turno basica (etiqueta chat y conversational en el repositorio).
- Inferencia en dispositivo y en navegador mediante transformers.js.
- Exportacion a ONNX y GGUF para runtimes ligeros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Autocompletado y generacion de texto en aplicaciones moviles: con ~270 MB de pesos en bfloat16, el modelo cabe en memoria de un telefono moderno y permite generar texto sin conexion, preservando la privacidad del usuario.
- Asistentes conversacionales embebidos en navegador: la exportacion a ONNX y el soporte de transformers.js permiten ejecutar inferencia en el cliente sin backend, reduciendo coste de servidor y latencia de red.
- Clasificacion y etiquetado de texto en pipelines de borde: su bajo coste computacional lo hace adecuado para tareas de preprocesado, filtrado o categorizacion en dispositivos con CPU.
- Prototipado rapido de aplicaciones de PLN: sirve como modelo de referencia para validar pipelines de generacion antes de escalar a modelos mayores, gracias a su licencia Apache 2.0 y su facilidad de despliegue.
- Educacion y demos interactivas: su tamano permite ejecutarlo en portatiles sin GPU dedicada, util para talleres y demostraciones de conceptos de LLM.
- Generacion de texto en entornos con restricciones energeticas: el bajo consumo de un modelo de 150M encaja en escenarios de eco-diseno y computacion sostenible.
- Experimentacion con cuantizacion y despliegue en llama.cpp u Ollama: la disponibilidad de GGUF facilita probar distintas cuantizaciones en hardware modesto.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Metrica | KrynexAI 1.4 |
|---|---|
| HellaSwag | 42,1 |
| ARC (media) | 43,9 |
| PIQA | 68,4 |
| MMLU (cloze) | 31,5 |
| CommonsenseQA | 33,9 |
| OpenBookQA | 34,6 |

No se han publicado resultados comparativos con modelos similares en la informacion disponible. Los valores son coherentes con el rango esperado para un modelo de ~135-150M de parametros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en bfloat16/fp16; en torno a 100-150 MB con cuantizacion de 4 bits (estimacion, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en iGPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, llama.cpp, Ollama (via GGUF), transformers.js y Text Generation Inference (el repositorio incluye la etiqueta text-generation-inference).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera throughput alto en CPU y muy alto en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI 1.4 | ~150M (134,5M reales) | 8.192 | Apache 2.0 | HF, GGUF, ONNX |
| SmolLM2-135M (modelo base) | 135M | 8.192 | Apache 2.0 | HF |
| Qwen2.5-0.5B | 500M | 32.768 | Apache 2.0 | HF |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | HF |

KrynexAI 1.4 se posiciona en el segmento de SLM por debajo de los 200M de parametros, con un contexto superior al de TinyLlama y comparable al de SmolLM2-135M, del que deriva. No se dispone de datos de rendimiento comparativos publicados en la informacion disponible para establecer una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- La model card advierte de que aproximadamente la mitad de los archivos del repositorio no fueron modificados y pueden no reflejar el estado actual del proyecto.
- Riesgo elevado de alucinacion y de respuestas incorrectas, propio de un modelo de 150M; la propia card remite a una revision independiente que documenta fallos.
- Capacidad de razonamiento limitada: los resultados en MMLU (31,5) y CommonsenseQA (33,9) indican un conocimiento factual y de sentido comun bajo.
- Soporte multilingue declarado de forma inconsistente: la metadata de HF indica solo ingles, mientras la model card lista en, fr y zh; la calidad en frances y chino no esta verificada.
- No se documentan mecanismos de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines complejos.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de documentacion sobre el dataset de entrenamiento impide evaluar riesgos de sesgo y de contaminacion de datos.
- No apto para tareas que requieran alta precision factual, cumplimiento normativo estricto o generacion de codigo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.4-150M-Mobile-Model
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Revision independiente en YouTube: https://www.youtube.com/watch?v=qpV0DnLezzc
