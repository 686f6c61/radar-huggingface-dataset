# moqiu846/moqiu-style-gguf

## Resumen
moqiu-style-gguf es un modelo de generación de texto en chino, desarrollado por el usuario moqiu846 (identificado en la model card como 秋末), obtenido mediante un ajuste fino con LoRA sobre huihui-ai/Huihui-Qwen3-4B-abliterated-v2, a su vez derivado de Qwen3-4B. El objetivo declarado es un asistente conversacional que responde de forma directa a preguntas, incluidas temas sensibles, sin rodeos, y que se distribuye en un único archivo GGUF cuantizado en Q4_K_M de aproximadamente 2,33 GiB para ejecución local sin conexión.

El modelo tiene 4.022.468.096 parámetros (unos 4,02 mil millones), una ventana de contexto declarada de 40.960 tokens y está pensado para contexto conversacional en chino. Su relevancia actual es limitada pero concreta: es un ejemplo de cuantización GGUF publicada apenas tres días después de su creación, con una licencia permisiva Apache 2.0, y con una finalidad muy específica (diálogo sin filtros de contenido) que lo hace interesante para quien evalúe modelos pequeños en despliegue local, pero arriesgado para uso en producción sin revisión.

Al tratarse de un proyecto personal de ajuste sobre un modelo "abliterated" (es decir, con la dirección de rechazo suprimida), la ficha debe interpretarse como una descripción de lo que el autor publica, no como una recomendación de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de decodificación (familia Qwen3); detalles internos no disponibles |
| Parámetros totales | 4.022.468.096 (según metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (según la model card; longitud real utilizable limitada por la memoria del dispositivo) |
| Tipos de cuantización | Únicamente GGUF Q4_K_M en este repositorio |
| Idiomas soportados | Chino (zh), según la etiqueta de idioma del repositorio y la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`moqiu-style-q4_k_m.gguf`, ~2,33 GiB; repositorio de 2,5 GB) |

## Arquitectura y entrenamiento
La arquitectura corresponde a la familia Qwen3, un transformer de decodificación de unos 4.000 millones de parámetros en el modelo base Qwen3-4B. El autor indica que el ajuste se realizó mediante LoRA sobre huihui-ai/Huihui-Qwen3-4B-abliterated-v2 y que los pesos resultantes se fusionaron y posteriormente se cuantizaron a GGUF en formato Q4_K_M. No se publican detalles sobre el conjunto de datos de ajuste, el número de tokens utilizados, la composición del dataset ni la existencia de fases de RLHF o DPO posteriores.

La característica técnica más relevante es doble: por un lado, el modelo base es una variante "abliterated", que modifica los pesos para reducir el comportamiento de rechazo frente a solicitudes sensibles; por otro, el ajuste específico pretende reforzar un estilo de respuesta directo en chino sin mostrar razonamiento interno. La model card recomienda un prompt de sistema que pide no emitir el proceso de pensamiento; se trata de etiquetas think de la familia Qwen3, que el usuario debe desactivar o suprimir en el estilo de salida. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional en chino con estilo directo y sin rodeos, según la intención declarada del autor.
- Instrucciones en formato de chat, con un prompt de sistema recomendado para fijar el estilo.
- Respuesta a preguntas sobre temas sensibles con menor tasa de rechazo que el modelo base, debido al proceso de "abliteration".
- Ejecución local y sin conexión mediante herramientas compatibles con GGUF (llama.cpp, LM Studio, Ollama y aplicaciones móviles de modelos locales).
- Parámetros de muestreo sugeridos por el autor: temperature 0,7 y top_p 0,8.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidades multilingües no documentadas fuera del chino; la etiqueta de idioma del repositorio es únicamente `zh`.

