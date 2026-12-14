# davia1337/Fonlume-2-Edit-3B

## Resumen

Fonlume 2 Edit 3B es un adaptador LoRA experimental de tipo editor de texto, desarrollado por el usuario davia1337, que se monta sobre el modelo base Nanbeige4.3-3B congelado. Su propósito es limpiar dictados cortos en portugués, inglés y mezclas de ambos idiomas: elimina arranques falsos, resuelve correcciones habladas del tipo "14h15, quiero decir, 15h15" y devuelve una sugerencia revisable en lugar de una sustitución automática. Es relevante porque ataca un problema muy concreto de los flujos de dictado local en Apple Silicon, con un adaptador de apenas 425.984 parámetros entrenados y un peso de 2,49 GB en cuantización mixta 4/6/8 bits.

El modelo se distribuye como adaptador MLX y está pensado para ejecutarse en local sobre hardware Apple (se reportan latencias medidas en un M4 Pro). No es un modelo de propósito general: la model card lo describe explícitamente como un editor de dictado corto, con un CLI que aplica salvaguardas y rechaza cambios no soportados por el texto original.

La ficha se basa únicamente en la información publicada por el autor. Los resultados que se citan son diagnósticos internos del propio autor, sin revisión humana independiente ni posición oficial en leaderboards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Nanbeige4.3-3B) con adaptador LoRA |
| Parametros totales | 4.170 millones en el modelo base (incluye embeddings y tablas de salida); 425.984 parametros entrenados en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; los diagnosticos usan prompts cortos y un tope de generacion de 96 tokens |
| Tipos de cuantizacion | MLX mixta 4/6/8 bits (2,49 GB); variante de 2,23 GB que no supero el limite de error de desarrollo |
| Idiomas soportados | portugues, ingles y mezcla de ambos |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA); el modelo base se referencia en BF16 |
| Rango LoRA | 8, alpha 16 |
| Libreria | mlx |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Nanbeige4.3-3B congelado, un transformer decoder-only de 4,17 mil millones de parámetros almacenados (el nombre comercial "3B" no refleja el total real). El entrenamiento se realizó en una A100 de Vast.ai con BF16 para el modelo base. Los bloques 18 a 21 comparten matrices LoRA de query y value entre dos pasadas, lo que reduce el número de parámetros entrenables. Se usó AdamW con learning rate 0,0002, batch 8, semilla 214, tres pasadas y 375 actualizaciones; la mejor validación se obtuvo en el paso 321 sobre 24 comprobaciones.

El corpus de entrenamiento consta de 999 pares: 753 ejemplos sintéticos originales y 246 procedentes de tres fuentes externas. Solo el subconjunto sintético está publicado en NexoCorpus v3. La inferencia se midió con pesos MLX de cuantización mixta 4/6/8 bits. La model card indica que debe usarse en modo no-thinking y con el wrapper de tokenizer del proyecto; las etiquetas think del modelo base no forman parte del flujo previsto.

## Capacidades

- Edición de dictados cortos: elimina arranques falsos y resuelve correcciones habladas dentro de la misma frase.
- Limpieza de texto en portugués, inglés y mezclas de ambos idiomas, con soporte parcial de alemán en pruebas externas.
- Salida estructurada en JSON con el original, la sugerencia, la necesidad de revisión y el motivo.
- Modo `--raw` para inspeccionar candidatos rechazados y modo `--serial` para desactivar el lookahead.
- Fallback al texto fuente ante prompts inválidos, generaciones vacías o generaciones que alcanzan el tope de tokens.
- Salvaguarda de CLI que rechaza números y condiciones no soportados por el texto original.
- No está orientado a generación libre, razonamiento, código, matemáticas ni tool calling; no se documentan capacidades de agentes ni de visión.

## Casos de uso

- Dictado local en macOS: el adaptador se integra en un flujo de reconocimiento de voz y edición para limpiar la transcripción antes de insertarla en la aplicación, aprovechando la latencia medida de 291 ms de mediana en un M4 Pro en caliente.
- Corrección de notas de reunión en portugués: resuelve autocorrecciones habladas del tipo "a chamada começa às 14h15, quer dizer, 15h15" y devuelve la frase consolidada para revisión humana.
- Limpieza de mensajes cortos en inglés para mensajería: elimina muletillas y arranques falsos en mensajes de una o dos frases antes de enviarlos.
- Preprocesado de transcripciones mixtas portugués-inglés: normaliza dictados bilingües en entornos profesionales donde el hablante alterna idiomas.
- Herramienta de escritorio con revisión obligatoria: el CLI devuelve JSON con el motivo del cambio y exige revisión, lo que permite construir una UI de aceptar o descartar sugerencias.
- Evaluación de pipelines de dictado: sirve como componente de referencia para comparar tasas de preservación de texto limpio y de coincidencia de ediciones en corpus como UtterMark o Dictation Cleanup.
- Filtro de seguridad previo a la inserción automática: la salvaguarda de CLI rechaza cambios numéricos no soportados, útil como capa de validación en flujos semi-automáticos.

## Benchmarks y rendimiento

Resultados de los diagnósticos internos del autor (108 casos, 24 familias, generación greedy con tope de 96 tokens):

