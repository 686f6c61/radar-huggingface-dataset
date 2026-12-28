# mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-i1-GGUF

## Resumen
`mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-i1-GGUF` es la recopilación de cuantizaciones GGUF (estáticas y con imatrix) de un modelo de 31B de parámetros derivado de la familia Gemma-4, publicado por el usuario mradermacher el 25 de diciembre de 2026. El modelo base original es `petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16`, un merge generado con mergekit que incorpora una técnica de "abliteration" (decensor/heretic) para eliminar los mecanismos de rechazo y censura del modelo original. Está orientado a escritura creativa, roleplay, conversación fidelísima y generación de contenido sin filtros (nsfw).

La relevancia actual reside en que permite ejecutar localmente un modelo de 31B con cuantizaciones que van desde ~7,7 GB (IQ1_S) hasta ~20,5 GB (Q4_1), haciendo viable su despliegue en GPUs de consumo (RTX 3090/4090) o incluso en configuraciones con cuantizaciones muy agresivas (IQ2_XXS en ~9,2 GB). El repositorio ocupa 350,1 GB en total debido a la gran cantidad de variantes GGUF disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma-4; detalles exactos no disponibles) |
| Parametros totales | 32.106.631.740 (~31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, Q2_K_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M (imatrix y estáticas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con imatrix opcional para recuantización) |

## Arquitectura y entrenamiento
El modelo subyacente pertenece a la arquitectura Gemma-4 (transformer denso con atención multi-cabeza estándar y posiblemente mecanismos avanzados propios de la familia, aunque la model card no detalla componentes específicos). El proceso de creación combina dos fases: primero, un merge con mergekit a partir de checkpoints de Gemma-4 para construir la variante "Dark Gemistry"; segundo, una ablación ("heretic"/decensored/abliterated) que modifica las direcciones de rechazo en los pesos para permitir respuestas sin filtros de censura. El resultado se exporta a bf16 y luego se cuantiza con la cadena de mradermacher usando imatrix y cuantizaciones estáticas e "i1" (IQ). No se dispone de información detallada sobre el dataset de entrenamiento, proceso de RLHF/DPO ni número de tokens. El modelo está marcado como "vision model" en la model card, lo que sugiere soporte de entrada multimodal mediante archivos mmproj separados (en el repositorio estático).

## Capacidades
- Generación de texto en inglés con foco en escritura creativa y roleplay conversacional.
- Modo sin censura: respuestas sin rechazo a contenido sensible, nsfw o controvertido (etiquetas `uncensored`, `abliterated`, `decensored`, `nsfw`).
- Conversación multi-turno y contextual.
- Soporte de visión probable (mencionado en la model card como vision model; mmproj en repositorio estático).
- No hay confirmación de tool calling, function calling, agentes o razonamiento multi-paso específicos.
- Capacidades multilingües limitadas al inglés (`language: en`).

## Casos de uso
- Roleplay y ficción interactiva: el modelo está optimizado para conversación sin filtros y narrativa extensa, ideal para motores de personajes y juegos de texto.
- Escritura creativa profesional sin moderación: generación de relatos, guiones y escenas con contenido adulto o sensible que otros modelos rechazarían.
- Investigación en seguridad y alineación: permite estudiar cómo afecta la abliteración al comportamiento del modelo y a las tasas de rechazo.
- Evaluación de cuantizaciones extremas: el rango IQ1 a Q6 y los archivos imatrix facilitan experimentos comparativos de calidad/tamaño en hardware limitado.
- Despliegue local en GPU de consumo: con Q4_K_M (~19,6 GB) cabe en RTX 3090/4090 con cuantizaciones menores, y con IQ2/IQ3 en GPUs de 8-12 GB.
- Prototipado de asistentes sin políticas restrictivas para flujos internos (por ejemplo, generación de guiones para pruebas de estrés de sistemas de moderación).
- Evaluación de la estabilidad de merges via mergekit: útil para investigadores que quieran reproducir o iterar variantes de la receta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada (inferencia): desde ~8-10 GB con IQ1/IQ2 hasta ~19-20 GB con Q4_K_M/Q4_1 y ~25-30 GB con Q6_K. Para Q4_K_S (~18,7 GB) se recomienda una GPU de 24 GB.
- GPUs recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q4_K_M, A6000/A100 40-80 GB para cuantizaciones altas y bf16. En GPUs de 12 GB (RTX 3060 12 GB, RX 6700 XT) viable con IQ2/IQ3.
- Cabe en consumer GPU: sí, en RTX 3090/4090 (Q4_K_M), RTX 4080 (Q3_K_M), y RTX 3060 12 GB con IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, KoboldCpp, o cualquier runtime compatible con GGUF. El modelo base en bf16 se puede cargar con transformers (endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-i1-GGUF | 32,1B | no disponible | apache-2.0 | GGUF (cuantizaciones i1 + estáticas) |
| petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16 (base) | 32,1B | no disponible | apache-2.0 | safetensors bf16 |
| mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-GGUF | 32,1B | no disponible | apache-2.0 | GGUF estáticas + mmproj |
| Otros Gemma-4 31B abliterated (no listados) | ~31B | no disponible | apache-2.0 | no disponible |

Los comparables directos son las dos variantes del mismo modelo (base bf16 y GGUF estáticas) y otras versiones abliterated de Gemma-4 de tamaño similar, para las que no se dispone de datos concretos en la información proporcionada. El rendimiento comparativo no está documentado.

## Limitaciones y advertencias
- Sesgos desconocidos: no hay evaluación de sesgos; la abliteración puede amplificar respuestas sesgadas o inapropiadas.
- Riesgo de alucinación: inherente a modelos de 31B y mayor en cuantizaciones muy bajas (IQ1/IQ2, con notas del autor como "for the desperate" o "lower quality").
- Idioma: solo inglés declarado; el rendimiento en español no está documentado.
- Restricciones de licencia: apache-2.0 (permite uso comercial), pero el contenido generado puede ser sensible (nsfw, sin censura); el uso queda bajo responsabilidad del usuario.
- Modelo marcado como `not-for-all-audiences`: no apto para menores ni para despliegues públicos sin moderación externa.
- La calidad en cuantizaciones IQ1/IQ2 puede degradar severamente la coherencia y aumentar alucinaciones.
- Repositorio muy grande (350,1 GB): la descarga completa no es práctica; conviene descargar solo el archivo GGUF deseado y, si aplica, los mmproj.
- El proceso de abliteración no es una garantía: puede eliminar mecanismos de seguridad de forma parcial e impredecible.

## Enlaces
- Repositorio Hugging Face (este repo): https://huggingface.co/mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-i1-GGUF
- Página de conveniencia del autor: https://hf.tst.eu/model#Gemma-4-Dark-Gemistry-31B-heretic-bf16-i1-GGUF
- Cuantizaciones estáticas (GGUF + mmproj): https://huggingface.co/mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-GGUF
- Modelo base bf16: https://huggingface.co/petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16
- Guía de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
