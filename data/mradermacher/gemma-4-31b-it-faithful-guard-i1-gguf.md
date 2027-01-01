# mradermacher/gemma-4-31B-it-faithful-guard-i1-GGUF

## Resumen

`mradermacher/gemma-4-31B-it-faithful-guard-i1-GGUF` es un conjunto de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base `abacusai/Smaug-gemma-4-31B-it-faithful-guard`. El modelo subyacente es un `gemma-4-31B-it` ajustado por Abacus.AI para tareas de fidelidad en resúmenes, mitigación de alucinaciones, resistencia a inyección de prompts y uso en agentes con tool calling.

El paquete incluye cuantizaciones con calibración imatrix (en la nomenclatura del autor, quants `i1-*`) en un rango que va desde IQ1_S (7,3 GB) hasta Q6_K (25,3 GB), lo que permite desplegar un modelo de aproximadamente 30.700 millones de parámetros en hardware de consumo o en GPUs de centro de datos según el compromiso tamaño/calidad elegido. El repositorio ocupa 334,8 GB en total y está orientado a inferencia local con llama.cpp y herramientas compatibles con GGUF.

La relevancia práctica del paquete está en que el modelo base combina tres requisitos muy demandados en producción: fidelidad estricta al contexto aportado (reducción de alucinación), robustez frente a inyección de prompts y soporte de agentes y tool use. Las etiquetas del Hub también indican capacidades de visión (`this is a vision model`), aunque los mmproj se distribuyen en el repositorio estático del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `gemma-4-31B-it`, familia Gemma 4) |
| Parámetros totales | 30.697.345.596 (metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix `i1`) |
| Idiomas soportados | inglés (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers/llama.cpp); pesos originales en el repositorio base |

## Arquitectura y entrenamiento

