# mradermacher/kritha-functiongemma-270m-finetuned-GGUF

## Resumen

kritha-functiongemma-270m-finetuned-GGUF es la versión cuantizada en formato GGUF del modelo kaushalkrishnax/kritha-functiongemma-270m-finetuned, un ajuste fino especializado en function calling y uso de herramientas sobre la base Gemma 3 de 270 millones de parámetros de Google. La cuantización la ha realizado mradermacher, un conocido publicador de versiones GGUF de la comunidad, manteniendo la licencia Gemma original. El modelo está pensado para despliegue en dispositivos con recursos limitados (edge AI, on-device), donde el tamaño reducido y el formato GGUF permiten ejecución local sin GPU dedicada.

El modelo resuelve el problema de dotar a asistentes ligeros de la capacidad de invocar funciones y herramientas estructuradas (tool use) con un coste computacional mínimo. Con 268.098.176 parámetros reales y cuantizaciones que van de 0,3 GB a 0,6 GB, es viable en teléfonos, Raspberry Pi o navegadores. El ajuste fino se ha realizado sobre el dataset kaushalkrishnax/kritha-functiongemma-80tools-dataset, orientado a un conjunto de 80 herramientas.

Es relevante ahora porque la demanda de modelos pequeños especializados en function calling crece para pipelines de agentes ligeros, automatización local y asistentes embebidos donde no es viable enviar datos a la nube. No obstante, la información pública sobre el modelo base y sus resultados es muy limitada: no hay benchmarks publicados ni detalles de entrenamiento más allá de lo que indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3, según tags del modelo) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (licencia de Google para modelos Gemma) |
| Formato de pesos | GGUF (cuantizado); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Gemma 3 de 270 millones de parámetros, una arquitectura transformer decoder-only de Google diseñada para despliegue en dispositivo. Según los tags de la model card, el ajuste se ha orientado específicamente a function calling y tool use, empleando el dataset kaushalkrishnax/kritha-functiongemma-80tools-dataset, que presumiblemente contiene ejemplos de invocación de un conjunto de 80 herramientas. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La versión publicada por mradermacher es una cuantización estática (quantize_version 2, output_tensor_quantised 1) generada con herramientas estándar de conversión HF a GGUF. No se han generado cuantizaciones ponderadas/imatrix según indica el autor. La model card menciona tags relacionados con LiteRT y LiteRT-LM, lo que sugiere que el modelo base está pensado también para el runtime de Google para edge AI, aunque la versión GGUF es para llama.cpp y derivados.

## Capacidades

- Generación de texto conversacional en inglés (tag conversational).
- Function calling y tool use: capacidad central del ajuste fino, orientada a invocar herramientas estructuradas.
- Integración en pipelines de agentes ligeros con llamadas a funciones.
- Ejecución en dispositivo (on-device AI, edge AI) gracias al tamaño reducido.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz embebidos en dispositivos: el modelo puede residir en un teléfono o dispositivo IoT y resolver invocaciones de funciones (encender luces, consultar clima, enviar mensajes) sin conexión a la nube, gracias a su tamaño de 0,3-0,4 GB en cuantización Q4.
- Automatización de hogar y domótica local: interpretar comandos en lenguaje natural y mapearlos a llamadas de API de dispositivos, con latencia baja y sin enviar datos sensibles fuera del hogar.
- Agentes de atención al cliente en el borde: gestionar intenciones simples y derivar a herramientas internas (consulta de pedidos, estado de cuenta) en entornos con recursos limitados.
- Enrutamiento de herramientas en pipelines de CI/CD: clasificar solicitudes y seleccionar la función adecuada antes de invocar servicios más pesados, actuando como router ligero.
- Prototipado rápido de function calling: validar esquemas de herramientas y flujos de agentes en local con llama.cpp u Ollama antes de escalar a modelos mayores.
- Aplicaciones educativas y demos de edge AI: ejecutar ejemplos de tool use en Raspberry Pi o navegador con presupuesto de memoria mínimo.
- Filtrado y preprocesado de consultas: detectar si una consulta requiere invocación de herramienta y estructurarla, reduciendo carga en modelos mayores posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB y 1 GB según cuantización (Q4_K_M ~0,4 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; también CPU.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base también soporta transformers y, según tags, LiteRT-LM.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera decodificación de decenas a cientos de tokens por segundo en CPU moderna y muy superior en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| kritha-functiongemma-270m-finetuned-GGUF | 268 M | no disponible | Function calling | Gemma | GGUF |
| Gemma 3 270M (base) | 270 M | no disponible | Propósito general | Gemma | safetensors, GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32K (según documentación del modelo) | Instrucciones generales | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | 362 M | 8K (según documentación del modelo) | Instrucciones generales | Apache 2.0 | safetensors, GGUF |

La comparativa con Qwen2.5-0.5B y SmolLM2-360M es orientativa: son alternativas de tamaño similar para despliegue en el borde, pero no están especializadas en function calling de forma explícita. No hay datos de rendimiento comparativo disponibles para este modelo.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano no está validado y probablemente sea deficiente.
- Riesgo elevado de alucinación en la generación de argumentos de funciones, especialmente con esquemas complejos o herramientas fuera del conjunto de 80 del dataset de entrenamiento.
- Con 270 M de parámetros, la capacidad de razonamiento multi-paso y de manejar contextos largos es muy limitada; no es adecuado para tareas complejas de agente.
- No hay benchmarks publicados que permitan evaluar la fiabilidad del function calling.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Google antes de usar en producción.
- La cuantización introduce pérdida de calidad; las variantes Q2_K y Q3_K pueden degradar notablemente la precisión en la generación de JSON estructurado.
- No se dispone de información sobre sesgos, datos de entrenamiento ni procesos de alineación.
- El modelo base es un ajuste fino de la comunidad sin validación independiente; conviene evaluarlo en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/kritha-functiongemma-270m-finetuned-GGUF
- Modelo base: https://huggingface.co/kaushalkrishnax/kritha-functiongemma-270m-finetuned
- Dataset de entrenamiento: https://huggingface.co/datasets/kaushalkrishnax/kritha-functiongemma-80tools-dataset
- Página de overview del cuantizador: https://hf.tst.eu/model#kritha-functiongemma-270m-finetuned-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
