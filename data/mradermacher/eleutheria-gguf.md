# mradermacher/Eleutheria-GGUF

## Resumen

Eleutheria-GGUF es la colección de cuantizaciones en formato GGUF publicada por mradermacher del modelo base CVLTAI/Eleutheria, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) de aproximadamente 55.500 millones de parámetros totales. La model card etiqueta el modelo como perteneciente a la familia "qwen4", con capacidades multimodales, alineación de valores ("value-alignment") y una técnica denominada "actgra". El modelo está diseñado para generación de texto conversacional en inglés y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que mradermacher ofrece el conjunto completo de cuantizaciones estáticas (desde Q2_K hasta Q8_0, más IQ4_XS) y los archivos mmproj necesarios para el componente multimodal, lo que permite ejecutar un modelo de ~55B parámetros en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF. El repositorio ocupa 406,9 GB en total y acumula 1.185 descargas, lo que indica un uso moderado pero activo.

No se dispone de información detallada sobre el entrenamiento, la longitud de contexto ni los benchmarks del modelo base en la información proporcionada, por lo que varios apartados de esta ficha quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), etiquetada como "qwen4" |
| Parametros totales | 55.518.065.792 (~55,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); variantes ponderadas/imatrix en Eleutheria-i1-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en formato transformers/HF |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE (Mixture of Experts) y lo etiqueta con el tag "qwen4", lo que sugiere una arquitectura derivada o compatible con la familia Qwen. También incluye los tags "actgra", "value-alignment" y "multimodal", que apuntan a una técnica propietaria de activación/agregación ("actgra"), un proceso de alineación de valores y soporte para entradas multimodales (confirmado por la presencia de archivos mmproj en el repositorio GGUF). El número total de parámetros es de 55.518.065.792 según los metadatos del Hub.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas más allá de los tags mencionados. Tampoco se detalla el número de expertos activos por token ni la dimensión de la ventana de contexto. Todos estos datos deben considerarse "no disponible" a partir de la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés (tag "conversational").
- Soporte multimodal: el repositorio incluye archivos mmproj (Q8_0 y f16) que habilitan el procesamiento de entradas visuales junto con el modelo de lenguaje.
- Arquitectura MoE: en teoría permite un coste de inferencia menor que un modelo denso del mismo tamaño total, aunque no se especifican los parámetros activos.
- Alineación de valores ("value-alignment"): el modelo incorpora algún mecanismo de alineación, aunque no se detalla su naturaleza.
- Capacidad conversacional multi-turno (etiqueta "conversational" y pipeline "text-generation" implícito).
- No se documenta soporte explícito de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.
- No se documenta modo "thinking" ni etiquetas think en la model card.
- Capacidades multilingües limitadas al inglés según el campo "language: en".

## Casos de uso

