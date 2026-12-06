# mradermacher/annie-lite-v0.3.3-sft-qwen3-8b-GGUF

## Resumen

Annie Lite v0.3.3 SFT Qwen3-8B es un modelo de lenguaje conversacional de 8.190.735.360 parámetros (8,19 mil millones) derivado de la familia Qwen3 y ajustado mediante supervisión fina (SFT) por el usuario maidacundo. La versión aquí descrita es una cuantización GGUF publicada por mradermacher, un conocido mantenedor de cuantizaciones de la comunidad, que facilita su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo está pensado para generación de texto conversacional en inglés.

La relevancia de esta ficha radica en que se trata de una variante cuantizada de un modelo base de 8B con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales y despliegue local. La cuantización GGUF en múltiples niveles (desde Q2_K hasta f16) ofrece un abanico de compromisos entre tamaño en disco, consumo de memoria y calidad de salida, lo que lo hace atractivo para entornos con recursos limitados.

No obstante, la información pública disponible sobre el modelo original es escasa: la model card del repositorio cuantizado se limita a describir el proceso de cuantización y no detalla el dataset de entrenamiento, los hiperparámetros del SFT ni los resultados de benchmarks. Esta ficha refleja fielmente esa limitación y marca como "no disponible" todo aquello que no puede confirmarse a partir de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), según tags del repositorio |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es maidacundo/annie-lite-v0.3.3-sft-qwen3-8b, un ajuste SFT de un modelo de la familia Qwen3 de 8B parámetros. Los tags del repositorio indican el uso de Unsloth para el ajuste fino, una librería que optimiza el entrenamiento de modelos grandes reduciendo el consumo de memoria. La arquitectura es un transformer decoder-only propio de la familia Qwen3, aunque no se dispone de detalles específicos sobre el número de capas, dimensiones ocultas, mecanismos de atención ni la longitud de contexto nativa en la información proporcionada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de SFT, ni si se aplicaron técnicas de RLHF o DPO posteriores. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card del repositorio cuantizado se centra exclusivamente en el proceso de cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) y no aporta datos sobre el entrenamiento del modelo original.

## Capacidades

- Generación de texto conversacional en inglés, según la pipeline declarada (conversational) y el idioma indicado.
- Razonamiento y generación de código: capacidades heredadas de la familia Qwen3, aunque no se documentan explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede desplegarse en un equipo de sobremesa con GPU de consumo gracias a las cuantizaciones Q4_K_M (5,1 GB) o Q5_K_M (6,0 GB), ofreciendo respuestas conversacionales sin depender de servicios en la nube.
- Prototipado de chatbots: al ser un modelo de 8B con licencia Apache 2.0, es adecuado para experimentar con pipelines de diálogo multi-turno en entornos de desarrollo antes de escalar a modelos mayores.
- Generación de texto asistida en aplicaciones de escritorio: integrable mediante llama.cpp u Ollama, permite añadir funciones de redacción o resumen en herramientas locales sin conexión.
- Evaluación de cuantizaciones: el repositorio ofrece doce niveles de cuantización, lo que lo convierte en un banco de pruebas útil para medir el impacto de la cuantización en la calidad de salida en tareas conversacionales.
- Fine-tuning posterior: la licencia permisiva y el tamaño manejable permiten reajustar el modelo para dominios específicos en inglés con recursos moderados.
- Educación e investigación: útil para estudiar el comportamiento de modelos SFT de 8B y comparar variantes cuantizadas en experimentos académicos con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del archivo GGUF):
  - Q2_K: ~3,4 GB
  - Q4_K_M: ~5,1 GB
  - Q6_K: ~6,8 GB
  - Q8_0: ~8,8 GB
  - f16: ~16,5 GB
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, las cuantizaciones Q4 y Q5 caben en GPUs de consumo con 8 GB o más de VRAM; Q8_0 requiere 12 GB o más; f16 requiere 24 GB o más.
- Cabe en GPU de consumo: sí, para cuantizaciones Q4_K_M y Q5_K_M en GPUs con 8 GB de VRAM o superior.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, text-generation-inference (tag declarado), transformers con soporte GGUF. No se confirma compatibilidad con vLLM en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| annie-lite-v0.3.3-sft-qwen3-8b (este) | 8,19 B | no disponible | Apache 2.0 | GGUF, safetensors | Hugging Face |
| Qwen3-8B (base de la familia) | ~8 B | no disponible | Apache 2.0 (según familia Qwen3) | safetensors, GGUF | Hugging Face |
| Llama 3.1 8B | 8,03 B | 128 K | Llama 3.1 Community License | safetensors, GGUF | Hugging Face |

La comparativa se limita a datos estructurales; no se dispone de resultados de benchmarks que permitan comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado principalmente en inglés, puede reflejar sesgos culturales y lingüísticos de ese dominio.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta escala; no se han publicado evaluaciones específicas de fidelidad factual.
- Limitaciones de contexto o idioma: el modelo declara únicamente inglés; no se especifica la longitud de contexto, lo que impide garantizar su comportamiento en conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y se indique si se han realizado cambios.
- Caveats para producción: la información sobre el modelo original es muy escasa (sin benchmarks, sin dataset documentado, sin contexto declarado), lo que dificulta evaluar su idoneidad para entornos productivos. Se recomienda validar el comportamiento con datos propios antes de desplegarlo. Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad.

## Enlaces

- Repositorio Hugging Face (cuantización GGUF): https://huggingface.co/mradermacher/annie-lite-v0.3.3-sft-qwen3-8b-GGUF
- Modelo base: https://huggingface.co/maidacundo/annie-lite-v0.3.3-sft-qwen3-8b
- Página de descarga del cuantizador: https://hf.tst.eu/model#annie-lite-v0.3.3-sft-qwen3-8b-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Discusión sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher (nethype GmbH): https://www.nethype.de/
