# mradermacher/LFM3-1.7B-Uncensored-Peymandc-V2-GGUF

## Resumen

LFM3-1.7B-Uncensored-Peymandc-V2-GGUF es una distribucion de cuantizaciones GGUF del modelo Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2, un derivado afinado del modelo LFM3 de 1.700 millones de parametros de Liquid AI. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de versiones GGUF para llama.cpp, que genera variantes estaticas en multiples niveles de precision (desde Q2_K hasta f16) para facilitar su uso en hardware de consumo.

El modelo base pertenece a la familia LFM3 (Liquid Foundation Model 3), disenada por Liquid AI para despliegue en el borde (edge) con arquitectura de tipo transformer optimizada para eficiencia. Sobre esa base, el autor Peymandc aplico un proceso de "abliteration" o decensurado (etiquetado como heretic, uncensored, decensored, abliterated) para eliminar los mecanismos de rechazo del modelo original, de modo que responda a solicitudes que un modelo alineado convencional rechazaria.

La relevancia de esta ficha radica en que combina tres elementos: un modelo compacto de 1,7B parametros apto para ejecucion local, cuantizaciones listas para usar con llama.cpp y una variante sin censura. Conviene advertir que la licencia del modelo base es lfm1.0 (licencia propia de Liquid AI), no una licencia permisiva estandar, y que el proceso de decensurado puede degradar la calidad y la seguridad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI); requiere custom_code |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (licencia propia de Liquid AI, marcada como "other") |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un LFM3 de Liquid AI de 1,7B parametros, orientado a despliegue en el borde. La model card del repositorio de cuantizacion indica que requiere `custom_code` y esta etiquetado como `liquid`, `lfm3` y `edge`, lo que implica que la arquitectura no es un transformer estandar y necesita el codigo personalizado de Liquid AI para cargarse en transformers. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Sobre el modelo base, el autor Peymandc aplico un proceso de decensurado (abliteration) que modifica los pesos para eliminar las respuestas de rechazo. Las etiquetas `heretic`, `uncensored`, `decensored` y `abliterated` confirman este proceso. No se detalla en la informacion disponible la tecnica concreta empleada (por ejemplo, edicion de direcciones de rechazo o fine-tuning con datos sin filtro) ni el volumen de datos utilizado. El repositorio de mradermacher se limita a generar cuantizaciones estaticas del modelo base, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational`.
- Respuestas sin mecanismos de rechazo para contenido que un modelo alineado rechazaria (variante uncensored/abliterated).
- Soporte multilingue en 16 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Ejecucion local en hardware modesto gracias a las cuantizaciones GGUF de bajo tamano (desde 0,9 GB en Q2_K).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) para despliegue en infraestructura de inferencia.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio o modo thinking en la documentacion proporcionada.

## Casos de uso

- Experimentacion local en equipos de consumo: las cuantizaciones Q4_K_S y Q4_K_M (1,2 GB) permiten ejecutar el modelo en portatiles con 8 GB de RAM mediante llama.cpp u Ollama, ideal para pruebas de concepto sin GPU dedicada.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa adulta donde los filtros de seguridad de modelos alineados resultan limitantes; el proceso de abliteration elimina los rechazos, aunque con riesgo de menor coherencia.
- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio para analizar como el abliteration afecta a la calidad, la coherencia y la tendencia a la alucinacion en comparacion con el LFM3 original.
- Prototipado de chatbots conversacionales multilingues: con soporte para 16 idiomas, puede usarse para validar flujos de conversacion en espanol, arabe o hindi antes de migrar a un modelo mayor.
- Despliegue en dispositivos de borde: por su tamano de 1,7B y sus cuantizaciones de 1 GB, encaja en entornos con recursos limitados (Raspberry Pi 5 con 8 GB, mini-PC, moviles de gama alta) para tareas de generacion de texto offline.
- Fine-tuning posterior sobre dominio especifico: al ser un modelo pequeno y disponible en GGUF y safetensors, puede servir de base para ajustes con LoRA en tareas concretas, aunque la licencia lfm1.0 debe revisarse antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q2_K ~0,9 GB; Q3_K_S ~1,0 GB; IQ4_XS ~1,1 GB; Q4_K_S y Q4_K_M ~1,2 GB; Q5_K_M ~1,4 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva para cuantizaciones Q4-Q8; tarjetas como RTX 3060, RTX 4060, RTX 4090 o A100 pueden alojar el modelo completo en f16 sin problemas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (GTX 1650 4 GB en adelante) e incluso en CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en safetensors requiere transformers con `custom_code` de Liquid AI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano (1,7B) se espera alta velocidad en GPU de consumo, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-Peymandc-V2 (este) | 1,7B | no disponible | lfm1.0 | GGUF, safetensors | Variante decensurada de LFM3 |
| LFM3-1.7B original (Liquid AI) | 1,7B | no disponible | lfm1.0 | safetensors | Modelo alineado de referencia |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Alternativa permisiva y ampliamente cuantizada |
| Llama 3.2 1B Instruct | 1,2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de Meta con licencia restrictiva |

Nota: los datos de contexto y licencia de Qwen2.5 y Llama 3.2 provienen de conocimiento general de esos modelos; no se han verificado en la informacion proporcionada para esta ficha y deben contrastarse en sus repositorios oficiales.

## Limitaciones y advertencias

- El proceso de abliteration/decensurado puede degradar la coherencia, la calidad de las respuestas y la capacidad de razonamiento respecto al LFM3 original; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Riesgo elevado de alucinacion y de generar contenido danino, ilegal o sexualmente explicito; no es apto para entornos de produccion orientados al publico general sin filtros adicionales.
- Sesgos desconocidos: no se documenta la composicion del dataset ni los sesgos del modelo base ni del proceso de decensurado.
- Licencia lfm1.0: es una licencia propia de Liquid AI con posibles restricciones de uso comercial; debe revisarse el archivo LICENSE antes de cualquier despliegue productivo. La etiqueta "other" en Hugging Face no implica permisividad.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificar la model card del modelo base.
- El modelo requiere `custom_code` en transformers; no funciona con un pipeline estandar sin el codigo de Liquid AI, lo que limita su portabilidad fuera de llama.cpp y runtimes compatibles con GGUF.
- El repositorio pesa 15,9 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- Solo 1 like y 1636 descargas en el momento de la consulta: comunidad muy pequena, sin validacion independiente de calidad.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/LFM3-1.7B-Uncensored-Peymandc-V2-GGUF
- Modelo base: https://huggingface.co/Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/LFM3-1.7B-Uncensored-Peymandc-V2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#LFM3-1.7B-Uncensored-Peymandc-V2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
