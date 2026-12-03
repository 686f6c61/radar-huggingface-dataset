# mradermacher/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-i1-GGUF

## Resumen

Esta ficha describe la cuantizacion GGUF del modelo `gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator`, un ajuste fino derivado de la familia Gemma 4 de Google. El modelo original lo publica el usuario `llmfan46` y esta especializado en traduccion de japones a ingles, con un proceso de "abliteration" o "decensoring" que elimina los mecanismos de rechazo del modelo base. La cuantizacion la realiza `mradermacher`, un perfil conocido en Hugging Face por generar versiones GGUF optimizadas con ficheros imatrix para su uso en llama.cpp y entornos de inferencia local.

El modelo cuenta con aproximadamente 30.700 millones de parametros en formato safetensors, lo que lo situa en la gama de modelos de 31B. Se distribuye bajo licencia Apache 2.0 segun los metadatos del repositorio, aunque la model card enlaza a la licencia especifica de Gemma 4 de Google, lo que introduce cierta ambiguedad que conviene verificar antes de un uso comercial. Los idiomas declarados son ingles y japones, coherente con su proposito de traduccion.

La relevancia de este modelo radica en su doble naturaleza: por un lado, ofrece traduccion especializada japones-ingles con un modelo de tamano medio-grande; por otro, la variante "heretic/uncensored" lo hace atractivo para casos donde el modelo base rechaza contenido por politicas de seguridad. La cuantizacion GGUF con multiples niveles de compresion (desde IQ1 hasta Q6) permite desplegarlo en hardware muy diverso, desde equipos de gama alta hasta configuraciones con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4, detalles no disponibles) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 (metadatos); enlace a licencia Gemma 4 de Google en la model card |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un derivado de Gemma 4 de Google, por lo que se asume una arquitectura transformer decoder-only, aunque la informacion proporcionada no detalla la configuracion exacta de capas, atencion ni dimensiones ocultas. El ajuste fino original (`llmfan46/...`) esta orientado a la traduccion japones-ingles y ha sido sometido a un proceso de "abliteration" o "decensoring" (etiquetado como heretic/uncensored), que tipicamente consiste en la modificacion de los pesos para eliminar direcciones de activacion asociadas al rechazo de contenido.

La cuantizacion de `mradermacher` emplea la metodologia i1, que combina cuantizacion por tensores con ficheros imatrix (importance matrix) generados a partir de datos de calibracion. Esto produce cuantizaciones de mayor calidad que las estaticas a igual tamano, especialmente en los niveles bajos (IQ2, IQ3). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el ajuste original. La model card indica que es un modelo de vision, y que los ficheros mmproj (proyector multimodal) se encuentran en el repositorio estatico asociado.

## Capacidades

- Traduccion de japones a ingles, proposito principal del ajuste fino.
- Generacion de texto conversacional en ingles y japones.
- Capacidades multimodales (vision) segun la model card, con ficheros mmproj en el repositorio estatico.
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base rechazaria.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues limitadas a los idiomas declarados (en, ja).

## Casos de uso

- Traduccion de documentacion tecnica japonesa a ingles: el modelo esta afinado especificamente para esta direccion de traduccion, lo que puede ofrecer mayor fidelidad que modelos genericos en terminologia especializada.
- Localizacion de contenido editorial japones: articulos, novelas o guiones donde se requiere traduccion con matices y donde el modelo "uncensored" evita rechazos ante tematicas sensibles.
- Analisis de documentacion con imagenes (vision): al ser un modelo multimodal, permite extraer texto de capturas o escaneos japoneses y traducirlo al ingles en un solo paso.
- Investigacion sobre alineacion y seguridad: util como objeto de estudio para analizar el efecto del abliteration sobre el comportamiento del modelo y sus sesgos residuales.
- Procesamiento por lotes en local: las cuantizaciones IQ3/IQ4 permiten ejecutar traduccion masiva en GPUs de consumo sin depender de APIs externas.
- Prototipado de pipelines de traduccion asistida: integrable en llama.cpp u Ollama para pruebas rapidas de calidad antes de escalar a un modelo mayor o a un servicio gestionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada, modelo de ~31B):
  - IQ1_S / IQ1_M: ~7-8 GB (calidad muy degradada).
  - IQ2_XXS a IQ2_M: ~9-11 GB.
  - IQ3_XXS a IQ3_M: ~12-15 GB.
  - IQ4_XS / Q4_K_M: ~17-19 GB.
  - Q5_K_M: ~21-22 GB.
  - Q6_K: ~25-26 GB.
- GPU recomendadas: A100 40GB o H100 para FP16/BF16 sin cuantizar; RTX 4090 (24 GB) para Q4/Q5; RTX 3090 (24 GB) para Q4; GPUs de 16 GB (RTX 4080, 4070 Ti Super) para IQ3/IQ4_XS con contexto moderado.
- Cabe en GPU de consumo: si, en cuantizaciones IQ3/IQ4 con GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI solo con los pesos safetensors del modelo base, no con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Gemma 4 31B heretic, traduccion JA-EN) | ~30,7B | no disponible | en, ja | apache-2.0 / Gemma 4 | GGUF, safetensors |
| Gemma 4 31B IT (base oficial) | ~31B | no disponible | multilingue | Gemma 4 license | safetensors, GGUF |
| Modelos de traduccion JA-EN dedicados (p. ej. familia NLLB) | variable (600M-54B) | variable | multilingue | variable (CC-BY-NC en algunos) | safetensors, GGUF |
| Qwen 2.5 32B Instruct | ~32B | 128K (segun version) | multilingue amplio | Apache 2.0 | safetensors, GGUF |

La comparativa con modelos de traduccion dedicados es aproximada: no se dispone de datos de rendimiento de este modelo que permitan una comparacion cuantitativa justa. Su ventaja diferencial es la combinacion de tamano (31B), especializacion JA-EN y ausencia de rechazos; su desventaja es la falta de benchmarks publicados y la ambiguedad de licencia.

## Limitaciones y advertencias

- El proceso de abliteration/decensoring puede degradar capacidades generales y aumentar la produccion de contenido inapropiado; no se han publicado evaluaciones que cuantifiquen esta degradacion.
- Riesgo de alucinacion en traduccion: sin benchmarks, no hay garantia de fidelidad en textos tecnicos o legales.
- Ambiguedad de licencia: los metadatos indican Apache 2.0, pero la model card enlaza a la licencia Gemma 4 de Google, que impone restricciones adicionales de uso comercial. Verificar antes de desplegar en produccion.
- Idiomas limitados a ingles y japones; el rendimiento en castellano no esta garantizado.
- Las cuantizaciones por debajo de IQ3 (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Modelo de vision: para usar la funcionalidad multimodal es necesario descargar los ficheros mmproj del repositorio estatico, no incluidos en el repo i1.
- Sin datos de contexto maximo publicado; asumir valores conservadores hasta verificar con el modelo base.
- El repositorio ocupa 334,8 GB en total por incluir todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-GGUF
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
