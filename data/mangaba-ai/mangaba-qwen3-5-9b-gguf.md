# mangaba-ai/Mangaba-Qwen3.5-9B-GGUF

## Resumen

Mangaba-Qwen3.5-9B-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3.5-9B, publicada por Mangaba AI (mangaba.ia.br), una iniciativa brasileña de IA soberana orientada a despliegues on-premises en empresas de Brasil. El repositorio se distribuye bajo licencia Apache 2.0 y está pensado para inferencia local con llama.cpp, LM Studio, Ollama o el denominado Mangaba Gateway, en CPU o Apple Silicon.

El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 8,95 mil millones) en los pesos completos indicados por los metadatos del Hub, y el repositorio ocupa 6,0 GB. Está etiquetado para generación de texto conversacional en portugués (con variante pt-br) e inglés, e incluye la etiqueta `imatrix`, que indica el uso de matrices de importancia durante el proceso de cuantización.

Su relevancia actual es práctica: ofrece una alternativa empaquetada y ligera para desarrolladores que quieren ejecutar un modelo de casi 9.000 millones de parámetros en hardware sin GPU dedicada, manteniendo el formato estándar GGUF compatible con el ecosistema llama.cpp. La cuantización se deriva, según la propia model card, del trabajo del equipo Unsloth.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B; arquitectura no detallada en la información proporcionada) |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF cuantizado, con etiqueta `imatrix`; niveles concretos no disponibles |
| Idiomas soportados | portugués (pt, pt-br) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se proporciona en la información disponible la arquitectura interna detallada del modelo base Qwen/Qwen3.5-9B: no se indica si es un transformer denso estándar, híbrido o con atención lineal, ni el número de capas o dimensión de las representaciones. Lo único conocido es el tamaño de 8.953.803.264 parámetros y que se trata de un modelo de generación de texto conversacional.

Respecto al proceso de cuantización, la model card indica que el GGUF derivado proviene del trabajo del equipo Unsloth y que se emplean matrices de importancia (etiqueta `imatrix`). No se detallan datos de entrenamiento del modelo base como el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de esta versión.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Inferencia local en CPU y Apple Silicon con llama.cpp, LM Studio, Ollama o el Mangaba Gateway.
- Soporte de los idiomas portugués (variante brasileña) e inglés.
- Compatibilidad con el ecosistema GGUF y con la API compatible de endpoints indicada en los metadatos (`endpoints_compatible`).
- No se documentan capacidades de razonamiento avanzado, matemáticas, código, visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Atención al cliente en portugués de Brasil: el modelo está etiquetado para conversación y dialecto pt-br, lo que permite mantener interacciones multi-turno con usuarios brasileños en local, sin salida a la nube.
- Despliegue on-premises en pymes brasileñas: la propuesta de Mangaba AI es ejecutar el modelo en datacenters en Brasil con llama.cpp u Ollama, evitando exportar datos a terceros.
- Prototipado en portátil Apple Silicon: los 8,95B de parámetros cuantizados en GGUF (6,0 GB de repositorio) caben en memorias unificadas de 16 GB o superiores, lo que permite probar generación de texto sin GPU dedicada.
- Asistentes de texto internos en entornos sin GPU: el formato GGUF y la etiqueta de uso en CPU/Apple Silicon lo hacen apto para herramientas de procesamiento de lenguaje natural ejecutadas en servidores modestos o estaciones de trabajo convencionales.
- Evaluación comparativa de cuantizaciones: dado que incluye matrices de importancia (imatrix) y proviene de Unsloth, es útil para experimentar con distintos niveles de cuantización y medir su impacto en calidad frente al modelo base Qwen/Qwen3.5-9B.
- Filtrado y resumen de documentos corporativos en entornos aislados: el modelo puede integrarse en pipelines textuales en portugués e inglés dentro de redes sin acceso a internet, siempre que la ventana de contexto disponible (no documentada) sea suficiente para los documentos a procesar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 6,0 GB, lo que ofrece una orientación sobre el espacio en disco y la memoria aproximada para las cuantizaciones disponibles (los niveles concretos no están detallados).
- GPU recomendadas: no se documentan GPU específicas (A100, H100, RTX 4090 u otras) en la información disponible.
- Uso en GPU de consumo: la model card indica explícitamente uso recomendado en CPU y Apple Silicon; la compatibilidad con GPU de consumo no se detalla.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y Mangaba Gateway; también inferencia vía API compatible de endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mangaba-Qwen3.5-9B-GGUF | 8,95B | no disponible | GGUF | apache-2.0 | Cuantización con imatrix del modelo base Qwen/Qwen3.5-9B |
| Qwen/Qwen3.5-9B (modelo base) | no disponible en esta ficha | no disponible | no disponible | no disponible en esta ficha | Referencia directa; esta ficha es su versión GGUF |
| Otras cuantizaciones GGUF de Qwen3.5-9B | no disponible | no disponible | GGUF | apache-2.0 (previsible) | Alternativas del mismo modelo base, no documentadas en la información proporcionada |

No se dispone de datos suficientes sobre modelos comparables alternativos (arquitectura, benchmarks, contexto) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan explícitamente en la información disponible; al ser un modelo entrenado predominantemente en datos web, es esperable un sesgo genérico, pero no se detalla.
- Riesgo de alucinación: no se aportan métricas de fiabilidad ni evaluaciones de veracidad.
- Contexto e idiomas: la ventana de contexto no está documentada; el soporte de idiomas se limita a portugués (pt-br) e inglés, sin indicación de otros idiomas.
- Licencia: Apache 2.0 en el modelo base y en la cuantización, con uso comercial permitido según la model card. Los pesos del modelo base pertenecen a sus autores, aunque la cuantización y el card son reclamados como propiedad intelectual de Mangaba AI.
- Advertencia de autor: Mangaba AI indica que está en proceso de constitución como empresa y que, hasta el alta de CNPJ, la titularidad figura a nombre de su fundador, Dheiver Santos. Esto no afecta a la licencia del modelo base pero conviene tenerlo en cuenta para atribuciones.
- No se detallan niveles de cuantización concretos (Q4_K_M, Q8_0, etc.), por lo que el usuario debe verificar qué archivos están realmente disponibles en el repositorio antes de asumir calidad o tamaño.
- Para producción conviene validar el comportamiento real del GGUF frente al modelo base, ya que no se publican benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Qwen3.5-9B-GGUF
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Colección de modelos GGUF de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Sitio de Mangaba AI: https://mangaba.ia.br
- Todos los modelos de Mangaba AI en Hugging Face: https://huggingface.co/mangaba-ai
