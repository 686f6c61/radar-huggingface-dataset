# mradermacher/WikiMind-4-5B-E2B-Coder-GGUF

## Resumen

WikiMind-4-5B-E2B-Coder es un modelo de lenguaje orientado a generacion de codigo, derivado del modelo base Tom09S/WikiMind-4-5B-E2B-Coder. La version aqui descrita es una cuantizacion GGUF publicada por mradermacher, un conocido creador de cuantizaciones para llama.cpp. El modelo pertenece a la familia "WikiMind-4" y esta etiquetado como "gemma4", lo que sugiere que su arquitectura se basa en la familia Gemma 4, aunque esta afiliacion no se detalla de forma explicita en la model card. Cuenta con 4.647.450.147 parametros totales (aproximadamente 4,65 mil millones).

El modelo ha sido sometido a un proceso de SFT (supervised fine-tuning) con fusion de LoRA (lora-merged), segun las etiquetas de la model card, y esta especializado en tareas de codigo. Soporta los idiomas frances e ingles, lo que lo hace especialmente util en entornos francoparlantes. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

La relevancia de esta publicacion reside en que ofrece un modelo compacto de ~4,6B parametros en multiples cuantizaciones GGUF (desde Q2_K hasta f16), lo que permite desplegarlo en hardware de consumo. Sin embargo, la informacion publica es muy limitada: no hay benchmarks, no se detalla la longitud de contexto y no se especifica la composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Gemma 4 (segun etiqueta "gemma4"); detalles no disponibles |
| Parametros totales | 4.647.450.147 (~4,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | fr (frances), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original presumiblemente en safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles explicitos sobre la arquitectura interna. Las etiquetas indican "gemma4", lo que apunta a que el modelo base sigue la arquitectura de la familia Gemma 4 de Google, aunque no se confirma oficialmente. El modelo ha sido entrenado mediante SFT (supervised fine-tuning) y posteriormente se han fusionado los adaptadores LoRA en los pesos finales (lora-merged). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La presencia de archivos mmproj (multi-modal supplement) en el repositorio GGUF sugiere que el modelo base podria tener capacidades multimodales (vision), aunque no se detalla en la model card. No se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo: el modelo esta especializado en tareas de programacion (etiqueta "code" y sufijo "Coder" en el nombre).
- Generacion de texto general y conversacion (etiqueta "conversational").
- Capacidades multilingues limitadas a frances e ingles.
- Posible soporte multimodal (vision) segun la presencia de archivos mmproj, aunque no confirmado en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Asistencia en programacion en frances e ingles: el modelo puede generar fragmentos de codigo y explicaciones en ambos idiomas, adecuado para equipos francoparlantes que trabajan en entornos bilingues.
- Autocompletado de codigo en editores: con cuantizaciones Q4_K_M (3,5 GB) puede ejecutarse en local en un portatil con GPU de consumo, ofreciendo sugerencias de codigo de baja latencia.
- Generacion de documentacion tecnica: puede redactar docstrings y comentarios en frances e ingles para bases de codigo existentes.
- Traduccion tecnica frances-ingles: util para traducir documentacion o mensajes de error entre ambos idiomas.
- Prototipado rapido en entornos con recursos limitados: al caber en GPUs de consumo (incluso en CPU con cuantizaciones bajas), sirve para experimentar con generacion de codigo sin infraestructura dedicada.
- Educacion y aprendizaje de programacion: puede explicar conceptos de programacion y generar ejemplos en frances e ingles para estudiantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K (3,1 GB): ~4 GB de VRAM.
  - Q4_K_M (3,5 GB): ~5 GB de VRAM.
  - Q8_0 (5,1 GB): ~6-7 GB de VRAM.
  - f16 (9,4 GB): ~10-11 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 2070). Para f16 se recomienda RTX 3080/4080 o superior. Para despliegue en servidor, A100 o H100 no son necesarias dado el tamano reducido.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 6 GB o mas para cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI si la arquitectura es compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WikiMind-4-5B-E2B-Coder (este) | ~4,65B | no disponible | Apache 2.0 | GGUF / safetensors | Especializado en codigo, fr/en |
| Qwen2.5-Coder-7B | 7,6B | 32K (128K en variantes) | Apache 2.0 | safetensors, GGUF | Referencia en codigo open source, multilingue |
| CodeGemma-7B | 7B | 8K | Gemma license | safetensors, GGUF | Especializado en codigo, base Gemma |
| DeepSeek-Coder-6.7B | 6,7B | 16K | DeepSeek license | safetensors, GGUF | Fuerte en benchmarks de codigo |

Nota: los datos de los modelos comparativos son orientativos y pueden variar segun la version. No se dispone de benchmarks del modelo WikiMind para una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Informacion publica muy limitada: no hay benchmarks, no se detalla el contexto ni el dataset de entrenamiento, lo que dificulta evaluar su calidad real.
- Riesgo de alucinacion: como todo modelo de ~4,6B, puede generar codigo incorrecto o APIs inexistentes, especialmente en lenguajes poco representados.
- Sesgos conocidos: no documentados, pero al entrenarse presumiblemente con datos web puede heredar sesgos de genero, culturales y linguisticos.
- Limitacion idiomatica: solo soporta frances e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto limitado o desconocido: al no especificarse la ventana de contexto, no se recomienda para tareas que requieran contextos muy largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo cuantizado por un tercero (mradermacher): la calidad de las cuantizaciones puede degradar el rendimiento respecto al modelo original en safetensors, especialmente en Q2_K y Q3.
- Fecha de creacion futura (2026-12-04): dato anomalo que sugiere posible error en los metadatos del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/WikiMind-4-5B-E2B-Coder-GGUF
- Modelo base: https://huggingface.co/Tom09S/WikiMind-4-5B-E2B-Coder
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#WikiMind-4-5B-E2B-Coder-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
