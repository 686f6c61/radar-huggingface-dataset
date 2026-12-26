# Friday937/MC-Wiki-Qwen3.5-4B

## Resumen

MC-Wiki-Qwen3.5-4B es un modelo especializado en consultas enciclopédicas sobre Minecraft (ediciones Java y Bedrock, sin mods ni juegos derivados), desarrollado por Friday937 mediante post-entrenamiento sobre Qwen/Qwen3.5-4B. El objetivo es responder con precisión a preguntas factuales, distinguiendo explicitamente entre versiones y evitando alucinaciones cuando la documentación no cubre un dato.

El modelo parte de una arquitectura multimodal Qwen3.5 de 4.205.751.296 parámetros (4,2B en la torre de lenguaje, 4,67B totales con la torre visual), con la visión congelada al 100 % durante el ajuste. El post-entrenamiento combina un CPT aislado sobre bloques de la wiki de Minecraft con un SFT RAFT bilingüe (zh/en) filtrado por fidelidad, más un reranker auxiliar (BAAI/bge-reranker-v2-m3 ajustado) para pipelines RAG.

Su relevancia reside en la metodología de curación de datos y en la disponibilidad de pesos en BF16 y GGUF (Q8_0, Q6_K) con métricas de degradación por cuantización, lo que permite desplegarlo en GPUs de consumo de 8 GB para consultas en tiempo real durante partidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text), con 24 capas Gated DeltaNet en la torre de lenguaje y torre visual congelada |
| Parametros totales | 4.205.751.296 (metadatos Hub); 4,2B en lenguaje y 4,67B totales segun la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (recomendado y usado en las evaluaciones) |
| Tipos de cuantizacion | BF16, GGUF Q8_0, GGUF Q6_K |
| Idiomas soportados | Chino (zh) e ingles (en), bilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0, Q6_K) |

## Arquitectura y entrenamiento

Se trata de un modelo Qwen3.5 multimodal de 4,2B parámetros en la parte de lenguaje, con 24 capas de tipo Gated DeltaNet cuyo estado recurrente puede arrastrar información entre documentos si los bloques de contexto son demasiado largos. Para mitigarlo, la wiki se troceó en bloques independientes de hasta 3817 caracteres con anclas de [词条] y [章节], evitando el cruce de entidades entre entradas. La torre visual quedó congelada al 100 % y el ajuste se realizó con LoRA (r=64, alpha=64) sobre 248 capas lineales del componente lingüístico.

El entrenamiento se dividió en fases. La Fase 1 (CPT) usó 25.357 bloques de núcleo de la wiki más un 25 % de FineWeb-Edu como replay (20,84M tokens, 1 época, lr=5e-5), reduciendo la perplejidad de validación de 10,21 a 5,30. La Fase 2 (RAFT-SFT) empleó 5.327 ejemplos bilingües filtrados de un total de 8.095 semillas destiladas de Qwen/Qwen3.5-35B-A3B, con gates de trazabilidad numérica y de versión que descartaron el 34,2 %; se añadieron 500 ejemplos de diálogo general (2 épocas, lr=2,5e-5, max_len=2560 con descarte en lugar de truncado). El Stage 3 de DPO se descartó por regresión medida: caída de 74,0 % a 64,0 % en el conjunto anti-confusión de 50 preguntas. Como complemento, se publica un reranker basado en BAAI/bge-reranker-v2-m3 ajustado 2 épocas con negativos duros BM25.

## Capacidades

- Respuesta factual bilingüe (zh/en) sobre Minecraft Java y Bedrock en todas las versiones.
- Distinción explícita entre ediciones cuando el dato diverge (por ejemplo, probabilidades de loot tables o requisitos de encantamiento).
- Rechazo calibrado de temas fuera de alcance (mods de terceros, juegos derivados) y de atributos inexistentes.
- Generación de texto conversacional con multi-turno y system prompt.
- Integración en pipelines RAG con un reranker específico para reducir interferencias entre entradas vecinas.
- Modo de razonamiento desactivable (etiquetas think) para respuestas directas con decodificación greedy.
- Admisión de entradas de imagen según el pipeline image-text-to-text heredado de Qwen3.5 (la torre visual no se reentrenó).

## Casos de uso

- Asistente de jugador durante partida: desplegado en local con GGUF Q6_K y llama.cpp sobre una GPU de 8 GB, responde consultas puntuales de mecánicas, recetas y componentes manteniendo 8192 tokens de contexto para incluir entradas de la wiki.
- Atención al soporte de una comunidad o servidor: con RAG sobre la wiki oficial, el modelo gestiona preguntas de usuarios en chino e inglés distinguiendo versión Java/Bedrock, con frecuentes rechazos correctos frente a preguntas de mods.
- Generación de respuestas para desarrolladores de modpacks: consultas sobre comportamiento vanilla (loot tables, encantamientos, biomas) que sirvan de referencia antes de implementar cambios.
- Autocompletado en herramientas de mapa o calculadora: el modelo actúa como capa explicativa en pipelines que devuelven cifras (por ejemplo, probabilidades de encantamiento) y requieren texto justificativo en dos idiomas.
- Evaluación factual en frontend de wikis: integrado como backend de búsqueda conversacional con el reranker incluido para ordenar fragmentos y evitar mezclas entre entradas con nombres parecidos.
- Clasificación y filtro de entradas de bajo valor: usado de forma auxiliar para detectar preguntas fuera de dominio o peticiones fraudulentas por medio de la tasa medida de rechazo en el conjunto de 20 preguntas trampa (95 %).
- Investigación sobre post-entrenamiento eficiente: los logs, benchmarking JSON y el informe de rewiews permiten reproducir la metodología con solo 20,84M tokens de CPT, útil como caso de estudio para modelos de dominio.

