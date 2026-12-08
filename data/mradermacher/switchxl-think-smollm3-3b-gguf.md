# mradermacher/SwitchXL-Think-SmolLM3-3B-GGUF

## Resumen

SwitchXL-Think-SmolLM3-3B-GGUF es la distribucion en formato GGUF del modelo BSC-LT/SwitchXL-Think-SmolLM3-3B, un modelo de lenguaje de 3.075.098.624 parametros (aproximadamente 3B) desarrollado por el Barcelona Supercomputing Center (BSC-LT) y cuantizado por mradermacher. El modelo esta disenado para razonamiento con cadena de pensamiento (chain-of-thought) y una capacidad destacable: el cambio configurable del idioma de razonamiento (switchable-reasoning-language), una innovacion que permite alternar el idioma en el que el modelo genera sus pasos intermedios de razonamiento.

El modelo parte de la familia SmolLM3 de Hugging Face y ha sido sometido a un ajuste supervisado (SFT) sobre el dataset toroe/ReasonXL-SFT, orientado a mejorar las capacidades de razonamiento. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos. Esta cuantizacion GGUF esta pensada para despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles, con opciones que van desde 1,4 GB (Q2_K) hasta 6,3 GB (f16).

La relevancia de esta ficha radica en que ofrece un modelo de razonamiento de 3B parametros con contexto de conversacion y soporte multilingue declarado, empaquetado en cuantizaciones listas para usar en entornos con recursos limitados. No obstante, la informacion publicada sobre arquitectura detallada, contexto maximo y benchmarks es escasa, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3); detalles especificos no disponibles |
| Parametros totales | 3.075.098.624 (aproximadamente 3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estaticas); disponibles tambien cuantizaciones con imatrix en el repo i1-GGUF |
| Idiomas soportados | en (segun la model card); el tag "multilingual" sugiere capacidades adicionales no especificadas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es BSC-LT/SwitchXL-Think-SmolLM3-3B, construido sobre la arquitectura SmolLM3 de Hugging Face, un transformer de aproximadamente 3B parametros. Sobre esta base se aplico un ajuste supervisado (SFT) utilizando el dataset toroe/ReasonXL-SFT, orientado a reforzar el razonamiento con cadena de pensamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales.

La innovacion tecnica mas destacada es la capacidad de "switchable-reasoning-language": el modelo puede alternar el idioma en el que genera sus pasos de razonamiento, lo que resulta util para controlar coste, latencia o calidad segun el idioma. Esta cuantizacion GGUF ha sido generada por mradermacher con cuantizacion de tensores de salida (output_tensor_quantised) y version de cuantizacion 2, e incluye tanto cuantizaciones estaticas como una variante con imatrix (i1-GGUF) para mejor calidad por tamano. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno (tag "conversational").
- Razonamiento con cadena de pensamiento (chain-of-thought) mediante etiquetas think.
- Cambio configurable del idioma de razonamiento (switchable-reasoning-language).
- Capacidades multilingues declaradas mediante el tag "multilingual", aunque el idioma principal documentado es el ingles.
- Ajuste supervisado (SFT) orientado a tareas de razonamiento.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Razonamiento asistido en local: desplegar el modelo en una estacion de trabajo con llama.cpp para resolver problemas de logica o matematicas paso a paso, aprovechando la cadena de pensamiento y el bajo requisito de VRAM en cuantizacion Q4_K_M (2,0 GB).
- Prototipado rapido de asistentes conversacionales: usar la cuantizacion Q4_K_S (1,9 GB) para iterar sobre prompts y flujos multi-turno en un portatil con GPU de consumo, gracias a que el modelo cabe holgadamente en 8 GB de VRAM.
- Investigacion sobre razonamiento multilingue: emplear la capacidad de cambio de idioma de razonamiento para estudiar como afecta el idioma de los pasos intermedios a la calidad de la respuesta final en ingles y otros idiomas.
- Educacion y tutoria automatizada: generar explicaciones paso a paso de problemas, con la ventaja de que el modelo puede razonar en un idioma distinto al de la respuesta para ajustar el nivel de detalle.
- Despliegue en entornos con recursos limitados: integrar la cuantizacion Q2_K (1,4 GB) en dispositivos edge o contenedores pequenos donde no es viable un modelo mayor, aceptando la perdida de calidad asociada.
- Evaluacion comparativa de cuantizaciones: usar las multiples variantes (Q2_K a f16) para medir el impacto de la cuantizacion en tareas de razonamiento, aprovechando que el repo incluye tanto cuantizaciones estaticas como imatrix.
- Generacion de contenido tecnico en ingles: redactar borradores y explicaciones con razonamiento previo, adecuado para documentacion o notas tecnicas donde se valora la trazabilidad del razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 1,4 GB; Q3_K_S 1,5 GB; Q3_K_M 1,7 GB; Q3_K_L 1,8 GB; IQ4_XS 1,8 GB; Q4_K_S 1,9 GB; Q4_K_M 2,0 GB; Q5_K_S y Q5_K_M 2,3 GB; Q6_K 2,6 GB; Q8_0 3,4 GB; f16 6,3 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM en cuantizaciones Q4 o superiores; incluso GPUs integradas o CPU pueden ejecutar las variantes mas pequenas.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 o superiores para las cuantizaciones de mayor calidad; no se requiere hardware de datacenter.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SwitchXL-Think-SmolLM3-3B (este) | 3,07B | no disponible | Apache 2.0 | GGUF / safetensors | Razonamiento con cambio de idioma |
| SmolLM3 base (Hugging Face) | aproximadamente 3B | no disponible | Apache 2.0 | safetensors / GGUF | Modelo base sin el SFT de razonamiento |
| Qwen2.5-3B | 3,09B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors / GGUF | Alternativa generalista de tamano similar |

La comparacion con Qwen2.5-3B se ofrece como referencia de categoria; no se dispone de datos de rendimiento comparativo para este modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de SmolLM3 y entrenarse con un dataset de razonamiento, puede heredar sesgos del corpus base.
- Riesgo de alucinacion: presente como en cualquier modelo de 3B; la cadena de pensamiento no garantiza correccion factual.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el unico idioma declarado es el ingles, aunque el tag "multilingual" sugiere capacidades no verificadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset toroe/ReasonXL-SFT.
- Caveats para produccion: las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan el rendimiento en razonamiento; se recomienda Q4_K_M o superior. No hay benchmarks publicados que respalden el rendimiento en tareas concretas.
- El tag "reasoning" y las etiquetas think implican que el modelo puede generar pasos intermedios; en produccion debe gestionarse la longitud de salida y el coste asociado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SwitchXL-Think-SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/BSC-LT/SwitchXL-Think-SmolLM3-3B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/SwitchXL-Think-SmolLM3-3B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#SwitchXL-Think-SmolLM3-3B-GGUF
- Dataset de SFT: https://huggingface.co/datasets/toroe/ReasonXL-SFT
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
