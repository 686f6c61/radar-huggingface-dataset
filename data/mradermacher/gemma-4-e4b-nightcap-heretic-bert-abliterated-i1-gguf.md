# mradermacher/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-i1-GGUF

## Resumen
Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-i1-GGUF es un conjunto de cuantizaciones GGUF (tanto estáticas como con imatrix) del modelo hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated, publicado por el usuario mradermacher. Se trata de una variante "abliterated" (con las capas de rechazo eliminadas mediante técnicas de abliteración y de "heretic") de un modelo basado en la familia Gemma 4 de Google, orientada a eliminar los mecanismos de censura del modelo original.

El modelo cuenta con 7.463.013.674 parámetros en sus pesos completos, lo que lo sitúa en el rango de modelos de aproximadamente 7-8B. La model card indica que se trata de un modelo con capacidad de visión (vision model) y que está etiquetado para conversación (conversational). Los datasets empleados en el proceso de ajuste/abliteración son mlabonne/harmful_behaviors, mlabonne/harmless_alpaca, heretic-org/Semantic-Harmful y heretic-org/Semantic-Harmless.

La relevancia de este repositorio radica en que ofrece múltiples niveles de cuantización GGUF (desde IQ1_S hasta Q6_K según los tags) para ejecutar el modelo en hardware de consumo, con un tamaño de repositorio de 111,0 GB debido al gran número de variantes publicadas. Está pensado para desarrolladores e investigadores que necesiten ejecutar localmente una variante sin censura de un modelo de la familia Gemma, con soporte de endpoints y formato de pesos GGUF compatible con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como transformers; variante basada en Gemma 4 con capacidad de vision) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, entre otras (IEEE/llama.cpp) |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento
No se dispone en la informacion proporcionada de la arquitectura interna detallada del modelo base (transformer, MoE o hibrida). Los metadatos del Hub indican que el modelo base es hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated, etiquetado con transformers y con capacidad de vision, y que el repositorio de cuantizaciones se ha generado mediante cuantizacion ponderada con imatrix (weighted/imatrix quants) a partir de dicho modelo base.

La model card indica que el ajuste/abliteración empleó los datasets mlabonne/harmful_behaviors, mlabonne/harmless_alpaca, heretic-org/Semantic-Harmful y heretic-org/Semantic-Harmless. El nombre del modelo hace referencia a técnicas de "abliteración" (eliminación de direcciones de rechazo) y "heretic", además de BERT apply y Nightcap. No se han detallado el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO. Las cuantizaciones de mradermacher se generaron con la etiqueta nicoboss y output_tensor_quantised, con una versión de cuantización 2.

## Capacidades
- Generación de texto conversacional (etiqueta conversational).
- Capacidad de visión (la model card indica explícitamente que es un modelo de visión; los archivos mmproj, si existen, están en el repositorio estático).
- Variante "abliterated": se han eliminado mecanismos de rechazo, lo que permite responder a contenidos que el modelo original podría rechazar.
- Idiomas: solo inglés según los metadatos (language: en).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se detallan en la información disponible capacidades concretas de tool calling, function calling, razonamiento multi-paso, matemáticas o razonamiento extendido.

## Casos de uso
- Investigación sobre alineación y seguridad: evaluar cómo responde un modelo sin mecanismos de rechazo a peticiones con contenido sensible, como estudio de robustez y sesgos de desalineación.
- Ejecución local en equipos de consumo: gracias a las numerosas cuantizaciones GGUF (desde aproximadamente 3,4 GB hasta los tamaños Q4/Q5/Q6), el modelo puede ejecutarse con llama.cpp u Ollama en una RTX 3060/4060/4090 o incluso en CPU.
- Experimentación con modelos abliterated: comparar el comportamiento del modelo "heretic" frente al modelo Gemma 4 original en tareas de generación de texto.
- Generación de texto en inglés en entornos offline: para pipelines internos que necesiten un modelo de aproximadamente 7B sin dependencia de API externa.
- Prototipado de aplicaciones conversacionales en inglés: con el formato GGUF se integra en servidores compatibles con endpoints, como llama.cpp server.
- Uso con capacidad de visión (si se incluyen los archivos mmproj del repositorio estático): análisis de imágenes en tareas de investigación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada según cuantización: i1-IQ1_S ~3,4 GB; i1-IQ2_XXS ~3,6 GB; i1-IQ3_M ~4,8 GB; i1-IQ4_XS ~5,1 GB; i1-Q4_K_S ~5,3 GB. Los tamaños de Q5 y Q6 no están listados en la tabla visible de la model card, pero deberían situarse en torno a 5,5-6,5 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A10G o superiores permiten cargar las cuantizaciones de mayor calidad (Q5/Q6) con holgura; GPU de 8 GB como RTX 4060/3060 son suficientes para IQ3/IQ4.
- Compatibilidad con GPU de consumo: sí. Las cuantizaciones i1-Q4_K_S o i1-IQ4_XS (≈5,3 GB) caben en la mayoría de GPU de 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con OpenAI (endpoints_compatible), y herramientas basadas en GGUF; los archivos imatrix permiten generar cuantizaciones propias.
- Latencia y throughput estimados: no disponible en la información proporcionada. No se han publicado números de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-i1-GGUF | 7.463.013.674 | no disponible | gemma | GGUF | Variante abliterated/heretic con cuantizaciones GGUF |
| hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated (modelo base) | 7.463.013.674 (según el tag base_model) | no disponible | gemma | Safetensors/transformers | Modelo base sin cuantizar del que derivan estas GGUF |
| Gemma 4 E4B estándar (familia oficial) | 7-8B (aprox.) | no disponible | gemma | Safetensors/GGUF | Versión oficial con mecanismos de rechazo intactos |
| Otros modelos abliterated de la comunidad (p. ej. variantes abliterated de Gemma/Llama de ~7B) | ~7-8B | no disponible | variable | GGUF | Alternativas similares con menor soporte de vision |

## Limitaciones y advertencias
- El modelo es una variante "abliterated": se eliminan mecanismos de rechazo, lo que puede derivar en la generación de contenido sensible, sesgado o inapropiado y en mayores riesgos de alucinación o de respuestas vulnerables.
- El idioma soportado es solo inglés (en); no hay soporte multilingüe declarado.
- La licencia "gemma" implica restricciones de uso comercial y de redistribución; es imprescindible revisar los términos de la Gemma License antes de cualquier uso en producción.
- El repositorio ocupa 111,0 GB; descargar todas las cuantizaciones puede resultar inviable en disco y ancho de banda.
- Los archivos mmproj (proyección multimodal) no están en esta cuantización i1; si se necesitan, deben buscarse en el repositorio estático.
- La calidad de las cuantizaciones IQ1/IQ2 es baja ("for the desperate", "mostly desperate", "very low quality" según la propia model card), por lo que no se recomiendan para producción.
- No se han publicado benchmarks, por lo que el rendimiento real no está verificado en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-GGUF
- Página de vista general y descargas: https://hf.tst.eu/model#Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-i1-GGUF
- Guía de uso de GGUF referenciada: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Datasets utilizados: https://huggingface.co/datasets/mlabonne/harmful_behaviors, https://huggingface.co/datasets/mlabonne/harmless_alpaca, https://huggingface.co/datasets/heretic-org/Semantic-Harmful, https://huggingface.co/datasets/heretic-org/Semantic-Harmless
