# mradermacher/Ministral-4b-instruct-GGUF

## Resumen

Ministral-4b-instruct-GGUF es la versión cuantizada en formato GGUF del modelo Ministral-4b-instruct, un modelo de lenguaje instructivo de aproximadamente 4.400 millones de parámetros desarrollado originalmente por Mistral AI. Esta ficha concreta corresponde al repositorio publicado por mradermacher, un conocido creador de cuantizaciones estáticas para llama.cpp y entornos compatibles, que distribuye el modelo en múltiples niveles de compresión (de Q2_K a f16) bajo licencia Apache 2.0.

El modelo base es un transformer decoder-only de la familia Ministral, orientado a tareas de conversación, generación de texto y razonamiento de propósito general en inglés. Su tamaño compacto lo hace especialmente atractivo para despliegues en hardware modesto, incluyendo GPUs de consumo y entornos de edge, donde un modelo de 4B cuantizado a 4 bits ocupa apenas unos 2,6 GB de memoria.

La relevancia de esta ficha radica en que permite ejecutar un modelo instructivo de Mistral AI en infraestructura local mediante llama.cpp, Ollama o vLLM, sin necesidad de GPUs de datacenter. Al estar publicado bajo Apache 2.0, es apto para uso comercial sin restricciones adicionales, lo que lo convierte en una opción práctica para prototipado y producción ligera.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Ministral-4b-instruct) |
| Parámetros totales | 4.423.159.808 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Ministral-4b-instruct es un transformer decoder-only de aproximadamente 4,4 mil millones de parámetros, perteneciente a la familia Ministral de Mistral AI. Esta ficha no incluye detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde a la model card del modelo original, no a esta cuantización.

La contribución de este repositorio es exclusivamente la cuantización: mradermacher aplica cuantizaciones estáticas (no imatrix) sobre los pesos en safetensors del modelo original, generando archivos GGUF compatibles con llama.cpp. Para versiones con cuantización ponderada/imatrix, el autor remite a un repositorio separado (Ministral-4b-instruct-i1-GGUF). No se documentan innovaciones arquitectónicas adicionales en esta ficha.

## Capacidades

- Generación de texto conversacional en inglés, con formato instructivo.
- Razonamiento de propósito general y respuesta a preguntas.
- Generación de código y tareas básicas de programación (capacidad heredada del modelo base; no verificada en esta ficha).
- Soporte de conversaciones multi-turno mediante plantilla de chat instructiva.
- Ejecución local en CPU y GPU mediante llama.cpp y derivados.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- No se documenta soporte explícito de tool calling, agentes o visión en la información disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en inglés ejecutándose en un portátil con GPU de consumo gracias a su cuantización Q4_K_M de 2,8 GB, sin depender de APIs externas.
- Prototipado rápido de aplicaciones de chat: al estar en GGUF y ser compatible con llama.cpp y Ollama, permite integrar un LLM instructivo en una aplicación en minutos, ideal para validar ideas antes de escalar a modelos mayores.
- Generación de texto en entornos con recursos limitados: despliegue en dispositivos edge o servidores sin GPU dedicada usando la cuantización Q2_K (1,8 GB) o Q3_K_S (2,1 GB), a costa de cierta pérdida de calidad.
- Automatización de tareas de redacción en inglés: resúmenes, reescritura y generación de borradores en pipelines por lotes donde el throughput importa más que la calidad máxima.
- Base para fine-tuning o experimentación: el modelo original en safetensors (no esta cuantización) puede servir como punto de partida para ajuste supervisado en tareas específicas de dominio.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización, lo que permite medir el compromiso entre tamaño, velocidad y perplejidad en un mismo modelo.
- Servicio de inferencia ligero con vLLM o TGI: aunque el formato nativo es GGUF, el modelo base puede servirse con motores de alto rendimiento si se dispone de GPU, aprovechando su reducido tamaño para alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~1,8 GB; Q4_K_M ~2,8 GB; Q8_0 ~4,8 GB; f16 ~8,9 GB (más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 para mayor velocidad; A100/H100 no son necesarias pero ofrecerían el máximo throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4-8 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-4b-instruct (esta ficha) | ~4,4B | no disponible | Apache 2.0 | GGUF | Hugging Face (mradermacher) |
| Llama 3.2 3B Instruct | ~3,2B | 128K (según model card oficial) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, Ollama |
| Qwen2.5 3B Instruct | ~3,1B | 32K (según model card oficial) | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Phi-3.5-mini Instruct | ~3,8B | 128K (según model card oficial) | MIT | safetensors, GGUF | Hugging Face, Ollama |

Nota: los datos de contexto y licencia de los modelos comparables provienen de sus model cards oficiales; no se dispone de benchmarks comparativos en la información proporcionada para esta ficha.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Contexto: no se especifica la longitud de contexto en la información disponible; conviene consultar la model card del modelo base antes de usarlo en tareas de contexto largo.
- Alucinación: como todo LLM de 4B, presenta riesgo de generar información incorrecta o inventada, especialmente en dominios especializados.
- Sesgos: no se documentan evaluaciones de sesgo en esta ficha; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Cuantización: las versiones de baja precisión (Q2_K, Q3_K) degradan la calidad; para producción se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la model card del modelo base por si hubiera términos adicionales.
- Esta ficha es una cuantización de terceros; no está mantenida por Mistral AI y puede quedar desactualizada respecto al modelo original.
- No se documenta soporte de tool calling ni de agentes en la información disponible; verificar en la model card del modelo base antes de diseñar flujos agénticos.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mradermacher/Ministral-4b-instruct-GGUF
- Modelo base: https://huggingface.co/ministral/Ministral-4b-instruct
- Cuantizaciones imatrix del mismo modelo: https://huggingface.co/mradermacher/Ministral-4b-instruct-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Ministral-4b-instruct-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
