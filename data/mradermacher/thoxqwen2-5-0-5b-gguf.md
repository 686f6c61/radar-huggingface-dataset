# mradermacher/ThoxQwen2.5-0.5B-GGUF

## Resumen

ThoxQwen2.5-0.5B-GGUF es la version cuantizada en formato GGUF del modelo ThoxQwen2.5-0.5B, un modelo de lenguaje de 494 millones de parametros derivado de la familia Qwen2.5 y afinado mediante SFT (supervised fine-tuning) sobre el dataset Thox-ai/thox-factory-sft-v5. La cuantizacion ha sido realizada por mradermacher, un conocido publicador de versiones GGUF para inferencia local, y esta pensada para despliegue en dispositivos con recursos limitados (edge, on-device, local-first).

El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a un unico idioma (ingles). Su tamano reducido (menos de 500 millones de parametros) lo hace adecuado para ejecucion en CPU, moviles, Raspberry Pi o GPUs de gama baja, aunque con las limitaciones propias de un modelo de este tamano en tareas de razonamiento complejo.

La relevancia de esta ficha radica en que permite evaluar rapidamente si un modelo de menos de 0.5B parametros, con cuantizaciones desde 0.4 GB, puede cubrir necesidades concretas de inferencia local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en formato transformers) |

## Arquitectura y entrenamiento

El modelo base ThoxQwen2.5-0.5B deriva de Qwen2.5-0.5B, una arquitectura transformer decoder-only con atencion por ventanas deslizantes y RoPE, disenada por Alibaba para modelos pequenos de alta eficiencia. Sobre esa base, Thox-ai ha aplicado un proceso de SFT (supervised fine-tuning) utilizando el dataset Thox-ai/thox-factory-sft-v5, segun los metadatos de la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version publicada por mradermacher es una cuantizacion estatica del modelo fusionado (merged), generada con herramientas de conversion de Hugging Face a GGUF. Se ofrecen cuantizaciones de 2 a 16 bits por peso, incluyendo variantes IQ (imatrix) en un repositorio separado (ThoxQwen2.5-0.5B-i1-GGUF) para quienes priorizan calidad frente a tamano. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a escenarios de asistencia y chat.
- Afinado mediante SFT, lo que sugiere capacidad para seguir instrucciones y mantener dialogos multi-turno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; por su tamano (0.5B) es previsible que sea limitado.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Compatibilidad con endpoints y despliegue local (tags: on-device, edge, ollama, local-first).

## Casos de uso

- Asistente local en dispositivos edge: el modelo cabe en menos de 1 GB en cuantizacion Q4_K_M, por lo que puede ejecutarse en Raspberry Pi, moviles o mini-PCs para tareas de chat basico sin conexion.
- Clasificacion y etiquetado de texto en ingles: con 0.5B parametros y baja latencia en CPU, es adecuado para pipelines de preprocesado, moderacion o categorizacion de tickets.
- Autocompletado y generacion de texto corto en aplicaciones de escritorio: integrable via llama.cpp u Ollama para sugerencias en editores o formularios.
- Prototipado rapido de agentes conversacionales: sirve como modelo de desarrollo para validar prompts y flujos antes de escalar a modelos mayores.
- Generacion de respuestas FAQ en entornos sin GPU: su huella de memoria reducida permite desplegarlo en contenedores ligeros con CPU.
- Educacion e investigacion: util como modelo de referencia para estudiar tecnicas de cuantizacion (comparar Q2_K frente a Q8_0) y el impacto en calidad.
- Filtrado o resumen de documentos cortos en ingles: aunque limitado por contexto desconocido, puede emplearse en tareas de extraccion simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0.4 GB (Q2_K/Q3_K_S) y 1.1 GB (f16), segun la cuantizacion elegida.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama (tag ollama), y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por el tamano, se espera alta velocidad en CPU y muy alta en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxQwen2.5-0.5B-GGUF | 494M | no disponible | Apache 2.0 | GGUF | Afinado SFT, solo ingles |
| Qwen2.5-0.5B (base) | 494M | 32K (segun documentacion publica de Qwen2.5) | Apache 2.0 | safetensors, GGUF | Modelo original multilingue |
| SmolLM2-360M | 360M | 8K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Alternativa pequena de Hugging Face |
| Gemma 2 2B | 2.6B | 8K (segun documentacion publica) | Gemma Terms | safetensors, GGUF | Mayor calidad, mayor tamano |

Nota: los datos de contexto de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; verificar antes de usar en produccion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen2.5 y afinarse en un dataset propio, puede heredar sesgos del corpus original.
- Riesgo de alucinacion: elevado por el tamano reducido (0.5B) y por tratarse de un modelo afinado con SFT sin refuerzo documentado.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta documentada, lo que impide garantizar conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen2.5 y del dataset de SFT.
- Caveats para produccion: no se han publicado benchmarks ni evaluaciones de seguridad; el modelo no debe usarse en aplicaciones criticas sin validacion previa. La ausencia de datos sobre tool calling o agentes limita su uso en flujos automatizados complejos.
- La model card no documenta el proceso de entrenamiento ni la composicion del dataset, lo que dificulta auditar su comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ThoxQwen2.5-0.5B-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/ThoxQwen2.5-0.5B-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#ThoxQwen2.5-0.5B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
