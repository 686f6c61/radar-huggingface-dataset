# MouseWurX/Wicked-Nano5-95B-Mistral-GGUF

## Resumen

Wicked Nano5-95B-Mistral-GGUF es una cuantización GGUF de precisión mixta del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por MouseWurX el 23 de diciembre de 2026. El modelo base es un transformer de mezcla de expertos (MoE) de 95.192.439.439 parámetros totales con aproximadamente 7.000 millones de parámetros activos por token ("A7B"), desarrollado por Mistral AI. La versión de MouseWurX emplea la metodología WickTrim, que combina calibración con matrices de importancia (imatrix) y cuantización de precisión mixta para reducir el modelo original (53 GB) hasta 27,3 GB sin perder demasiada fidelidad respecto a los pesos completos.

El problema que resuelve es hacer viable la inferencia local de un MoE de 95.000 millones de parámetros en hardware de consumo o de gama profesional asequible: la variante mayor (45,9 GB en IQ3_M) ofrece entre el 94,1 % y el 95,7 % de coincidencia de token con el modelo original, y la variante mínima (27,3 GB en IQ2_XXS) mantiene entre el 84,7 % y el 89,6 %. Con 89.503 descargas y compatibilidad con endpoints, es relevante ahora porque demuestra que una familia MoE grande puede desplegarse con llama.cpp y, con `--cpu-moe`, descargar los expertos a memoria principal.

