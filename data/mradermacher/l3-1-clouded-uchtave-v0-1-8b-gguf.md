# mradermacher/L3.1-Clouded-Uchtave-v0.1-8B-GGUF

## Resumen

L3.1-Clouded-Uchtave-v0.1-8B es un modelo de lenguaje de 8.030.261.312 parámetros derivado de Llama 3.1, creado por el usuario kromeurus mediante técnicas de fusión de modelos (mergekit) y orientado a roleplay, narrativa interactiva (storytelling) y conversación de personajes. La versión aquí documentada es una cuantización estática en formato GGUF publicada por mradermacher, un mantenedor habitual de cuantizaciones para la comunidad de inferencia local. El modelo base conserva la licencia Llama 3.1 y está entrenado únicamente en inglés.

El modelo no es un lanzamiento de un laboratorio, sino una fusión comunitaria pensada para obtener un comportamiento creativo y de personaje concreto a partir de pesos de Llama 3.1 y otros modelos derivados. La model card es mínima: no documenta la receta de mezcla, los datasets de ajuste ni resultados de evaluación. Por tanto, buena parte de las especificaciones técnicas (contexto efectivo, proceso de entrenamiento, benchmarks) no están disponibles y se indican como tales.

Su relevancia práctica es acotada: sirve a quienes despliegan modelos de rol en local con llama.cpp u Ollama, y necesitan variantes cuantizadas de 3 a 16 GB. Para uso en producción generalista o tareas de razonamiento y código no hay evidencia publicada que lo respalde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1, según el nombre y la licencia del modelo base); detalles de la fusión no disponibles |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.1 soporta 128K, pero no se confirma para esta fusión) |
| Tipos de cuantizacion | GGUF: Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de 8.000 millones de parámetros, heredada de la familia Llama 3.1. El modelo se ha generado mediante mergekit, una herramienta de fusión de pesos que combina varios modelos ya entrenados sin un nuevo ciclo de preentrenamiento completo. La model card no especifica qué modelos se fusionaron, con qué método (SLERP, TIES, DARE, passthrough, etc.) ni con qué proporciones, por lo que la receta exacta no está disponible.

Tampoco hay información sobre datos de ajuste fino, número de tokens de entrenamiento, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Las etiquetas del repositorio (roleplay, RP, storytelling, not-for-all-audiences) indican que la fusión busca un estilo conversacional y creativo, presumiblemente a partir de modelos afinados para rol, pero esto es una inferencia a partir de las etiquetas y no un dato documentado.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos multi-turno con personajes.
- Roleplay y narrativa interactiva: mantenimiento de personajes, estilo y escenas a lo largo de una conversación.
- Storytelling creativo: continuación de relatos, descripción de escenas y diálogo ficcional.
- Conversación general en inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el perfil del modelo no lo sugiere.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Roleplay de personajes en local: el modelo está etiquetado explícitamente para RP y puede sostener conversaciones de personaje con llama.cpp u Ollama en una GPU de consumo, usando cuantizaciones Q4_K_M o Q5_K_M.
- Escritura asistida de ficción: generación de diálogos y escenas para autores que quieran un borrador rápido en inglés, con control de estilo mediante prompts de sistema.
- Prototipado de chatbots de entretenimiento: útil para validar interfaces de chat y flujos de conversación antes de invertir en modelos mayores o con API de pago.
- Motores de narrativa para videojuegos independientes: integración vía llama.cpp en un servidor local para generar respuestas de PNJ, aceptando la latencia de un modelo de 8B cuantizado.
- Experimentación con fusiones de modelos: sirve como caso de estudio para quienes investigan mergekit y quieren comparar el comportamiento de distintas mezclas de Llama 3.1.
- Evaluación de cuantizaciones: la disponibilidad de 15 variantes GGUF permite medir el impacto de la cuantización en la calidad del texto creativo con hardware modesto.
- Generación de contenido para juegos de mesa o campañas de rol: el modelo puede improvisar descripciones y respuestas de PNJ en inglés durante una partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,3 GB (Q2_K) hasta 8,6 GB (Q8_0); la versión f16 ocupa unos 16,2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4 a Q8; A100 o H100 solo si se necesita servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, desde una GPU de 6-8 GB con Q4_K_S o IQ4_XS; las variantes Q6_K y Q8_0 requieren 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI (el repositorio incluye la etiqueta endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa para este caso sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L3.1-Clouded-Uchtave-v0.1-8B (GGUF) | 8,03B | No disponible | Roleplay y storytelling (fusión) | Llama 3.1 | GGUF en Hugging Face |
| Llama 3.1 8B Instruct | 8,03B | 128K | Asistente generalista | Llama 3.1 | Safetensors y GGUF de terceros |
| Mistral 7B Instruct | 7,24B | 32K | Asistente generalista | Apache 2.0 | Safetensors y GGUF |
| Qwen2.5 7B Instruct | 7,62B | 128K | Asistente generalista multilingüe | Apache 2.0 | Safetensors y GGUF |

La comparación de rendimiento con estas alternativas no está disponible, ya que no se han publicado evaluaciones del modelo. Frente a ellas, la diferencia principal es el enfoque creativo y la licencia Llama 3.1, más restrictiva que Apache 2.0.

## Limitaciones y advertencias

- No hay benchmarks publicados: no se puede verificar su calidad frente al modelo base ni frente a alternativas.
- La receta de fusión no está documentada, lo que dificulta reproducir el modelo o auditar su procedencia.
- Entrenado solo en inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación inherente a un modelo de 8B sin evaluación publicada, especialmente en tareas factuales.
- La etiqueta not-for-all-audiences indica que el modelo puede generar contenido adulto o sensible; requiere moderación en despliegues públicos.
- La licencia Llama 3.1 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar sus términos antes de integrarlo en un producto.
- El contexto efectivo no está confirmado; no se debe asumir la ventana de 128K de Llama 3.1 sin pruebas.
- Es una cuantización estática: las variantes IQ del repositorio i1-GGUF pueden ofrecer mejor calidad por tamaño, según el propio autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/L3.1-Clouded-Uchtave-v0.1-8B-GGUF
- Modelo base: https://huggingface.co/kromeurus/L3.1-Clouded-Uchtave-v0.1-8B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/L3.1-Clouded-Uchtave-v0.1-8B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#L3.1-Clouded-Uchtave-v0.1-8B-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
