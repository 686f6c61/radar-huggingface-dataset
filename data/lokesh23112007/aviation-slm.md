# lokesh23112007/aviation-slm

## Resumen

Aviation SLM V3 es un modelo de lenguaje compacto de tipo decoder-only desarrollado por el usuario lokesh23112007 como proyecto educativo y de investigación. Se trata de un modelo de aproximadamente 43,55 millones de parámetros entrenado mediante predicción del siguiente token sobre datos textuales del dominio de la aviación obtenidos de Kaggle, que fueron limpiados, deduplicados y estructurados antes del entrenamiento. Su relevancia es limitada: no es un modelo de propósito general ni compite con los SLM comerciales actuales, sino una demostración técnica de un pipeline completo de preparación de datos, arquitectura Transformer y generación de texto en un dominio vertical concreto.

La arquitectura emplea 6 capas, 4 cabezas de atención (2 cabezas KV), dimensión de modelo de 256, dimensión feed-forward de 768, vocabulario de 151.669 tokens y una longitud máxima de secuencia de 512 tokens. Incorpora RMSNorm, codificaciones posicionales RoPE, atención con consultas agrupadas (GQA), activación SwiGLU y embeddings de entrada y salida atados. El modelo se distribuye como checkpoint PyTorch (`aviation_slm_v3.pt`) acompañado de `config.json` y una carpeta `tokenizer/`, con el código de arquitectura e inferencia alojado en un repositorio de GitHub independiente.

El autor complementa el modelo con una integración opcional en Ollama y un servicio RAG en Python que recupera registros estructurados de incidentes aéreos (9.503 registros cargados en las pruebas), de modo que las respuestas se fundamentan en datos del dataset y no solo en los pesos del modelo. Esta separación entre recuperación y generación está documentada explícitamente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | ~43,55 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrenamiento); 2048 en la configuración Ollama con RAG |
| Tipos de cuantizacion | No disponible (se menciona un modelo GGUF en la integración Ollama, sin especificar formatos) |
| Idiomas soportados | No disponible (los datos provienen de Kaggle, presumiblemente inglés, sin confirmación) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (`.pt`); tokenizer en carpeta `tokenizer/`; posible GGUF para Ollama |
| Capas | 6 |
| Cabezas de atención | 4 (2 cabezas KV) |
| Dimensión del modelo | 256 |
| Dimensión feed-forward | 768 |
| Tamaño de vocabulario | 151.669 |
| Normalización | RMSNorm |
| Codificación posicional | RoPE |
| Activación | SwiGLU |
| Embeddings | Atados entrada/salida |
| Tamaño del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only con 6 capas y un diseño compacto orientado a un dominio vertical. Emplea atención con consultas agrupadas (GQA) con 4 cabezas de consulta y 2 cabezas KV, lo que reduce el coste de memoria del caché KV durante la inferencia. La dimensión de modelo es 256 y la feed-forward 768, con SwiGLU como activación, RMSNorm para normalización y RoPE para codificación posicional. Los embeddings de entrada y salida están atados, lo que reduce el número de parámetros. El vocabulario de 151.669 tokens es notablemente grande para el tamaño del modelo, lo que sugiere un tokenizer reutilizado de otro modelo o entrenado sobre un corpus amplio.

El entrenamiento se realizó mediante predicción del siguiente token sobre datos de aviación obtenidos de Kaggle. El pipeline de preparación incluyó limpieza, eliminación de duplicados, combinación de información relevante, organización en formato estructurado, conversión a texto de entrenamiento y división en conjuntos de entrenamiento, validación y test. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifican detalles sobre la implementación del entrenamiento (framework, hardware, duración). El código de arquitectura e inferencia está en un repositorio de GitHub separado, lo que implica que el modelo no se puede cargar directamente con `AutoModelForCausalLM` de transformers sin adaptaciones.

## Capacidades

- Generación de texto en el dominio de la aviación: el modelo está entrenado para producir texto relacionado con aviación a partir de los datos de Kaggle, aunque con calidad limitada por su tamaño y contexto.
- Predicción del siguiente token: capacidad base de modelado de lenguaje, sin instrucciones específicas documentadas.
- Integración con RAG: mediante el proxy Ollama-compatible y el servicio Python, el sistema puede responder preguntas fundamentadas en 9.503 registros de incidentes aéreos.
- Interfaz Ollama: se proporciona una configuración `aviation-slm-v3-rag:latest` con temperatura 0 y contexto de 2048 tokens para consultas deterministas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; no se especifican idiomas soportados.
- No se documenta chat template más allá de la mención de un archivo de plantilla en la carpeta `tokenizer/`.

