# mradermacher/ANTRU-3B-i1-GGUF

## Resumen

ANTRU-3B-i1-GGUF es la colección de cuantizaciones GGUF en formato imatrix del modelo ANTRU-3B, publicada por mradermacher en Hugging Face. El modelo original, ANTRUhub/ANTRU-3B, es un ajuste (LoRA + SFT) sobre una base de la familia Qwen2.5-Coder, orientado a generación de código y conversación en inglés, y entrenado según sus etiquetas en hardware de consumo. Esta versión GGUF permite ejecutar el modelo en entornos locales con llama.cpp y derivados, sin necesidad de GPU de centro de datos.

El repositorio reúne 25 cuantizaciones con distintos niveles de compresión, desde i1-IQ1_S (0,9 GB) hasta i1-Q6_K (2,6 GB), más el fichero imatrix empleado para generarlas. Es relevante ahora porque facilita el despliegue de un modelo de 3B parámetros en portátiles y equipos de sobremesa con poca VRAM, manteniendo la compatibilidad con el ecosistema GGUF. La licencia heredada es qwen-research, lo que condiciona el uso comercial.

El contexto, la composición exacta del dataset y los datos de entrenamiento del modelo base no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5-Coder, ajustada con LoRA y SFT); detalles no disponibles |
| Parámetros totales | 3B según el nombre del modelo (recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (cuantizado con iMatrix); el modelo base en safetensors, no disponible en este repo |

## Arquitectura y entrenamiento

El modelo base ANTRUhub/ANTRU-3B se construye sobre Qwen2.5-Coder mediante LoRA y SFT (supervised fine-tuning), según las etiquetas de la model card. No se especifica si hubo RLHF, DPO o preferencias posteriores. Las etiquetas indican que fue entrenado en hardware de consumo ("trained-on-consumer-hardware"), un detalle relevante para quienes replican el ajuste en local.

Esta publicación no es el modelo original, sino su cuantización: mradermacher aplica cuantización ponderada con imatrix (fichero ANTRU-3B.imatrix.gguf de 0,1 GB) para generar los distintos niveles de precisión. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto y conversación en inglés.
- Generación de código y asistencia a la programación (herencia de la base Qwen2.5-Coder).
- Razonamiento y resolución de problemas matemáticos básicos dentro de las capacidades de un modelo de 3B; sin evidencia publicada en la información disponible.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada (la base Qwen2.5-Coder lo incluye, pero el ajuste puede haber alterado la plantilla).
- Capacidades de agente y razonamiento multi-paso: no confirmado; depende de la plantilla de chat y del contexto disponible.
- Multilingüe: no; los idiomas soportados declarados son solo inglés.
- Modo de razonamiento (etiquetas think): no disponible.
- Entrada multimodal (visión/audio): no disponible.

## Casos de uso

- Autocompletado de código en el editor: el modelo GGUF puede cargarse en llama.cpp u Ollama y usarse como backend local de un plugin de completado; con 3B y cuantización Q4_K_M (2,0 GB) cabe en GPU de consumo.
- Asistente de chat en inglés integrado en herramientas de desarrollo: con i1-Q4_K_M como equilibrio calidad/tamaño, sirve para explicar fragmentos de código o responder dudas técnicas en un flujo local.
- Automatización de tareas de análisis de código en lotes: desplegado con llama.cpp o vLLM (versión original), puede procesar scripts para detectar errores simples o sugerir refactorizaciones en equipos sin GPU dedicada.
- Prototipado de agentes de código en portátiles: las cuantizaciones i1-Q4_K_S o i1-Q4_K_M permiten levantar un servicio local de inferencia con APIs compatibles con OpenAI mediante servidores GGUF (llama-server, Ollama), adecuado para iterar sobre prompts antes de pasar a un modelo mayor.
- Documentación técnica en inglés generada a partir de código: la base Qwen2.5-Coder y el SFT lo hacen apropiado para producir docstrings y README de módulos, aunque se recomienda revisión humana por el riesgo de alucinación propio de un modelo de 3B.
- Evaluación de cuantizaciones de bajo presupuesto: el repositorio ofrece un abanico de 24 niveles, útil para estudiar la degradación de calidad (pérdida de perplejidad) con los ficheros de imatrix y comparar contra la versión estática ANTRU-3B-GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 a 2,6 GB según la cuantización (0,9 GB para i1-IQ1_S; 1,9-2,0 GB para i1-Q4_K_S y i1-Q4_K_M; 2,6 GB para i1-Q6_K). Hay que sumar el overhead de contexto y KV-cache, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU consumer moderna con ≥4 GB VRAM (RTX 3050, RTX 4060, RTX 3060) es suficiente con cuantizaciones Q4; una RTX 4090 o A100/H100 no aportan ventaja específica salvo throughput masivo, al ser un modelo de 3B.
- Cabe en GPU de consumo: sí, cómodamente en RTX 3060/4060/4090 y en Apple Silicon con Metal.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, text-generation-webui y otros clientes GGUF; el modelo original ANTRUhub/ANTRU-3B puede servirse con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ANTRU-3B-i1-GGUF (esta ficha) | 3B (sin verificar) | No disponible | qwen-research | GGUF en HF (imatrix) |
| ANTRU-3B-GGUF (mradermacher) | 3B | No disponible | qwen-research | GGUF estático en HF |
| ANTRUhub/ANTRU-3B (original) | 3B | No disponible | qwen-research | Pesos HF (transformers) |
| Qwen2.5-Coder-3B (base) | 3B | No disponible en esta ficha (base oficial Qwen2.5-Coder: 32K) | qwen-research | HF |

No hay datos de rendimiento comparativos en la información disponible; la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; no usar como modelo principal para castellano u otros idiomas.
- Licencia qwen-research heredada de la base: restringe el uso comercial; revisar los términos antes de desplegar en producción.
- Riesgo de alucinación elevado en un modelo de 3B, especialmente en tareas de código complejas y afirmaciones factuales; validar las respuestas.
- No hay benchmarks publicados; el rendimiento real frente a Qwen2.5-Coder-3B tras LoRA/SFT no está cuantificado.
- Las cuantizaciones por debajo de Q3 (IQ1, IQ2, Q2_K) pueden degradar seriamente la calidad; la propia model card advierte "very low quality" en Q2_K_S y "desperate" en IQ1.
- Longitud de contexto no disponible: verificar antes de usarlo en conversaciones multi-turno largas o con ventanas grandes.
- Recuento de parámetros sin verificar: el tamaño de los pesos GGUF (0,9-2,6 GB) es coherente con un modelo de 3B, pero no es prueba definitiva.
- Datos de entrenamiento no publicados: no se puede evaluar composición del dataset ni sesgos heredados.
- Soporte de tool calling no confirmado tras el ajuste SFT; probar antes de integrarlo en pipelines de CI/CD.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/ANTRU-3B-i1-GGUF
- Modelo base: https://huggingface.co/ANTRUhub/ANTRU-3B
- Cuantizaciones estáticas (no imatrix): https://huggingface.co/mradermacher/ANTRU-3B-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#ANTRU-3B-i1-GGUF
- README de ejemplo para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones y FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
- Nethype GmbH: https://www.nethype.de/
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
