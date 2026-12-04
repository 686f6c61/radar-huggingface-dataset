# mradermacher/vox-mens-qwen3.5-2b-GGUF

## Resumen

vox-mens-qwen3.5-2b es un modelo de lenguaje de aproximadamente 1.880 millones de parámetros (1,88 B) desarrollado por la organización vox-foundation. Se trata de un ajuste fino del modelo base Qwen3.5-2B, orientado a tareas de generación de texto, código y conversación, con un enfoque particular en el inglés y en el dominio de "vox-mens" (un conjunto de datos y benchmarks propios del autor, etiquetados como vox-lang). El modelo se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha reside en la versión cuantizada publicada por mradermacher, que ofrece pesos en formato GGUF con múltiples niveles de cuantización (desde Q2_K hasta f16), lo que permite ejecutar el modelo en hardware de consumo. El modelo base incorpora innovaciones técnicas como gated delta networks y fue entrenado mediante técnicas de ajuste eficiente (QLoRA y RS-LoRA), según las etiquetas de la model card.

El modelo es especialmente interesante para desarrolladores que necesitan un modelo pequeño, ligero y desplegable localmente, con soporte para vLLM, text-generation-inference y candle, y que puede integrarse en pipelines de generación de código y conversación sin requerir infraestructura de GPU de gama alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con gated delta networks (según etiquetas de la model card) |
| Parámetros totales | 1.881.825.088 (1,88 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1 en el repo i1-GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un transformer con gated delta networks, una variante de atención lineal que busca mejorar la eficiencia en secuencias largas. El modelo base es Qwen3.5-2B, del que hereda la arquitectura general, y ha sido ajustado mediante QLoRA y RS-LoRA (técnicas de ajuste eficiente con cuantización de bajo rango). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

Los conjuntos de datos asociados son vox-mens-eval-vox-lang-bench (evaluación) y vox-mens-data-vox-lang (entrenamiento), ambos propiedad de vox-foundation. La etiqueta "gate-passed" sugiere que el modelo superó algún criterio de validación interno del autor. No se dispone de detalles sobre la innovación técnica concreta de las gated delta networks ni sobre el proceso de decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Generación de código (etiqueta "code" en la model card).
- Razonamiento y respuesta a instrucciones (etiqueta "conversational").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Generación de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletar funciones y generar tests, gracias a su tamaño reducido (1,4 GB en Q4_K_M) que permite ejecución en CPU o GPU de consumo.
- Asistente conversacional embebido: adecuado para chatbots de atención al cliente en inglés con despliegue en vLLM o llama.cpp, sin necesidad de GPU dedicada.
- Prototipado rápido de aplicaciones NLP: su licencia Apache 2.0 y su formato GGUF permiten experimentar sin coste de licencia ni infraestructura cloud.
- Generación de documentación técnica: el modelo puede redactar comentarios de código y documentación a partir de fragmentos de código, aprovechando su entrenamiento en código.
- Filtrado y clasificación de texto: puede emplearse para tareas de etiquetado y moderación de contenido en inglés en entornos con recursos limitados.
- Educación y demos: su tamaño permite ejecutarlo en portátiles con Ollama o llama.cpp para demostraciones interactivas de IA generativa.
- Investigación en eficiencia: útil como banco de pruebas para estudiar el rendimiento de cuantizaciones GGUF y arquitecturas con gated delta networks en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q2_K), 1,4 GB (Q4_K_M), 2,1 GB (Q8_0) y 3,9 GB (f16), según los tamaños de archivo indicados en la model card.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores para cuantizaciones altas y mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas (GTX 1650 en adelante) e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, text-generation-inference (TGI), candle (según etiquetas de la model card).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vox-mens-qwen3.5-2b | 1,88 B | no disponible | Apache 2.0 | GGUF, safetensors | Hugging Face |
| Qwen2.5-1.5B | 1,5 B | 32 K (típico) | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama 3.2 1B | 1,2 B | 128 K | Llama 3.2 Community | safetensors, GGUF | Hugging Face |
| Gemma 2 2B | 2,6 B | 8 K | Gemma Terms | safetensors, GGUF | Hugging Face |

Nota: los datos de contexto y rendimiento de los modelos comparables son orientativos y no se han verificado en la información proporcionada; se incluyen para contextualizar la categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste sobre Qwen3.5, puede heredar sesgos del modelo base.
- Riesgo de alucinación: presente en modelos de este tamaño; no se han publicado evaluaciones específicas de fidelidad.
- Limitaciones de contexto o idioma: solo se declara soporte de inglés; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-2B.
- Caveats para producción: la model card no documenta tool calling ni agentes; el rendimiento en tareas complejas puede ser limitado por el tamaño del modelo (1,88 B). Verificar la calidad de las cuantizaciones bajas (Q2_K, Q3_K_S) antes de usarlas en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/vox-mens-qwen3.5-2b-GGUF
- Modelo base: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-2b
- Cuantizaciones i1 (weighted/imatrix): https://huggingface.co/mradermacher/vox-mens-qwen3.5-2b-i1-GGUF
- Página de overview del cuantizador: https://hf.tst.eu/model#vox-mens-qwen3.5-2b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de evaluación: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