La información disponible corresponde a la cuantización, no al entrenamiento del modelo base. El autor indica que los quants se han generado con el método `i1` de mradermacher (cuantización ponderada con imatrix, `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), aplicado sobre `abacusai/Smaug-gemma-4-31B-it-faithful-guard`.

Del modelo base solo se conocen las etiquetas de la model card: `gemma4`, `prompt-injection`, `agents`, `tool-use`, `summarization`, `faithfulness`, `hallucination` y `dial`. Estas sugieren un ajuste fino orientado a fidelidad de resumen y robustez frente a inyección de prompts, además de uso en agentes con herramientas. No se proporcionan detalles sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones arquitectónicas concretas.

## Capacidades

- Generación de texto conversacional en inglés (pipeline declarado: `summarization`).
- Resúmenes con control de fidelidad al documento fuente y mitigación de alucinaciones (según las etiquetas del modelo).
- Resistencia frente a inyección de prompts, relevante para aplicaciones que procesan contenido externo no confiable.
- Soporte de agentes y `tool use` / function calling (etiqueta `tool-use`, `agents`).
- Capacidad multimodal declarada: el autor indica que es un modelo de visión y que los ficheros `mmproj` se publican en el repositorio estático.
- Modo conversacional (`conversational`), con etiquetado de chat acorde a Gemma.

## Casos de uso

- Resumen fiable de documentación extensa: el modelo está ajustado específicamente para resúmenes fieles al contexto y con menor tasa de invención, lo que lo hace adecuado para informes legales, actas o documentación técnica donde la fidelidad del resumen es el criterio principal de calidad.
- Enmascarado y saneado de contenido no confiable: al estar entrenado frente a inyección de prompts, encaja en pipelines que procesan HTML, correos o tickets de usuario externos antes de pasarlos a otro modelo.
- Agentes con herramientas en entornos controlados: las etiquetas `agents` y `tool-use` indican soporte de llamadas a funciones; combinado con cuantización Q4_K_M (18,8 GB) se puede desplegar en una única GPU de 24 GB con margen para contexto.
- Clasificación y filtrado de contenido sensible o manipulado: en tareas tipo "guard" o moderación, la combinación de etiquetas de robustez y fidelidad permite construir un clasificador de entrada que examine prompts y detecte intentos de desvío.
- Asistente local de documentación técnica en estaciones de trabajo: la versión IQ4_XS (16,8 GB) cabe en GPUs de consumo tipo RTX 4080/4090 con cuantización de 4 bits y permite uso offline.
- Servicio de resumen o respuesta sobre corpus internos sin salida a la nube: la licencia Apache 2.0 y el formato GGUF facilitan despliegues autoalojados con llama.cpp u Ollama.
- Evaluación de calidad de resúmenes en pipelines de datos: usado como modelo "juez" o generador de referencia para medir fidelidad frente a modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF, sin contar contexto ni overhead de runtime):
  - IQ1_S: ~7,3 GB
  - IQ2_M: ~11,0 GB
  - IQ3_S: ~13,9 GB
  - Q4_K_S: ~17,9 GB
  - Q4_K_M (recomendado por el autor): ~18,8 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
- GPUs recomendadas: por tamaño, Q4_K_M cabe en RTX 4090 (24 GB) o L4; Q5_K_M y Q6_K requieren 24-32 GB (A10G/A100 40 GB o RTX 5090/3090 según presupuesto). Las cuantizaciones IQ1-IQ3 (7,3-14,5 GB) son las únicas viables en GPUs de 12-16 GB.
- ¿Cabe en GPU de consumo? Sí, en el rango IQ1_S a Q4_K_S (7,3-17,9 GB) para RTX 3090/4080/4090; Q4_K_M (18,8 GB) entra en 24 GB con contexto moderado; Q5/Q6 requieren al menos 24 GB y margen escaso o modelos de 32 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui y servidores compatibles GGUF. `endpoints_compatible` figura en las etiquetas del Hub. Para los ficheros `mmproj` de visión, consultar el repositorio estático del autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-31B-it-faithful-guard-i1-GGUF (este) | 30.697.345.596 | no disponible | Apache 2.0 | GGUF | Cuantizaciones i1 (imatrix) de 7,3 a 25,3 GB |
| mradermacher/gemma-4-31B-it-faithful-guard-GGUF | 30.697.345.596 | no disponible | Apache 2.0 | GGUF | Quants estáticos del mismo modelo base; incluye `mmproj` |
| abacusai/Smaug-gemma-4-31B-it-faithful-guard | 30.697.345.596 | no disponible | Apache 2.0 | safetensors | Modelo base en precisión original; requiere hardware mayor |

No se han identificado en la información disponible otros modelos comparables de ajuste específico para fidelidad de resumen e inyección de prompts.

## Limitaciones y advertencias

- La model card no especifica sesgos conocidos; al tratarse de un ajuste sobre Gemma 4, caben sesgos heredados del modelo base, no documentados aquí.
- Riesgo de alucinación reducido por diseño (etiqueta `hallucination` / `faithfulness`), pero no eliminado; el modelo puede seguir inventando datos en contextos ambiguos.
- Idiomas: solo inglés según la model card; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Longitud de contexto no documentada: no se puede planificar despliegue que dependa de una ventana concreta sin comprobarla empíricamente.
- Las cuantizaciones IQ1/Q2 (7,3-12 GB) degradan notablemente la calidad; el propio autor anota "for the desperate" o "very low quality" en algunas.
- El repositorio ocupa 334,8 GB por incluir todas las variantes; descargar solo el fichero GGUF necesario.
- Licencia Apache 2.0: uso comercial permitido con atribución, pero conviene revisar los términos del modelo base `abacusai/Smaug-gemma-4-31B-it-faithful-guard` por si añaden condiciones adicionales (no documentadas aquí).
- Los mmproj de visión no se incluyen en este repositorio; están en el repositorio estático del autor. Las capacidades de visión requieren su descarga adicional y un runtime compatible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-31B-it-faithful-guard-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard
- Repositorio de quants estáticos (incluye `mmproj`): https://huggingface.co/mradermacher/gemma-4-31B-it-faithful-guard-GGUF
- Página de overview de quants del autor: https://hf.tst.eu/model#gemma-4-31B-it-faithful-guard-i1-GGUF
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
