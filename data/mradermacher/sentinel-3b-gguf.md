# mradermacher/Sentinel-3B-GGUF

## Resumen

Sentinel-3B-GGUF es la versión cuantizada en formato GGUF del modelo Sentinel-3B, desarrollado originalmente por Sentovara. Se trata de un modelo de lenguaje de aproximadamente 3.075 millones de parámetros, afinado específicamente para function calling y tool use, y construido sobre la arquitectura SmolLM3. Esta variante GGUF la publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, y su objetivo es facilitar el despliegue local del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base está pensado para tareas de invocación de herramientas: interpretar esquemas de funciones, generar llamadas con argumentos estructurados y sostener conversaciones multi-turno donde el modelo debe decidir cuándo llamar a una herramienta externa. Su licencia Apache 2.0 lo hace atractivo para integraciones comerciales y para prototipado rápido de agentes ligeros.

Esta ficha se centra en la variante GGUF, que ofrece un abanico de cuantizaciones desde Q2_K (1,4 GB) hasta f16 (6,3 GB), cubriendo así desde GPUs integradas y CPU hasta tarjetas de gama alta. Al estar basado en SmolLM3, hereda la arquitectura transformer de Hugging Face, aunque la model card no detalla la longitud de contexto ni la composición exacta del dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3, según tags del autor) |
| Parámetros totales | 3.075.098.624 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Sentinel-3B se construye sobre SmolLM3, una familia de modelos transformer de Hugging Face. Según los tags de la model card, está afinado para function calling y tool use. Los datasets declarados en la model card del modelo base son Salesforce/xlam-function-calling-60k, NousResearch/hermes-function-calling-v1 y glaiveai/glaive-function-calling-v2, todos ellos corpus orientados a la generación de llamadas a funciones y al uso de herramientas en conversaciones.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla la innovación arquitectónica concreta más allá de la herencia de SmolLM3. La variante GGUF es una cuantización estática (quantize_version 2, output_tensor_quantised 1) del modelo original en safetensors, con quants de imatrix disponibles en un repositorio separado (Sentinel-3B-i1-GGUF).

## Capacidades

- Generación de texto conversacional en inglés.
- Function calling y tool use: el modelo está afinado para producir llamadas estructuradas a funciones a partir de esquemas.
- Razonamiento multi-paso orientado a agentes: la naturaleza del dataset de entrenamiento (xLAM, Hermes function calling, Glaive) sugiere soporte para cadenas de invocación de herramientas.
- Soporte de conversaciones multi-turno.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Agentes de automatización de tareas: el modelo puede decidir qué herramienta invocar en cada paso de un flujo de trabajo (por ejemplo, consultar una API, enviar un correo o actualizar un CRM) gracias a su afinado específico en function calling.
- Asistente de atención al cliente con integración de backend: puede interpretar la petición del usuario y generar llamadas a funciones para consultar pedidos, devoluciones o estado de cuenta, manteniendo el diálogo multi-turno.
- Enrutamiento de consultas en pipelines RAG: usar el modelo para clasificar la intención del usuario y decidir qué retriever o herramienta activar, reduciendo el coste frente a modelos de mayor tamaño.
- Prototipado local de agentes en portátil: con la cuantización Q4_K_M (2,0 GB) puede ejecutarse en CPU o en GPUs de gama media, lo que permite iterar sobre prompts y esquemas de herramientas sin depender de la nube.
- Extracción estructurada de datos: generar salidas JSON conformes a un esquema de función para poblar bases de datos a partir de texto libre.
- Automatización de soporte técnico interno: integrar el modelo en un bot de Slack o Teams que invoque herramientas de ticketing, monitorización o despliegue mediante function calling.
- Evaluación de esquemas de herramientas: al ser un modelo pequeño y rápido, sirve como banco de pruebas para validar definiciones de funciones antes de pasarlas a un modelo mayor en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~1,4 GB; Q4_K_M ~2,0 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M (por ejemplo, GTX 1650, RTX 3050); RTX 4090 o A100 no son necesarias para este tamaño, pero permiten cargar f16 y maximizar velocidad.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. También puede usarse vLLM o TGI con el modelo base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 3B, se espera una latencia baja en hardware de consumo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sentinel-3B-GGUF | 3,075 B | no disponible | Apache 2.0 | GGUF | Afinado para function calling |
| SmolLM3 (base) | ~3 B | no disponible | Apache 2.0 | safetensors | Modelo generalista de Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo generalista con buen soporte de tool calling |
| Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Modelo generalista con restricciones de licencia |

La comparación con Qwen2.5-3B y Llama-3.2-3B es orientativa: no se dispone de benchmarks del Sentinel-3B que permitan una comparación cuantitativa. La ventaja principal de Sentinel-3B es su especialización en function calling y su licencia Apache 2.0 sin restricciones adicionales.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; su uso en castellano puede degradar la calidad de las llamadas a funciones.
- Contexto: no se especifica la longitud de contexto, lo que impide garantizar conversaciones largas o documentos extensos.
- Alucinación: como todo modelo de 3B, es propenso a generar argumentos de función plausibles pero incorrectos; se recomienda validación de esquemas en producción.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento declarados (xLAM, Hermes, Glaive) por si imponen restricciones adicionales.
- Producción: al ser una cuantización GGUF, la calidad puede degradarse en las variantes de menor bits (Q2_K, Q3_K_S); se recomienda Q4_K_M o superior para uso real.
- No se documentan capacidades de visión, audio ni modo thinking, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Sentinel-3B-GGUF
- Modelo base: https://huggingface.co/Sentovara/Sentinel-3B
- Quants con imatrix: https://huggingface.co/mradermacher/Sentinel-3B-i1-GGUF
- Página de overview del cuantizador: https://hf.tst.eu/model#Sentinel-3B-GGUF
- Dataset xLAM function calling: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset Hermes function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset Glaive function calling: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
