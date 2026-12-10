# mradermacher/K2-Horizon-0.9B-FreshInk-GGUF

## Resumen

K2-Horizon-0.9B-FreshInk-GGUF es la versión cuantizada en formato GGUF del modelo base bennylabs/K2-Horizon-0.9B-FreshInk, publicada por el usuario mradermacher, conocido en el ecosistema por generar cuantizaciones estáticas de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo original es un transformer de tipo base (no instruido) con 1.078.285.824 parámetros totales, orientado a experimentación e investigación más que a despliegue en producción de asistentes.

La relevancia de esta publicación es doble: por un lado, ofrece el modelo original en múltiples niveles de cuantización (desde Q2_K de 0,5 GB hasta f16 de 2,3 GB), lo que permite ejecutarlo en hardware muy modesto; por otro, el modelo base incluye la etiqueta `uncheatable-eval`, que sugiere un interés por parte del autor original en evaluaciones resistentes a contaminación de benchmarks. La información pública disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es muy limitada.

La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines propios, aunque al tratarse de un modelo base sin ajuste por instrucciones, no está pensado para conversación directa sin un proceso de fine-tuning o prompting adecuado. Esta ficha se centra en lo que se puede verificar a partir de los metadatos y la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle interno no disponible) |
| Parametros totales | 1.078.285.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en safetensors) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no aporta detalles sobre la arquitectura interna del modelo original más allá de identificarlo como un transformer de tipo base. No se especifican el número de capas, la dimensión del modelo, el número de cabezas de atención ni la longitud de contexto nativa. Tampoco se documentan los datos de entrenamiento: no hay información sobre el número de tokens procesados, la composición del corpus ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones (la etiqueta `base-model` indica que no las hubo, al menos no en esta variante).

El único elemento técnico reseñable que aparece en los metadatos es la etiqueta `uncheatable-eval`, que apunta a un interés del autor original por metodologías de evaluación resistentes a la contaminación de benchmarks, aunque no se detalla en qué consiste dicha aproximación. Las cuantizaciones publicadas por mradermacher son estáticas (no ponderadas ni con imatrix), y el propio autor indica que no tiene previsto generar variantes ponderadas a corto plazo. No se documentan innovaciones como decodificación especulativa, atención lineal o arquitecturas híbridas SSM.

## Capacidades

- Generación de texto autoregresiva propia de un modelo base, sin ajuste específico para diálogo.
- Capacidad de continuación de texto y modelado de lenguaje en inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no confirmadas; la model card solo declara inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).
- Al ser un modelo base, su comportamiento depende fuertemente del prompting y de un posible fine-tuning posterior.

## Casos de uso

- Investigación sobre evaluación no contaminada: la etiqueta `uncheatable-eval` sugiere que el modelo puede emplearse como sujeto de pruebas en estudios sobre metodologías de evaluación resistentes a la filtración de benchmarks.
- Fine-tuning experimental en hardware modesto: con cuantizaciones de 0,5 a 1,2 GB, se puede adaptar en GPUs de consumo para tareas específicas de generación de texto en inglés.
- Prototipado de pipelines de generación de texto: sirve como modelo de referencia ligero para validar infraestructura (llama.cpp, servidores compatibles con endpoints) antes de escalar a modelos mayores.
- Educación y docencia: su tamaño reducido permite ilustrar el funcionamiento de un transformer base y el efecto de distintas cuantizaciones en la calidad de salida.
- Pruebas de cuantización y benchmarking de GGUF: útil para comparar la degradación de perplejidad entre Q2_K, Q4_K_M, Q6_K y f16 en un modelo pequeño.
- Despliegue en entornos con recursos muy limitados: con Q4_K_S (0,7 GB) puede ejecutarse en CPU o en GPUs integradas para tareas de continuación de texto no críticas.
- Base para experimentos de destilación o generación de datos sintéticos en inglés, dado que la licencia Apache 2.0 permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,7 GB con Q2_K/Q4_K_S, 0,8-1,0 GB con Q4_K_M/Q5_K_M, 1,2 GB con Q8_0 y 2,3 GB con f16 (sin contar overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 de 12 GB o superior permite ejecutar f16 con contexto amplio. Para cuantizaciones Q4 basta con 2-4 GB de VRAM.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada de los últimos años, e incluso en iGPUs y CPU.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints (el repositorio incluye la etiqueta `endpoints_compatible`), y cualquier runtime que soporte GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera throughput alto en GPU y aceptable en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-FreshInk (este) | 1,08 B | No disponible | Apache 2.0 | GGUF / safetensors | Modelo base, etiqueta uncheatable-eval |
| Qwen2.5-0.5B | 0,49 B | 32 K (variante base) | Apache 2.0 | Safetensors, GGUF | Modelo base e instruct, ampliamente testeado |
| SmolLM2-1.7B | 1,7 B | 8 K | Apache 2.0 | Safetensors, GGUF | Modelo base e instruct de Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2 K | Apache 2.0 | Safetensors, GGUF | Modelo base e instruct, muy extendido |

La comparación se ofrece a título orientativo por rango de parámetros; no se dispone de datos de rendimiento del modelo K2-Horizon que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no es adecuado para uso conversacional directo sin fine-tuning o prompting específico.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Riesgo de alucinación inherente a cualquier modelo de lenguaje, agravado por la falta de datos de evaluación publicados.
- Sesgos: no se documenta ningún análisis de sesgos; al ser un modelo base entrenado con corpus no especificado, pueden aparecer sesgos de diversa índole.
- Cuantizaciones estáticas sin imatrix: las versiones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de documentación sobre el entrenamiento exige validación propia antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/K2-Horizon-0.9B-FreshInk-GGUF
- Modelo base: https://huggingface.co/bennylabs/K2-Horizon-0.9B-FreshInk
- Página de descargas del autor: https://hf.tst.eu/model#K2-Horizon-0.9B-FreshInk-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
