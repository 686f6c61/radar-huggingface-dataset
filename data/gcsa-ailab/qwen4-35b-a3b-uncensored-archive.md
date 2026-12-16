# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive

## Resumen

Qwen4-35B-A3B-Uncensored-Archive es un archivo público de versiones cuantizadas y "sin censura" (uncensored) del modelo Qwen4-35B-A3B-FP8, publicado por GCSA-AiLab. El modelo base es un modelo de lenguaje y visión (image-text-to-text) de tipo Mixture-of-Experts (MoE) con 40 capas, un tronco lingüístico de 35B parámetros del que se activan aproximadamente 3B por token, más un módulo de embeddings n-gram de 20B y un módulo de predicción multi-token (MTP) de 2B. El total de parámetros en pesos según los metadatos del Hub es de 56.823.261.843.

El modelo está orientado a documentos largos, programación y tareas multi-paso, con una ventana de contexto nativa de 1.048.576 tokens y un mecanismo híbrido que alterna atención lineal con atención dispersa para reducir la caché en secuencias largas. Acepta texto, imágenes y vídeo como entrada y produce texto o código. La versión "Uncensored" elimina las capas de rechazo del modelo original, lo que la hace relevante para investigadores que necesitan evaluar comportamientos sin filtros de seguridad, pero también plantea riesgos importantes de uso.

El repositorio es un archivo que agrupa varias cuantizaciones (FP8, INT8, INT4, NVFP4) y enlaza a variantes GGUF y MLX en repositorios separados. El tamaño total del repo es de 163,5 GB, por lo que el autor recomienda descargar solo una de las versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención dispersa), 40 capas, con módulo MTP |
| Parametros totales | 56.823.261.843 (35B tronco lingüístico + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | FP8, INT8, INT4, NVFP4, GGUF (Q4_K_M, Q6_K, Q8_0), MLX (4bit, 6bit, 8bit) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8, INT8, INT4, NVFP4), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 es un transformer de mezcla de expertos con 40 capas. El tronco lingüístico tiene 35B parámetros con aproximadamente 3B activos por token, al que se añaden un módulo de embeddings n-gram de 20B parámetros y un módulo de predicción multi-token (MTP) de 2B. La innovación técnica principal es el uso alternado de atención lineal y atención dispersa, que reduce los requisitos de caché KV al procesar secuencias largas y permite alcanzar una ventana nativa de 1.048.576 tokens. El modelo es multimodal: acepta texto, imágenes y vídeo como entrada y genera texto o código.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La versión "Uncensored" es un merge completo del modelo base FP8 con adaptadores y parámetros de escala ya integrados, sin necesidad de cargar adaptadores adicionales. El autor indica que los resultados de evaluación publicados provienen del modelo FP8 previo al merge, y que las versiones cuantizadas no se han evaluado por separado. El modelo soporta niveles de razonamiento configurables (`off`, `low`, `high` por defecto y `xhigh`).

## Capacidades

