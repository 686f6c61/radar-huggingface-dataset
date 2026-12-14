# mradermacher/chef-flavor-qwen2.5-3b-GGUF

## Resumen

`mradermacher/chef-flavor-qwen2.5-3b-GGUF` es una coleccion de cuantizaciones GGUF del modelo `melvincarassco/chef-flavor-qwen2.5-3b`, un fine-tune de Qwen2.5-3B especializado en cocina y maridaje de sabores (flavor pairing). El modelo base fue ajustado mediante QLoRA con Unsloth sobre el dataset `melvincarassco/cookbook-flavor-dataset`, y esta ficha cubre la version cuantizada publicada por mradermacher para su uso en entornos con llama.cpp y derivados.

El interes practico de esta publicacion es que ofrece el modelo en 12 formatos GGUF distintos, desde Q2_K (1,4 GB) hasta f16 (6,3 GB), lo que permite ejecutarlo en hardware muy modesto, incluidos portatiles sin GPU dedicada o GPUs de gama media. La licencia Apache 2.0 facilita su uso comercial y su integracion en aplicaciones de recetas, recomendacion de ingredientes o asistentes culinarios.

El modelo esta orientado exclusivamente al ingles (`language: en`) y no dispone de resultados de benchmarks publicados ni de una model card detallada sobre datos de entrenamiento o arquitectura interna mas alla de su base Qwen2.5-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-3B) |
| Parametros totales | 3B (heredados de Qwen2.5-3B; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Qwen2.5-3B base soporta hasta 32K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (12 variantes); el modelo base original esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen2.5-3B, un transformer decoder-only de 3.000 millones de parametros. El ajuste se realizo con QLoRA mediante Unsloth sobre el dataset `melvincarassco/cookbook-flavor-dataset`, orientado a tareas culinarias y de combinacion de sabores. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO.

La publicacion de mradermacher es una conversion estatica a GGUF (convert_type: hf, output_tensor_quantised: 1) del modelo base. No se han generado cuantizaciones ponderadas/imatrix; el autor indica que podrian solicitarse mediante una discusion en la comunidad. Las cuantizaciones IQ4_XS y Q4_K_M se marcan como recomendadas por equilibrio entre tamano y calidad.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en tematica culinaria.
- Sugerencia de combinaciones de sabores e ingredientes (flavor pairing).
- Redaccion de recetas y explicaciones culinarias basicas.
- Conversaciones multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun la metadata.

## Casos de uso

- Asistente culinario conversacional: el modelo puede mantener dialogos multi-turno en ingles para sugerir recetas a partir de ingredientes disponibles, aprovechando su ajuste especifico sobre un dataset de cocina.
- Recomendador de maridajes: dada una lista de ingredientes o un plato, el modelo propone combinaciones de sabores y acompanamientos, que es la tarea principal para la que fue ajustado.
- Generacion de fichas de receta: integrado en una aplicacion web o movil, puede producir descripciones, pasos e ideas de variaciones a partir de una consulta breve.
- Chatbot de cocina para comercio electronico: asistente en una tienda de alimentacion que responde preguntas sobre usos de productos y sugiere recetas con ellos.
- Prototipado rapido en local: gracias a las cuantizaciones Q4_K_M (2,0 GB) o Q2_K (1,4 GB), puede ejecutarse en portatiles para experimentar con asistentes culinarios sin infraestructura cloud.
- Filtrado y enriquecimiento de catalogos: generacion automatica de descripciones y sugerencias de maridaje para bases de datos de recetas o productos gastronomicos.
- Educacion y contenido: apoyo a la redaccion de material divulgativo sobre tecnicas culinarias y combinaciones de sabores en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache):
  - Q2_K: ~1,4 GB
  - Q4_K_M: ~2,0 GB
  - Q6_K: ~2,6 GB
  - Q8_0: ~3,4 GB
  - f16: ~6,3 GB
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes. El modelo es pequeno y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1660, RTX 20/30/40, incluso iGPU con suficiente memoria compartida para Q2/Q3).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). El modelo base en transformers puede servirse con vLLM o TGI, pero esta publicacion concreta es GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de 3B cuantizado, se espera inferencia en tiempo real en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| chef-flavor-qwen2.5-3b-GGUF (este) | 3B | no disponible | Cocina / flavor pairing, ingles | Apache 2.0 | GGUF |
| Qwen2.5-3B-Instruct (base) | 3B | hasta 32K (segun documentacion de Qwen) | Generalista, multilingue | Apache 2.0 | safetensors / GGUF |
| Llama 3.2 3B Instruct | 3B | 128K (segun documentacion de Meta) | Generalista, multilingue | Llama 3.2 Community License | safetensors / GGUF |

El modelo se diferencia de los generalistas por su especializacion culinaria, pero carece de benchmarks publicados que permitan comparar su calidad frente a Qwen2.5-3B-Instruct o Llama 3.2 3B en tareas de cocina. La ventaja practica es su licencia Apache 2.0 y la disponibilidad de cuantizaciones GGUF listas para usar.

## Limitaciones y advertencias

- Entrenado y documentado solo en ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No hay benchmarks publicados que validen la calidad del fine-tune frente al modelo base.
- Al ser un fine-tune pequeno (3B) sobre un dataset especifico, es probable que el rendimiento en tareas generales (codigo, matematicas, razonamiento) sea inferior al de Qwen2.5-3B-Instruct original.
- Riesgo de alucinacion en recomendaciones culinarias: puede inventar combinaciones de sabores o proporciones no contrastadas; conviene validar en contextos de seguridad alimentaria o alergenos.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para flujos automatizados que requieran llamadas a funciones.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- El tamano del repositorio (27,9 GB) incluye todas las variantes GGUF; descargar solo el archivo necesario.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/chef-flavor-qwen2.5-3b-GGUF
- Modelo base: https://huggingface.co/melvincarassco/chef-flavor-qwen2.5-3b
- Dataset de entrenamiento: https://huggingface.co/datasets/melvincarassco/cookbook-flavor-dataset
- Pagina de descargas del autor: https://hf.tst.eu/model#chef-flavor-qwen2.5-3b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
