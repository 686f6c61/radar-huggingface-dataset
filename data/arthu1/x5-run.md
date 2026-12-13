# arthu1/X5-run

## Resumen

X5-run es un repositorio de artefactos de entrenamiento (no un modelo publicado y listo para uso) correspondiente al piloto "Wind Flame 2.0" del autor arthu1. Contiene un checkpoint de tipo transformer con atención dispersa, un almacén de conocimiento (knowledge store) con recuperación por lector KB, slices de tokens para las fases de anneal y cool-down, datos de SFT y RL, y el código que los generó. El repositorio ocupa 15,7 GB y se presenta como un staging privado, no como un modelo final destinado a inferencia directa.

El checkpoint tiene una configuración declarada de d=1536, L=27, con capas de atención en las posiciones 5, 11, 17 y 23, bloques retro en 7-10 y un lector de knowledge base tras el bloque 12. El entrenamiento combina datos web (Ultra-FineWeb-L3), matemáticas sintéticas (UltraData-Math), trazas de agentes Jupyter, Stack Exchange y la Biblia King James, además de datos de SFT generados por GLM-5.3 y mezclas de Dolly-15k, OASST2 y MBPP.

Su relevancia es limitada para el público general: no hay model card de uso, no hay benchmarks publicados, no hay pesos en formato estándar (safetensors/GGUF) y la licencia es "other" con una procedencia de datos compleja. Es útil como referencia para quienes investigan arquitecturas híbridas con recuperación externa y pipelines de anneal/SFT/RL, pero no como un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención dispersas (5, 11, 17, 23), bloques retro (7-10) y lector de knowledge base tras el bloque 12 |
| Parametros totales | no disponible (d=1536, L=27; el recuento exacto no se declara) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | other |
| Formato de pesos | checkpoint PyTorch (`ckpt/ckpt.pt`) con argumentos en `ckpt/args.txt`; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint sigue una arquitectura transformer con un patrón de atención no uniforme: solo cuatro capas (5, 11, 17 y 23) llevan atención, mientras que los bloques 7-10 son bloques "retro" y tras el bloque 12 se inserta un lector de knowledge base que recupera fragmentos de un almacén externo tokenizado con ids de SmolLM2. El almacén (`kb/`) usa chunks de 64 tokens con metadatos de longitud, documento y fuente, y una tabla de frecuencia documental (`df.u32`). Las fuentes del KB son Stack Exchange (se_ml, so_ml), trazas de agentes Jupyter y la Biblia King James; se eliminaron `arxiv_ml` y `code_mlstack` en una limpieza posterior.

El pipeline de entrenamiento se organiza en fases: anneal (con slices de tokens en `data/cd/` y un plan en `data/stage_plan.json`), cool-down, SFT y un piloto de RL. Los datos de SFT combinan filas generadas por GLM-5.3 (filtradas), Dolly-15k, primeros turnos de OASST2, MBPP, matemáticas generadas programáticamente (`mathgen.py`) y filas templadas de saludos y herramientas. También hay SFT de edición de código con spans enmascarados y verificación en sandbox (`data/sft_edit/`). No se documentan detalles de RLHF/DPO más allá de la existencia de `rl_an.jsonl` y `rl_build_an.py`.

## Capacidades

- Generación de texto y respuestas conversacionales, a partir de los datos de SFT de chat (GLM-5.3, Dolly, OASST2).
- Razonamiento matemático y aritmética exacta, con datos programáticos generados y verificados en Python.
- Edición de código con spans enmascarados y verificación en sandbox, orientada a corrección de bugs.
- Recuperación aumentada mediante lector de knowledge base sobre un almacén tokenizado propio.
- Posible soporte de tool calling y filas de herramientas, aunque no se documenta el formato ni la interfaz.
- Capacidades multilingües: no disponibles; los datos son predominantemente en inglés.
- No se declaran modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Investigación de arquitecturas con atención dispersa: el checkpoint permite estudiar cómo afecta el patrón de atención en capas concretas al rendimiento en tareas de lenguaje, comparándolo con un transformer denso equivalente.
- Estudio de recuperación externa: el lector KB tras el bloque 12 y el almacén tokenizado sirven para experimentar con RAG integrado en el modelo en lugar de en el prompt.
- Reproducción de pipelines de anneal y cool-down: los slices de tokens y `stage_plan.json` permiten replicar las fases de entrenamiento y medir su impacto.
- Evaluación de SFT de edición de código: los ficheros `eval_fix.jsonl` y `eval_write.jsonl` (split de test de MBPP, nunca entrenado) permiten medir corrección de bugs de forma controlada.
- Análisis de procedencia y licencias de datos: el repositorio documenta fuentes y licencias de cada slice, útil para auditar pipelines de datos.
- Prototipado de asistentes con recuperación sobre documentación técnica: el KB con Stack Exchange y trazas Jupyter puede adaptarse a un dominio concreto para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el checkpoint ocupa parte de los 15,7 GB del repositorio, pero el tamaño exacto del modelo no se declara.
- GPU recomendadas: no disponible; por la configuración (d=1536, L=27) probablemente quepa en GPU de consumo con suficiente memoria, pero no hay confirmación.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no se documentan; el formato `ckpt.pt` requeriría conversión a safetensors o GGUF para usarse con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables publicados con esta configuración exacta (atención dispersa, bloques retro y lector KB integrado) ni el autor proporciona referencias de comparación.

## Limitaciones y advertencias

- No es un modelo listo para uso: es un repositorio de staging con checkpoint, datos y código, sin model card de inferencia ni instrucciones de despliegue.
- Licencia "other" sin texto completo en la información disponible; el uso comercial no está claro y requiere revisión legal.
- Procedencia de datos compleja: incluye contenido CC-BY-SA de Stack Exchange sin atribución por publicación reproducible, trazas generadas por modelos (Qwen3, GLM-5.3) cuya licencia de los prompts es desconocida, y texto web de licencia ODC-By.
- Riesgo de alucinación y sesgos: no evaluado; no hay benchmarks ni análisis de sesgos publicados.
- Idiomas: no se declaran capacidades multilingües; el entrenamiento es mayoritariamente en inglés.
- Contexto: longitud no documentada, lo que impide planificar su uso en conversaciones largas.
- Los datos sintéticos de GLM-5.3 y las trazas Jupyter pueden introducir sesgos y errores de los modelos generadores.
- No hay garantías de calidad: el propio autor marca como "unknown" varios extremos del pipeline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arthu1/X5-run
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
