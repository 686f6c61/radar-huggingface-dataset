# klyce-ai/Klyce-300M-Instruct

## Resumen

Klyce-300M-Instruct es un modelo de lenguaje conversacional de 304,1 millones de parametros desarrollado integramente desde cero por Klyce AI, y afina­do para instrucciones a partir de su modelo base Klyce-300M-Base. Emplea una arquitectura Llama (`LlamaForCausalLM`) con 24 capas, dimension oculta de 1024, FFN de 2816 y atencion GQA con 16 cabezas de consulta y 4 de clave/valor, con una ventana de contexto de 2048 tokens.

Su relevancia radica en ser un modelo extremadamente ligero pensado para ejecutarse en CPU, portatiles y dispositivos edge, con cuantizaciones GGUF de 182 MB (Q4_K_M) y 309 MB (Q8_0). El ajuste se realizo por SFT sobre 64.950 conversaciones multi-turno (2 epocas, perdida solo en turnos del asistente), con una perdida de validacion final de 1,8102, y el modelo se distribuye bajo licencia Apache 2.0 con soporte nativo para Transformers, Ollama y plantillas ChatML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): 24 capas, 1024 dimension oculta, FFN 2816, atencion GQA 16Q/4KV |
| Parametros totales | 304.137.216 (~304,1 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | bfloat16 (safetensors), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Ingles (`en`); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (Q8_0, Q4_K_M), plantillas `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama estandar de tipo decoder-only con 24 capas, dimension de modelo de 1024, capa feed-forward de 2816 y atencion con agrupacion de consultas (16 cabezas de consulta y 4 de clave/valor). El preentrenamiento se realizo desde cero sobre 723,0 millones de tokens, y el ajuste de instrucciones consistio en SFT sobre 64.950 conversaciones multi-turno durante 2 epocas, aplicando la perdida unicamente a los turnos del asistente.

El formato de chat empleado es ChatML (`<|im_start|>role\n...<|im_end|>`). El ajuste se realizo sobre los datasets `HuggingFaceTB/smoltalk` y `HuggingFaceH4/ultrachat_200k`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas naturales a saludos y conversacion cotidiana.
- Mantenimiento de contexto en conversaciones multi-turno dentro de la ventana de 2048 tokens.
- Identidad propia definida: el modelo reconoce llamarse Klyce y distingue su identidad de ChatGPT, Gemini, Claude, Llama y otros modelos.
- Restriccion explicita para no inventar comandos de barra (`/help`, `/search`), plugins o herramientas que no posee.
- Formato ChatML con soporte de mensaje de sistema.
- No dispone de tool calling, function calling, capacidades de agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Chatbots conversacionales en dispositivos edge: el modelo cabe en 182 MB en Q4_K_M y puede ejecutarse en Raspberry Pi, moviles o portatiles de gama baja para asistentes locales sin conexion, gracias a su ventana de 2048 tokens y su entrenamiento en conversacion cotidiana.
- Prototipado rapido de aplicaciones de chat en Ollama: con `ollama run hf.co/klyce-ai/Klyce-300M-Instruct:Q4_K_M` se obtiene un asistente funcional en minutos, ideal para validar interfaces conversacionales antes de escalar a modelos mayores.
- Educacion y demos de IA generativa: su tamano reducido permite desplegarlo en portatiles de estudiantes y aulas para demostrar conceptos de tokenizacion, plantillas ChatML e inferencia local sin GPU.
- Generacion de respuestas de baja latencia en CPU: al ser un modelo denso de 304 M, la generacion en CPU es viable para aplicaciones que requieren respuestas inmediatas en entornos sin acelerador.
- Asistentes embebidos en aplicaciones de escritorio o CLI: integrable via Transformers o llama.cpp para asistencia simple en herramientas locales, con la advertencia de que no debe usarse para consultas factuales criticas.
- Evaluacion comparativa de tecnicas de SFT: su documentacion detalla tamano de dataset, epocas, perdida de validacion y configuracion de atencion GQA, lo que lo convierte en una referencia reproducible para investigacion sobre ajuste de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en bfloat16 (pesos de 580,1 MB), 0,31 GB en GGUF Q8_0 y 0,18 GB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), llama.cpp, Ollama (via `Modelfile` incluido), text-generation-inference segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor indica que "se ejecuta sin esfuerzo en CPU de consumo, portatiles y dispositivos edge" en Q4_K_M o Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Klyce-300M-Instruct | 304,1 M | 2048 | Ingles | Apache 2.0 | safetensors, GGUF | No disponible |
| Klyce-300M-Base | 304,1 M | 2048 | Ingles | Apache 2.0 | safetensors, GGUF | No disponible |
| SmolLM2-360M-Instruct | 360 M | 8192 | Ingles | Apache 2.0 | safetensors, GGUF | No disponible en esta ficha |
| Qwen2.5-0.5B-Instruct | 494 M | 32K | Multilingue | Apache 2.0 | safetensors, GGUF | No disponible en esta ficha |

La comparativa se limita a datos estructurales; no se dispone de resultados de benchmarks que permitan comparar rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido (304 M): no es adecuado para conocimiento especializado profundo, matematicas complejas ni recuperacion de hechos; el propio autor recomienda verificar cualquier dato importante de forma independiente.
- Riesgo de alucinacion elevado en preguntas factuales o tecnicas, inherente a un modelo de esta escala entrenado con 723 M tokens de preentrenamiento.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Soporte unicamente en ingles segun los metadatos; no se garantiza calidad en castellano u otros idiomas.
- Sin capacidades de tool calling, function calling, agentes, vision ni audio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; conviene revisar los terminos completos de la licencia para produccion.
- El modelo ha sido creado en diciembre de 2026 y cuenta con muy pocas descargas (245) y likes (1), por lo que su validacion por la comunidad es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/klyce-ai/Klyce-300M-Instruct
- Modelo base: https://huggingface.co/klyce-ai/Klyce-300M-Base
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
