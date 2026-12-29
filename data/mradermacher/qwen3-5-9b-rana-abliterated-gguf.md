# mradermacher/Qwen3.5-9B-RANA-abliterated-GGUF

## Resumen
`Qwen3.5-9B-RANA-abliterated-GGUF` es una coleccion de cuantizaciones GGUF publicadas por mradermacher a partir del modelo `abliterant/Qwen3.5-9B-RANA-abliterated`, una variante "abliterated" (sin rechazo de contenido) del modelo Qwen3.5 de 9B de Alibaba. El modelo base incluye capacidad vision-language segun los tags del repositorio y esta etiquetado como conversacional y compatible con endpoints. El paquete de pesos completos registra 9.197.093.888 parametros y una licencia Apache 2.0.

El aporte de este repositorio concreto es la conversion a formato GGUF con 12 cuantizaciones estaticas (desde Q2_K de 4,1 GB hasta f16 de 18,5 GB) mas dos ficheros mmproj para el componente multimodal (0,7 GB en Q8_0 y 1,0 GB en f16). Esto permite ejecutar el modelo en llama.cpp, Ollama y otros motores compatibles con GGUF sobre GPU de consumo, algo inviable con los pesos originales en precision completa.

Es relevante ahora porque la familia Qwen3.5 es reciente y el ecosistema de cuantizaciones GGUF es la via principal para desplegar modelos de 9B con vision en hardware modesto. Ademas, la variante abliterated esta pensada para casos donde se requiere menor filtrado de contenido en generacion, aunque ello conlleva riesgos de seguridad que deben evaluarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5, con componente vision-language segun tags) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas), mas pesos transformers originales referenciados en el modelo base |

## Arquitectura y entrenamiento
No hay informacion detallada sobre la arquitectura en la model card de este repositorio; los tags apuntan a la familia Qwen3.5 con capacidad vision-language y a una modificacion mediante "abliteration", tecnica que identifica y anula las direcciones de activacion asociadas a los mecanismos de rechazo de contenido para eliminar la negativa a responder. El modelo base `abliterant/Qwen3.5-9B-RANA-abliterated` recibe el filtro sobre Qwen3.5-9B de 9.197.093.888 parametros.

No se detallan datos de entrenamiento (numero de tokens, composicion del dataset) ni metodos de alineamiento como RLHF o DPO en la informacion disponible. Tampoco se especifica si hay innovaciones tecnicas adicionales mas alla de la cuantizacion GGUF (las cuantizaciones i1 con imatrix se publican en un repositorio separado: `mradermacher/Qwen3.5-9B-RANA-abliterated-i1-GGUF`).

## Capacidades
- Generacion de texto conversacional multi-turno (tag `conversational`).
- Capacidad vision-language, dado que el repositorio incluye ficheros mmproj para el modulo multimodal; el uso con imagenes requiere cargar el mmproj junto al modelo principal en engines como llama.cpp.
- Comportamiento "abliterated": menor tasa de rechazo de contenido frente al modelo Qwen3.5 original.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, razonamiento, matematicas o agentes multi-step: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el unico idioma declarado es ingles (`en`).

## Casos de uso
- Procesamiento de imagenes en local con vision: cargando el fichero `mmproj` junto con una cuantizacion Q4_K_M o Q5_K_M en llama.cpp, se puede describir o analizar imagenes en hardware de consumo con un modelo de ~6 GB.
- Asistente conversacional sin filtros para investigacion en seguridad de IA: la variante abliterated permite estudiar comportamientos de modelos sin rechazo de contenido en entornos controlados.
- Despliegue en Ollama o motores GGUF: el modelo es directamente utilizable en pipelines locales que ya usan GGUF, sin necesidad de GPU de datacenter.
- Generacion de contenido editorial creativo sin restricciones: redaccion de textos donde el modelo original rechaza determinadas peticiones (ficcion explicita, temas sensibles), con la advertencia de revision humana.
- Evaluacion comparativa de cuantizaciones: los 12 niveles GGUF permiten medir el impacto de cuantizacion en calidad para un modelo de 9B con vision.
- Prototipado de aplicaciones VLM en estaciones de trabajo: el par f16 (18,5 GB) + mmproj-f16 sirve como referencia de maxima calidad para comparar con cuantizaciones menores durante el desarrollo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada segun cuantizacion: Q2_K ~4,1 GB; Q4_K_M ~5,9 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB (tamanos de fichero, debe sumarse overhead de KV cache y, para vision, los ~0,7-1,0 GB del mmproj).
- GPU recomendadas: no disponible en la documentacion, pero por tamano encaja en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizaciones Q4-Q8; en A100/H100 sin problema con f16.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_S/Q4_K_M (unos 5,6-5,9 GB) en GPUs de 8 GB o superiores; con Q8_0 en GPUs de 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; los ficheros mmproj habilitan inferencia multimodal en llama.cpp. vLLM y TGI no se mencionan para GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-9B-RANA-abliterated-GGUF (este) | ~9,2B | no disponible | Si (via mmproj) | Apache 2.0 | GGUF |
| abliterant/Qwen3.5-9B-RANA-abliterated (base) | ~9,2B | no disponible | Si (tag vision-language) | Apache 2.0 | Pesos transformers |
| Qwen3.5-9B (original de Alibaba) | ~9B | no disponible | no disponible | Apache 2.0 (asumida por la familia Qwen) | Pesos originales |
| mradermacher/Qwen3.5-9B-RANA-abliterated-i1-GGUF | ~9,2B | no disponible | Si | Apache 2.0 | GGUF con imatrix |

## Limitaciones y advertencias
- El proceso de abliteration reduce los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o inapropiado que el original rechazaria. No es apto para produccion sin capas de moderacion adicionales.
- Solo se declara soporte de ingles (`en`); el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: no hay datos de benchmarks que cuantifiquen su fiabilidad, y la cuantizacion degrada aun mas la calidad en niveles bajos (Q2_K, Q3_K_S).
- Los ficheros Q3_K_M estan marcados como "lower quality" por el propio autor; para calidad fiable usar Q4_K_M o superiores.
- El componente multimodal requiere cargar correctamente el mmproj; omitirlo elimina la capacidad de vision.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre los contenidos generados recae en el usuario.
- Modelo reciente (creado el 25 de diciembre de 2026): ecosistema de evaluacion comparativa minimo (0 likes al momento de la captura).

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-9B-RANA-abliterated-GGUF
- Modelo base: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated
- Variante con cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Qwen3.5-9B-RANA-abliterated-i1-GGUF
- Pagina de resumen de descargas: https://hf.tst.eu/model#Qwen3.5-9B-RANA-abliterated-GGUF
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