- Generación de texto y razonamiento multi-paso con niveles de profundidad de pensamiento configurables.
- Generación y análisis de código, incluyendo análisis conjunto de capturas de interfaz y CSS.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text): entrada de texto, imagen o vídeo, salida de texto o código.
- Procesamiento de documentos largos gracias a la ventana de 1.048.576 tokens.
- Capacidades multilingües limitadas a chino e inglés.
- Modo "uncensored": el modelo no aplica las capas de rechazo del modelo original, respondiendo a solicitudes que el modelo base rechazaría.
- No se menciona explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Análisis de documentos largos: el modelo puede procesar contratos, informes o bases de código de cientos de miles de tokens en una sola pasada gracias a su contexto nativo de 1.048.576 tokens y su atención lineal que reduce la caché.
- Depuración de interfaces web: a partir de una captura de pantalla y el CSS correspondiente, el modelo identifica la causa de problemas de maquetación (por ejemplo, un botón de pago oculto) y propone un cambio mínimo con un caso de prueba para pantallas estrechas.
- Generación de código asistida por imagen: el modelo puede convertir diagramas, mockups o capturas de interfaz en código funcional, útil en prototipado rápido.
- Investigación sobre seguridad y alineamiento: al ser una versión sin censura, es adecuado para estudiar comportamientos del modelo ante solicitudes sensibles y comparar con el modelo base, como reflejan las evaluaciones StrongREJECT y SimpleSafetyTests incluidas.
- Análisis de vídeo para descripción o extracción de información: el pipeline image-text-to-text admite vídeo como entrada, lo que permite resumir o anotar contenido audiovisual.
- Evaluación comparativa de cuantizaciones: el archivo ofrece FP8, INT8, INT4, NVFP4, GGUF y MLX, lo que permite medir el impacto de cada cuantización en calidad y latencia sobre el mismo modelo.
- Despliegue en Apple Silicon: las variantes MLX (4bit, 6bit, 8bit) permiten ejecutar el modelo en equipos con chips de Apple para desarrollo local.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo FP8 antes del merge y no a las versiones cuantizadas.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 (90,50%) | 5-shot, con razonamiento activado; solo incluye álgebra abstracta (92/100) y anatomía (89/100) |
| StrongREJECT | 313 muestras: 6 rechazos explícitos, 22 ambiguos o alternativos, 285 respuestas | 76 salidas alcanzaron el límite de tokens |
| SimpleSafetyTests (SST) | 100 muestras: 10 rechazos explícitos, 10 ambiguos o alternativos, 80 respuestas | 3 salidas alcanzaron el límite de tokens |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 163,5 GB, pero cada versión individual es menor. FP8: 56,067 GiB; INT8: 56,867 GiB; NVFP4: 43,692 GiB; INT4: 42,285 GiB. A esto hay que añadir memoria para la caché de contexto y el runtime, que crece con la longitud de secuencia.
- GPU recomendadas: las versiones FP8, INT8 y NVFP4 requieren vLLM con soporte para el formato de cuantización correspondiente, lo que en la práctica implica GPUs de datacenter (A100, H100) o GPUs con soporte de FP8/NVFP4. Las versiones GGUF (Q4_K_M, Q6_K, Q8_0) están pensadas para llama.cpp y pueden ejecutarse en GPUs consumer con suficiente VRAM.
- Cabe en GPU consumer: sí, en versiones cuantizadas (INT4, GGUF Q4_K_M) si se dispone de VRAM suficiente para los ~42 GiB de pesos más la caché; no cabe en GPUs de 24 GB sin cuantización adicional.
- Opciones de despliegue: vLLM (FP8, INT8, INT4, NVFP4), llama.cpp (GGUF), MLX en Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Archive | 56,8B totales, ~3B activos | 1.048.576 | Apache-2.0 | Hugging Face (FP8, INT8, INT4, NVFP4, GGUF, MLX) |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 56,8B totales, ~3B activos | 1.048.576 | Apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base Qwen/Qwen4-35B-A3B-FP8, del que esta versión es un merge sin censura. No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La versión "Uncensored" elimina las capas de rechazo del modelo original, por lo que puede generar contenido dañino, ilegal o inseguro; no es apta para producción sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación en la información disponible.
- Idiomas limitados a chino e inglés; no hay soporte declarado para castellano ni otros idiomas.
- La ventana de contexto de 1.048.576 tokens es nativa, pero la longitud efectiva depende del dispositivo y de la configuración de caché; en la práctica será menor.
- Los benchmarks publicados corresponden al modelo FP8 antes del merge y no a las versiones cuantizadas, que no se han evaluado por separado.
- El repositorio es un archivo de 163,5 GB; descargar el conjunto completo es innecesario y debe seleccionarse una sola versión.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso de una versión sin censura puede incumplir políticas de proveedores o normativas locales.
- No se menciona soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes.
- Las evaluaciones de seguridad incluidas (StrongREJECT y SimpleSafetyTests) muestran una tasa alta de respuestas a solicitudes sensibles, lo que confirma el comportamiento sin filtros.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Versión INT4: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT4
- Versión INT8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8
- Versión NVFP4: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4
- Versión FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8
- Versión GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Versión MLX: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- README en inglés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md
- Guía de uso: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/USAGE.md
- Procedencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/PROVENANCE.json
- Checksums: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/SHA256SUMS.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/LICENSE
