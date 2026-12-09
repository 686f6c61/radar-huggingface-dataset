# mradermacher/Inkling-2-Mini-20B-A3B-Uncensored-i1-GGUF

## Resumen

Inkling-2-Mini-20B-A3B-Uncensored-i1-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo Inkling-2-Mini-20B-A3B-Uncensored, publicado por el usuario mradermacher. El modelo base procede de Nitral-AI y se presenta como una variante "uncensored" (sin los filtros de alineamiento habituales) de una arquitectura de tipo mezcla de expertos (MoE) con aproximadamente 20.000 millones de parametros totales y unos 3.000 millones de parametros activos por token, tal como indica el sufijo "A3B". El nombre "Mini-20B" sugiere un modelo compacto dentro de una familia mayor, orientado a inferencia eficiente en hardware modesto.

Este repositorio concreto no contiene los pesos originales en safetensors, sino un conjunto de cuantizaciones GGUF generadas con la herramienta de cuantizacion de llama.cpp, empleando pesos de importancia (imatrix) para mejorar la calidad de las versiones de baja precision. El paquete incluye numerosos niveles de cuantizacion, desde IQ1_S e IQ2_XXS hasta Q6_K, lo que permite desplegar el modelo en un rango amplio de capacidades de memoria, desde configuraciones muy ajustadas hasta entornos con mas holgura. El tamano total del repositorio es de 133,5 GB, coherente con la suma de todas las variantes publicadas.

La relevancia de esta ficha radica en que documenta un artefacto de inferencia listo para usar con llama.cpp y derivados (Ollama, LM Studio, etc.), pero la informacion disponible sobre el modelo base es muy limitada: no se especifican licencia, idiomas, contexto, datos de entrenamiento ni resultados de benchmarks. El autor del modelo original (Nitral-AI) y el cuantizador (mradermacher) no han publicado en esta pagina los detalles tecnicos necesarios para una evaluacion rigurosa, por lo que muchas filas de la tabla de especificaciones quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun el sufijo A3B; detalles no disponibles |
| Parametros totales | 19.953.319.680 (aprox. 20B) |
| Parametros activos | Aprox. 3B (segun el sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. El identificador "20B-A3B" indica un diseno de mezcla de expertos con aproximadamente 20.000 millones de parametros totales y unos 3.000 millones activos por token, lo que implica que solo una fraccion de los expertos se activa en cada paso de inferencia. Este patron es habitual en modelos MoE disenados para reducir el coste computacional manteniendo una capacidad de representacion cercana a la de un modelo denso de mayor tamano. No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento ni la proporcion de parametros compartidos.

Respecto al entrenamiento, no se han publicado en la informacion proporcionada datos sobre el numero de tokens, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineamiento. La etiqueta "Uncensored" en el nombre sugiere que el modelo base ha sido sometido a un proceso de eliminacion o reduccion de los filtros de seguridad y rechazo, pero no se especifica la metodologia. Las cuantizaciones de este repositorio se han generado con pesos de importancia (imatrix), una tecnica que calibra la cuantizacion a partir de un corpus de calibracion para preservar mejor la calidad en niveles de baja precision; los metadatos de la model card indican `quantize_version: 2` y `output_tensor_quantised: 1`, propios de la herramienta de cuantizacion de llama.cpp.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y esta pensado para dialogos multi-turno.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, aunque es esperable en un modelo de esta familia; no se aportan detalles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- Modo "uncensored": el modelo base ha sido modificado para reducir los rechazos y filtros de contenido, lo que puede ampliar el rango de respuestas generadas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Despliegue local en hardware de consumo: las cuantizaciones de baja precision (IQ2, Q3, Q4) permiten ejecutar un modelo MoE de 20B totales en GPUs con 8-16 GB de VRAM, algo inviable con un modelo denso del mismo tamano, gracias a que solo se activan unos 3B parametros por token.
- Experimentacion con modelos sin filtros: util para investigadores que estudian el comportamiento de modelos "uncensored" en tareas de analisis de sesgos, robustez o generacion creativa sin restricciones de rechazo.
- Prototipado de asistentes conversacionales: el modelo esta etiquetado como conversacional y puede integrarse en aplicaciones de chat mediante llama.cpp u Ollama para pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de veinte niveles de cuantizacion, lo que permite medir el impacto de la precision en la calidad de salida para un mismo modelo base.
- Fine-tuning o destilacion sobre pesos cuantizados: aunque el fine-tuning directo sobre GGUF es limitado, las versiones de mayor precision (Q5_K_M, Q6_K) pueden servir como referencia para estudiar el efecto de la cuantizacion.
- Entornos con restricciones de memoria: en estaciones de trabajo sin GPU dedicada, las variantes IQ1/IQ2 permiten inferencia en CPU con RAM moderada, a costa de una perdida de calidad notable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Las variantes IQ1_S e IQ2_XXS pueden ocupar del orden de 5-8 GB; las Q4_K_M en torno a 11-13 GB; las Q6_K alrededor de 16-18 GB. Estas cifras son estimaciones a partir del numero de parametros y no estan confirmadas por el autor.
- GPU recomendadas: para cuantizaciones Q4-Q6, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para IQ2-IQ3, una RTX 4060 Ti (16 GB) o RTX 3060 (12 GB) puede bastar. En entornos profesionales, A100 o H100 permiten ejecutar las variantes de mayor precision con holgura.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4 o inferiores, en tarjetas con 8-16 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-20B-A3B-Uncensored (este) | ~20B | ~3B | no disponible | no disponible | GGUF |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32k | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | ~14,3B | ~2,7B | 32k | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | ~15,7B | ~2,4B | 32k | DeepSeek License | safetensors |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que la comparacion se limita a parametros y disponibilidad. Los modelos alternativos citados son referencias habituales en la categoria de MoE compactos, pero sus cifras de contexto y licencia corresponden a sus respectivas model cards y no a este repositorio.

## Limitaciones y advertencias

- Ausencia de informacion sobre licencia: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o consultar el modelo base antes de usarlo en produccion.
- Modelo "uncensored": la reduccion de filtros de seguridad implica un mayor riesgo de generar contenido inapropiado, danino o ilegal; requiere supervision humana y moderacion en cualquier despliegue publico.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; debe asumirse un riesgo estandar en modelos de este tamano.
- Idiomas no especificados: se desconoce el soporte real multilingue; probablemente este optimizado para ingles, pero no esta confirmado.
- Contexto desconocido: no se puede planificar el uso en tareas de contexto largo sin conocer la ventana real del modelo base.
- Cuantizaciones de muy baja precision (IQ1, IQ2): degradan notablemente la calidad y la coherencia; no recomendadas para produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- El paquete de 133,5 GB incluye todas las variantes; descargar solo la cuantizacion necesaria para evitar consumo innecesario de almacenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A3B-Uncensored-i1-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/Nitral-AI/Inkling-2-Mini-20B-A3B-Uncensored
- Perfil del cuantizador: https://huggingface.co/mradermacher
- Herramienta de cuantizacion llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
