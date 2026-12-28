# mradermacher/Dolphin-Mistral-24B-Venice-Edition-heretic-i1-GGUF

## Resumen
Este repositorio contiene cuantizaciones GGUF del modelo Yingyaeliae/Dolphin-Mistral-24B-Venice-Edition-heretic, una variante "abliterated" o "decensored" derivada de la familia Dolphin-Mistral de 24B de parámetros. Está publicado por el usuario mradermacher, especializado en generar versiones cuantizadas de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo base parte de Mistral de aproximadamente 24.000 millones de parámetros y ha sido sometido a técnicas de "abliteration" (eliminación selectiva de direcciones de rechazo en el espacio de activaciones) para reducir los mecanismos de censura o rechazo de peticiones. Esto lo hace relevante para desarrolladores e investigadores que necesitan estudiar comportamiento de modelos sin filtros de seguridad, evaluar sesgos o generar contenido creativo sin restricciones, aunque con importantes caveats éticos y legales.

Su relevancia actual radica en que ofrece una alternativa ejecutable en hardware relativamente modesto gracias a la variedad de cuantizaciones disponibles (desde IQ1_S de 5,4 GB hasta Q6_K de mayor tamaño), permitiendo experimentar con un modelo de 24B en GPUs de consumo o incluso CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Dolphin-Mistral, no disponible el detalle exacto de la model card) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S (y superiores en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo imatrix para crear cuantizaciones propias) |

## Arquitectura y entrenamiento
El modelo base es una variante "heretic" / "abliterated" de Dolphin-Mistral-24B-Venice-Edition. La arquitectura subyacente es un transformer decoder-only de Mistral de ~23,6B de parámetros, aunque la model card del repositorio de cuantizaciones no detalla capas, cabezas de atención ni dimensión de embedding. La técnica de "abliteration" (también llamada "decensoring") consiste en identificar la dirección latente asociada a la negativa a responder y proyectarla fuera de las activaciones del modelo, de modo que pierda el comportamiento de rechazo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; no disponible.

La cuantización utiliza el método weighted/imatrix de mradermacher (etiquetado como versión 2), que emplea estadísticas de importancia por tensor (imatrix) para asignar precisión de forma no uniforme, preservando mejor las capas críticas. Se ofrecen tanto cuantizaciones IQ (que suelen dar mejor calidad por bit) como cuantizaciones K-quant clásicas.

## Capacidades
- Generación de texto conversacional en inglés, orientada a diálogo multi-turno (tag "conversational").
- Razonamiento y respuesta abierta sin filtros de seguridad impuestos por alineamiento estándar (tag "uncensored"/"abliterated").
- Capacidad de seguir instrucciones generales, heredada de la familia Dolphin-Mistral.
- No se documenta en la información disponible soporte de tool calling, function calling explícito, visión, audio, modo "thinking" ni capacidades agénticas.
- Capacidades multilingües limitadas al inglés segun los metadatos (`language: en`).
- Compatibilidad con endpoints de la API de Hugging Face (tag `endpoints_compatible`).

