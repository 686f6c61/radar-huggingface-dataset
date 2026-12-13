# 1234bulibuli/Qwen2.5-1.5B-Instruct-GGUF

## Resumen

Qwen2.5-1.5B-Instruct-GGUF es una cuantización en formato GGUF del modelo Qwen2.5-1.5B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Esta versión concreta ha sido generada por el usuario 1234bulibuli reutilizando el trabajo de cuantización de bartowski, empleando llama.cpp (release b3772) con el método imatrix para producir múltiples variantes de precisión. El modelo base es un transformer decoder-only de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) ajustado para instrucciones y conversación.

El propósito de esta publicación es ofrecer una versión ligera y ejecutable en hardware de consumo mediante el formato GGUF, lo que permite desplegar el modelo en CPU, GPUs modestas y dispositivos con poca memoria mediante llama.cpp, LM Studio u otros runners compatibles. Al tratarse de una cuantización, no introduce cambios arquitectónicos respecto al original: mantiene el tokenizador, el formato de prompt ChatML y las capacidades del Qwen2.5-1.5B-Instruct.

Su relevancia radica en la posibilidad de ejecutar un modelo de chat de 1,5B parámetros en entornos con recursos limitados (desde aproximadamente 0,78 GB en IQ3_M hasta 3,09 GB en f16), lo que lo hace útil para prototipado, inferencia en el borde y aplicaciones donde el coste por token o la privacidad local son críticos. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens segun la documentacion oficial de Qwen) |
| Tipos de cuantizacion | f16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, Q4_0, Q3_K_XL, Q4_0_8_8, Q4_0_4_8, Q4_0_4_4, IQ4_XS, Q3_K_L, IQ3_M |
| Idiomas soportados | en (segun la model card; el modelo base declara soporte multilingue, pero esta ficha se limita a lo indicado) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen2.5, con 1.543.714.304 parámetros y ajuste por instrucciones (Instruct). Esta publicación no aporta información sobre el proceso de entrenamiento del modelo base: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF, DPO u otras técnicas de alineación. Tampoco se describen innovaciones arquitectónicas específicas más allá de las propias de la familia Qwen2.5.

La contribución técnica de esta publicación es exclusivamente la cuantización. Se ha utilizado llama.cpp release b3772 con la opción imatrix, empleando un dataset de calibración publicado por bartowski. Algunas variantes (Q3_K_XL, Q4_K_L, Q5_K_L, Q6_K_L) cuantizan los pesos de embedding y de salida a Q8_0 en lugar del valor por defecto, lo que según el autor puede mejorar la calidad. También se incluyen variantes optimizadas para ARM (Q4_0_8_8, Q4_0_4_8, Q4_0_4_4) que requieren soporte de instrucciones SVE o i8mm.

## Capacidades

