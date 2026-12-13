# mradermacher/Kvark-Sparkle-1.5-27B-GGUF

## Resumen

Kvark-Sparkle-1.5-27B es un modelo de lenguaje de 27.320.697.856 parámetros (unos 27,3 mil millones) desarrollado por Egzakta y distribuido en formato GGUF por mradermacher. Se presenta como un modelo orientado al razonamiento eficiente, con etiquetas que apuntan a casos de uso de agentes de código, RAG agéntico y razonamiento multi-paso. La model card lo etiqueta con el identificador "qwen3.8" y "mtp", lo que sugiere una base arquitectónica derivada de la familia Qwen, aunque no se detalla la arquitectura exacta en la información disponible.

El modelo destaca por su enfoque multilingüe en lenguas balcánicas: además del inglés, declara soporte para serbio (sr), croata (hr), bosnio (bs), búlgaro (bg), esloveno (sl) y macedonio (mk). Esta cobertura es poco habitual en modelos de su tamaño y lo convierte en una opción relevante para aplicaciones en la región de los Balcanes.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas. La versión GGUF publicada por mradermacher incluye un conjunto amplio de cuantizaciones estáticas (desde Q2_K hasta Q8_0, además de IQ4_XS) y archivos mmproj para capacidades multimodales, lo que facilita el despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base derivada de Qwen, segun etiqueta "qwen3.8"; detalles no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K (estaticas); versiones imatrix en repo i1-GGUF |
| Idiomas soportados | en, sr, hr, bs, bg, sl, mk |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Las etiquetas de la model card indican "qwen3.8" y "mtp" (probablemente multi-token prediction), lo que sugiere una arquitectura transformer derivada de la familia Qwen con alguna forma de predicción multi-token. El modelo base es Egzakta/Kvark-Sparkle-1.5-27B, del que no se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO.

La model card del repositorio GGUF es una plantilla de cuantización generada por mradermacher: no incluye información sobre el proceso de entrenamiento, innovaciones técnicas como decodificación especulativa o atención lineal, ni detalles sobre la composición de datos. Los tags "reasoning" y "efficient-reasoning" sugieren un entrenamiento orientado a cadenas de razonamiento, pero no se aportan especificaciones técnicas concretas.

## Capacidades

- Generación de texto conversacional en inglés y lenguas balcánicas (serbio, croata, bosnio, búlgaro, esloveno y macedonio).
- Razonamiento multi-paso y razonamiento eficiente (según tags "reasoning" y "efficient-reasoning").
- Agentes de código ("coding-agents"): soporte previsto para tareas de programación agéntica.
- RAG agéntico ("agentic-rag"): orientado a recuperación aumentada con razonamiento iterativo.
- Capacidades multimodales: el repositorio incluye archivos mmproj (Q8_0 y f16), lo que indica soporte de entrada visual en el modelo base, aunque no se detalla el alcance.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües limitadas a los siete idiomas declarados; no se indica cobertura adicional.
- Modo de razonamiento explícito (thinking mode): no confirmado en la documentación disponible.

## Casos de uso