No hay datos de contexto, idiomas ni benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); arquitectura exacta no detallada en la información disponible |
| Parámetros totales | 95.192.439.439 (metadatos del Hub) |
| Parámetros activos | Aproximadamente 7.000 millones (sufijo A7B del modelo base; cifra no desglosada en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ2_XXS (27,3 GB y 29,8 GB), IQ2_M (34,0 GB), IQ3_XXS (40,0 GB), IQ3_M (45,9 GB); precisión mixta con imatrix |
| Idiomas soportados | No disponible |
| Licencia | other (mistral-5-ecosystem-open-weight-license); versión no oficial no respaldada por Mistral AI |
| Formato de pesos | GGUF (llama.cpp) |
| Tamaño del repositorio | 276,9 GB |
| Soporte de visión | Sí, mediante un fichero adicional |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95.192.439.439 parámetros totales y una proporción de activación de aproximadamente 7.000 millones por token, según el identificador del modelo base. La información disponible no detalla el número de expertos, la dimensión de capas, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicó RLHF o DPO sobre el modelo original.

La contribución técnica de esta versión es WickTrim, un método de cuantización con imatrix y precisión mixta, acompañado de las herramientas Lamplight y Lightsmith. Parte de un fichero de referencia de 53 GB y produce cinco variantes entre 27,3 GB y 45,9 GB. La model card reporta una métrica de coincidencia de siguiente token frente al modelo completo: IQ2_XXS al 27,3 GB alcanza 84,7 % en Wikipedia, 89,2 % en código C y 89,6 % en otro código; IQ3_M al 45,9 GB alcanza 94,1 %, 95,2 % y 95,7 % respectivamente. El autor declara que la variante de 40 GB tiene aproximadamente la mitad del error de la de 34 GB.

## Capacidades

- Generación de texto en formato conversacional (pipeline text-generation, tag `conversational`).
- Capacidades de visión mediante un fichero adicional según la model card del autor.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Generación y comprensión de código, a juzgar por las métricas de coincidencia reportadas sobre código C y otro código.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multietapa: no detallado; la model card no lo documenta de forma explícita.
- Capacidades multilingües: no disponible.
- No se documenta modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Asistente de código local en estación de trabajo: con la variante IQ3_M (45,9 GB, 95,7 % de coincidencia en código no-C), puede servir como autocompletado y generación de funciones de C y otros lenguajes mediante llama.cpp. Atención: la model card advierte que los ficheros de 27 y 34 GB pueden entrar en bucles repetitivos, por lo que conviene evitar esas variantes en tareas de código.
- Análisis de capturas y diagramas: la capacidad de visión documentada mediante el fichero adicional permite describir imágenes de interfaz, extraer texto de diagramas o resumir pantallazos.
- Inferencia local con expertos en CPU: con `--cpu-moe` en llama.cpp, los expertos se cargan en memoria principal y solo la parte densa reside en la GPU. Es útil en equipos con tarjeta de 8-16 GB y RAM abundante para pruebas de prototipos.
- Despliegue en entornos de privacidad estricta: una cuantización GGUF ejecutable en local permite procesar datos sensibles sin salida a servicios en la nube.
- Generación de documentación técnica y correlaciones de código: el modelo base es conversacional; con la variante IQ3_XXS o IQ3_M puede asistir en tareas de revisión y redacción sobre repositorios.
- Evaluación comparativa de métodos de cuantización: las métricas de coincidencia de token por variante permiten usar el paquete como caso de estudio reproducible de WickTrim frente a cuantizaciones convencionales.
- Prototipado de aplicaciones de agente con API compatible con OpenAI: al ser GGUF y con endpoint compatible, puede integrarse en pipelines de CI/CD para tareas de generación asistida en preproducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la información disponible. La model card sí reporta métricas de fidelidad de cuantización (coincidencia de siguiente token con el modelo completo):

| Variante | Descarga | VRAM (expertos en tarjeta) | VRAM (expertos en CPU) | Wikipedia | Código C | Otro código |
|---|---|---|---|---|---|---|
| IQ2_XXS 27,3 GB | 27,3 GB | 27,0 GB | 2,7 GB | 84,7 % | 89,2 % | 89,6 % |
| IQ2_XXS 29,8 GB | 29,8 GB | 29,0 GB | 4,6 GB | 85,9 % | 89,8 % | 90,3 % |
| IQ2_M 34,0 GB | 34,0 GB | 33,1 GB | 4,6 GB | 88,7 % | 91,6 % | 92,1 % |
| IQ3_XXS 40,0 GB | 40,0 GB | 39,1 GB | 4,6 GB | 92,4 % | 94,1 % | 94,3 % |
| IQ3_M 45,9 GB | 45,9 GB | 45,1 GB | 4,6 GB | 94,1 % | 95,2 % | 95,7 % |

## Requisitos de hardware

- VRAM para inferencia con todos los expertos en GPU: 27,0 GB (IQ2_XXS 27,3 GB), 29,0 GB (IQ2_XXS 29,8 GB), 33,1 GB (IQ2_M), 39,1 GB (IQ3_XXS) y 45,1 GB (IQ3_M).
- VRAM con `--cpu-moe` (expertos en RAM): 2,7 GB para la variante de 27,3 GB y 4,6 GB para el resto; requiere además memoria principal y espacio para el contexto de chat.
- GPU recomendadas: no detalladas en la información disponible. Por capacidad, las variantes IQ2_XXS entran en tarjetas de 32 GB; las de 40-46 GB requieren tarjetas de 48 GB o superiores, o el modo `--cpu-moe`.
- Cabe en GPU de consumo: la variante IQ2_XXS de 27,3 GB cabe en tarjetas de 32 GB; ninguna variante cabe íntegra en tarjetas de 24 GB o menos sin descargar los expertos a CPU.
- Opciones de despliegue: llama.cpp (principal, con soporte de `--cpu-moe`); Ollama y vLLM no están confirmados en la documentación del autor.
- Latencia y throughput: no disponibles; el autor indica que no ha cronometrado las variantes con todos los expertos en la tarjeta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral NemoChonk-Nano-95B-A7B-Preview (pesos completos) | 95.192.439.439 totales, ~7.000 M activos | No disponible | Referencia de fidelidad al 100 % (métrica de coincidencia) | mistral-5-ecosystem-open-weight-license | 53 GB en el Hub, pesos completos |
| Wicked Nano5-95B-Mistral-GGUF (esta versión) | 95.192.439.439 totales, ~7.000 M activos | No disponible | 84,7-95,7 % de coincidencia con el original según variante | other (misma familia, derivada) | GGUF de 27,3 GB a 45,9 GB |
| Otros ficheros GGUF de terceros del mismo modelo base | 95.192.439.439 totales | No disponible | El autor indica que las suyas de 50 GB o más se acercan más al original | No disponible | No disponible |

No se dispone de más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva: las variantes IQ2 pierden entre el 10 % y el 15 % de coincidencia de token con el modelo completo; no deben usarse en tareas críticas de precisión.
- Bucles de repetición: el autor advierte explícitamente que los ficheros de 27 y 34 GB pueden quedarse atascados repitiendo texto.
- No es un lanzamiento oficial de Mistral AI: el autor aclara que Mistral no respalda esta versión; los errores de cuantización proceden del método de terceros.
- Licencia: `mistral-5-ecosystem-open-weight-license`, etiquetada como "other". Es imprescindible revisar LICENSE.md antes de uso comercial; no se detallan en la información disponible las restricciones concretas.
- Idiomas soportados no disponibles; no se puede garantizar comportamiento en castellano.
- Riesgo de alucinación no evaluado en la información disponible; la coincidencia de token no mide veracidad.
- La longitud de contexto no está documentada, por lo que no conviene planificar despliegues que dependan de ventanas grandes.
- Repositorio de 276,9 GB: descargar solo el fichero de cuantización deseado, no el repositorio completo.
- Las métricas de fidelidad son del propio autor de la cuantización; se recomienda validar en la tarea concreta antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Wicked-Nano5-95B-Mistral-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Guía de ficheros de WickTrim (paper): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Informe técnico de Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Código WickTrim: https://github.com/MouseWurX/WickTrim
- Proyecto Lamplight: https://github.com/MouseWurX/lamplight
- Proyecto Lightsmith: https://github.com/MouseWurX/Lightsmith
- Perfil del autor en Hugging Face: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Prueba externa (Sentinel AI Partners): https://sentinelaipartners.com/model-testing/wickednanoiq3
- Anuncio de Mistral del modelo original: https://x.com/MistralAI/status/2133583970558263676
- Historial de subidas del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/commits/main
- Historial de subidas de esta versión: https://huggingface.co/MouseWurX/Wicked-NemoChonk-95B-A7B-Mistral-5-Nano-GGUF/commits/main