## Casos de uso
- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo responde un LLM sin dirección de rechazo, comparando comportamientos frente a la versión base y midiendo tasas de cumplimiento de peticiones sensibles.
- Generación creativa sin restricciones: escritura de ficción, guiones o roleplay donde los filtros estándar interrumpen la generación; el amplio abanico de cuantizaciones permite ajustar calidad y recursos.
- Evaluación de sesgos y toxicidad: usar el modelo como sujeto de pruebas para detectar estereotipos que los modelos alineados atenúan artificialmente.
- Desarrollo de herramientas locales de chat: al estar en GGUF, puede ejecutarse con llama.cpp, Ollama o LM Studio en estaciones de trabajo, integrándose en interfaces de conversación privadas.
- Benchmarking de cuantizaciones: el repositorio ofrece 20+ variantes (de IQ1_S de 5,4 GB a Q4_K_M de 14,4 GB) que permiten estudiar la degradación de calidad por bit en un modelo de 24B, útil como caso de estudio metodológico.
- Prototipado de asistentes conversacionales en inglés: por su formato GGUF y compatibilidad con endpoints, sirve como backend de pruebas antes de migrar a modelos alineados o de mayor tamaño.
- Docencia universitaria en técnicas de abliteration: el modelo y su imatrix permiten reproducir el proceso de cuantización y analizar el efecto de la eliminación de direcciones de rechazo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (según cuantización, usando los tamaños del repo):
  - i1-IQ1_S: ~5,4 GB de pesos; con overhead de KV cache y contexto, ~7-8 GB en GPU.
  - i1-Q2_K: ~9,0 GB; ~10-11 GB con overhead.
  - i1-Q4_K_M: ~14,4 GB; ~16-17 GB con contexto moderado.
  - i1-Q5_K_S: ~16,4 GB; ~18 GB con overhead.
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M/Q5_K_S con contexto amplio; RTX 4080/4070 Ti (12-16 GB) para Q2_K/Q3_K_M con contexto reducido.
  - Workstation/datacenter: A100 40/80 GB, H100, L40S para cuantizaciones Q5/Q6 y contextos largos.
- Cabe en GPU de consumo: sí, en GPUs de 16-24 GB con cuantizaciones Q3_K_M a Q4_K_M; en GPUs de 8-12 GB con IQ2/IQ3 o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF (vLLM solo con soporte GGUF experimental; TGI requiere pesos safetensors, por lo que habría que usar el modelo base de Yingyaeliae).
- Latencia y throughput estimados: no disponible (no hay datos medidos en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Dolphin-Mistral-24B-Venice-Edition-heretic (Yingyaeliae, base) | ~23,6B | no disponible | apache-2.0 | safetensors en HF |
| Dolphin-Mistral-24B-Venice-Edition | ~23,6B | no disponible | apache-2.0 | safetensors en HF |
| Opciones de cuantización estática mradermacher/Dolphin-Mistral-24B-Venice-Edition-heretic-GGUF | ~23,6B | no disponible | apache-2.0 | GGUF sin imatrix |

No se dispone de datos comparativos de rendimiento con otras familias (p. ej. Mistral Small 24B o Qwen 32B) en la información proporcionada; no disponible.

## Limitaciones y advertencias
- Al ser "abliterated"/"uncensored", el modelo puede generar contenido sensible, ofensivo o peligroso sin el mismo grado de rechazo que la versión original; no debe usarse sin supervisión humana en aplicaciones públicas.
- Riesgo de alucinación probablemente similar al de la familia Mistral en la que se basa; no hay datos de benchmarks que lo cuantifiquen.
- Solo se reporta idioma inglés; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- La longitud de contexto no está indicada en el repositorio; hay que comprobar la configuración del modelo base antes de asumir ventanas extendidas.
- Aunque la licencia es Apache-2.0, el modelo deriva de la familia Dolphin (basada en Mistral), por lo que conviene revisar las licencias intermedias y términos de uso de Mistral y Dolphin antes de uso comercial.
- La categoría "heretic" o "abliterated" puede degradar la coherencia y la adherencia a instrucciones en comparación con el modelo alineado de referencia.
- El tamaño del repositorio (253,6 GB) implica que descargar solo una cuantización concreta; el modelo no se distribuye en un único artefacto pequeño.
- No se proporciona información sobre medidas de seguridad, moderación ni filtros post-generación: si se despliega en producción, habrá que implementarlas externamente.
- El archivo imatrix está pensado para crear cuantizaciones propias; no es un modelo utilizable directamente.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Dolphin-Mistral-24B-Venice-Edition-heretic-i1-GGUF
- Modelo base: https://huggingface.co/Yingyaeliae/Dolphin-Mistral-24B-Venice-Edition-heretic
- Versión de cuantizaciones estáticas: https://huggingface.co/mradermacher/Dolphin-Mistral-24B-Venice-Edition-heretic-GGUF
- Página de descarga del modelo dentro del hub de mradermacher: https://hf.tst.eu/model#Dolphin-Mistral-24B-Venice-Edition-heretic-i1-GGUF
- Ejemplo de uso de GGUF y multiparte (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
