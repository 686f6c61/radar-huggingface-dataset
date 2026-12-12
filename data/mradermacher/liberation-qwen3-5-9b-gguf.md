# mradermacher/Liberation-Qwen3.5-9B-GGUF

## Resumen

Liberation-Qwen3.5-9B-GGUF es la versión cuantizada en formato GGUF del modelo TeskesLab/Liberation-Qwen3.5-9B, un modelo de lenguaje de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) derivado de la familia Qwen3.5 y sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo y censura, seguido de un ajuste fino orientado a instrucciones. La cuantización la mantiene mradermacher, un mantenedor habitual de GGUF en Hugging Face, que publica versiones estáticas y con imatrix de modelos populares para facilitar su ejecución en hardware de consumo.

El modelo resuelve el problema de desplegar localmente un modelo de ~9B con comportamiento sin censura (uncensored) en entornos donde no se dispone de GPUs de datacenter. Al ofrecer cuantizaciones desde Q2_K (4,1 GB) hasta f16 (18,5 GB), permite ajustar el equilibrio entre calidad y requisitos de memoria, desde portátiles con 8 GB de VRAM hasta estaciones con 24 GB. Es relevante ahora porque la demanda de modelos locales sin restricciones de contenido crece entre investigadores y desarrolladores que necesitan estudiar comportamientos del modelo sin filtros.

La arquitectura subyacente es la de Qwen3.5, un transformer decoder-only con atención estándar, del que no se detallan en la información disponible ni la longitud de contexto ni la composición exacta del dataset de entrenamiento. La licencia Apache 2.0 facilita su uso comercial, aunque el proceso de abliteration introduce caveats de calidad que conviene evaluar antes de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5) |
| Parámetros totales | 9.197.093.888 (~9,2 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; variantes imatrix en el repo i1-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base TeskesLab/Liberation-Qwen3.5-9B parte de la arquitectura Qwen3.5, un transformer decoder-only con atención multi-cabeza estándar. Sobre ese checkpoint se aplicó abliteration, una técnica que identifica y proyecta fuera las direcciones de activación asociadas al rechazo de peticiones, y posteriormente un ajuste fino supervisado orientado a instrucciones. La información disponible no especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La contribución de esta ficha es la cuantización: mradermacher genera versiones estáticas con llama.cpp (quantize_version 2, tensores de salida cuantizados, conversión desde formato HF) y publica además cuantizaciones ponderadas con imatrix en el repositorio Liberation-Qwen3.5-9B-i1-GGUF, que suelen ofrecer mejor calidad por bit que las estáticas equivalentes. No se documentan innovaciones arquitectónicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con ajuste fino de instrucciones.
- Comportamiento sin censura (abliterated): menor tendencia a rechazar peticiones que el modelo base.
- Razonamiento general y respuesta a instrucciones complejas heredado de Qwen3.5.
- Soporte multimodal parcial: el repositorio incluye ficheros mmproj (Q8_0 y f16) como suplemento multi-modal, lo que sugiere capacidad de visión en el modelo base, aunque la información disponible no lo confirma explícitamente.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta explícitamente capacidad de agentes o razonamiento multi-paso más allá del heredado de Qwen3.5.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar cómo varía el comportamiento al eliminar las direcciones de rechazo, comparando respuestas con el Qwen3.5 original en tareas controladas.
- Generación creativa sin restricciones de contenido: escritura de ficción, guiones o narrativa adulta donde los filtros del modelo base resultan limitantes, ejecutándose localmente en una RTX 4090 con Q5_K_M (6,8 GB).
- Despliegue en portátiles de gama media: la cuantización Q4_K_S (5,6 GB) permite ejecutar el modelo en GPUs de 8 GB de VRAM vía llama.cpp u Ollama, con latencia aceptable para chat interactivo.
- Prototipado de asistentes conversacionales en inglés: con Q8_0 (9,9 GB) se obtiene la mejor calidad dentro del formato GGUF para integrar en aplicaciones de chat mediante la API compatible de llama.cpp.
- Evaluación comparativa de cuantizaciones: el repo i1-GGUF con imatrix permite medir la degradación de perplejidad entre Q2_K y Q8_0 en un modelo de 9B, útil para calibrar políticas de cuantización internas.
- Experimentación con modelos multimodales locales: los ficheros mmproj permiten probar entrada de imágenes en llama.cpp si el modelo base confirma esa capacidad, en un entorno totalmente offline.
- Fine-tuning posterior sobre GGUF: aunque el formato no está pensado para entrenamiento, sirve como referencia de calidad para decidir si merece la pena reentrenar el checkpoint safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~4,1 GB; Q4_K_M ~5,9 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB. Añadir ~0,7-1,0 GB si se usa el suplemento mmproj multimodal.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q4_K_M/Q5_K_M; RTX 4090 24 GB para Q8_0 o f16 con contexto amplio; A100/H100 solo necesarias para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6-8 GB hasta Q8_0 en 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de llama.cpp; el repo declara endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Liberation-Qwen3.5-9B-GGUF | ~9,2 B | no disponible | Apache 2.0 | GGUF | Abliterated, solo inglés, cuantizaciones estáticas e imatrix |
| TeskesLab/Liberation-Qwen3.5-9B | ~9,2 B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva esta ficha |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | ~30 B (MoE, ~3 B activos) | no disponible | no disponible | GGUF | Alternativa abliterated de mayor tamaño y arquitectura MoE |
| Qwen3.5-9B original (familia) | ~9 B | no disponible | no disponible | safetensors/GGUF | Modelo con censura estándar; referencia de calidad frente a la versión abliterated |

## Limitaciones y advertencias

- La abliteration degrada capacidades: es habitual perder rendimiento en razonamiento, matemáticas y seguimiento de instrucciones frente al modelo original, aunque no se han publicado métricas que lo cuantifiquen.
- Riesgo elevado de alucinación y de generar contenido dañino, ilegal o sexualmente explícito al haberse eliminado los mecanismos de rechazo; no es apto para aplicaciones de cara al público sin moderación externa.
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada; conviene verificar el valor real en el config del modelo base antes de diseñar aplicaciones con contexto largo.
- Soporte de tool calling y function calling no documentado; no asumir compatibilidad con pipelines de agentes.
- Licencia Apache 2.0 permite uso comercial, pero el responsable del despliegue asume la responsabilidad legal del contenido generado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validación comunitaria.
- Las cuantizaciones Q2_K y Q3_K_M degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior, o las variantes imatrix del repo i1-GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Liberation-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/TeskesLab/Liberation-Qwen3.5-9B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Liberation-Qwen3.5-9B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Liberation-Qwen3.5-9B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