- Generación de texto conversacional y ajuste por instrucciones (chat).
- Razonamiento básico y respuesta a preguntas en inglés.
- Generación de código y tareas de programación sencillas, heredadas del modelo base.
- Capacidades matemáticas básicas, limitadas por el tamaño de 1,5B parámetros.
- Soporte de conversaciones multi-turno mediante el formato de prompt ChatML.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Prototipado rápido de chatbots: el modelo puede gestionar conversaciones multi-turno en inglés con el formato ChatML, y su reducido tamaño permite iterar en local sin coste de API.
- Inferencia en el borde y dispositivos con poca memoria: las variantes IQ3_M (0,78 GB) y Q4_K_M (0,99 GB) permiten ejecutar el modelo en Raspberry Pi, mini-PC o portátiles sin GPU dedicada mediante llama.cpp.
- Asistentes locales con privacidad de datos: al ejecutarse íntegramente en la máquina del usuario, es adecuado para procesar texto sensible sin enviarlo a servicios externos.
- Generación de texto auxiliar en pipelines: puede emplearse para resumir, reformular o clasificar texto en inglés dentro de flujos automatizados donde no se requiere un modelo grande.
- Educación y experimentación: sirve como modelo de referencia para estudiar cuantizaciones GGUF, comparar calidades entre variantes (Q4_K_M frente a Q6_K) y medir el impacto en latencia y memoria.
- Pruebas de integración con LM Studio o llama.cpp: útil para validar infraestructura de despliegue local antes de migrar a modelos mayores de la misma familia.
- Aplicaciones de escritorio offline: integrable en herramientas nativas que necesiten generación de texto sin conexión, gracias a la licencia Apache 2.0 y al formato GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: IQ3_M ~0,78 GB; Q4_K_M ~0,99 GB; Q5_K_M ~1,13 GB; Q6_K ~1,27 GB; Q8_0 ~1,65 GB; f16 ~3,09 GB. A estas cifras hay que sumar la memoria para el contexto KV cache, que crece con la longitud de la ventana utilizada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar las cuantizaciones Q4 y Q5; una RTX 3060, RTX 4060 o superior ofrece margen holgado. En A100 o H100 el modelo es sobredimensionado para su tamaño, pero puede usarse para servir muchas instancias concurrentes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3050, RTX 4090, etc.) e incluso en CPU con 2-4 GB de RAM libre.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (importando el GGUF), y servidores compatibles con la API de OpenAI gracias al tag endpoints_compatible. vLLM y TGI no son la vía natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput: no disponibles en la información proporcionada. En CPU, un modelo de 1,5B en Q4 suele generar decenas de tokens por segundo en hardware moderno, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-GGUF (esta ficha) | 1,54B | no disponible en la info (32.768 en el base) | Apache 2.0 | GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct (original) | 1,54B | 32.768 (según documentación de Qwen) | Apache 2.0 | safetensors | Hugging Face |
| Llama 3.2 1B Instruct | 1,24B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, Ollama |
| Gemma 2 2B Instruct | 2,6B | 8.192 | Gemma Terms of Use | safetensors, GGUF | Hugging Face, Kaggle |

La comparación de rendimiento entre estos modelos no puede establecerse con los datos disponibles en esta ficha, ya que no se han publicado benchmarks para esta cuantización concreta. La principal ventaja de esta publicación frente al modelo original es la disponibilidad en GGUF con múltiples niveles de cuantización; su desventaja es que no aporta mejoras de calidad ni información adicional sobre el entrenamiento.

## Limitaciones y advertencias

- Alucinación: como todo modelo de 1,5B parámetros, tiende a inventar datos con mayor frecuencia que modelos mayores; conviene validar sus salidas en producción.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el modelo base puede reflejar sesgos presentes en sus datos de entrenamiento.
- Idioma: la model card declara únicamente inglés (en); el rendimiento en castellano no está garantizado ni documentado en esta publicación.
- Contexto: la longitud de contexto no se especifica en la información proporcionada; debe consultarse la documentación del modelo base antes de asumir 32.768 tokens.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y citar adecuadamente a Qwen y a bartowski.
- Cuantización: las variantes de menor precisión (IQ3_M, Q3_K_L) degradan la calidad; para producción se recomiendan Q4_K_M o superiores.
- Variantes ARM: Q4_0_8_8, Q4_0_4_8 y Q4_0_4_4 requieren soporte de instrucciones SVE o i8mm y no funcionan en CPUs sin ellas.
- Repositorio de terceros: esta publicación la mantiene un usuario individual (1234bulibuli) a partir del trabajo de bartowski; no es un repositorio oficial de Qwen, por lo que la trazabilidad y el mantenimiento no están garantizados.
- Sin datos de benchmarks ni de rendimiento medido: no hay evidencia publicada en esta ficha sobre calidad o velocidad concretas.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/1234bulibuli/Qwen2.5-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
- Cuantizaciones originales de bartowski: https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF
- llama.cpp (release b3772): https://github.com/ggerganov/llama.cpp/releases/tag/b3772
- Dataset de calibración imatrix: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- LM Studio: https://lmstudio.ai/
