# mradermacher/Tenet-8B-Qwen3-Unslop-v2-i1-GGUF

## Resumen

Tenet-8B-Qwen3-Unslop-v2-i1-GGUF es la versión cuantizada en formato GGUF del modelo Tenet-8B-Qwen3-Unslop-v2, desarrollado originalmente por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) construido sobre la arquitectura Qwen3, orientado a razonamiento, uso de herramientas (tool calling), generación de código y flujos agénticos. La variante "Unslop-v2" y las etiquetas asociadas (abliterated, uncensored) indican que ha sido ajustado para reducir respuestas evasivas o excesivamente restrictivas, y las etiquetas grpo, fp8 y vllm sugieren un entrenamiento con refuerzo y despliegue optimizado.

El modelo base incorpora capacidades de "thinking mode" (razonamiento explícito) y está diseñado para escenarios multilingües en inglés, chino y ruso. Esta versión concreta es una cuantización de tipo imatrix (i1) que ofrece un abanico muy amplio de niveles de compresión, desde IQ1_S (2,2 GB) hasta Q6_K (6,8 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo hasta servidores.

Su relevancia actual radica en que combina un tamaño de 8B manejable, licencia Apache-2.0 permisiva para uso comercial, soporte de tool calling y razonamiento, y un ecosistema de cuantizaciones que facilita la inferencia local con llama.cpp u Ollama. Es una opción interesante para desarrolladores que necesitan un modelo agéntico desplegable en local sin depender de APIs externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (según etiquetas del modelo base) |
| Parámetros totales | 8.190.735.360 (~8,19 B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only, según se desprende de las etiquetas y del nombre del modelo base (mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2). El número exacto de capas, dimensiones ocultas, cabezas de atención y longitud de contexto nativa no se detallan en la información proporcionada. Las etiquetas indican el uso de GRPO (Group Relative Policy Optimization) para el ajuste por refuerzo, lo que sugiere un entrenamiento posterior orientado a mejorar el razonamiento y la adherencia a instrucciones.

El proceso de cuantización emplea el método imatrix (importance matrix) de llama.cpp, que genera cuantizaciones ponderadas de mayor calidad que las estáticas equivalentes. Los datasets citados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que apunta a un entrenamiento con datos de contraste, evaluación tipo arena y tareas de SQL con refuerzo. El modelo base está marcado como "abliterated" y "uncensored", lo que implica una modificación de las capas de rechazo para reducir negativas a responder. No se dispone de información sobre el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito con modo "thinking" (etiqueta reasoning/thinking).
- Generación y asistencia de código (etiqueta coding).
- Tool calling y function calling (etiqueta tool-use).
- Flujos agénticos y razonamiento multi-paso (etiqueta agentic).
- Capacidades multilingües limitadas a inglés, chino y ruso.
- Comportamiento "uncensored"/"abliterated": menor tendencia a rechazar peticiones.
- Compatibilidad con despliegue en vLLM y OpenRouter según etiquetas.
- Soporte de formato FP8 en el modelo base (etiqueta fp8).

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletar, revisar y generar código, aprovechando su etiqueta coding y su tamaño de 8B que cabe en GPUs de consumo con cuantización Q4_K_M (5,1 GB).
- Agente autónomo con tool calling: gracias a su soporte de function calling y razonamiento multi-paso, puede orquestar llamadas a APIs, consultas a bases de datos y ejecución de tareas encadenadas en un bucle agéntico.
- Automatización de consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en tareas de SQL; puede usarse para generar y depurar consultas en asistentes de BI o herramientas internas.
- Chatbot de atención al cliente sin filtros excesivos: la variante "uncensored" y "unslop" reduce respuestas evasivas, útil en dominios donde se requiere franqueza (soporte técnico, legal informativo), aunque con las cautelas oportunas.
- Razonamiento asistido en investigación: el modo thinking permite generar cadenas de razonamiento para análisis de problemas, resolución de acertijos lógicos o descomposición de tareas complejas.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (2,6-4,0 GB) permiten ejecutar el modelo en GPUs de 4-6 GB o incluso en CPU con llama.cpp, habilitando prototipado rápido en portátiles.
- Evaluación comparativa de modelos abliterated: útil para investigadores que estudian el efecto de la eliminación de capas de rechazo en la calidad y seguridad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - i1-IQ1_S: ~2,2 GB de pesos; VRAM total ~3-4 GB con contexto moderado.
  - i1-IQ2_M: ~3,2 GB; VRAM total ~4-5 GB.
  - i1-IQ3_M: ~4,0 GB; VRAM total ~5-6 GB.
  - i1-Q4_K_M: ~5,1 GB; VRAM total ~6-8 GB (recomendado para calidad/velocidad).
  - i1-Q5_K_M: ~6,0 GB; VRAM total ~8-9 GB.
  - i1-Q6_K: ~6,8 GB; VRAM total ~9-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q6; A100/H100 para despliegue en FP16/BF16 o vLLM con alta concurrencia.
- ¿Cabe en GPU de consumo? Sí: las cuantizaciones Q4_K_M y superiores caben en GPUs de 8-12 GB; las IQ2/IQ3 caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (para el modelo base en safetensors/FP8), TGI (para el base). El formato GGUF es directamente compatible con llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Qwen3-Unslop-v2-i1-GGUF | ~8,19 B | No disponible | Apache-2.0 | GGUF | Modelo abliterated/uncensored, tool calling, thinking |
| Qwen3-8B (base oficial) | ~8 B | No disponible en esta ficha | Apache-2.0 (según familia Qwen3) | safetensors, GGUF | Modelo original sin modificar; referencia de calidad |
| Llama 3.1 8B Instruct | ~8 B | 128 K (según ficha oficial) | Llama 3.1 Community License | safetensors, GGUF | Alternativa popular con contexto largo |
| Mistral 7B Instruct | ~7,2 B | 32 K (según ficha oficial) | Apache-2.0 | safetensors, GGUF | Alternativa ligera con licencia permisiva |

La comparación de rendimiento con estos modelos no puede establecerse sin datos de benchmarks publicados para Tenet-8B-Qwen3-Unslop-v2.

## Limitaciones y advertencias

- El modelo está marcado como "abliterated" y "uncensored", lo que implica que puede generar contenido que otros modelos rechazarían; requiere moderación adicional en producción.
- Riesgo de alucinación inherente a los modelos de 8B; no se han publicado evaluaciones de fidelidad.
- Idiomas limitados a inglés, chino y ruso; el castellano no está declarado como soportado, por lo que su rendimiento en español es incierto.
- Longitud de contexto no documentada en la información disponible; no asumir ventanas largas sin verificación.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), el modelo base contiene modificaciones (abliterated) que pueden plantear riesgos reputacionales o de cumplimiento en sectores regulados.
- Las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- No hay garantías de soporte ni mantenimiento por parte del cuantizador; verificar la integridad de los archivos GGUF antes de desplegar.
- El repositorio tiene 0 likes y 3949 descargas, lo que sugiere poca validación comunitaria; conviene realizar pruebas propias antes de adoptarlo.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/Tenet-8B-Qwen3-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-8B-Qwen3-Unslop-v2-GGUF
- Página de overview del cuantizador: https://hf.tst.eu/model#Tenet-8B-Qwen3-Unslop-v2-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
