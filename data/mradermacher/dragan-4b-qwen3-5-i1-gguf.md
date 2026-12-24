# mradermacher/Dragan-4B-Qwen3.5-i1-GGUF

## Resumen

Dragan-4B-Qwen3.5-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo base Dragan-4B-Qwen3.5, publicado por el usuario mradermacher en Hugging Face. El modelo original procede del usuario xtools-at y se distribuye aquí en una batería amplia de formatos cuantizados generados con el esquema de cuantización i1 (imatrix/weighted), orientado a reducir el tamaño en disco y la memoria necesaria para inferencia local sin reentrenar los pesos.

La relevancia de este repositorio es práctica: permite ejecutar un modelo de la familia Qwen3.5 de aproximadamente 4B de parámetros en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF. El repositorio incluye 25 variantes de cuantización, desde IQ1_S e IQ2_XXS hasta Q6_K, lo que cubre desde despliegues con muy poca memoria hasta configuraciones de mayor fidelidad numérica.

La información pública disponible es muy limitada: no se han publicado especificaciones detalladas del modelo base, licencia, idiomas, benchmarks ni pipeline en la ficha del Hub. Los datos de descargas y likes son 0 en el momento de la consulta, y el tamaño del repositorio figura como 0.0 GB, lo que sugiere que los archivos de pesos podrían no estar presentes o no haberse indexado correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere base Qwen3.5, sin confirmar en la ficha) |
| Parametros totales | no disponible (los metadatos del Hub indican 1.613.456 en el campo de parametros de pesos, cifra inconsistente con el nombre "4B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base Dragan-4B-Qwen3.5 en la ficha disponible. El nombre indica que se trata de un modelo de 4B de parámetros construido sobre la familia Qwen3.5, pero no se confirma si es un transformer denso o una variante MoE, ni se detallan datos de entrenamiento, número de tokens, composición del dataset o técnicas de alineación como RLHF o DPO.

El repositorio en sí documenta únicamente el proceso de cuantización: se han generado cuantizaciones con el método i1 (imatrix/weighted) mediante un flujo de conversión de tipo "hf", con `quantize_version: 2` y `output_tensor_quantised: 1`. No se indica el número de tokens de calibración de la imatrix ni la herramienta exacta empleada, aunque el formato y la nomenclatura son compatibles con llama.cpp.

## Capacidades

- Generación de texto: capacidad básica esperable en un modelo de la familia Qwen3.5, sin confirmación explícita en la ficha.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en portátil o estación de trabajo: las variantes IQ3_S, Q3_K_M o Q4_K_S permiten ejecutar el modelo en equipos con 8-16 GB de RAM o VRAM mediante llama.cpp, útil para prototipado y pruebas offline.
- Despliegue en Raspberry Pi o dispositivos de borde: las cuantizaciones IQ1_S, IQ2_XXS o IQ2_XS reducen el peso a unos pocos GB, permitiendo ejecución en hardware con memoria limitada a costa de una pérdida notable de calidad.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 25 variantes del mismo modelo, lo que facilita medir el impacto de la cuantización en calidad, latencia y consumo de memoria con un único modelo base.
- Servidor de inferencia con Ollama o llama.cpp server: las variantes Q4_K_M y Q5_K_M son candidatas razonables para servir el modelo en producción ligera con un equilibrio entre calidad y rendimiento.
- Integración en pipelines de generación aumentada por recuperación (RAG) locales: al ejecutarse sin dependencia de API externa, el modelo puede usarse en entornos con requisitos de privacidad, siempre que se valide su calidad real con benchmarks propios.
- Experimentación académica con cuantización: útil para estudiar el efecto de distintos niveles de cuantización (Q2 frente a Q6) sobre tareas específicas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~4B en GGUF, las variantes IQ1/IQ2 ocupan del orden de 1-2 GB, las Q3 del orden de 2-3 GB, las Q4 del orden de 2,5-3,5 GB y las Q6 del orden de 3,5-4,5 GB, sin contar el contexto KV cache.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar compatibilidad con RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100, pero no hay datos publicados.
- Compatibilidad con GPU de consumo: previsiblemente sí en la mayoría de tarjetas con 6 GB o más para cuantizaciones Q4 o inferiores, no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier motor compatible con GGUF; vLLM y TGI requieren habitualmente pesos safetensors y no se ha confirmado soporte GGUF en este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Dragan-4B-Qwen3.5-i1-GGUF | no disponible (nombre indica 4B) | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| Qwen3.5 (familia base) | no disponible | no disponible | no disponible | safetensors / GGUF | no disponible en esta ficha |
| Otros modelos GGUF de ~4B (p. ej. Llama 3.2 3B, Gemma 2 2B) | 2-3B | 8K-128K | licencias abiertas | GGUF | amplia disponibilidad |

No se dispone de datos suficientes para una comparativa rigurosa; la tabla anterior es orientativa y refleja únicamente categorías generales.

## Limitaciones y advertencias

- La ficha del repositorio no incluye licencia, lo que impide confirmar si el uso comercial está permitido; debe consultarse la licencia del modelo base en xtools-at/Dragan-4B-Qwen3.5 antes de cualquier uso en producción.
- No hay información sobre sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas.
- El repositorio figura con 0 descargas, 0 likes y tamaño 0.0 GB, lo que sugiere que los archivos pueden no estar subidos o no haberse indexado; conviene verificar la integridad antes de descargar.
- Los metadatos del Hub indican 1.613.456 parámetros de pesos, cifra incompatible con un modelo de 4B; puede tratarse de un error de metadatos o de un modelo mucho más pequeño de lo que sugiere el nombre.
- Las cuantizaciones IQ1/IQ2 introducen pérdida de calidad significativa; no se recomienda su uso en tareas sensibles sin evaluación previa.
- No se han publicado benchmarks, por lo que no es posible validar el rendimiento real del modelo ni de sus cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Dragan-4B-Qwen3.5-i1-GGUF
- Modelo base referenciado: https://huggingface.co/xtools-at/Dragan-4B-Qwen3.5
