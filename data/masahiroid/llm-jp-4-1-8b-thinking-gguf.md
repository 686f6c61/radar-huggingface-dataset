# masahiroid/llm-jp-4.1-8b-thinking-gguf

## Resumen

llm-jp-4.1-8b-thinking-gguf es una conversión comunitaria a formato GGUF del modelo llm-jp/llm-jp-4.1-8b-thinking, un LLM de razonamiento en japonés de 8.590 millones de parámetros desarrollado por el proyecto llm-jp. La conversión la mantiene el usuario masahiroid y está pensada para su uso con llama.cpp, lo que permite ejecutar el modelo en hardware de consumo mediante cuantizaciones de 4 y 3 bits. El modelo base es un transformer denso orientado a generación de texto con modo de razonamiento (thinking), con soporte de japonés e inglés.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de cuantización ligera (IQ4_XS e IQ3_M calibradas con imatrix sobre texto japonés) que reduce el peso del modelo hasta 4,13 GB; por otro, expone un problema conocido y grave de tokenización en los ficheros publicados. Según la propia model card, la tokenización no coincide con la del modelo original (0 de 200 secuencias de prueba coinciden), lo que degrada la perplejidad de 5,13 a 23,0 en el cuantizado IQ3_M. Los ficheros corregidos dependen de un PR de llama.cpp aún no fusionado.

Por tanto, esta conversión es útil como referencia técnica y para experimentación, pero el propio autor recomienda usar el repositorio oficial de llm-jp para producción. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque las limitaciones técnicas descritas condicionan su viabilidad en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base llm-jp-4.1-8b-thinking); no se detalla en la informacion disponible |
| Parametros totales | 8.590.200.832 (8,59 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (sin calibrar), IQ4_XS (imatrix japonesa), IQ3_M (imatrix japonesa) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es llm-jp-4.1-8b-thinking, un LLM de razonamiento del proyecto llm-jp con 8,59 mil millones de parámetros. La model card de esta conversión no detalla la arquitectura interna (número de capas, dimensión oculta, tipo de atención) ni los datos de entrenamiento del modelo original, por lo que esos datos deben consultarse en el repositorio oficial de llm-jp. Se trata de un modelo denso, no MoE, con un tokenizador Unigram nativo de Hugging Face (tokenizer.json sin binario sentencepiece).

El trabajo técnico de esta conversión se centra en el proceso de cuantización: el script estándar de conversión de llama.cpp no soporta el tokenizador Unigram del modelo original, por lo que el autor aplicó un parche que lee los pares (pieza, score) directamente del campo model.vocab de tokenizer.json. Las cuantizaciones IQ4_XS e IQ3_M se calibraron con llama-imatrix sobre texto japonés de Aozora Bunko (416 fragmentos de 512 tokens, unos 213k tokens). La perplejidad se midió con llama-perplexity sobre texto literario japonés antiguo no solapado con el conjunto de calibración.

## Capacidades

- Generación de texto en japonés e inglés.
- Razonamiento con modo thinking: el modelo produce bloques de razonamiento con etiquetas de canal propias del formato harmony de llm-jp.
- Conversación multi-turno mediante plantilla de chat (jinja), aunque llama.cpp estándar no procesa correctamente la salida de chat de este modelo y requiere el fork oficial llm-jp/llama.cpp.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.
- Capacidades multilingües limitadas a japonés e inglés según los metadatos del repositorio.

## Casos de uso

- Experimentación con razonamiento en japonés en hardware de consumo: con el fichero IQ3_M (4,13 GB) el modelo cabe en máquinas de 8 GB de RAM, lo que permite probar generación con razonamiento en portátiles sin GPU dedicada mediante llama.cpp.
- Investigación sobre cuantización y tokenizadores: el repositorio documenta un caso real de incompatibilidad entre tokenizadores Unigram y el formato BPE de llama.cpp, útil para quienes convierten modelos con tokenizers no estándar.
- Generación de texto literario o histórico en japonés: la calibración imatrix se hizo sobre Aozora Bunko, por lo que el modelo cuantizado está ajustado a ese dominio, aunque la perplejidad alta en ese mismo tipo de texto indica que la calidad es limitada.
- Pruebas de integración con llama.cpp y ecosistema GGUF: sirve para validar pipelines de inferencia local antes de migrar al GGUF oficial de llm-jp.
- Evaluación comparativa de cuantizaciones: los tres ficheros publicados (Q4_K_M, IQ4_XS, IQ3_M) con sus perplejidades permiten estudiar el compromiso entre tamaño y calidad en un modelo de 8B.
- Docencia y divulgación: como ejemplo de conversión comunitaria con auditoría de seguridad (model-audit-lite) y linaje ML-BOM, útil para explicar buenas prácticas de publicación de modelos.
- No recomendado para atención al cliente, generación de código en producción ni agentes autónomos: el problema de tokenización documentado y la falta de datos sobre tool calling impiden garantizar calidad en esos escenarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye medidas de perplejidad de los ficheros GGUF sobre texto japonés de Aozora Bunko:

| Fichero | Cuantizacion | imatrix | Tamano | Perplejidad |
|---|---|---|---|---|
| llm-jp-4.1-8b-thinking-Q4_K_M.gguf | Q4_K_M | ninguna (baseline) | 5,30 GB | 41,23 ± 0,81 |
| llm-jp-4.1-8b-thinking-IQ4_XS-imat.gguf | IQ4_XS | japonesa | 4,82 GB | 42,29 ± 0,84 |
| llm-jp-4.1-8b-thinking-IQ3_M-imat.gguf | IQ3_M | japonesa | 4,13 GB | 44,38 ± 0,88 |

El autor advierte que estos valores absolutos son altos por el tipo de texto (japonés literario antiguo) y solo sirven para comparar los ficheros entre sí. Además, el problema de tokenización hace que la perplejidad real del IQ3_M con el vocabulario corregido sea de 5,13 frente a 23,0 con los ficheros actuales, según el aviso de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB para Q4_K_M (5,30 GB de pesos más overhead de contexto), 5-5,5 GB para IQ4_XS y 4,5-5 GB para IQ3_M.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070) para Q4_K_M; para IQ3_M basta con 6 GB.
- Cabe en GPU de consumo: sí, en todas las RTX de 8 GB o más y en algunas de 6 GB con IQ3_M. También puede ejecutarse en CPU con 8 GB de RAM usando IQ3_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y otros frontends compatibles con GGUF. Para chat con plantilla jinja se requiere el fork llm-jp/llama.cpp (rama llmjp-harmony-handler); llama.cpp estándar funciona mejor con --no-jinja para completado de prompt.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| masahiroid/llm-jp-4.1-8b-thinking-gguf | 8,59B | no disponible | GGUF (Q4_K_M, IQ4_XS, IQ3_M) | Apache 2.0 | Conversion comunitaria con problema de tokenizacion documentado |
| llm-jp/llm-jp-4.1-8b-thinking-gguf (oficial) | 8,59B | no disponible | GGUF (BF16, Q4_K_M con imatrix) | Apache 2.0 | Release oficial del proyecto llm-jp; recomendado para produccion |
| masahiroid/llm-jp-4.1-8b-thinking-4bit-mlx | 8,59B | no disponible | MLX 4bit | Apache 2.0 | Conversion para Apple Silicon, tambien sin calibrar |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con modelos de otros proyectos (por ejemplo, Llama o Qwen de tamano similar) en la información proporcionada.

