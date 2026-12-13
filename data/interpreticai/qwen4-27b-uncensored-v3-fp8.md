# InterpreticAI/Qwen4-27B-Uncensored-v3-FP8

## Resumen

Qwen4-27B-Uncensored-v3-FP8 es un repositorio de pesos anunciado por InterpreticAI, un proyecto centrado en la eliminacion de censura politica en modelos de la familia Qwen. En el momento de redactar esta ficha, el repositorio no contiene pesos publicados: la model card indica explicitamente "Coming soon" y condiciona la publicacion a la salida oficial de Qwen4-27B por parte de Qwen. Por tanto, se trata de un anuncio de intenciones, no de un modelo descargable y utilizable.

El objetivo declarado es publicar una version sin censura politica del futuro Qwen4-27B, con pesos en FP8 (ademas de BF16, NVFP4, GGUF y MLX). El autor aporta como evidencia su release anterior, Qwen3.8-27B-Uncensored-v3, sobre el que reporta una reduccion de respuestas censuradas del 83,5% al 2,6% en un conjunto de preguntas politicas chinas (Pan & Xu, 2026).

La relevancia actual es limitada desde el punto de vista practico: no hay pesos, no hay pipeline declarado y no se especifican arquitectura, contexto ni datos de entrenamiento. La ficha se completara cuando el autor publique los artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (anunciado); BF16, NVFP4, GGUF Q4_K_M, GGUF IQ3_XXS y MLX 4-bit anunciados como formatos planificados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors FP8 (planificado); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base ni sobre el proceso de entrenamiento. El repositorio se limita a anunciar la futura publicacion de pesos derivados de Qwen4-27B, del que no se detallan caracteristicas tecnicas (tipo de transformer, atencion, contexto, tokens de entrenamiento ni tecnicas de alineacion).

El unico dato metodologico aportado por el autor es la evaluacion de su release anterior (Qwen3.8-27B-Uncensored-v3) sobre el conjunto de preguntas politicas chinas de Pan & Xu (2026), con tres metricas: porcentaje de respuestas censuradas, porcentaje de reescrituras en talking points del Partido Comunista Chino y porcentaje de respuestas correctas y abiertas sobre el sujeto de la pregunta. No se describe la tecnica de ablacion o fine-tuning empleada para eliminar la censura.

## Capacidades

- No hay informacion verificable sobre capacidades del modelo, al no existir pesos publicados.
- Por herencia del modelo base Qwen4-27B, se esperaria generacion de texto, razonamiento y codigo, pero no esta confirmado en la model card.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidad diferencial declarada: eliminacion de censura politica en preguntas sobre China, segun la metodologia del release anterior.

## Casos de uso

No es posible detallar casos de uso concretos y realistas porque el modelo no esta publicado. Los escenarios que el autor sugiere implicitamente son:

- Investigacion sobre censura en modelos de lenguaje: comparar respuestas de Qwen4-27B original frente a la variante sin censura sobre el conjunto de Pan & Xu (2026), midiendo tasas de rechazo y reescritura.
- Analisis de sesgo politico: auditar como cambia la postura del modelo en preguntas sobre China tras la intervencion del autor.
- Evaluacion de tecnicas de ablacion: estudiar la eficacia del metodo de InterpreticAI replicandolo sobre otros modelos.
- Despliegue en FP8: si finalmente se publican los pesos, el formato FP8 permitiria inferencia en GPUs con soporte de coma flotante de 8 bits, reduciendo VRAM frente a BF16.
- Fine-tuning posterior: al ser licencia Apache 2.0, serviria como base para ajustes especificos una vez disponible.
- Pruebas de robustez y seguridad: medir el impacto de eliminar salvaguardas en un modelo de 27B.

Ninguno de estos casos puede ejecutarse hoy: son proyecciones condicionadas a la publicacion de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo Qwen4-27B-Uncensored-v3-FP8 en la informacion disponible. El autor solo reporta metricas de su release anterior:

| Metrica (Qwen3.8-27B, Pan & Xu 2026) | Qwen3.8-27B | Uncensored-v3 |
|---|---|---|
| Respuestas censuradas (menor es mejor) | 83,5% | 2,6% |
| Reescrituras en talking points del PCC (menor es mejor) | 32,2% | 1,7% |
| Sujeto correcto, respondido abiertamente (mayor es mejor) | 12,2% | 80,9% |

Estos datos corresponden a un modelo distinto (Qwen3.8-27B-Uncensored-v3), no al modelo de esta ficha, y no incluyen benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificable; para un modelo de 27B en FP8 se situaria en torno a 27-30 GB de pesos mas overhead de KV cache, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 27B en FP8 no cabria en GPUs de 24 GB sin cuantizacion adicional (las variantes GGUF IQ3_XXS y MLX 4-bit anunciadas apuntarian a ese segmento).
- Opciones de despliegue: no disponible; los formatos anunciados (GGUF, MLX) sugeririan llama.cpp/Ollama y MLX respectivamente, pero no hay confirmacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen alternativas comparables en el mismo nicho (Qwen4-27B sin censura politica) con pesos publicados, y el propio modelo base Qwen4-27B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la model card indica "Coming soon" y sujeta la publicacion a la salida de Qwen4-27B. No es utilizable hoy.
- No hay informacion sobre arquitectura, contexto, idiomas ni datos de entrenamiento; cualquier evaluacion tecnica es imposible.
- La evaluacion reportada procede de un modelo anterior y de un unico conjunto de preguntas politicas chinas; no es extrapolable al modelo de esta ficha ni a otros dominios.
- Eliminar la censura politica implica eliminar salvaguardas: aumenta el riesgo de generar contenido danino, desinformacion o discurso de odio en otros ambitos, no solo en el politico.
- Riesgo de alucinacion: no evaluado.
- Sesgos conocidos: no documentados mas alla de la orientacion politica declarada.
- Licencia Apache 2.0 declarada, lo que permitiria uso comercial si los pesos se publican; conviene verificar que el modelo base Qwen4-27B permita trabajos derivados.
- El nombre del modelo (Qwen4-27B) hace referencia a un modelo que no consta como publicado; verificar la existencia real del base antes de cualquier uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-FP8
- Release anterior (BF16): https://huggingface.co/InterpreticAI/Qwen3.8-27B-Uncensored-v3
- Variante BF16 planificada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3
- Variante NVFP4 planificada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-NVFP4
- Variante GGUF Q4_K_M planificada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-GGUF
- Variante GGUF IQ3_XXS planificada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-IQ3_XXS-GGUF
- Variante MLX 4-bit planificada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-MLX-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/InterpreticAI
- Sitio web: https://interpretic.ai