## Casos de uso
- Asistente conversacional local en chino: ejecutable en un portátil o en un móvil con 6 GB o más de memoria mediante llama.cpp o LM Studio, adecuado para prototipos de chat sin conexión y sin coste de API.
- Prototipado rápido de productos de chat en chino: el archivo GGUF de 2,33 GiB permite integrar el modelo en pruebas de concepto de bots en una máquina sin GPU dedicada, con carga en minutos.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar la degradación de calidad entre el modelo base en precisión completa y una cuantización Q4_K_M de 4B, en un rango de memoria asequible.
- Investigación sobre alineamiento y comportamiento de rechazo: al derivar de una variante "abliterated", permite comparar tasas de cumplimiento y estilos de respuesta frente al Qwen3-4B original, siempre dentro de un marco de uso responsable y legal.
- Generación de diálogo de estilo definido en entornos cerrados: el prompt de sistema fija una personalidad concreta, útil para prototipar asistentes con tono específico en aplicaciones internas de una sola lengua.
- Educación y experimentación en despliegue de modelos: permite practicar la carga de GGUF, ajuste de parámetros de muestreo y gestión de contexto largo (hasta 40.960 tokens declarados, sujeto a memoria) en hardware de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye medidas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, ni comparativas numéricas frente al modelo base.

## Requisitos de hardware
- VRAM o memoria estimada para inferencia: al tratarse de una cuantización Q4_K_M de 2,33 GiB, el peso del modelo ocupa esa cifra y debe sumarse el contexto KV; el autor recomienda un dispositivo con 6 GB o más de memoria.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 3060 de 12 GB, RTX 4070, RTX 4090 o GPUs de centro de datos como A100 y H100 podrían ejecutarlo con holgura, aunque no hay datos de rendimiento para confirmarlo.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 6 a 8 GB de VRAM si se usa un contexto moderado; con contexto de 40.960 tokens las necesidades de memoria crecen y pueden superar esa cifra.
- Opciones de despliegue: llama.cpp (ejemplo oficial `llama-cli -m moqiu-style-q4_k_m.gguf -cnv`), LM Studio, Ollama y aplicaciones locales de modelos en móvil; no hay pesos en safetensors en este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| moqiu-style-gguf | 4.022.468.096 | 40.960 | Apache 2.0 | GGUF Q4_K_M | No disponible |
| huihui-ai/Huihui-Qwen3-4B-abliterated-v2 (base) | Familia Qwen3-4B (no disponible en detalle) | No disponible en esta ficha | No indicada en la información disponible | No indicada en la información disponible | No disponible |
| Qwen3-4B (modelo original del que deriva la familia) | Familia Qwen3-4B | No disponible en esta ficha | No indicada en la información disponible | No indicada en la información disponible | No disponible |

La comparación cuantitativa no puede completarse: la información disponible solo documenta los datos del repositorio analizado y la identificación del modelo base, sin cifras de rendimiento ni especificaciones completas de las alternativas.

## Limitaciones y advertencias
- Tamaño reducido: el autor advierte explícitamente de que, con solo 4B de parámetros, la capacidad de conocimiento y razonamiento es limitada y las respuestas pueden contener errores; recomienda verificar la información importante.
- Riesgo de alucinación: propio de un modelo de 4B cuantizado a Q4_K_M y ajustado sobre un conjunto de datos no documentado; no hay evaluación publicada que acote este riesgo.
- Sesgos y contenido: el proceso de "abliteration" reduce los rechazos ante solicitudes sensibles, lo que incrementa el riesgo de respuestas inapropiadas o dañinas; el autor indica que el usuario debe cumplir la legislación de su jurisdicción.
- Idioma: soporte declarado únicamente en chino; el comportamiento en castellano no está documentado y previsiblemente será deficiente.
- Licencia: Apache 2.0, permisiva y compatible con uso comercial, aunque el autor no ofrece garantías sobre el origen y las condiciones de los datos de ajuste.
- Contexto largo: los 40.960 tokens declarados dependen de la memoria del dispositivo y no se ha verificado su comportamiento efectivo en el límite.
- Uso en producción: proyecto personal con 11 descargas y 0 me gusta en el momento de la consulta; sin versiones safetensors para reentrenamiento, sin benchmarks, sin evaluación de seguridad y sin mantenimiento garantizado. No se recomienda su despliegue en producción sin una validación propia exhaustiva.
- Recomendación del autor en la model card: un prompt de sistema que pide suprimir el proceso de pensamiento (etiquetas think de la familia Qwen3); sin esa instrucción, el modelo podría emitirlas según el comportamiento heredado del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/moqiu846/moqiu-style-gguf
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-abliterated-v2
- Repositorio del autor: https://huggingface.co/moqiu846
- Paper, blog técnico, repositorio de código o demostraciones adicionales: no disponible en la información proporcionada.