## Benchmarks y rendimiento

| Conjunto | Resultado | Notas |
|---|---|---|
| Validación Stage 2 (Val CE) | 0,7048 | Frente a 0,8676 en v2 (descenso del 18,8 %) |
| Conjunto anti-confusión (50 preguntas) | 86,0 % (43/50) | RAG multientidad + filtro + MatchModel; precisión humana ~90 % |
| Conjunto integral (200 preguntas) | 94,0 % automático / 80,5 % revisado humano | tricky_100: 96,7 %; mc_eval_100: 95,0 %; refusal_20: 95,0 % |
| Conjunto duro probabilidades y loot (25 preguntas) | 76,0 % humano (64,0 % literal) | Verificación manual de cifras finas |
| PPL sobre wiki MC no vista (8K) BF16 | 6,7009 | Referencia base |
| PPL Q8_0 | 6,7081 (+0,11 %) | Coincidencia con Q8_0: línea base |
| PPL Q6_K | 6,7301 (+0,44 %) | Coincidencia con Q8_0: 97,3 % (73/75) |
| Velocidad Q8_0 (RTX 5060 8GB) | 50,4 tok/s | +4,7 GB VRAM para 8K de contexto |
| Velocidad Q6_K (RTX 5060 8GB) | 59,2 tok/s | +3,7 GB VRAM para 8K de contexto |
| Ablación DPO (descartado) | 64,0 % (32/50) | Caída de -22 pp frente a 86,0 % |

## Requisitos de hardware

- BF16: pesos safetensors de 8,68 GB; requiere aproximadamente 17-18 GB de VRAM en inferencia con contexto de 8K (probado en A100-80GB para evaluación interpretativa).
- GGUF Q8_0: 4,17 GB de archivo y +4,77 GB de VRAM adicionales a 8K de contexto; ejecuta a 50,4 tok/s en RTX 5060 de 8 GB.
- GGUF Q6_K: 3,23 GB de archivo y +3,80 GB de VRAM a 8K; ejecuta a 59,2 tok/s en RTX 5060 de 8 GB.
- Caben en GPU de consumo de 8 GB (RTX 3060 8GB, RTX 4060, RTX 5060) con Q6_K o Q8_0 y contexto 8K; en GPUs de 16 GB o superiores sobra margen para mayores contextos.
- Opciones de despliegue: llama.cpp (llama-server con soporte de arquitectura qwen35), transformers con AutoModelForImageTextToText, y endpoints compatibles con la API estándar.
- El reranker asociado (1,10 GB) puede ejecutarse en CPU con <0,3 s para 20 fragmentos.
- Parámetros recomendados de inferencia: temperature=0, repeat_penalty=1.08, reasoning desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MC-Wiki-Qwen3.5-4B (este) | 4,2B (lenguaje) / 4,67B totales | 8192 | Wiki Minecraft Java/Bedrock bilingüe | Apache-2.0 | GGUF y safetensors en HF |
| Qwen/Qwen3.5-4B | 4,2B (lenguaje) | no disponible en los datos | Generalista multimodal | no disponible en los datos | HF |
| Qwen/Qwen3.5-35B-A3B (profesor de destilación) | 35B totales / A3B activos | no disponible en los datos | Generalista MoE | no disponible en los datos | HF |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | Reranker multilingüe | no disponible en los datos | HF (base del reranker incluido) |

## Limitaciones y advertencias

- Cobertura restringida a Minecraft Java y Bedrock vanilla; fuera de ese dominio la calidad se degrada y el modelo debe rechazar (aunque la tasa humana de acierto en 200 preguntas fue 80,5 %).
- Solo soporta chino e inglés; no hay garantía de calidad en otros idiomas.
- Riesgo de confusión entre entradas de nombres parecidos: la precisión se eleva con el reranker incluido y con inyección de múltiples entidades; un RAG de consulta única acusó 12 pp menos de acierto.
- El modelo puede perder precisión en cifras muy finas si se cuantiza a Q6_K en modo cerrado (el ejemplo citado en la card lo demuestra); Q8_0 es preferible para consultas sin contexto.
- Las respuestas se apoyan en datos de la wiki; ideas falsas sobre características inexistentes (rumores, mods) requieren una instrucción de sistema restrictiva.
- El modelo hereda los sesgos de Qwen3.5 y no ha recibido filtrado adicional de seguridad más allá del SFT y del replay de FineWeb-Edu.
- La licencia Apache-2.0 permite uso comercial; conviene revisar los términos de los datos y del modelo base por separado.
- Los resultados informados son auto-reportados por el autor y las métricas humanas no son reproducibles sin el detalle del informe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Friday937/MC-Wiki-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo profesor citado: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Reranker base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Informe de post-entrenamiento (dentro del repo): reports/report.md y reports/report.html
- Registros de entrenamiento y benchmarks: directorios benchmarks/ y training_logs/ del repositorio
