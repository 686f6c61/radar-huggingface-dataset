# ggufvault/Spark-X2.6-4B-i1-GGUF

## Resumen

Spark-X2.6-4B-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo base XHToken/Spark-X2.6-4B, publicado por el usuario ggufvault. Se trata de una colección de ficheros cuantizados con el método iMatrix (perfil `sota_protect`, corpus de referencia `bartowski_v6`) pensados para su uso con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base cuenta con 4.112.079.360 parámetros (aproximadamente 4,11B) y una arquitectura denominada `Spark2_5ForCausalLM`, con una ventana de contexto máxima de 1.048.576 tokens según la model card.

La relevancia de esta ficha radica en que ofrece cuantizaciones no lineales compactas (IQ4_NL, IQ4_XS, IQ3_M) que reducen el peso a entre 2,12 GB y 2,57 GB, permitiendo ejecutar un modelo de 4B con contexto muy largo en GPU de consumo. El repositorio está etiquetado para inglés y chino, se distribuye bajo licencia Apache 2.0 y se apoya en el modelo cuantizado original, sin que se documenten benchmarks ni datos de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM |
| Parametros totales | 4.112.079.360 (aproximadamente 4,11B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (GGUF, método iMatrix); las K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se ofrecen en otro repositorio |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ficheros individuales por cuantización) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `Spark2_5ForCausalLM`, una implementación de transformer causal para generación de texto con cabecera `custom_code` en transformers. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensiones ocultas, mecanismos de atención ni si incorpora técnicas como atención lineal o decodificación especulativa. La ventana de contexto declarada alcanza 1.048.576 tokens, lo que sugiere soporte de contexto extendido, aunque no se documenta el método concreto (RoPE, ALiBi u otro).

No se ha publicado en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o SFT. Tampoco se detallan innovaciones técnicas del modelo original. Lo que sí se documenta es el proceso de cuantización: se emplea el método iMatrix con protección de tensores de salida y embeddings en Q8_0 (`Q8_0` output/embedding tensor protection), perfil `sota_protect` y corpus de referencia `bartowski_v6`, generando cuantizaciones no lineales IQ* con eficiencias de 3,66, 4,25 y 4,50 bits por peso.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y generación de código: no hay documentación específica en la model card, por lo que no se puede confirmar ni descartar.
- Soporte de tool calling / function calling: la model card indica habilitar `--jinja` en llama-server para "native tool calling", lo que sugiere compatibilidad con plantillas Jinja para herramientas.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Contexto extendido de hasta 1.048.576 tokens declarado en la model card.
- Modo thinking: no se menciona en la información disponible.
- Visión y audio: no soportados según los metadatos (pipeline text-generation).

## Casos de uso

- Asistente conversacional local en inglés o chino: el modelo puede gestionar diálogos multi-turno con ventana de contexto muy amplia (hasta 1M tokens declarados), adecuado para usuarios que necesitan privacidad y ejecución en GPU de consumo con cuantizaciones IQ4_XS o IQ4_NL.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, puede resumir o responder preguntas sobre libros, contratos o informes extensos en una sola pasada, siempre que la VRAM disponible permita la caché KV correspondiente.
- Integración en pipelines con llama.cpp: el formato GGUF y las instrucciones de `llama-cli` y `llama-server` permiten desplegar un endpoint compatible con OpenAI para aplicaciones internas.
- Uso en LM Studio, Jan u Open WebUI: la model card proporciona configuraciones listas para estas interfaces, lo que facilita prototipado rápido y pruebas de prompting sin infraestructura adicional.
- Despliegue en Ollama: mediante `ollama run hf.co/ggufvault/Spark-X2.6-4B-i1-GGUF:IQ4_XS` se puede levantar el modelo en entornos de desarrollo con un solo comando.
- Automatización de tareas con tool calling: si se habilita `--jinja` en llama-server, el modelo puede invocar funciones expuestas por el servidor, útil para asistentes que consultan APIs o bases de datos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece tres niveles (IQ4_NL, IQ4_XS, IQ3_M) para medir el compromiso entre tamaño, VRAM y calidad en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (según la model card):
  - IQ4_NL: fichero de 2,57 GB, mínimo ~3,2 GB de RAM/VRAM.
  - IQ4_XS: fichero de 2,47 GB, mínimo ~3,1 GB de RAM/VRAM.
  - IQ3_M: fichero de 2,12 GB, mínimo ~2,7 GB de RAM/VRAM.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por el tamaño de las cuantizaciones, caben en GPU de consumo con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) para las cuantizaciones IQ3_M e IQ4_XS, siempre que se reserve espacio para la caché KV.
- Cabe en consumer GPU: sí, según los mínimos declarados (~2,7 a ~3,2 GB), en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (CLI y servidor OpenAI-compatible), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante conexión OpenAI-compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de la model card: elegir la cuantización más alta cuyo tamaño de fichero más 1-2 GB de headroom para caché KV quepa en la VRAM de la GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como alternativas de la misma categoría (modelos de ~4B en GGUF), podrían considerarse familias como Llama 3.2 3B, Qwen2.5 3B o Phi-3.5-mini, pero no se han incluido métricas comparativas en la model card, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.6-4B (i1-GGUF) | 4,11B | 1.048.576 | apache-2.0 | Hugging Face (ggufvault) |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado solo en inglés y chino, el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificarlo.
- Limitaciones de contexto o idioma: el contexto declarado de 1M tokens puede no ser efectivo en la práctica con cuantizaciones de 3-4 bits y VRAM limitada, ya que la caché KV crece con la longitud; los idiomas soportados son únicamente inglés y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base XHToken/Spark-X2.6-4B y del modelo base original XHToken/Spark-X2.6-4B-Base.
- Caveats para producción: el repositorio es una cuantización de terceros (ggufvault), no el modelo oficial; la model card no documenta el proceso de entrenamiento ni evaluaciones de calidad; las cuantizaciones IQ3_M pueden degradar notablemente el rendimiento en tareas sensibles a precisión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Spark-X2.6-4B-i1-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo base upstream: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/Spark-X2.6-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
