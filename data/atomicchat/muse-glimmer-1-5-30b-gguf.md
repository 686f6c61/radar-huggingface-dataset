# AtomicChat/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la colección de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por AtomicChat el 18 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. El modelo base es un pipeline image-text-to-text con 27.854.794.240 parámetros en pesos BF16, es decir, unos 27,85 mil millones de parámetros, y esta ficha cubre las versiones cuantizadas para su ejecución local con llama.cpp.

La relevancia de esta release radica en el método de cuantización: AtomicChat aplica imatrix junto con sus técnicas GSQ (rounding) y RCO (asignación de precisión mixta) para exprimir modelos de 30B en ficheros de entre 7,21 GB y 10,65 GB, con tasas de coincidencia de token siguiente frente a BF16 declaradas de entre el 77,5 % y el 90,6 %. El repositorio acumula 509.587 descargas y 67 me gusta, y se distribuye bajo licencia Apache 2.0.

El modelo está orientado a conversación y a entrada imagen-texto, con etiquetas que mencionan decodificación especulativa (dflash2), selectores neuronales opcionales para aceleración en Metal y CUDA, y adaptaciones publicadas aparte para agentes (LoRA para Hermes Agent) y variantes sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | 27.854.794.240 (27,85 mil millones, según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con precisión mixta: IQ2_XXS (variantes XS, S, RM, RL, RXS, M, L) e IQ3_S, con asignación RCO y redondeo GSQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con tamaños desde 7,21 GB hasta 10,65 GB por fichero; tamaño total del repo 296,0 GB) |

## Arquitectura y entrenamiento

La model card de esta release no documenta la arquitectura interna, los datos de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base meta-models/Muse-Glimmer-1.5-30B (revisión 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa), que no se ha proporcionado. Lo que sí se detalla es el pipeline de cuantización: se parte de los pesos BF16 originales y se generan ficheros GGUF con calibración imatrix, precisión mixta (RCO, con sufijos que indican la asignación de bits por capa) y redondeo GSQ.

Las técnicas destacadas de la release son GSQ-RCO, que según AtomicChat mejora la coincidencia de token siguiente frente a IQ2_XXS estándar en un mismo test sobre H100 (81,50 % frente a 76,23 % en un fichero de tamaño casi idéntico), y el soporte de decodificación especulativa dflash2, además de selectores neuronales opcionales para "Muse Auto" en Apple Metal y CUDA. También se publican adaptaciones externas: un LoRA v5 y un GGUF independiente de 9,21 GB para Hermes Agent.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta "conversational").
- Entrada multimodal imagen-texto (pipeline image-text-to-text): el modelo acepta imágenes junto con texto.
- Inferencia local con llama.cpp y compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Decodificación especulativa mediante dflash2 para acelerar la generación.
- Selectores neuronales opcionales ("Muse Auto") para elegir variante de cuantización en Apple Metal y CUDA.
- Integración con agentes mediante la adaptación publicada para Hermes Agent.
- Uso mediante la aplicación Atomic Chat o la API de terceros enlazada por el autor.
- Razonamiento y generación de código: no se documentan capacidades específicas más allá de las métricas de coincidencia en muestras de texto y código.

## Casos de uso

- Despliegue local en equipos de consumo: los ficheros de 7,46 GB a 10,65 GB permiten ejecutar un modelo de 27,85B en GPU de gama media o en Apple Silicon, con la variante GSQ-RCO de 7,95 GB como punto de partida recomendado por el autor para equipos con menos de 8 GB de VRAM.
- Asistentes conversacionales privados: la licencia Apache 2.0 y el formato GGUF facilitan integrar un chatbot en local sin depender de servicios en la nube, con la etiqueta "conversational" como indicador del enfoque.
- Aplicaciones con entrada de imagen: el pipeline image-text-to-text permite flujos de descripción de imágenes, extracción de información de capturas o asistencia sobre documentos visuales.
- Pipelines de CI/CD y agentes: la compatibilidad con endpoints y la adaptación para Hermes Agent permiten usar el modelo como componente de agentes automatizados con herramientas externas.
- Evaluación de cuantizaciones: el repositorio ofrece pares de ficheros comparables (GSQ-RCO frente a RCO con la misma asignación de precisión) para medir el impacto del redondeo en tareas de texto y código.
- Servidores de inferencia con llama.cpp: los ficheros GGUF son compatibles con llama.cpp y con endpoints, lo que permite montar un servidor de inferencia local para prototipado.
- Aceleración con decodificación especulativa: entornos que ya usen dflash2 pueden aprovechar la etiqueta de soporte para reducir latencia en generación autoregresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí publica métricas de fidelidad de cuantización frente a BF16 (coincidencia de token siguiente y divergencia KL) sobre una muestra de texto y otra de código:

