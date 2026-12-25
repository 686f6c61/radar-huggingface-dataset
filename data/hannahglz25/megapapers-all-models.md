# hannahglz25/megapapers-all-models

## Resumen

`megapapers-all-models` es un repositorio experimental publicado por el usuario de Hugging Face hannahglz25 que agrupa, en un único espacio de 302,9 GB, decenas de checkpoints de modelos base de distintos tamaños, todos ellos sometidos a un proceso de *continued pretraining* (CPT) con contexto extendido de 65.536 tokens sobre variantes del dataset `megapapers`. El objetivo del proyecto es puramente de investigación: comprobar si agrupar papers científicos junto con las referencias que citan (y en qué orden) mejora la capacidad de contexto largo más que empaquetar los mismos papers sin esa estructura. Ninguno de los modelos está ajustado con instrucciones.

El repositorio cubre cuatro familias de modelos base: OLMo 3 7B de AllenAI (10 ejecuciones CPT más 3 checkpoints oficiales de referencia), SmolLM3 3B de Hugging Face (9 ejecuciones), Olmicro 275M (9 ejecuciones) y Olmicro 2.7B (9 ejecuciones). Dentro de cada familia todas las ejecuciones parten del mismo checkpoint y usan la misma receta; la única variable que cambia es la variante de datos de entrenamiento.

