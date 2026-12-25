# jamesedit/qwen35-4b-remotion-GGUF

## Resumen

`jamesedit/qwen35-4b-remotion-GGUF` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-4B`, especializado en la generación de código Remotion en TypeScript/TSX y en conversación bilingüe inglés-tailandés para tareas de agente de programación. Lo publica el usuario `jamesedit` en Hugging Face y se distribuye en formato GGUF, listo para `llama.cpp`, LM Studio o inferencia local en GPU de consumo.

El ajuste se realizó mediante destilación del profesor `meta-models/Muse-Glimmer-1.5-30B` sobre un conjunto de 214 filas (81 trayectorias verificadas de Muse-Glimmer, 60 de repetición de la ronda 6, 69 de TSX de Remotion y 4 de comportamiento). El autor conserva la cabeza especulativa MTP completa de 15 tensores (`blk.32.*`, `nextn_predict_layers = 1`) y un proyector de visión `mmproj` separado, lo que permite decodificación especulativa y entrada multimodal imagen-texto.

El resultado declarado por el autor es una mejora sustancial frente al Qwen3.5-4B de serie en generación de TSX de Remotion con decodificación voraz: puntuación `0.867` en `43,1 s` frente a `0.667` en `248,9 s` del modelo base, con cero bucles en 5 pruebas. El modelo cabe en GPU de 6 GB de VRAM y se ofrece bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen35` con 33 bloques y cabeza MTP especulativa de 15 tensores (`blk.32.*`, `nextn_predict_layers = 1`); proyector de visión `qwen3vl_merger` (298 tensores) en `mmproj` separado |
| Parametros totales | 4.326.350.848 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `-c 16384` |
| Tipos de cuantizacion | GGUF Q4_K_M (2,62 GiB), GGUF Q6_K (3,32 GiB), proyector `mmproj` en F16 (641 MiB) |
| Idiomas soportados | inglés y tailandés (en, th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`), con `mmproj` GGUF para visión |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y mantiene su arquitectura `qwen35` de 33 bloques, junto con la cabeza de predicción multi-token (MTP) completa de 15 tensores en el bloque `blk.32.*`, que habilita decodificación especulativa en `llama.cpp`. Se preserva además un proyector visual `mmproj` de 298 tensores (`qwen3vl_merger`) para el procesamiento de imagen y texto a texto, aunque el GGUF de texto no contiene filtración de tensores de visión según las 23 comprobaciones estructurales declaradas por el autor.

El entrenamiento se describe como una continuación del ajuste desde el checkpoint `r6-soup` sobre 214 filas con tasa de aprendizaje `8e-5` (LR suave). El dataset combina 81 trayectorias verificadas destiladas de `meta-models/Muse-Glimmer-1.5-30B`, 60 filas de repetición de la ronda 6, 69 ejemplos de TSX de Remotion y 4 de comportamiento. La selección del checkpoint `r7-epoch1` se hizo sobre dos conjuntos de validación sin solapamiento con entrenamiento (`val_v2` con pérdida 0,84358 y un conjunto Held-Out Grade A con 0,24753, un 21,4 % inferior a `r6-soup`); las épocas 2 y 3 mostraron sobreajuste. No se mencionan en la información disponible técnicas de RLHF, DPO ni detalles sobre el volumen total de tokens de entrenamiento.

## Capacidades

- Generación de código TypeScript y componentes TSX específicos de Remotion (vídeo programático), incluida la exportación correcta de componentes.
- Agente de programación con múltiples pasos: el autor lo evalúa sobre un conjunto «Hard-12» de tareas de OpenCode y obtiene `11/12`.
- Llamada a herramientas (tool calling) y uso de herramientas en flujos de agente, con casos de «cero herramientas» que requieren respuesta directa.
- Soporte bilingüe inglés-tailandés, declarado sin filtración de caracteres CJK en las respuestas en tailandés ni de tailandés/CJK en inglés.
- Entrada multimodal imagen-texto a texto mediante el proyector `mmproj` opcional.
- Decodificación especulativa mediante la cabeza MTP de 15 tensores (`blk.32.*`).
- Inferencia determinista con decodificación voraz (`temp=0`) o con un preset recomendado (`temp=0.3, top_p=0.8, top_k=20, presence_penalty=1.2, repeat_penalty=1.05`).
- Compatible con `llama.cpp`, LM Studio y servidor `llama-server` con plantilla Jinja (`--jinja`) y soporte de atención flash (`-fa on`).

## Casos de uso

- Generación de componentes TSX de Remotion en producción: el modelo escribe componentes con exportaciones válidas y un estilo consistente; el autor reporta `0.867` en puntuación de TSX voraz en `43,1 s`, con cero bucles en 5 pruebas, lo que permite generar vídeos programáticos con menos iteraciones manuales.
- Asistente de programación integrado en el editor (flujo tipo OpenCode): con contexto de 16 384 tokens y tool calling puede ejecutar tareas multi-paso de edición, lectura de archivos y pruebas; resuelve 11 de 12 tareas duras en `229,4 s` sobre una GPU RTX 4050 de 6 GB.
- Servicio de atención a desarrolladores tailandeses: la especialización bilingüe inglés-tailandés permite responder consultas técnicas en tailandés sin contaminación CJK y en inglés sin restos de tailandés, útil para chat de soporte en equipos mixtos.
- Generación de pruebas unitarias en Python con enfoque TDD: el conjunto de evaluación incluye la tarea `h04_py_tdd_th`, resuelta en `22,7 s`, lo que muestra capacidad de redactar pruebas y código acompañante a partir de instrucciones.
- Revisión y resumen de diffs de Git: la tarea `h06_git_diff` (tailandés) se resuelve en `13,2 s` con respuestas de 115 caracteres, adecuado para comentarios de revisión breves y automatizados en pipelines de integración.
- Despliegue en portátil o estación de trabajo con GPU de 6–8 GB: al ser GGUF con cuantización Q4_K_M (2,62 GiB) y Q6_K (3,32 GiB), permite ejecutar localmente un asistente de código sin dependencia de la nube, con decodificación especulativa que acelera la generación.
- Análisis de capturas o fotogramas en tareas de vídeo: con el proyector `mmproj` opcional puede recibir imágenes junto al texto (imagen-texto a texto) para describir o interpretar contenido visual en flujos de producción de vídeo.
- Evaluación de calidad de código determinista en CI: con decodificación voraz (`temp=0`) las salidas son reproducibles, lo que facilita comparar versiones del modelo o ejecutar pruebas de regresión de generación de código.

## Benchmarks y rendimiento

Las cifras proceden de la model card del autor, medidas en una GPU RTX 4050 Laptop de 6 GB con cuantización Q4_K_M y cabeza MTP de 15 tensores. La «puntuación TSX» es una métrica propia del autor no estandarizada.

| Modelo | Puntuación TSX voraz (temp=0) | Tiempo voraz | Bucles voraz | Puntuación TSX Preset B | Tiempo Preset B | Bucles Preset B |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B base (Q4_K_M) | 0,667 | 248,9 s | 0/5 (truncado) | 0,733 | 214,1 s | 0/5 (truncado) |
| Ronda 5 | 0,733 | 95,7 s | 1/5 | 0,867 | 60,3 s | 0/5 |
| Ronda 6 (`r6-soup`) | 0,600 | 94,8 s | 2/5 | 0,733 | 77,0 s | 1/5 |
| Ronda 6 (`r6-epoch2`) | 0,733 | 67,0 s | 1/5 | 0,867 | 48,5 s | 0/5 |
| Ronda 7 (`r7-soup35`) | 0,667 | 82,4 s | 1/5 | 0,867 | 58,4 s | 0/5 |
| Ronda 7 (`r7-epoch1`, Q4_K_M) — este modelo | 0,867 | 43,1 s | 0/5 | 0,867 | 52,3 s | 0/5 |
| Ronda 7 (`r7-epoch1`, Q6_K) — este modelo | 0,867 | 94,8 s | 0/5 | 0,867 | 80,8 s | 0/5 |

| Modelo | Puntuación Hard-12 | Tiempo total | Longitud media de respuesta | `h04` TDD en Python (TH) | `h06` Git Diff (TH) | `h10` sin herramientas (TH) |
|---|---:|---:|---:|---|---|---|
| Qwen3.5-4B base (Q4_K_M) | 11/12 | 298,3 s | 222 caracteres | fallo | éxito (16,5 s) | éxito (7,3 s, 0 herramientas) |
| Ronda 6 (`r6-epoch2`) | 11/12 | 279,8 s | no disponible | éxito | éxito | éxito |
| Ronda 7 (`r7-epoch1`) — este modelo | 11/12 | 229,4 s | 184 caracteres | éxito (22,7 s) | éxito (13,2 s, 115 caracteres) | éxito (10,3 s, 0 herramientas) |
| Ronda 7 (`r7-soup35`) | 12/12 | 176,4 s | 246 caracteres | éxito (23,9 s) | éxito (14,4 s, 107 caracteres) | éxito (8,8 s, 0 herramientas) |

Valores de validación: `val_v2` con pérdida 0,84358 y Held-Out Grade A con 0,24753 para `r7-epoch1`. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4–6 GB con la cuantización Q4_K_M (2,62 GiB de pesos GGUF más caché KV para el contexto configurado); entre 5 y 8 GB con Q6_K (3,32 GiB). Si se usa visión, sumar 641 MiB del `mmproj` en F16.
- GPU recomendadas: el autor valida con una RTX 4050 Laptop de 6 GB; encaja también en RTX 4090, L4, A10 y similares. No se han publicado pruebas en A100 o H100.
- GPU de consumo: sí, cabe en tarjetas de 6 GB con Q4_K_M y de 8 GB o más con Q6_K.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--jinja`, `-fa on` y `-ngl 99`), LM Studio y cualquier runtime compatible con GGUF; la model card incluye un ejemplo con `-c 16384`.
- Latencia y throughput: el autor cita `58,3 tok/s` en la generación voraz de TSX con Q4_K_M en RTX 4050; con la decodificación especulativa MTP la generación TSX voraz tarda 43,1 s frente a 94,8 s del mismo checkpoint en Q6_K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento TSX voraz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jamesedit/qwen35-4b-remotion-GGUF` (este modelo) | 4,3 mil millones | no disponible (ejemplo con 16 384) | 0,867 en 43,1 s (Q4_K_M) | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.5-4B base (Q4_K_M) | 4,3 mil millones | no disponible | 0,667 en 248,9 s | Apache 2.0 | Hugging Face |
| `jamesedit/qwen35-4b-opencode-agent-GGUF` (`r7-soup35`) | 4,3 mil millones | no disponible | 0,667 en 82,4 s; 12/12 en Hard-12 en 176,4 s | Apache 2.0 | Hugging Face, GGUF |

El modelo se compara principalmente con su base y con el modelo hermano `qwen35-4b-opencode-agent-GGUF`: el presente ajuste rinde mejor en generación de TSX voraz, mientras que el hermano `r7-soup35` obtiene mejor puntuación en el conjunto de agente Hard-12 (12/12 frente a 11/12) y tiempos más cortos en esa tarea.

## Limitaciones y advertencias

- La especialización es muy estrecha: Remotion, TSX y agentes de programación. El ajuste puede degradar capacidades generales respecto a Qwen3.5-4B original, como se aprecia en el descenso de la puntuación Hard-12 con `r7-epoch1` frente a `r6-epoch2` en tiempo y en longitud de respuesta.
- Riesgo de alucinación inherente a modelos de 4 mil millones de parámetros; la model card no detalla tasas de error factuelación.
- La ventana de contexto no está declarada en la información disponible; el ejemplo de uso configura 16 384 tokens, por lo que conviene no asumir contextos mayores sin verificación.
- Idiomas limitados a inglés y tailandés; no hay soporte declarado de castellano ni de otros idiomas, con riesgo de respuestas degradadas o mezcla de idiomas.
- La evaluación se ha hecho íntegramente en una RTX 4050 de 6 GB con Q4_K_M y Q6_K; no se documentan resultados de benchmarks estandarizados ni comparativas con cuantizaciones de menor precisión.
- El proyector `mmproj` procede del modelo base (`qwen3vl_merger`) y la model card no indica si fue ajustado; la calidad visual es la del modelo base.
- El repositorio ocupa 16,8 GB aunque los pesos GGUF declarados suman unos 6,6 GB, sugiere archivos de checkpoint o artefactos adicionales; conviene verificar qué se descarga antes de desplegar.
- Las métricas de «puntuación TSX» y «Hard-12» son propias del autor y no están estandarizadas, por lo que no son directamente comparables con benchmarks públicos.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado de Qwen3.5-4B conviene revisar las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jamesedit/qwen35-4b-remotion-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo hermano (agente OpenCode): https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
- Modelo profesor: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card; no se proporciona URL)
- No se han encontrado otros papers, blogs, repositorios o demos en la información disponible.