- Atención al cliente en lenguas balcánicas: el modelo cubre serbio, croata, bosnio, búlgaro, esloveno y macedonio, lo que permite desplegar un único modelo para soporte multi-país en la región sin necesidad de modelos específicos por idioma.
- RAG agéntico sobre documentación corporativa: la etiqueta "agentic-rag" sugiere que el modelo está entrenado para iterar sobre recuperaciones, reformular consultas y sintetizar respuestas a partir de fragmentos recuperados, adecuado para bases de conocimiento internas.
- Asistentes de código en pipelines de CI/CD: con la etiqueta "coding-agents", puede integrarse en flujos de revisión de código, generación de tests o resolución de incidencias, aunque la ausencia de benchmarks publicados obliga a validación previa.
- Análisis de documentos con componente visual: gracias a los archivos mmproj incluidos, puede procesar imágenes junto a texto en tareas de extracción de información o descripción de capturas.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (17,1 GB) y Q4_K_S (16,0 GB) permiten ejecución en GPUs de 24 GB (RTX 3090/4090) o en configuraciones con RAM suficiente mediante llama.cpp.
- Procesamiento por lotes en servidores sin GPU dedicada: la cuantización Q2_K (11,4 GB) y Q3_K_S (12,4 GB) posibilitan inferencia en CPU con requisitos de memoria moderados, útil para tareas de clasificación o generación no crítica.
- Investigación en razonamiento eficiente: el tag "efficient-reasoning" lo hace candidato para experimentos sobre cadenas de razonamiento con coste computacional reducido, comparándolo con modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, pesos + overhead de contexto):
  - Q8_0: ~29,2 GB de pesos; requiere ~32 GB de VRAM (A100 40GB, RTX A6000, 2x RTX 4090).
  - Q6_K: ~22,6 GB; requiere ~24-26 GB (RTX 3090/4090 24GB con contexto corto, A5000 24GB).
  - Q5_K_M: ~19,8 GB; requiere ~22 GB (RTX 3090/4090 24GB).
  - Q4_K_M: ~17,1 GB; requiere ~19-20 GB (RTX 3090/4090 24GB, RTX 4080 16GB con contexto reducido).
  - Q4_K_S: ~16,0 GB; requiere ~18 GB.
  - IQ4_XS: ~15,8 GB; requiere ~18 GB.
  - Q3_K_L: ~15,1 GB; requiere ~17 GB.
  - Q3_K_M: ~13,8 GB; requiere ~16 GB (RTX 4080 16GB).
  - Q3_K_S: ~12,4 GB; requiere ~14 GB (RTX 4070 Ti 12GB con contexto corto).
  - Q2_K: ~11,4 GB; requiere ~13 GB (RTX 4070 12GB con contexto muy reducido).
- GPU recomendadas: A100 40GB o H100 para Q8_0 con contexto largo; RTX 3090/4090 para Q4_K_M y Q5_K_M; RTX 4080/4070 Ti para cuantizaciones Q3.
- Cabe en GPU de consumo: sí, desde Q4_K_M en adelante en GPUs de 24 GB; Q3 en GPUs de 16 GB; Q2 en GPUs de 12 GB con contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI (no confirmado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. La información proporcionada no incluye métricas de rendimiento ni detalles de arquitectura comparables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kvark-Sparkle-1.5-27B | 27,3B | no disponible | Apache 2.0 | GGUF, safetensors | Multilingüe balcánico, tags de razonamiento y agentes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar |

## Limitaciones y advertencias

- No se han publicado benchmarks: no es posible evaluar su rendimiento objetivo frente a otros modelos de 27B sin pruebas propias.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; la ausencia de datos de entrenamiento impide estimar su calibración.
- Sesgos conocidos: no documentados en la información disponible; la cobertura multilingüe balcánica puede introducir sesgos regionales no evaluados.
- Contexto: no se especifica la longitud máxima de contexto, lo que impide planificar aplicaciones con ventanas largas sin validación empírica.
- Idiomas: fuera de los siete declarados, el rendimiento no está garantizado; el castellano no figura entre los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en el repo GGUF; conviene revisar la licencia del modelo original Egzakta/Kvark-Sparkle-1.5-27B.
- Capacidades multimodales: los archivos mmproj están presentes, pero no se documenta el alcance ni la calidad del soporte visual.
- Tool calling y modo de razonamiento: no confirmados explícitamente; requieren validación antes de usarlos en producción.
- Fecha de creación del repositorio: 2026-12-10, lo que puede indicar un modelo reciente con poca validación comunitaria (2740 descargas, 0 likes).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kvark-Sparkle-1.5-27B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Kvark-Sparkle-1.5-27B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Kvark-Sparkle-1.5-27B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
