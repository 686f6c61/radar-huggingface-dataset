# mradermacher/SwitchXL-Think-SmolLM3-3B-i1-GGUF

## Resumen

SwitchXL-Think-SmolLM3-3B-i1-GGUF es la versión cuantizada en formato GGUF del modelo BSC-LT/SwitchXL-Think-SmolLM3-3B, un modelo de 3.075.098.624 parámetros (aproximadamente 3B) desarrollado por el Barcelona Supercomputing Center (BSC-LT) y cuantizado por mradermacher. El modelo está orientado al razonamiento con cadena de pensamiento (chain-of-thought) y presenta una característica singular: la capacidad de conmutar el idioma del razonamiento, lo que permite al modelo pensar en un idioma distinto al de la respuesta final.

El modelo se ha afinado mediante SFT (supervised fine-tuning) sobre el dataset toroe/ReasonXL-SFT y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Su tamaño compacto de 3B parámetros lo hace apto para despliegue en hardware de consumo, especialmente en las cuantizaciones más agresivas que reducen el peso a menos de 2 GB.

Esta ficha se centra en la versión cuantizada i1 (imatrix) publicada por mradermacher, que ofrece un abanico de cuantizaciones desde IQ1_S (0,9 GB) hasta Q6_K (2,6 GB), permitiendo ajustar el equilibrio entre calidad y requisitos de memoria según el hardware disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basado en SmolLM3, según el nombre del modelo base) |
| Parámetros totales | 3.075.098.624 (aproximadamente 3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | en (inglés, según la model card); el tag "multilingual" sugiere capacidades adicionales no detalladas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es BSC-LT/SwitchXL-Think-SmolLM3-3B, construido sobre la arquitectura SmolLM3 (un transformer decoder-only de la familia SmolLM). El nombre "SwitchXL-Think" y el tag "switchable-reasoning-language" indican que el modelo incorpora un mecanismo de conmutación del idioma de razonamiento: puede generar la cadena de pensamiento en un idioma y la respuesta final en otro, una técnica útil para mejorar el rendimiento en tareas de razonamiento cuando el idioma de destino no es el óptimo para el pensamiento.

El entrenamiento se realizó mediante SFT sobre el dataset toroe/ReasonXL-SFT, que presumiblemente contiene ejemplos de razonamiento con cadena de pensamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización i1 utiliza un fichero imatrix (matriz de importancia) para ponderar los pesos durante la cuantización, lo que mejora la calidad respecto a cuantizaciones estáticas del mismo tamaño.

## Capacidades

- Generación de texto con razonamiento explícito mediante cadena de pensamiento (chain-of-thought), incluyendo etiquetas think para delimitar el razonamiento interno.
- Conmutación del idioma de razonamiento: el modelo puede pensar en un idioma y responder en otro (switchable-reasoning-language).
- Capacidades multilingües (según el tag "multilingual", aunque la model card solo declara inglés de forma explícita).
- Ajuste fino supervisado (SFT) orientado a tareas de razonamiento.
- Conversación multi-turno (tag "conversational").
- Compatible con endpoints (tag "endpoints_compatible").
- No se dispone de información sobre soporte de tool calling, function calling, agentes, visión o audio.

## Casos de uso

- Razonamiento matemático y lógico en entornos con recursos limitados: el modelo puede resolver problemas paso a paso gracias a su cadena de pensamiento, y su tamaño de 3B permite ejecutarlo en una GPU de consumo con cuantizaciones Q4_K_M (2,0 GB).
- Asistente de razonamiento multilingüe: la capacidad de conmutar el idioma de razonamiento permite al modelo pensar en inglés (idioma para el que fue entrenado) y responder en otro idioma, útil para usuarios que necesitan respuestas en su lengua materna con calidad de razonamiento óptima.
- Despliegue en dispositivos edge o portátiles: con cuantizaciones IQ2 o Q3 (1,0-1,8 GB), el modelo cabe en memoria de sistemas con poca VRAM o incluso en CPU, permitiendo asistentes locales sin conexión.
- Prototipado rápido de pipelines de razonamiento: al ser un GGUF compatible con llama.cpp y Ollama, se puede integrar en prototipos de agentes o cadenas de razonamiento sin necesidad de infraestructura de GPU dedicada.
- Educación y tutoría automatizada: el modelo puede explicar su razonamiento paso a paso, lo que resulta útil para generar explicaciones didácticas en matemáticas o lógica.
- Investigación en conmutación de idioma de razonamiento: el modelo sirve como banco de pruebas para estudiar cómo afecta el idioma del chain-of-thought a la calidad de la respuesta final en modelos pequeños.
- Generación de contenido conversacional en inglés: gracias a su ajuste SFT conversacional, puede emplearse en chatbots de dominio general con requisitos de hardware mínimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 GB (IQ1_S/IQ2_XXS) y 3,0 GB (Q6_K) aproximadamente, incluyendo overhead de contexto y KV cache; las cuantizaciones Q4_K_M (2,0 GB) son el punto de equilibrio recomendado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque para un modelo de 3B las consumer GPU son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); las cuantizaciones IQ2/IQ3 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; también es posible usar vLLM o TGI con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SwitchXL-Think-SmolLM3-3B-i1-GGUF (este) | 3,07B | no disponible | Apache 2.0 | GGUF (i1) | Razonamiento con conmutación de idioma |
| SmolLM3-3B (base) | 3B | no disponible | Apache 2.0 | safetensors | Modelo base de HuggingFaceTB; sin ajuste de razonamiento específico |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo instruct multilingüe con contexto largo |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Modelo instruct con contexto muy largo y licencia restrictiva |

No se dispone de datos de rendimiento comparativo (benchmarks) para este modelo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al derivar de un modelo base entrenado con datos web, es probable que herede sesgos presentes en dichos datos.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información falsa o inventada, especialmente en tareas de razonamiento complejo o con contexto limitado.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el único idioma declarado explícitamente es el inglés, aunque el tag "multilingual" sugiere capacidades adicionales no verificadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base podría tener condiciones adicionales no reflejadas en esta cuantización.
- Caveats para producción: las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior. La cuantización i1 con imatrix mejora la calidad respecto a cuantizaciones estáticas, pero no elimina la pérdida inherente a la cuantización.
- El modelo es una cuantización de terceros (mradermacher), no una publicación oficial del BSC-LT; para uso crítico se recomienda validar contra el modelo base en safetensors.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/mradermacher/SwitchXL-Think-SmolLM3-3B-i1-GGUF
- Modelo base: https://huggingface.co/BSC-LT/SwitchXL-Think-SmolLM3-3B
- Cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/SwitchXL-Think-SmolLM3-3B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#SwitchXL-Think-SmolLM3-3B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/toroe/ReasonXL-SFT
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelo del autor: https://huggi (enlace truncado en la información disponible)
