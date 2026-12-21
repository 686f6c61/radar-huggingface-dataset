# merterbak/Mert-Bilge-9B-Instruct-TR-GGUF

## Resumen

Mert-Bilge-9B-Instruct-TR-GGUF es la versión cuantizada en formato GGUF del modelo Kıvılcım-Bilge-9B-Instruct-TR, un modelo de lenguaje de 9.031.693.312 parámetros (~9B) especializado en turco y ajustado para instrucciones y conversación. Lo publica el usuario merterbak como trabajo comunitario independiente, derivado del modelo base Bilge-9B-Base desarrollado por TÜBİTAK BİLGEM, y no está afiliado oficialmente a TÜBİTAK ni a BİLGEM.

El modelo resuelve el problema de disponer de un LLM competente en turco ejecutable en local: al estar distribuido en GGUF con cuantizaciones desde Q4_K_M (5,5 GB) hasta BF16 (18,1 GB), puede desplegarse en llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF, incluyendo GPUs de consumo. Su relevancia actual radica en que cubre un nicho lingüístico (turco) poco representado en los modelos abiertos mainstream, con licencia comunitaria específica (bilge-community-1.0) y 9.763 descargas registradas en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Bilge-9B-Base; no se detalla en la información disponible) |
| Parámetros totales | 9.031.693.312 (~9B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server de la model card; no se especifica el máximo oficial) |
| Tipos de cuantización | Q4_K_M (5,5 GB), Q5_K_M (6,4 GB), Q6_K (7,4 GB), Q8_0 (9,6 GB), BF16 (18,1 GB) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | GGUF (pre-tokenizer `llama-bpe`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Bilge-9B-Base (transformer, MoE u otra), ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas como RLHF o DPO. La model card remite a la página del modelo base Kıvılcım-Bilge-9B-Instruct-TR para obtener información sobre datos y método de entrenamiento.

Lo que sí se documenta es el proceso de conversión: el modelo Instruct-TR original se ha convertido a GGUF mediante llama.cpp, publicándose con el pre-tokenizer `llama-bpe` para garantizar compatibilidad con las versiones actuales de LM Studio, Ollama y llama.cpp. Se recomienda usar `temperature=0.6`, `top_p=0.9` y `repeat_penalty=1.0`; en LM Studio conviene desactivar el Repeat Penalty o fijarlo en 1.0, ya que el valor por defecto de 1.1 degrada notablemente la calidad de las respuestas.

## Capacidades

- Generación de texto en turco con ajuste de instrucciones (instruct/chat).
- Conversación multi-turno orientada a chat.
- Ejecución local en CPU y GPU mediante llama.cpp, Ollama, LM Studio y otros runtimes GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente conversacional en turco ejecutado en local: el modelo puede gestionar diálogos multi-turno en turco con una ventana de hasta 8192 tokens, adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Atención al cliente en turco: integrado vía Ollama o llama-server, puede atender consultas en turco en un servidor propio con la cuantización Q4_K_M (5,5 GB), que cabe en GPUs de consumo.
- Generación de contenido en turco: redacción de textos, resúmenes y respuestas en turco para blogs, documentación o comunicaciones internas, usando Q5_K_M o Q6_K para mayor fidelidad.
- Prototipado de aplicaciones de IA en turco: desarrolladores que necesitan un modelo instruct en turco pueden desplegarlo con `ollama run hf.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF:Q4_K_M` sin infraestructura dedicada.
- Investigación lingüística sobre turco: evaluación de modelos abiertos en turco con cuantizaciones reproducibles (Q4_K_M a BF16) para comparar el impacto de la cuantización en la calidad.
- Despliegue en estaciones de trabajo sin GPU: la versión Q4_K_M (5,5 GB) puede ejecutarse en CPU con llama.cpp, útil para entornos educativos o de desarrollo con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,5 GB para Q4_K_M, ~6,4 GB para Q5_K_M, ~7,4 GB para Q6_K, ~9,6 GB para Q8_0 y ~18,1 GB para BF16 (tamaños de archivo; la VRAM real añade overhead de contexto KV).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, Q4_K_M cabe en GPUs de consumo con 8 GB o más (p. ej. RTX 3060 Ti/4060 Ti 8 GB, RTX 4070), Q8_0 requiere ~12 GB o más (RTX 4070 Ti, RTX 4080) y BF16 ~24 GB (RTX 4090, A10, A100).
- Cabe en GPU de consumo: sí, en las cuantizaciones Q4_K_M a Q8_0 según la VRAM disponible.
- Opciones de despliegue: llama.cpp (`llama-server -hf merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF:Q4_K_M --jinja -c 8192`), Ollama (`ollama run hf.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF:Q4_K_M`), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el modelo base es Bilge-9B-Base de TÜBİTAK BİLGEM (vía Kıvılcım-Bilge-9B-Instruct-TR), pero no se han encontrado en la información disponible otros modelos turcos de ~9B con los que comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado principalmente en turco, puede presentar sesgos culturales y lingüísticos propios de los datos de entrenamiento.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo LLM de 9B, puede generar contenido incorrecto con aparente seguridad.
- Limitaciones de contexto e idioma: solo se declara soporte de turco (`tr`); el rendimiento en otros idiomas no está garantizado. El contexto de ejemplo es de 8192 tokens, sin que se documente un máximo oficial.
- Restricciones de licencia: la licencia bilge-community-1.0 (Bilge Community License) es de tipo "other"; deben revisarse los archivos LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial.
- Caveat de producción: en LM Studio hay que desactivar el Repeat Penalty o fijarlo en 1.0, porque el valor por defecto de 1.1 degrada la calidad de las respuestas.
- El modelo es un trabajo comunitario independiente y no está afiliado a TÜBİTAK ni a TÜBİTAK BİLGEM; no debe presentarse como producto oficial.
- El repo ocupa 282,4 GB en total (incluye todas las cuantizaciones), por lo que conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR-GGUF
- Modelo base (Instruct-TR): https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Licencia Bilge Community: https://bilge.gov.tr/license
- llama.cpp: https://github.com/ggml-org/llama.cpp
