# KarlKinda/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una version con ablacion direccional (abliterated) del modelo base meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario KarlKinda en Hugging Face y esta pensado para su uso con llama.cpp, con soporte opcional de entrada de imagen y video mediante un proyector multimodal separado.

El modelo cuenta con 27.854.794.240 parametros (aproximadamente 30B nominales) y se distribuye en tres cuantizaciones de texto (Q4_K_M, Q6_K y Q8_0) mas un proyector de vision en Q8_0. La licencia declarada es Apache 2.0 y la pipeline es image-text-to-text, lo que indica capacidades multimodales de entrada.

Su relevancia radica en ofrecer una alternativa sin filtros de contenido (uncensored) en un formato directamente ejecutable en hardware de consumo y servidores, con una ventana de contexto configurable que en los ejemplos de uso se fija en 32768 tokens. El repositorio acumula 19.748 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun el formato GGUF; no se detalla en la informacion) |
| Parametros totales | 27.854.794.240 (aproximadamente 30B nominales) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens en los ejemplos de uso de llama-server; no se especifica el maximo oficial |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (texto); Q8_0 para el proyector de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de meta-models/Muse-Glimmer-1.5-30B y que la variante Uncensored se obtuvo mediante ablacion direccional (directional ablation), una tecnica de edicion de pesos que elimina selectivamente direcciones asociadas a comportamientos de rechazo. No se especifican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Las cuantizaciones Q4_K_M y Q6_K se generaron directamente desde BF16 con llama-quantize sin imatrix, y la conversion a GGUF se realizo con convert_hf_to_gguf.py de llama.cpp. El repositorio incluye un proyector multimodal (mmproj) en Q8_0 de 1,91 GiB que habilita la entrada de imagen y video.

## Capacidades

- Generacion de texto conversacional (tag conversational en el Hub).
- Entrada multimodal de imagen y video mediante el proyector mmproj opcional.
- Razonamiento y generacion de codigo: no disponible (no se detalla en la informacion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.
- Modelo sin filtros de contenido (uncensored / abliterated), orientado a respuestas sin rechazos.

## Casos de uso

- Asistente conversacional local sin filtros de contenido: el modelo puede gestionar dialogos multi-turno con contexto configurable de hasta 32768 tokens en llama-server, adecuado para entornos donde se requiere menor censura en las respuestas.
- Analisis de imagenes y video: con el proyector mmproj en Q8_0 se puede procesar entrada visual para descripcion de imagenes, extraccion de informacion de capturas o analisis de fotogramas de video.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (15,77 GiB) permite ejecutar el modelo en GPUs de gama alta para consumidores con suficiente VRAM, usando llama.cpp.
- Investigacion sobre ablacion direccional: el modelo sirve como caso de estudio para evaluar el efecto de la abliteration sobre el comportamiento y la calidad de las respuestas en un modelo de 30B.
- Generacion de contenido creativo sin restricciones: util para escritura creativa o guiones donde se busca evitar rechazos del modelo base.
- Prototipado de aplicaciones multimodales con llama.cpp: el formato GGUF y el proyector separado facilitan la integracion en pipelines locales de vision-lenguaje sin infraestructura de servidor compleja.
- Evaluacion comparativa de cuantizaciones: los tres niveles (Q4_K_M, Q6_K, Q8_0) permiten medir el compromiso entre calidad y memoria en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos de texto): Q4_K_M aproximadamente 16,94 GB, Q6_K aproximadamente 22,87 GB, Q8_0 aproximadamente 29,61 GB. El proyector de vision Q8_0 anade aproximadamente 2,06 GB adicionales.
- GPU recomendadas: no disponibles de forma explicita en la informacion; por tamano de pesos, Q4_K_M y Q6_K son viables en GPUs de consumo de gama alta con VRAM suficiente, y Q8_0 requiere GPUs profesionales o de gama alta con 32 GB o mas.
- Cabe en consumer GPU: si, en el caso de Q4_K_M y Q6_K en GPUs con VRAM suficiente (no se especifican modelos concretos en la informacion).
- Opciones de despliegue: llama.cpp (llama-server), con soporte de GPU mediante -ngl 99. No se mencionan vLLM, Ollama ni TGI en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base meta-models/Muse-Glimmer-1.5-30B y la variante sin cuantizar OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored son las alternativas directas del mismo linaje, pero no se aportan datos comparativos de parametros activos, contexto, rendimiento ni licencia de esos modelos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| KarlKinda/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 27.854.794.240 | 32768 en ejemplos | Apache 2.0 | GGUF |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | no disponible | no disponible | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser un modelo uncensored/abliterated, puede generar contenido que otros modelos rechazarian; requiere politicas de uso y moderacion adecuadas en produccion.
- La ablacion direccional puede degradar la calidad en tareas que dependian de los comportamientos eliminados; no hay benchmarks que cuantifiquen este efecto.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingue concreto.
- La longitud de contexto de 32768 tokens aparece solo en los ejemplos de uso; no se confirma como maximo oficial del modelo.
- Las cuantizaciones Q4_K_M y Q6_K se generaron sin imatrix, lo que puede implicar mayor perdida de calidad frente a cuantizaciones con matriz de importancia.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar las condiciones del modelo base y de la variante uncensored antes de uso comercial.
- No se dispone de informacion sobre soporte de tool calling, agentes ni modo de pensamiento, por lo que no debe asumirse su funcionamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KarlKinda/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; sin URL directa en la informacion)