La relevancia es doble. Por un lado, ofrece un banco de pruebas reproducible sobre cómo el orden y la estructura de los documentos largos (citing-first, citing-last, concatenación aleatoria, con *thoughts* intermedias o con reescritura) afectan al rendimiento en contexto largo. Por otro lado, pone a disposición checkpoints base de 275M a 7B entrenados a 64K de contexto con licencia Apache 2.0, útiles para quien necesite modelos pequeños con ventana larga sin pasar por un ajuste propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familias OLMo 3, SmolLM3 y Olmicro, heredadas de sus repos base) |
| Parametros totales | 275M, 2.7B, 3B y 7B según la familia |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | 65.536 tokens (entrenamiento CPT); ventana efectiva depende del modelo base |
| Tipos de cuantizacion | No disponible (solo se documenta carga en bfloat16; los pesos están en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los modelos son transformers decoder-only estándar, sin mezcla de expertos, heredados de OLMo 3 7B, SmolLM3 3B, Olmicro 275M y Olmicro 2.7B. No se introducen cambios arquitectónicos: las configuraciones CPT mantienen el escalado RoPE YaRN bajo `rope_parameters`, de modo que hace falta `transformers >= 5` para OLMo 3 7B (exportado y evaluado con 5.15.1) y `>= 4.53` para SmolLM3 3B. Olmicro 275M y 2.7B se entrenaron con *document masking*.

Todos los runs parten de checkpoints previos a la fase de contexto largo de cada familia: OLMo 3 7B desde `stage2-step47684` (fin de mid-training), SmolLM3 3B desde `stage3-step-4720000` (fin de pretraining) y las dos variantes de Olmicro desde el final de *stage 2*. Cada ejecución entrena una época sobre la partición de entrenamiento de una variante del dataset `megapapers`, con secuencias empaquetadas a 65.536 tokens, separador `"\n\n"` entre papers y token de fin de texto al final de cada fila. El volumen total por run oscila entre 1,12B y 2,01B tokens según la variante (con tokenizador de OLMo) y los pasos de entrenamiento entre 538 y 961 para OLMo 3 7B/Olmicro y entre 472 y 847 para SmolLM3 3B. No se aplicó RLHF ni DPO: son modelos base sin alineamiento por preferencias.

Las variantes de datos comparan estrategias de estructura documental: `independent-shuffled` (control con cada paper como fila independiente), `concat-random` (tres papers no relacionados concatenados), las combinaciones citing-first/citing-last con papers citados de impacto alto, medio, bajo o referencias aleatorias, `high-impact-citing-last-thoughts` (con etiquetas think generadas por un LLM antes de cada paper explicando la conexión con el siguiente) y `high-impact-citing-last-rewrite` (papers reescritos por un LLM como documento autocontenido, ~59 % de los tokens originales). Además, OLMo 3 7B incluye una variante de control con `dolma3_longmino_mix-50B-1025` de AllenAI.

## Capacidades

- Generación de texto autoregresiva en modo base (sin ajuste instructivo).
- Procesamiento de contexto largo de hasta 65.536 tokens entrenados explícitamente mediante CPT, con escalado YaRN en las configuraciones CPT.
- Distintos tamaños (275M, 2.7B, 3B, 7B) para experimentar con la relación entre tamaño y habilidad de contexto largo.
- Reproducción de experimentos controlados: comparación directa entre variantes de datos con receta idéntica.
- Checkpoints oficiales de OLMo 3 y SmolLM3 pueden consultarse por separado para comparar contra el punto de partida original.
- No se documenta soporte de tool calling, agentes, visión, audio, razonamiento multilingüe ni modo thinking.

## Casos de uso

- Investigación sobre contexto largo: comparar el impacto de structure-aware vs. packed documents en benchmarks de ventana amplia, usando los checkpoints como controles emparejados.
- Estudios de continued pretraining a pequeña escala: validar recetas de CPT a 64K sobre modelos de 275M–7B sin coste de entrenamiento desde cero.
- Experimentos de ordenamiento documental: probar si colocar primero la evidencia (cited papers) o la conclusión (citing paper) afecta a tareas de question answering sobre documentos largos.
- Aprendizaje curricular en corpus científicos: usar `high-impact-citing-last-thoughts` como ejemplo de currículo con narrativa explícita entre documentos.
- Evaluación de resúmenes largos: modelos base de 64K como punto de partida para pipelines de summarization de review papers.
- Base para fine-tuning específico: partir de un checkpoint con 64K reales y licencia Apache 2.0 para tareas downstream cuando el presupuesto no permite entrenamiento extendido.
- Reproducibilidad académica: replicar el estudio con los mismos hashes de datos y pasos por variante documentados en la model card.
- Despliegue de modelos pequeños con contexto largo en entornos limitados (las variantes Olmicro 275M y 2.7B permiten probar ventanas de 64K en hardware muy modesto, aunque con capacidad lingüística reducida).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (bfloat16): ~0,55 GB para Olmicro 275M (más margen de activaciones y KV cache), ~5,4 GB para Olmicro 2.7B, ~6 GB para SmolLM3 3B y ~14 GB para OLMo 3 7B. A longitudes de 64K la KV cache crece proporcionalmente al contexto, por lo que hay que sumar varios GB adicionales.
- GPU recomendadas: OLMo 3 7B y SmolLM3 3B caben en una RTX 4090 (24 GB) sólo si el contexto se limita o se cuantiza; para 64K en fp16/bf16 se recomienda A100 40/80 GB o H100. Olmicro 2.7B y 275M pueden ejecutarse en GPU consumer de 8–16 GB.
- Opciones de despliegue: al ser modelos `transformers` con pesos safetensors, se cargan con `AutoModelForCausalLM`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Tarifa estimada de descarga: el repo completo ocupa 302,9 GB; conviene descargar una única subcarpeta con `hf download ... --include`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de entrenamiento | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hannahglz25/megapapers-all-models (OLMo 3 7B CPT) | 7B | 65.536 | Apache 2.0 | Hugging Face | CPT sobre variantes de megapapers |
| allenai/Olmo-3-1025-7B (oficial) | 7B | no disponible | Apache 2.0 | Repo de AllenAI | Referencia de partida y de stage 3 |
| HuggingFaceTB/SmolLM3-3B | 3B | no disponible | Apache 2.0 | Repo de Hugging Face | Modelo base oficial |
| allenai/olmicro-275m-base | 275M | no disponible | Apache 2.0 | Repo de AllenAI | Modelo base oficial |

## Limitaciones y advertencias

- Son modelos base sin instruction tuning; no responden bien a instrucciones conversacionales ni a formato chat sin ajuste posterior.
- El repo tiene 0 descargas y 0 likes y se creó el 2026-12-25; no hay evidencia pública de evaluación independiente de calidad.
- La model card no documenta resultados de benchmarks, ni composición completa del corpus, ni número de tokens exactos por idioma.
- El rendimiento a 64K depende de la variante de datos usada; los modelos están pensados para comparar variantes, no para uso de producción sin validación previa.
- No se especifican idiomas soportados; dado que se entrenó sobre papers científicos, se presume predominio del inglés, pero no está confirmado.
- Las variantes con etiquetas think generadas por un LLM pueden introducir estilos o sesgos heredados del generador, no documentados.
- Requiere `transformers >= 5` para OLMo 3 7B y `transformers >= 4.53` para SmolLM3 3B; versiones antiguas ejecutan sin YaRN y degradan el contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero sin garantías ni avisos de seguridad adicionales.
- El tamaño del repo (302,9 GB) puede dificultar su descarga completa; debe restringirse a la subcarpeta de interés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hannahglz25/megapapers-all-models
- Dataset megapapers: https://huggingface.co/datasets/hannahglz25/megapapers
- Modelo base OLMo 3 7B: https://huggingface.co/allenai/Olmo-3-1025-7B
- Checkpoints de SmolLM3 3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-checkpoints
- Modelo base Olmicro 275M: https://huggingface.co/allenai/olmicro-275m-base
- Modelo base Olmicro 2.7B: https://huggingface.co/allenai/olmicro-2.7b-base