## Casos de uso

- Consulta de registros de incidentes aéreos: el sistema RAG con 9.503 registros permite formular preguntas en lenguaje natural sobre incidentes y obtener respuestas fundamentadas en el dataset, adecuado para exploración documental y análisis retrospectivo.
- Demostración educativa de pipeline completo de ML: el proyecto cubre preparación de datos, arquitectura, entrenamiento e inferencia, útil como material didáctico para entender el ciclo de vida de un SLM.
- Prototipado de asistentes de dominio vertical: sirve como base para experimentar con modelos compactos especializados en aviación antes de escalar a modelos mayores.
- Generación de texto exploratoria en aviación: útil para generar borradores o resúmenes de contenido aeronáutico, siempre con revisión humana dada la limitación de contexto de 512 tokens.
- Integración local con Ollama: al ejecutarse en local con Ollama, permite desplegar un asistente de consulta de incidentes sin dependencia de la nube, adecuado para entornos con requisitos de privacidad.
- Investigación sobre RAG en dominios verticales: la separación entre recuperación (servicio Python) y generación (modelo) permite estudiar el impacto de la recuperación en la calidad de las respuestas.
- Evaluación de arquitecturas compactas: con 43,55 M de parámetros y GQA, sirve para comparar configuraciones de atención y tokenización en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~43,55 M de parámetros, los pesos en FP32 ocupan aproximadamente 174 MB; en FP16 unos 87 MB; en cuantización de 8 bits unos 44 MB y en 4 bits unos 22 MB. El caché KV para 512 tokens es despreciable.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GTX 1650 pueden ejecutar el modelo. También es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Ollama (documentado por el autor con la configuración `aviation-slm-v3-rag:latest`), inferencia mediante el script de GitHub con PyTorch. No se documenta soporte para vLLM, llama.cpp o TGI, aunque el formato GGUF mencionado sugiere compatibilidad potencial con llama.cpp.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia muy baja (milisegundos por token) en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aviation SLM V3 | ~43,55 M | 512 | No disponible | Hugging Face + GitHub | Dominio aviación, proyecto educativo |
| TinyLlama 1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face | Modelo generalista, mucho mayor |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face | SLM generalista de Hugging Face |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face | Referencia histórica de SLM |

La comparación es orientativa: Aviation SLM V3 es aproximadamente 3 veces menor que SmolLM-135M y GPT-2 small, y 25 veces menor que TinyLlama 1.1B. Su contexto de 512 tokens es inferior al de los alternativas generalistas. No se dispone de benchmarks para comparar rendimiento real.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo puede generar respuestas incorrectas, incompletas, irrelevantes o repetitivas, y que sus salidas no deben tratarse como información aeronáutica verificada.
- No es un sistema de aviación listo para producción y no debe usarse para operaciones de vuelo reales, mantenimiento de aeronaves ni decisiones de seguridad aeronáutica.
- Contexto máximo de 512 tokens en el modelo base, insuficiente para conversaciones multi-turno largas o documentos extensos; la configuración Ollama amplía a 2048 pero depende del proxy RAG.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no documentados; probablemente limitado al inglés de los datos de Kaggle.
- Riesgo de alucinación elevado por el tamaño reducido del modelo y la ausencia de fases de alineación documentadas (RLHF/DPO).
- Sesgos desconocidos: no se documenta evaluación de sesgos ni composición demográfica del dataset.
- La integración RAG no está embebida en los pesos: requiere ejecutar el servicio Python y el proxy de forma separada, lo que añade complejidad operativa.
- El modelo requiere código de arquitectura personalizado del repositorio de GitHub; no es cargable directamente con transformers estándar.
- El repositorio tiene 0 descargas destacadas (75 descargas) y 0 likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lokesh23112007/aviation-slm
- GitHub (arquitectura e inferencia): https://github.com/LOKESH467-eng/Airplane-Crashes-Data-Preparation
- No se han encontrado papers, blogs, demos ni otros enlaces relevantes en la información disponible.
