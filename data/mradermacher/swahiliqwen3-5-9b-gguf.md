# mradermacher/SwahiliQwen3.5-9B-GGUF

## Resumen

SwahiliQwen3.5-9B-GGUF es la versión cuantizada en formato GGUF del modelo SwahiliBench/SwahiliQwen3.5-9B, un ajuste fino del modelo Qwen3.5 de 9B parámetros orientado a tareas de evaluación y adaptación lingüística del suajili (sw) e inglés (en). El trabajo de cuantización lo firma mradermacher, un conocido publicador de cuantizaciones GGUF para llama.cpp y ecosistemas compatibles, que distribuye el modelo en múltiples niveles de compresión (desde Q2_K hasta f16).

El modelo base parte de la familia Qwen3.5, con 8.953.803.264 parámetros totales según los pesos en safetensors del repositorio. La adaptación al suajili sugiere un proceso de ajuste fino supervisado sobre un modelo denso de tipo transformer, pensado para mejorar el rendimiento en tareas de evaluación lingüística y generación conversacional en suajili sin perder capacidades en inglés.

La relevancia de esta ficha radica en que ofrece el modelo en formato GGUF listo para inferencia local con llama.cpp, Ollama o interfaces compatibles, lo que permite desplegar un modelo de casi 9B parámetros en hardware de consumo. Además, la presencia de ficheros mmproj indica soporte multimodal (visión) heredado del modelo base. La licencia no está declarada en la información disponible, lo que es un caveat importante para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5); multimodal con proyector mmproj |
| Parámetros totales | 8.953.803.264 (≈8,95B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | Suajili (sw) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |
| Tamaño del repositorio | 83,5 GB |
| Modelo base | SwahiliBench/SwahiliQwen3.5-9B |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 8,95B parámetros derivado de la familia Qwen3.5, adaptado al suajili mediante un proceso de ajuste fino (language adaptation) por parte de SwahiliBench. La model card del repositorio cuantizado no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo base y no están disponibles en la información proporcionada.

La innovación técnica principal de este repositorio es la cuantización estática en formato GGUF realizada por mradermacher, que genera versiones de 4,0 GB (Q2_K) hasta 18,0 GB (f16), incluyendo variantes IQ (IQ4_XS) que suelen ofrecer mejor relación calidad/tamaño que las cuantizaciones K estándar de tamaño similar. La presencia de ficheros mmproj-Q8_0 y mmproj-f16 indica que el modelo conserva el proyector multimodal para entrada de imágenes, aunque la model card no describe el pipeline de visión. No se indica el uso de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional en suajili e inglés, con ajuste específico para tareas de evaluación lingüística.
- Procesamiento multimodal: los ficheros mmproj permiten entrada de imágenes en despliegues compatibles con llama.cpp.
- Razonamiento y generación de código heredados del modelo base Qwen3.5 (no verificados en la información disponible).
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- Capacidades multilingües limitadas a suajili e inglés según los metadatos declarados.
- Tool calling y function calling: no confirmado en la información disponible.

## Casos de uso

- Evaluación de modelos en suajili: el modelo está etiquetado como `evaluation` y `language-adaptation`, por lo que puede usarse como referencia o generador de respuestas en benchmarks de suajili, comparando su salida con la de modelos multilingües genéricos.
- Atención al cliente en suajili: despliegue local con llama.cpp u Ollama para gestionar conversaciones multi-turno en suajili, aprovechando la adaptación lingüística específica y evitando enviar datos a la nube.
- Traducción asistida sw-en: uso del modelo para borradores de traducción entre suajili e inglés en entornos con recursos limitados, con revisión humana posterior.
- Procesamiento de documentos con imágenes: gracias a los ficheros mmproj, se puede usar en pipelines de extracción de texto o descripción de imágenes en contextos donde el suajili sea el idioma principal.
- Investigación en adaptación lingüística: útil para estudiar el efecto del ajuste fino en lenguas de bajos recursos comparando el modelo base Qwen3.5 con esta variante suajili.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (5,8 GB) y Q4_K_S (5,5 GB) permiten ejecutar el modelo en GPUs de consumo con 8 GB de VRAM, ideal para prototipos y demos locales.
- Generación de contenido educativo en suajili: redacción de materiales didácticos o resúmenes en suajili con un modelo que ha sido adaptado específicamente a ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-6 GB para Q4_K_S/Q4_K_M (con overhead de contexto), 7-8 GB para Q6_K, 10-11 GB para Q8_0 y 18-20 GB para f16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100 o H100 para f16 y despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en Q4_K_M (5,8 GB) cabe en GPUs de 8 GB; Q8_0 requiere 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, interfaces compatibles con GGUF y endpoints compatibles; para el modelo base en safetensors, vLLM o TGI (no confirmado para esta variante).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SwahiliQwen3.5-9B-GGUF | ≈8,95B | No disponible | sw, en | No disponible | GGUF |
| Qwen3.5-9B (base) | ≈9B | No disponible | Multilingüe | No disponible | safetensors |
| Modelos suajili de 7-9B (p. ej. adaptaciones de Llama/Mistral) | 7-9B | Variable | sw, en | Variable | GGUF/safetensors |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a parámetros, idiomas y formato.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base SwahiliBench/SwahiliQwen3.5-9B antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en tareas factuales y en suajili, donde los datos de entrenamiento pueden ser escasos.
- Sesgos potenciales derivados del corpus de ajuste fino y del modelo base Qwen3.5, no documentados en la model card.
- Longitud de contexto no especificada: no se puede garantizar el rendimiento en contextos largos.
- Soporte limitado a suajili e inglés; otros idiomas pueden degradarse notablemente.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de forma significativa; se recomienda Q4_K_M o superior para producción.
- No se han publicado benchmarks que validen la calidad del ajuste fino en suajili.
- El repositorio ocupa 83,5 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/SwahiliQwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/SwahiliBench/SwahiliQwen3.5-9B
- Página de descargas del autor: https://hf.tst.eu/model#SwahiliQwen3.5-9B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
