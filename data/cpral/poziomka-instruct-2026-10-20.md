# cpral/Poziomka-Instruct-2026-10-20

## Resumen

Poziomka Instruct 2026-10-20 es un modelo de lenguaje de tipo instruct en polaco desarrollado por el usuario cpral, entrenado desde cero sobre aproximadamente 90.000 millones de tokens, de los cuales unos 8.000 millones corresponden al conjunto de datos de instrucciones. Con 4.119.797.632 parámetros totales (aproximadamente 4,1 mil millones), se posiciona en la gama de modelos compactos que pueden ejecutarse en hardware de consumo, y su enfoque exclusivo en el idioma polaco lo hace relevante para aplicaciones de nicho lingüístico donde los modelos multilingües generalistas rinden de forma irregular.

El modelo emplea la arquitectura `bailing_moe` con código personalizado (`custom_code`), lo que implica que requiere `trust_remote_code` para cargarse y que no es compatible directamente con implementaciones estándar sin adaptadores. Soporta una longitud de contexto de hasta 16.384 tokens, aunque la mayor parte del preentrenamiento se realizó con 8.192 tokens de contexto. Según la model card, se trata de una versión no final y solo admite el modo de respuesta rápida, sin modo de razonamiento extendido.

La relevancia actual del modelo reside en su propuesta de entrenamiento desde cero para un idioma específico, con datasets propios de instrucciones y rol (los repositorios `Polski_Polish_SFT_poziomka-fun-rp-v12`, `poziomka-fun-rp-v11` y `polskie-sprawy-v8`), y en su licencia OpenMDW-1.1, que permite uso comercial bajo ciertas condiciones. No obstante, la ausencia de benchmarks publicados y el bajo número de descargas (50) limitan la evidencia disponible sobre su calidad real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `bailing_moe` con `custom_code` (requiere `trust_remote_code`) |
| Parámetros totales | 4.119.797.632 (≈4,1 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 16.384 tokens (entrenamiento mayoritario con 8.192 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (tamaño del repo: 8,2 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `bailing_moe`, una variante de mezcla de expertos (MoE) que, según los tags de Hugging Face, requiere código personalizado para su carga. No se especifica en la información disponible el número de expertos, la dimensión oculta ni el número de parámetros activos por token, por lo que estos datos deben considerarse no disponibles. El entrenamiento se realizó desde cero (no es un fine-tuning de un modelo existente) sobre aproximadamente 90.000 millones de tokens, de los cuales 8.000 millones pertenecen a datasets de instrucciones. La model card indica que gran parte del entrenamiento se llevó a cabo en hardware local.

Los datasets de instrucciones empleados son `cpral/Polski_Polish_SFT_poziomka-fun-rp-v12`, `cpral/poziomka-fun-rp-v11` y `cpral/polskie-sprawy-v8`, orientados a instrucciones generales, rol (roleplay) y temáticas polacas. No se documenta en la información proporcionada si se aplicaron técnicas de RLHF, DPO u otras fases de alineación posteriores al SFT, ni detalles sobre la composición exacta del corpus de preentrenamiento. La model card menciona que el modelo solo soporta el modo de respuesta rápida ("tryb błyskawicznej odpowiedzi"), sin modo de razonamiento extendido, y recomienda su uso con SGLang y el parser de razonamiento de Qwen3.

## Capacidades

- Generación de texto en polaco con modo de respuesta rápida (sin razonamiento extendido).
- Instrucciones generales y conversación multi-turno, gracias a los datasets SFT empleados.
- Roleplay y conversación creativa, según los datasets `poziomka-fun-rp-v11` y `poziomka-fun-rp-v12`.
- Temáticas específicas polacas, a partir del dataset `polskie-sprawy-v8`.
- Soporte de contexto de hasta 16.384 tokens, aunque el entrenamiento mayoritario fue con 8.192 tokens.
- Compatibilidad con SGLang y su parser de razonamiento `qwen3`, según la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Asistente conversacional en polaco: el modelo puede gestionar diálogos multi-turno con un contexto de hasta 16.384 tokens, adecuado para atención al cliente o asistentes virtuales en empresas que operan en Polonia, aunque la ventana efectiva recomendada es de 8.192 tokens.
- Generación de contenido creativo y roleplay: los datasets `poziomka-fun-rp-v11` y `poziomka-fun-rp-v12` lo orientan a narrativa interactiva, personajes y ficción, por lo que encaja en plataformas de entretenimiento conversacional en polaco.
- Procesamiento de documentos largos en polaco: con 16.384 tokens de contexto puede resumir o extraer información de informes, contratos o artículos periodísticos, siempre que se validen los resultados por el riesgo de alucinación.
- Prototipado rápido en investigación lingüística: al ser un modelo entrenado desde cero para el polaco, sirve para estudiar el comportamiento de modelos compactos en un idioma específico y comparar con modelos multilingües.
- Despliegue en hardware de consumo: con 4,1 mil millones de parámetros y pesos en safetensors de 8,2 GB, puede ejecutarse en GPUs de consumo con cuantización, lo que facilita entornos de desarrollo y pruebas locales.
- Integración en pipelines de generación aumentada por recuperación (RAG) para dominios polacos: el modelo puede consumir fragmentos de contexto recuperados y generar respuestas, aunque requiere validación humana por la falta de benchmarks.
- Educación y tutoría en polaco: puede emplearse para explicar conceptos o responder preguntas en un entorno controlado, con revisión docente debido a las limitaciones de fiabilidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,1 mil millones de parámetros y pesos safetensors de 8,2 GB, en precisión completa (FP16/BF16) se requieren aproximadamente 8,2 GB solo para los pesos, más memoria para el contexto y el runtime.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 con cuantización, y en GPUs profesionales como A100 o H100 para despliegues de mayor throughput.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en GPUs con 12-16 GB de VRAM o más, dependiendo de la cuantización, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: SGLang es la opción recomendada explícitamente por el autor, con el comando indicado en la model card y `--trust-remote-code`. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas oficiales en la información proporcionada. A continuación se comparan características estructurales con alternativas de tamaño similar, sin datos de rendimiento:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poziomka Instruct 2026-10-20 | ≈4,1 mil millones | 16.384 tokens | pl | openmdw-1.1 | Hugging Face (cpral) |
| Qwen2.5-3B-Instruct | ≈3,1 mil millones | 32.768 tokens | multilingüe | Apache 2.0 | Hugging Face (Qwen) |
| Llama 3.2 3B Instruct | ≈3,2 mil millones | 128.000 tokens | multilingüe | Llama 3.2 Community License | Hugging Face (Meta) |
| Phi-3.5-mini-instruct | ≈3,8 mil millones | 128.000 tokens | multilingüe | MIT | Hugging Face (Microsoft) |

Los datos de los modelos comparativos corresponden a especificaciones públicas conocidas; no se han contrastado con benchmarks en esta ficha. El modelo de cpral se distingue por su especialización exclusiva en polaco y por requerir `trust_remote_code`, lo que puede complicar su integración frente a alternativas con soporte nativo en frameworks estándar.

## Limitaciones y advertencias

- El autor indica explícitamente que no es la versión final del modelo y que "aún queda un largo camino por recorrer".
- Solo admite el modo de respuesta rápida; no dispone de modo de razonamiento extendido.
- La mayor parte del preentrenamiento se realizó con 8.192 tokens de contexto, por lo que el rendimiento con contextos cercanos a 16.384 tokens puede degradarse.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse desde cero con datasets propios, pueden persistir sesgos de los corpus empleados.
- Limitación idiomática: solo se declara soporte de polaco (pl), por lo que su uso en otros idiomas no está garantizado.
- Requiere `trust_remote_code` y la arquitectura `bailing_moe` con código personalizado, lo que implica revisar el código antes de ejecutarlo en producción y limita la compatibilidad con herramientas estándar.
- Licencia openmdw-1.1: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar como Apache 2.0 o MIT.
- El número de descargas (50) y la ausencia de likes sugieren una validación comunitaria muy limitada; no se recomienda su uso en producción sin evaluación propia.
- El repositorio ocupa 8,2 GB, lo que puede requerir espacio considerable en disco para el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/Poziomka-Instruct-2026-10-20
- Modelo base: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset de instrucciones: https://huggingface.co/datasets/cpral/Polski_Polish_SFT_poziomka-fun-rp-v12
- Dataset de roleplay v11: https://huggingface.co/datasets/cpral/poziomka-fun-rp-v11
- Dataset de temáticas polacas: https://huggingface.co/datasets/cpral/polskie-sprawy-v8
- Script de consumo por API local: https://github.com/adamo1139/Ling-V2/tree/main/chat
- Model card en inglés: https://huggingface.co/cpral/Poziomka-Instruct-2026-10-20/blob/main/README_en.md