- Asistente conversacional en inglés: el modelo puede gestionar diálogos multi-turno en inglés gracias a su naturaleza conversacional y su tamaño de ~55B parámetros, adecuado para respuestas de alta calidad en entornos donde el inglés es el idioma principal.
- Procesamiento de documentos con imágenes: gracias a los archivos mmproj incluidos, puede utilizarse para tareas de comprensión de imagen y texto combinados, como descripción de capturas o extracción de información de documentos escaneados, siempre que se use un motor GGUF compatible con multimodalidad (por ejemplo, llama.cpp con soporte de visión).
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (34,8 GB) y Q4_K_M (36,1 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB no es suficiente para el modelo completo, pero sí para cuantizaciones Q2_K de 25,3 GB con offloading parcial o en configuraciones multi-GPU).
- Investigación en alineación de valores: el tag "value-alignment" sugiere que el modelo puede emplearse como objeto de estudio en experimentos sobre alineación y comportamiento ético de modelos MoE.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un rango completo de cuantizaciones (de Q2_K a Q8_0) que permite estudiar el impacto de la cuantización en la calidad de salida, útil para investigadores que calibran pipelines de despliegue.
- Servidores de inferencia compatibles con GGUF: puede integrarse en servidores como llama.cpp server, Ollama o text-generation-webui para exponer una API de generación de texto en inglés, aprovechando la compatibilidad de GGUF con estos motores.
- Fine-tuning posterior sobre el modelo base: aunque esta ficha cubre la versión GGUF, el modelo base CVLTAI/Eleutheria en formato transformers puede servir como punto de partida para ajuste fino en tareas específicas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización elegida. Q2_K ~25,3 GB; Q3_K_S ~27,5 GB; Q3_K_M ~29,1 GB; Q3_K_L ~30,5 GB; IQ4_XS ~31,3 GB; Q4_K_S ~34,8 GB; Q4_K_M ~36,1 GB; Q5_K_S ~40,2 GB; Q5_K_M ~40,9 GB; Q6_K ~51,1 GB; Q8_0 ~59,5 GB. Añadir ~0,7-1,0 GB para el mmproj si se usa multimodalidad.
- GPU recomendadas: para Q8_0 (59,5 GB) se necesita una GPU de 80 GB (A100 80GB, H100 80GB) o múltiples GPUs. Para Q4_K_M (36,1 GB) se recomienda una A100 40GB o dos RTX 4090 (24 GB cada una) con tensor parallelism. Para Q2_K (25,3 GB) es posible usar una RTX 4090 con offloading parcial o una GPU de 32 GB (por ejemplo, RTX 5090 si está disponible).
- Cabe en consumer GPU: sí, en cuantizaciones bajas (Q2_K, Q3_K_S) con offloading parcial en GPUs de 24 GB como la RTX 4090; las cuantizaciones Q4 y superiores requieren múltiples GPUs de consumo o GPUs profesionales.
- Opciones de despliegue: llama.cpp (recomendado para GGUF), Ollama, text-generation-webui, y servidores compatibles con GGUF. El repositorio también incluye variantes imatrix en Eleutheria-i1-GGUF para mayor calidad.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de parámetros activos para comparar directamente con alternativas de la misma categoría. A continuación se ofrece una comparativa estructural basada únicamente en datos disponibles de la información proporcionada y en características conocidas de modelos MoE de tamaño similar (los datos de los modelos comparados son aproximados y deben verificarse en sus respectivas fichas):

| Modelo | Parametros totales | Contexto | Licencia | Formato GGUF disponible |
|---|---|---|---|---|
| Eleutheria-GGUF (mradermacher) | ~55,5B (MoE) | no disponible | Apache 2.0 | Sí (Q2_K a Q8_0) |
| Qwen2.5-72B (referencia) | 72B (denso) | 128K | Apache 2.0 (variantes) | Sí |
| Mixtral 8x7B (referencia) | ~46,7B (MoE, 12,9B activos) | 32K | Apache 2.0 | Sí |
| DeepSeek-V2-Lite (referencia) | ~15,7B (MoE, 2,4B activos) | 32K | MIT | Sí |

Nota: los datos de los modelos de referencia son aproximados y no provienen de la información proporcionada; se incluyen solo como orientación estructural. No se dispone de comparativas de rendimiento porque no hay benchmarks publicados para Eleutheria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No se documenta información sobre sesgos del modelo base.
- Riesgo de alucinación: no disponible; al ser un modelo de ~55B parámetros sin benchmarks publicados, no se puede estimar su tasa de alucinación.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés según el campo "language: en". La longitud de contexto no está documentada, lo que supone un riesgo para aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. Sin embargo, al ser una cuantización de un modelo base de terceros (CVLTAI/Eleutheria), conviene verificar la licencia del modelo base por si impone condiciones adicionales.
- Caveats para producción: la información disponible es muy limitada (sin benchmarks, sin parámetros activos, sin contexto documentado). No se recomienda su uso en producción sin una evaluación previa propia. El tamaño del repositorio (406,9 GB) implica un coste de almacenamiento y descarga considerable. La cuantización Q2_K puede degradar significativamente la calidad; se recomienda Q4_K_M o superior para aplicaciones sensibles. La compatibilidad multimodal requiere motores GGUF con soporte de mmproj, lo que limita las opciones de despliegue.
- Etiquetas de razonamiento: la model card no menciona etiquetas think, por lo que no se documenta un modo de razonamiento explícito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Eleutheria-GGUF
- Modelo base: https://huggingface.co/CVLTAI/Eleutheria
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Eleutheria-i1-GGUF
- Página de resumen del modelo (mradermacher): https://hf.tst.eu/model#Eleutheria-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
