# mradermacher/LFM3-1.7B-Uncensored-BF16-GGUF

## Resumen

LFM3-1.7B-Uncensored-BF16-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo GCSA-AiLab/LFM3-1.7B-Uncensored-BF16. El modelo base pertenece a la familia LFM3 (Liquid Foundation Models 3) y ha sido modificado mediante la tecnica de abliteration (etiqueta "abliterix"), que elimina las direcciones de rechazo del espacio de activaciones para reducir las negativas del modelo a responder. Se distribuye con 1.728.801.600 parametros en pesos completos y esta orientado al despliegue en el borde (edge deployment).

El repositorio ofrece 12 variantes estaticas de cuantizacion que van desde Q2_K (0,9 GB) hasta f16 (3,6 GB), lo que permite ejecutar el modelo en hardware muy limitado, desde mini-PC hasta GPUs de consumo. El modelo declara soporte para chino e ingles, y se publica bajo la licencia lfm-open-license-v1.0, que no es una licencia open source estandar y requiere revision para uso comercial.

Su relevancia actual radica en que combina un tamano reducido (1,7B parametros) con despliegue local via llama.cpp u Ollama, lo que lo hace adecuado para prototipado rapido de asistentes conversacionales sin censura en entornos controlados, aunque con las cautelas propias de un modelo abliterado y de un cuantizador de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3, transformer; detalles de la arquitectura base no incluidos en la informacion) |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (BF16 de origen) |
| Idiomas soportados | zh, en |
| Licencia | lfm-open-license-v1.0 (categoria "other") |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en BF16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. La ficha del repositorio indica que se trata de un modelo de la familia LFM3 (Liquid Foundation Models 3) con 1,7B parametros, etiquetado como "conversational" y con soporte de transformers. La modificacion "Uncensored" se asocia a la etiqueta "abliterix", lo que sugiere que se aplico abliteration sobre el modelo original para reducir los comportamientos de rechazo.

Tampoco se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El repositorio es exclusivamente un trabajo de cuantizacion: mradermacher convierte el checkpoint BF16 de GCSA-AiLab a GGUF con cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se aportan innovaciones tecnicas adicionales mas alla de las propias del formato GGUF y de la tecnica de abliteration aplicada por el autor del modelo base.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento y respuesta a instrucciones en formato de chat (pipeline "conversational").
- Ejecucion local en dispositivos de borde gracias a las cuantizaciones de bajo bit-width (desde 0,9 GB en Q2_K).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y con el ecosistema transformers/llama.cpp.
- Comportamiento menos restrictivo que el modelo original debido a la abliteration (respuestas menos censuradas).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta soporte multilingue mas alla de chino e ingles.

## Casos de uso

- Prototipado de asistentes conversacionales locales: el modelo puede ejecutarse en un portatil o mini-PC con llama.cpp usando la cuantizacion Q4_K_M (1,2 GB), lo que permite iterar sobre prompts y flujos de chat sin depender de APIs externas.
- Despliegue en dispositivos de borde con recursos limitados: las variantes Q2_K y Q3_K permiten inferencia en hardware con poca RAM o VRAM, adecuado para aplicaciones embebidas o entornos sin GPU dedicada.
- Investigacion sobre abliteration y seguridad de modelos: comparar las respuestas del modelo abliterado frente al original permite estudiar el efecto de la eliminacion de direcciones de rechazo en modelos pequenos.
- Generacion de texto en chino e ingles para tareas de redaccion o resumen en entornos privados donde no se quiere enviar datos a servicios en la nube.
- Evaluacion de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir el compromiso entre tamano, calidad y velocidad en un mismo modelo, util para calibrar pipelines de despliegue.
- Fines educativos y de aprendizaje: sirve para demostrar el flujo completo de cuantizacion GGUF y despliegue local con llama.cpp u Ollama en un modelo de 1,7B.
- Base para fine-tuning ligero en dominios concretos: al ser un modelo pequeno en formato transformers, puede adaptarse con LoRA en GPUs de consumo, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q2_K ~0,9 GB; Q3_K_S ~1,0 GB; Q4_K_M ~1,2 GB; Q5_K_M ~1,4 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,6 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU de consumo con al menos 2-4 GB de VRAM puede ejecutar las cuantizaciones Q4-Q8; para f16 se recomienda al menos 4-6 GB. En servidor, A100/H100 no son necesarias para este tamano, pero pueden usarse para lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base BF16 puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-BF16-GGUF (este) | 1,7B | no disponible | lfm-open-license-v1.0 | GGUF (12 cuants) | Abliterado, zh/en, edge deployment |
| GCSA-AiLab/LFM3-1.7B-Uncensored-BF16 | 1,7B | no disponible | lfm-open-license-v1.0 | BF16 (transformers) | Modelo base sin cuantizar |
| mradermacher/LFM3-1.7B-Uncensored-BF16-i1-GGUF | 1,7B | no disponible | lfm-open-license-v1.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas/imatrix |
| Otros modelos de 1,7B (p. ej. Qwen2.5-1.5B, SmolLM2-1.7B) | ~1,5-1,7B | no disponible en esta ficha | variable | GGUF/safetensors | Alternativas generalistas; no comparadas con datos en la informacion disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de direcciones de rechazo puede aumentar la probabilidad de generar contenido inapropiado, inseguro o sesgado; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: como modelo de 1,7B, la fidelidad factual es limitada; conviene validar salidas en tareas criticas.
- Idiomas: solo se declaran chino e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar tareas de contexto largo.
- Licencia: lfm-open-license-v1.0 no es una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- Cuantizaciones de baja calidad: Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Repositorio de terceros: las cuantizaciones las genera mradermacher, no el autor original del modelo; la trazabilidad del proceso de cuantizacion depende de la documentacion del cuantizador.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-1.7B-Uncensored-BF16-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16
- Variante con cuantizaciones imatrix: https://huggingface.co/mradermacher/LFM3-1.7B-Uncensored-BF16-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#LFM3-1.7B-Uncensored-BF16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
