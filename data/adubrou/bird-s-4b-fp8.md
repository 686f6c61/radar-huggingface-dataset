# adubrou/Bird-S-4B-FP8

## Resumen

Bird S 4B · FP8 es la versión cuantizada en FP8 de Bird S 4B, un modelo de lenguaje y visión de 4.539 millones de parámetros desarrollado por Bird Models (Francia). El modelo está construido sobre una arquitectura etiquetada como `qwen3_5` en Hugging Face y está orientado a usos empresariales concretos: redacción de correos, generación de presentaciones, procesamiento de documentos, búsqueda, llamada de herramientas y salida estructurada en JSON, con entrada de imágenes.

La relevancia de esta variante concreta es la eficiencia de despliegue: reduce el peso de los archivos de 9 GB a 5,5 GB mediante cuantización FP8 (e4m3) por bloques de 128 × 128 en las capas grandes del modelo de lenguaje, manteniendo visión, embeddings, normalizaciones y parámetros pequeños de atención lineal en bf16. Según el autor, conserva el 99,3 % de coincidencia en el siguiente token respecto al modelo completo, con una divergencia KL media de 0,0055.

El modelo se distribuye con licencia Apache 2.0, soporta francés e inglés, y está pensado para ejecutarse en tarjetas NVIDIA de 8 a 11 GB de VRAM mediante vLLM con una API compatible con OpenAI. Es, por tanto, una opción para despliegues locales en hardware de consumo con requisitos de privacidad y coste controlado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), etiqueta `qwen3_5`; incluye atención lineal en parámetros pequeños según la model card |
| Parámetros totales | 4.539.265.536 (≈4,54 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; el ejemplo de vLLM usa `--max-model-len 8192` |
| Tipos de cuantización | FP8 (e4m3) por bloques de 128 × 128 en capas grandes del LLM; bf16 en visión, embeddings, normalizaciones y parámetros pequeños de atención lineal |
| Idiomas soportados | francés (fr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,5 GB); compatible con vLLM (`quant_method: fp8`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5` y la mención a "atención lineal" en parámetros pequeños que se mantienen en bf16. Se trata de un modelo multimodal de entrada image-text-to-text, con un codificador de visión que no se cuantiza en esta variante. El pipeline declarado es `image-text-to-text`, lo que confirma capacidad de procesar imágenes junto a texto.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. La model card indica que Bird S 4B se construye a partir de un modelo abierto publicado bajo la misma licencia Apache 2.0, cuya notice figura en el archivo `LICENSE`, pero no se identifica explícitamente el modelo base. La innovación técnica destacable de esta variante es la cuantización FP8 con activaciones cuantizadas al vuelo, el formato nativo de vLLM, que reduce el peso a 5,5 GB con una divergencia media de pesos del 2,6 % respecto al modelo completo.

## Capacidades

- Generación de texto en francés e inglés: correos, resúmenes, explicaciones y respuestas factuales.
- Generación de presentaciones y documentos a partir de instrucciones.
- Procesamiento de documentos y búsqueda.
- Entrada de imágenes (pipeline image-text-to-text).
- Llamada de herramientas (tool calling / function calling), según los tags y la model card.
- Salida estructurada en JSON (extracción JSON verificada en las pruebas de calidad del autor).
- Conversación multi-turno orientada a uso empresarial.
- Razonamiento multi-paso y uso como agente: no se detalla explícitamente en la información disponible, aunque el soporte de tool calling lo habilita parcialmente.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Redacción de correos empresariales: el modelo genera correos breves y contextualizados en francés e inglés, como el ejemplo de la model card (correo de tres líneas para aplazar una reunión). Adecuado por su entrenamiento orientado a tareas de oficina y su bajo coste de despliegue.
- Extracción de datos estructurados: convertir documentos o texto libre en JSON válido para integrarlo en pipelines de datos. La model card confirma que la extracción JSON es idéntica a la del modelo completo en las pruebas realizadas.
- Generación de presentaciones y documentos: a partir de un brief, producir esquemas y contenido para diapositivas o informes, aprovechando la ventana de contexto configurable (hasta 8192 tokens en el ejemplo de vLLM).
- Asistentes conversacionales con privacidad: desplegado localmente en una RTX de 8-11 GB mediante vLLM, sirve una API compatible con OpenAI sin enviar datos a terceros, lo que encaja en entornos empresariales con requisitos de confidencialidad.
- Procesamiento de documentos con imágenes: al aceptar entrada image-text-to-text, puede describir o extraer información de capturas, formularios escaneados o figuras dentro de un flujo documental.
- Automatización con tool calling: integrar el modelo en un orquestador de agentes que llame a APIs externas (calendario, CRM, correo) para ejecutar tareas multi-paso, gracias a su soporte de function calling y salida JSON.
- Atención al cliente en francés e inglés: gestionar conversaciones multi-turno con contexto de hasta 8192 tokens, con latencia baja al ejecutarse en FP8 sobre GPU de consumo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo incluye métricas de fidelidad respecto al modelo completo:

| Métrica | Bird S 4B · FP8 |
|---|---|
| Coincidencia del siguiente token con el modelo completo | 99,3 % (277 tokens) |
| Divergencia media (KL) | 0,0055 |
| Respuestas idénticas palabra por palabra | 3 de 6 |
| Diferencia media de pesos | 2,6 % |
| Tamaño | 5,5 GB (modelo completo: 9 GB) |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 a 11 GB según el autor, con pesos de 5,5 GB más overhead de activaciones y caché KV.
- GPU recomendadas: NVIDIA RTX series 30, 40 y posteriores con 8-11 GB. Para tarjetas de mayor capacidad, el autor recomienda el modelo completo `adubrou/Bird-S-4B`.
- Cabe en GPU de consumo: sí, en RTX 3060/3070/4060/4070 y similares con 8-11 GB.
- Opciones de despliegue: vLLM (recomendado, formato FP8 nativo con `quant_method: fp8`); el autor proporciona un instalador para Linux, macOS y Windows que detecta la GPU. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El ejemplo de vLLM usa `--max-num-seqs 8`, lo que sugiere un despliegue de baja concurrencia orientado a uso individual o de pequeña oficina.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables identificados en la información proporcionada. La comparación más directa disponible es con el modelo completo del que deriva:

| Modelo | Parámetros | Contexto | Licencia | Tamaño de pesos | Hardware objetivo |
|---|---|---|---|---|---|
| Bird S 4B · FP8 | ≈4,54 B | 8192 (configurado en ejemplo) | Apache 2.0 | 5,5 GB | GPU NVIDIA 8-11 GB |
| Bird S 4B (completo) | ≈4,54 B | no disponible | Apache 2.0 | 9 GB | GPU de mayor capacidad |

Para alternativas de la misma categoría (modelos multimodales de ~4 B con licencia permisiva), no disponible en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a francés e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no documenta evaluaciones de factualidad más allá de una pregunta factual en las pruebas de fidelidad.
- La cuantización FP8 introduce divergencias respecto al modelo completo: el 99,3 % de coincidencia en el siguiente token implica que aproximadamente 1 de cada 150 tokens puede diferir, lo que puede acumularse en generaciones largas.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un modelo abierto cuya notice debe conservarse según el archivo `LICENSE`.
- El contexto máximo real no se especifica; el valor de 8192 aparece solo como configuración de ejemplo en vLLM, no como límite oficial.
- El soporte de vLLM es el único backend documentado; el uso con otros runtimes no está verificado.
- Modelo con muy baja adopción (27 descargas, 0 likes en el momento de la consulta), lo que implica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/adubrou/Bird-S-4B-FP8
- Modelo completo: https://huggingface.co/adubrou/Bird-S-4B
- Instalador (Linux/macOS): https://bird-s.vercel.app/install.sh
- Instalador (Windows): https://bird-s.vercel.app/install.ps1