| Fichero | GB en disco | Texto top-1 ↑ | Texto KL ↓ | Código top-1 ↑ | Código KL ↓ |
|---|---:|---:|---:|---:|---:|
| GSQ-RCO · IQ2_XXS_XS | 7,46 | 77,511 % | 0,452002 | 79,955 % | 0,420337 |
| GSQ-RCO · IQ2_XXS_S | 7,95 | 81,500 % | 0,313409 | 82,252 % | 0,319388 |
| RCO · IQ2_XXS_RM | 8,70 | 84,983 % | 0,193622 | 85,630 % | 0,209463 |
| RCO · IQ2_XXS_RL | 9,80 | 88,795 % | 0,115503 | 88,924 % | 0,131727 |
| RCO · IQ3_S_RCO | 10,65 | 90,451 % | 0,081397 | 90,634 % | 0,092646 |

Ficheros adicionales de comparación publicados por el autor:

| Fichero | GB en disco | Texto top-1 ↑ | Texto KL ↓ | Código top-1 ↑ | Código KL ↓ |
|---|---:|---:|---:|---:|---:|
| RCO · IQ2_XXS_RXS | 7,46 | 77,444 % | 0,449702 | 79,741 % | 0,417685 |
| GSQ-RCO · IQ2_XXS_M | 8,70 | 85,099 % | 0,194208 | 85,533 % | 0,213148 |
| GSQ-RCO · IQ2_XXS_L | 9,80 | 88,661 % | 0,120785 | 88,844 % | 0,133902 |

Nota: la model card no incluye los datos de la fila GSQ-RCO · IQ3_S_GSQ (10,65 GB) porque el fragmento disponible se corta antes de sus métricas.

## Requisitos de hardware

- VRAM estimada: entre 7 y 11 GB para cargar el fichero GGUF completo en memoria, según la variante elegida (7,21-7,46 GB para las de 2 bits compactas; 10,65 GB para IQ3_S_RCO), más margen para el contexto y el procesador de visión si se usa la entrada de imagen.
- GPU recomendadas: los benchmarks de "Muse Auto" del autor se ejecutaron en Apple M4 Max y RTX 3070, lo que indica que la release está pensada para hardware de gama media; para servidores se puede usar cualquier GPU con al menos 12 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB de VRAM (por ejemplo RTX 3070, RTX 4060 Ti de 16 GB) usando las variantes IQ2_XXS; las variantes de 9,80-10,65 GB requieren 12 GB o más.
- Opciones de despliegue: llama.cpp (biblioteca declarada), Atomic Chat, endpoints compatibles y decodificación especulativa dflash2; también existe una API de terceros (Uncensored API) y una variante LoRA para Hermes Agent.
- Latencia y throughput: no disponibles en la información proporcionada; el autor enlaza benchmarks de "Muse Auto" en Apple M4 Max y RTX 3070, pero no se incluyen sus cifras en el material disponible.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar Muse-Glimmer-1.5-30B-GGUF con modelos de la misma categoría: no se especifican benchmarks del modelo base, ni arquitectura, ni contexto. A nivel de release de cuantización, la comparativa más directa es interna al propio repositorio:

| Variante | GB en disco | Texto top-1 ↑ | Código top-1 ↑ | Licencia |
|---|---:|---:|---:|---|
| GSQ-RCO · IQ2_XXS_XS | 7,46 | 77,511 % | 79,955 % | Apache 2.0 |
| GSQ-RCO · IQ2_XXS_S | 7,95 | 81,500 % | 82,252 % | Apache 2.0 |
| RCO · IQ2_XXS_RL | 9,80 | 88,795 % | 88,924 % | Apache 2.0 |
| RCO · IQ3_S_RCO | 10,65 | 90,451 % | 90,634 % | Apache 2.0 |

## Limitaciones y advertencias

- La model card no documenta la arquitectura, la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base; cualquier evaluación de producción debería consultar la ficha de meta-models/Muse-Glimmer-1.5-30B.
- Las tasas de coincidencia de token siguiente y la divergencia KL se han medido sobre "una muestra de texto" y "una muestra de código" en un H100; no sustituyen a benchmarks de tarea y pueden no generalizar.
- Las variantes de 2 bits (IQ2_XXS) degradan la fidelidad respecto a BF16: incluso la mejor de las cinco recomendadas ronda el 90,6 % de coincidencia, lo que implica pérdida de precisión apreciable en tareas sensibles.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.
- Existe una release paralela de GGUFs "sin censura"; el uso de esa variante puede implicar menor alineación de seguridad, aunque la licencia sigue siendo Apache 2.0.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero AtomicChat también ofrece el modelo a través de una API de terceros cuyas condiciones no se detallan.
- El tamaño total del repositorio es de 296,0 GB; hay que descargar selectivamente un solo fichero GGUF en lugar de clonar el repositorio completo.
- En el fragmento de la model card disponible faltan los datos de la fila GSQ-RCO · IQ3_S_GSQ.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Aplicación Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_muse_glimmer_1_5_30b&utm_content=btn_atomic
- Discord del autor: https://discord.gg/8wGSsvmg4V
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Cuenta de X del autor: https://x.com/atomic_chat_hq
- Selectores neuronales opcionales: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF/tree/main/muse-assets
- Adaptación para Hermes Agent (LoRA y GGUF de 9,21 GB): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA
- Release de GGUFs sin censura: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- API de terceros: https://aimlapi.com/uncensored-ai-api