## Limitaciones y advertencias

- Problema de tokenización conocido y sin resolver en los ficheros publicados: 0 de 200 secuencias de prueba coinciden con el tokenizador original; la perplejidad del IQ3_M pasa de 5,13 a 23,0. Los ficheros corregidos esperan la fusión del PR ggml-org/llama.cpp#28864.
- Calidad degradada en comparación con el modelo original: no debe usarse en producción hasta que se publiquen los ficheros corregidos.
- El propio autor recomienda el repositorio oficial llm-jp/llm-jp-4.1-8b-thinking-gguf para uso en producción.
- llama.cpp estándar no procesa correctamente la plantilla de chat de este modelo; se necesita el fork oficial llm-jp/llama.cpp para conversación con jinja.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a modelos de 8B con razonamiento.
- Sesgos conocidos: no documentados en la información proporcionada.
- Cobertura lingüística limitada a japonés e inglés; no se garantiza calidad en castellano ni en otros idiomas.
- La perplejidad medida sobre texto literario japonés antiguo no es representativa de todos los dominios; los valores absolutos no deben compararse con los de otros modelos.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones técnicas descritas hacen desaconsejable su uso comercial en el estado actual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masahiroid/llm-jp-4.1-8b-thinking-gguf
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- GGUF oficial de llm-jp: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-gguf
- Fork oficial de llama.cpp: https://github.com/llm-jp/llama.cpp/tree/llmjp-harmony-handler
- PR pendiente de fusión: https://github.com/ggml-org/llama.cpp/pull/28864
- Issue sobre tokenización: https://github.com/ggml-org/llama.cpp/issues/33708
- Conversión MLX 4bit del mismo autor: https://huggingface.co/masahiroid/llm-jp-4.1-8b-thinking-4bit-mlx
- Herramienta de conversión: https://github.com/masahiroid/mlx-coreml-conversion-toolkit
- Auditoría de seguridad: https://github.com/masahiroid/model-audit-lite
- llama.cpp: https://github.com/ggml-org/llama.cpp