| Metodo | Limpios preservados / 60 | Ediciones acertadas / 48 | Exactos / 108 |
|---|---:|---:|---:|
| Copiar todo | 60 | 0 | 60 |
| Nanbeige sin modificar | 35 | 2 | 37 |
| Primera iteracion N1 | 48 | 7 | 55 |
| Adaptador Qwen3-1.7B G1 | 50 | 38 | 88 |
| N2 raw | 56 | 39 | 95 |
| N2 con salvaguarda CLI | 60 | 28 | 88 |

Por idioma, N2 raw acertó 30/36 en portugués, 34/36 en inglés y 31/36 en mixto, con seis alertas numéricas o de condición. La ventaja sobre G1 fue de siete aciertos, con intervalo de remuestreo pareado por familia de −2 a +17. El modelo base alcanzó el tope de tokens 39 veces; N2 nunca lo hizo en test. La latencia mediana bajó de 533 a 291 ms y el p95 de 736 a 387 ms en un M4 Pro en caliente, excluyendo carga, reconocimiento de voz e inserción en la app.

Pruebas externas de transferencia:

| Evaluacion | Resultado | Bypass / tope |
|---|---|---:|
| UtterMark | 57/102 exactos, 24 alertas | 0 / 0 |
| Suplemento alemán de UtterMark | 30/34 exactos, 3 alertas | 0 / 0 |
| Dictation Cleanup | 167/184 limpios preservados, 28/190 ediciones acertadas, 29 alertas de daño | 168 / 0 |
| AASR-Bench (solo transcripciones en inglés) | 53/54 limpios preservados, 2/353 ediciones acertadas, CER 28,11 % | 139 / 1 |

No hay puntuación oficial ni envío a leaderboard. La comparación con AASR mide coincidencia literal con una única referencia escrita; la evaluación oficial usa audio y un juez separado. El track en chino quedó fuera de esta ejecución.

## Requisitos de hardware

- VRAM o memoria unificada: 2,49 GB para los pesos MLX mixtos 4/6/8 bits; la variante de 2,23 GB no superó el límite de error de desarrollo.
- Hardware objetivo: Apple Silicon (mediciones en M4 Pro); el adaptador es MLX y no está pensado para CUDA en inferencia.
- GPU de entrenamiento: A100 en Vast.ai (BF16 para el modelo base congelado).
- Cabe en GPUs de consumo con memoria unificada de 8 GB o más; no se documenta soporte para GPUs dedicadas de consumo.
- Despliegue: `mlx` mediante el CLI `fonlume.py` del repositorio nexo-model; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 291 ms y p95 de 387 ms en M4 Pro en caliente, excluyendo carga, ASR e inserción.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test interno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fonlume 2 Edit 3B (N2 raw) | 4,17B base + 425.984 entrenados | no disponible | 95/108 exactos | Apache 2.0 | adaptador MLX en Hugging Face |
| Adaptador Qwen3-1.7B G1 | 1,7B base + adaptador | no disponible | 88/108 exactos | no disponible | no disponible |
| Nanbeige4.3-3B sin modificar | 4,17B | no disponible | 37/108 exactos | no disponible | Hugging Face |
| Copia literal del texto | no aplica | no aplica | 60/108 exactos | no aplica | no aplica |

La comparación se limita a los diagnósticos internos del autor; no hay evaluaciones independientes que permitan situar el modelo frente a alternativas comerciales o de otros autores.

## Limitaciones y advertencias

- Modelo experimental y de investigación: no hay evidencia de inserción automática segura ni revisión humana independiente.
- Riesgo de alucinación numérica: en una prueba el modelo sin salvaguarda convirtió "dezoito por cento" en "10 %"; el CLI rechaza ese tipo de cambios, pero la salvaguarda no está integrada en el adaptador.
- El modelo no decide cuándo el usuario ha aprobado una edición; la revisión es responsabilidad del flujo que lo integra.
- Dificultades con mensajes largos y reestructuraciones; el stress test copia la entrada no soportada y cualquier fuente de 96 tokens o más.
- En Dictation Cleanup se registraron 168 bypass y 29 alertas de daño; en AASR-Bench, 139 bypass y un CER del 28,11 %.
- Cobertura limitada a portugués, inglés y mezcla; el alemán solo se probó como suplemento y el chino quedó fuera.
- Requiere modo no-thinking y el wrapper de tokenizer del proyecto; el uso fuera de ese flujo no está validado.
- Sin datos publicados de sesgos, contexto máximo ni throughput.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de validación independiente desaconsejan su uso en producción sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Fonlume-2-Edit-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio del proyecto: https://github.com/davi-1337/nexo-model
- Corpus card: https://github.com/davi-1337/nexo-model/tree/c77d2ec85b08f6762c9058f792ba2876a391ad85/research/corpus-card.md
- Dataset NexoCorpus v3: https://huggingface.co/datasets/davia1337/NexoCorpus
- Protocolo de evaluacion: https://github.com/davi-1337/nexo-model/tree/c77d2ec85b08f6762c9058f792ba2876a391ad85/research/evaluation-protocol.md
- Resultados externos completos: https://github.com/davi-1337/nexo-model/blob/a74db5e9653886cbbca4a1890891bd6c9fc72f8e/research/results/nanbeige-n2-external.json
- Pesos MLX del modelo base: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- UtterMark: https://github.com/davi-1337/uttermark
- Dictation Cleanup Dataset: https://github.com/AbhishekBarali/dictation-cleanup-dataset
- AASR-Bench: https://huggingface.co/datasets/Andrew0425/AASR-Bench
