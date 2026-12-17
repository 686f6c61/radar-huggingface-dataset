# mradermacher/tyche-1-GGUF

## Resumen

`mradermacher/tyche-1-GGUF` es una colección de cuantizaciones en formato GGUF del modelo `tyche-1`, publicado originalmente por el usuario `tyche-space`. El repositorio actúa como espejo de conversión: no entrena ni modifica el modelo, sino que transforma los pesos originales en ficheros GGUF listos para su uso con motores de inferencia locales como llama.cpp, Ollama o LM Studio.

Los metadatos del Hub indican un total de 26.070.385.152 parámetros (aproximadamente 26,07 mil millones), lo que sitúa al modelo en la categoría de 26B. El repositorio ocupa 17,1 GB e incluye varias precisiones: x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K e IQ4_XS. El pipeline, la licencia y los idiomas no están declarados en la información disponible.

La relevancia de esta ficha es limitada pero práctica: permite saber qué se puede ejecutar y con qué requisitos, aunque la model card original no aporta datos sobre arquitectura, entrenamiento o rendimiento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.070.385.152 (aprox. 26,07B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (convertido desde safetensors/HF mediante convert_type: hf) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la documentación disponible. Los metadatos del Hub no indican si se trata de un transformer denso, un MoE o una arquitectura híbrida, ni tampoco el número de capas, dimensiones de atención o tipo de tokenizador. El campo `vocab_type` aparece vacío en las etiquetas de conversión.

Tampoco hay datos sobre el entrenamiento: número de tokens, composición del dataset, fases de ajuste (SFT, RLHF, DPO) o innovaciones técnicas. La única información técnica explícita es la relativa al proceso de cuantización: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y una lista de cuantizaciones generadas que incluye desde x-f16 hasta Q2_K e IQ4_XS. El campo `skip_mmproj` está vacío, lo que sugiere que no se ha omitido ningún componente multimodal en la conversión, aunque no confirma que el modelo sea multimodal.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el formato GGUF puede servirse mediante infraestructura compatible con la API de Hugging Face o motores estándar.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en estación de trabajo: con cuantizaciones Q4_K_M o Q5_K_M el modelo puede ejecutarse en GPUs de consumo alto (24 GB de VRAM) o en CPU con suficiente RAM, usando llama.cpp u Ollama. Es adecuado para prototipado sin depender de API externa.
- Servidor de chat interno: el tag `conversational` y la disponibilidad de GGUF permiten desplegar un endpoint de conversación con vLLM (soporte GGUF experimental) o llama.cpp server para equipos pequeños.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de precisión, lo que permite medir el impacto de la cuantización en calidad y latencia sobre un mismo modelo base.
- Integración en pipelines de CI/CD para pruebas de regresión de prompts: al ser un modelo de 26B con cuantización Q4, puede ejecutarse en runners con GPU para validar respuestas antes de desplegar.
- Investigación sobre degradación por cuantización: útil para estudiar cómo afectan Q2_K, Q3_K_S o IQ4_XS a tareas de razonamiento en modelos de ~26B.
- Despliegue en entornos con restricciones de red: al ser pesos descargables y ejecutables offline, encaja en escenarios air-gapped donde no se permite llamar a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (26,07B parámetros):
  - x-f16: ~52 GB (no cabe en GPU de consumo).
  - Q8_0: ~28 GB.
  - Q6_K: ~22 GB.
  - Q5_K_M / Q5_K_S: ~18-19 GB.
  - Q4_K_M / Q4_K_S: ~15-16 GB.
  - Q3_K_L / Q3_K_M / Q3_K_S: ~12-14 GB.
  - Q2_K: ~10 GB.
  - IQ4_XS: ~14-15 GB.
- GPU recomendadas: A100 40/80 GB o H100 para x-f16 y Q8_0; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M, Q5_K_M y Q6_K; GPUs de 12-16 GB (RTX 4080, RTX 4070 Ti) para Q3_K_M o Q2_K con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con Q3 o Q2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM con soporte GGUF (experimental); TGI no soporta GGUF de forma nativa.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone de datos suficientes sobre `tyche-1` (arquitectura, contexto, benchmarks, licencia) para establecer una comparativa rigurosa con alternativas de la misma categoría. La única referencia objetiva es el tamaño (~26B) y el formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tyche-1 (mradermacher GGUF) | 26,07B | no disponible | no disponible | GGUF | 12 cuantizaciones |
| Alternativas de ~26-27B | no disponible | no disponible | no disponible | no disponible | no se han identificado modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay información sobre el dataset de entrenamiento ni evaluaciones de sesgo.
- Riesgo de alucinación: no evaluado; sin benchmarks ni model card detallada no se puede estimar su fiabilidad factual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados, por lo que no se recomienda asumir ventanas largas ni cobertura multilingüe.
- Restricciones de licencia: la licencia no está declarada en el repositorio, lo que impide confirmar si el uso comercial está permitido. Es un riesgo relevante para producción.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, y la model card original no aporta documentación técnica; se recomienda validar el modelo antes de integrarlo en flujos críticos. Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad en tareas de razonamiento.
- El campo `pipeline` no está definido en el Hub, lo que puede afectar a la integración automática con herramientas que dependen de ese metadato.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/tyche-1-GGUF
- Modelo original: https://huggingface.co/tyche-space/tyche-1
- Perfil del autor de la cuantización: https://huggingface.co/mradermacher
