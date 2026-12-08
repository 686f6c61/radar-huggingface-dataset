# mradermacher/OneJev1.5-4B-GGUF

## Resumen

OneJev1.5-4B es un modelo multimodal de 4.841.450.496 parámetros (aproximadamente 4,8 mil millones) desarrollado por OmniJev y cuantizado a formato GGUF por mradermacher. Según las etiquetas de su model card, está orientado a tareas de decisión, calibración, interacción con interfaces gráficas (gui-agent), vídeo y un componente denominado "flide". El modelo base es OmniJev/OneJev1.5-4B y se distribuye bajo licencia Apache-2.0.

La relevancia de esta ficha reside en que mradermacher publica cuantizaciones estáticas en múltiples niveles (desde Q2_K hasta f16), lo que permite desplegar el modelo en hardware de consumo con llama.cpp u Ollama. El repositorio ocupa 45,4 GB e incluye un suplemento multimodal (mmproj) en Q8_0 y f16, lo que confirma que el modelo base acepta entradas de imagen o vídeo además de texto.

No obstante, la información pública disponible es escasa: la model card del repositorio cuantizado no detalla arquitectura, longitud de contexto, datos de entrenamiento ni resultados de benchmarks. Todo lo que no aparece en la información proporcionada se marca explícitamente como "no disponible" en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con componente mmproj) |
| Parámetros totales | 4.841.450.496 (~4,8 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (original en transformers/safetensors según el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base OmniJev/OneJev1.5-4B en la información proporcionada. Las etiquetas de la model card indican que se trata de un modelo multimodal (tag "multimodal") con soporte para vídeo ("video") y para agentes de interfaz gráfica ("gui-agent"), y que incorpora un componente de decisión y calibración ("decision-model", "calibration"). La presencia de un archivo mmproj en el repositorio GGUF confirma la existencia de un proyector multimodal que acompaña al modelo de lenguaje.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. El término "system-one" y "flide" aparecen como etiquetas sin más contexto en la información disponible. El proceso de cuantización lo realizó mradermacher con quantize_version 2 y convert_type hf, generando cuantizaciones estáticas (sin imatrix ni weighted quants en el momento de la publicación).

## Capacidades

- Generación de texto conversacional en inglés (tag "conversational").
- Procesamiento multimodal: acepta entradas de imagen o vídeo mediante el proyector mmproj.
- Interacción con interfaces gráficas (gui-agent), orientada a la automatización de tareas en entornos visuales.
- Modelo de decisión y calibración ("decision-model", "calibration"), según las etiquetas del autor.
- Compatible con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente, aunque la etiqueta gui-agent sugiere uso agéntico.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Automatización de interfaces gráficas: el modelo puede emplearse como agente que interpreta capturas de pantalla y decide la siguiente acción (clic, escritura, navegación), adecuado por su etiqueta gui-agent y su soporte multimodal.
- Análisis de vídeo para toma de decisiones: con el proyector multimodal, puede procesar secuencias de vídeo y emitir decisiones o clasificaciones, útil en monitorización o control de calidad.
- Asistentes conversacionales en inglés: su naturaleza conversacional y su tamaño de 4,8 B permiten desplegarlo como chatbot local con cuantización Q4_K_M (3,2 GB) en equipos de consumo.
- Calibración de decisiones en pipelines: la etiqueta "calibration" sugiere uso en sistemas donde se requiere estimar confianza o ajustar umbrales de decisión.
- Prototipado rápido en investigación: al estar disponible en GGUF con múltiples cuantizaciones, facilita experimentos en llama.cpp u Ollama sin infraestructura GPU dedicada.
- Evaluación de modelos multimodales pequeños: sirve como referencia para comparar el rendimiento de modelos de ~5 B con capacidades de visión y vídeo en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje): Q2_K ~2,2 GB; Q4_K_M ~3,2 GB; Q8_0 ~5,3 GB; f16 ~9,8 GB.
- El proyector multimodal añade 0,5 GB (Q8_0) o 0,8 GB (f16) adicionales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabe en GPUs de consumo con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) usando cuantizaciones Q4 o Q5, y en GPUs profesionales (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, con cuantizaciones Q2_K a Q6_K en tarjetas de 6-8 GB; f16 requiere ~10 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el modelo base es de transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (multimodal pequeño con capacidades de agente GUI) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte para inglés, por lo que su uso en castellano u otros idiomas no está garantizado.
- Información técnica incompleta: se desconoce la longitud de contexto, la arquitectura exacta y los datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, es probable, especialmente en tareas de decisión o calibración.
- Sesgos: no documentados.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior para uso serio.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base OmniJev/OneJev1.5-4B por si hubiera restricciones adicionales no reflejadas en el repositorio cuantizado.
- Cuantizaciones weighted/imatrix no disponibles en el momento de la publicación, lo que puede afectar a la calidad frente a alternativas con imatrix.
- El repositorio tiene 0 likes y un pipeline no especificado, lo que sugiere baja validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OneJev1.5-4B-GGUF
- Modelo base: https://huggingface.co/OmniJev/OneJev1.5-4B
- Página de descargas del cuantizador: https://hf.tst.eu/model#OneJev1.5-4B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
