# mradermacher/S5-nano-heretic-GGUF

## Resumen

S5-nano-heretic es un modelo de lenguaje de 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) desarrollado por rodrigomt, con cuantizaciones GGUF producidas por mradermacher. Se trata de una variante "heretic" del modelo base S5-nano de Maritaca, obtenida mediante un proceso de ablación (abliteration) que elimina las capas de rechazo y censura del modelo original, dando lugar a una versión sin restricciones de contenido. La arquitectura combina atención híbrida y un módulo de predicción multi-token (MTP), e incorpora capacidades de visión.

El modelo pertenece a la familia S5 de Maritaca y se asocia en sus etiquetas con Qwen3.5, lo que sugiere una arquitectura derivada o inspirada en dicha familia. Está orientado a portugués, inglés y español, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. Su tamaño compacto lo hace apto para despliegue en hardware de consumo y en el borde (edge).

Este repositorio concreto contiene únicamente cuantizaciones GGUF estáticas del modelo base rodrigomt/S5-nano-heretic, no los pesos originales en safetensors. Con 4774 descargas y un tamaño de repositorio de 41,3 GB, está pensado para su uso con llama.cpp y herramientas compatibles con GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención híbrida y MTP (predicción multi-token) |
| Parámetros totales | 4.326.350.848 (≈4,3 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | pt, en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); safetensors disponibles en el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura S5-nano de Maritaca, descrita mediante las etiquetas "hybrid-attention", "mtp" y "vision". La atención híbrida combina mecanismos de atención con otros tipos de capas para reducir el coste computacional en contextos largos, mientras que el módulo MTP (multi-token prediction) permite predecir varios tokens por paso, lo que puede acelerar la generación y servir como base para decodificación especulativa. La etiqueta "vision" indica la presencia de un codificador multimodal, coherente con la existencia de ficheros mmproj en el repositorio.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada. La variante "heretic" implica un proceso de ablación sobre el modelo base S5-nano para eliminar comportamientos de rechazo, del cual tampoco se detalla la metodología exacta. La integración con Qwen3.5 (etiqueta "qwen3_5") sugiere herencia de vocabulario o componentes arquitectónicos de esa familia.

## Capacidades

- Generación de texto conversacional en portugués, inglés y español.
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Procesamiento de imágenes mediante el codificador de visión (requiere cargar el fichero mmproj correspondiente).
- Predicción multi-token (MTP) que puede emplearse para acelerar la inferencia.
- Comportamiento sin censura (variante heretic), sin rechazos ante contenido sensible.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional en portugués y español: el modelo puede gestionar diálogos multi-turno en lenguas ibéricas y latinoamericanas, un nicho donde los modelos pequeños suelen tener cobertura limitada.
- Despliegue en el borde (edge): con cuantizaciones desde 2,1 GB (Q2_K) hasta 4,7 GB (Q8_0), cabe en dispositivos con recursos limitados y permite inferencia local sin conexión.
- Procesamiento de documentos con imágenes: gracias al codificador de visión y al fichero mmproj, puede extraer información de capturas, formularios o diagramas sencillos.
- Generación de contenido creativo sin restricciones: la variante heretic elimina los rechazos, lo que resulta útil en entornos de investigación sobre alineación y seguridad de modelos.
- Prototipado rápido en investigación: su tamaño compacto y licencia Apache 2.0 permiten experimentar con fine-tuning y evaluación sin grandes infraestructuras.
- Aplicaciones de bajo consumo en producción: la cuantización Q4_K_M (2,9 GB) ofrece un equilibrio entre calidad y velocidad adecuado para servicios con presupuesto de VRAM reducido.
- Traducción y adaptación entre portugués, inglés y español en flujos de trabajo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 2,5 GB con Q2_K hasta unos 5-6 GB con Q8_0 (incluyendo overhead de contexto); el fichero f16 ocupa 8,8 GB.
- El codificador de visión añade 0,5 GB (mmproj-Q8_0) u 0,8 GB (mmproj-f16).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para las cuantizaciones Q4 y Q5; para Q8_0 o f16 se recomienda 8-12 GB (RTX 4070 Ti, RTX 4080).
- Cabe holgadamente en GPU de consumo; también puede ejecutarse en CPU con llama.cpp, aunque con menor throughput.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los pesos originales en safetensors del modelo base permiten usar transformers, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| S5-nano-heretic (este) | ≈4,3 B | no disponible | pt, en, es | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-3B | ≈3,1 B | 32K (típico) | multilingüe | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B | ≈3,2 B | 128K | multilingüe | Llama 3.2 Community | safetensors, GGUF |
| Phi-3.5-mini | ≈3,8 B | 128K | multilingüe | MIT | safetensors, GGUF |

La comparación con modelos de la misma franja (3-4 mil millones de parámetros) sitúa a S5-nano-heretic en un rango de tamaño similar, con la particularidad de su enfoque en portugués y su variante sin censura. No se dispone de datos de rendimiento comparativo para establecer diferencias de calidad.

## Limitaciones y advertencias

- La variante heretic elimina los mecanismos de rechazo, por lo que puede generar contenido ofensivo, ilegal o peligroso sin filtro; no es adecuada para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en tareas de razonamiento complejo o datos factuales.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia.
- Cobertura lingüística limitada a portugués, inglés y español; el rendimiento en otras lenguas puede degradarse notablemente.
- El proceso de ablación puede haber degradado capacidades generales del modelo base; no se han publicado evaluaciones que cuantifiquen este efecto.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante sin censura puede conllevar obligaciones legales adicionales según la jurisdicción.
- Este repositorio contiene solo cuantizaciones GGUF; para fine-tuning o uso con transformers es necesario acudir al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/S5-nano-heretic-GGUF
- Modelo base: https://huggingface.co/rodrigomt/S5-nano-heretic
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/S5-nano-heretic-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#S5-nano-heretic-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
