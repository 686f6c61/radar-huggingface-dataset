# ilhamfp/Pasal-Gemma-4-E4B-Evidence-v2

## Resumen

Pasal-Gemma-4-E4B-Evidence-v2 es un adaptador LoRA sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario ilhamfp para la competición White Circle Halo. Su tarea es la lectura de evidencia jurídica en indonesio: recibe una afirmación (claim) y un conjunto de pasajes numerados extraídos de sentencias del Tribunal Supremo y del Tribunal Constitucional de Indonesia, y devuelve un veredicto (`didukung` para respaldado, `dibantah` para contradicho, `tidak_cukup` para evidencia insuficiente) junto con el subconjunto mínimo de identificadores de pasaje que sostienen dicho veredicto. Adicionalmente, el adaptador puede emitir llamadas a herramientas simuladas en JSON crudo.

El modelo resuelve un problema concreto de verificación de afirmaciones legales con recuperación cerrada: no dispone de capacidad de búsqueda, sino que evalúa únicamente los pasajes que se le entregan. Está entrenado exclusivamente en indonesio y su ámbito es el dominio legal indonesio. El adaptador contiene 9.076.736 parámetros LoRA entrenados en una sola época sobre 1.714 ejemplos, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que documenta un caso de ajuste fino paramétricamente eficiente (PEFT) orientado a una tarea de razonamiento jurídico verificable, con resultados medidos mediante un protocolo de tres semillas y replicación en dos tipos de GPU (H100 y H200). Es un ejemplo representativo de adaptadores de dominio especializado sobre modelos base multimodales recientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (Gemma 4 E4B) |
| Parametros totales | 9.076.736 parametros LoRA (el modelo base se carga por separado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre google/gemma-4-E4B-it, un modelo multimodal de la familia Gemma 4, cargado mediante `AutoModelForImageTextToText`. El adaptador en sí es un LoRA de rango 16 y alpha 32, con 9.076.736 parámetros entrenables, aplicado en una única época sobre 1.714 ejemplos. La configuración de entrenamiento emplea semilla 42, tasa de aprendizaje 0,00002 y tamaño de lote efectivo 8, lo que produjo 215 actualizaciones del optimizador. El dataset combina 1.522 filas legales procedentes de 403 familias de casos antiguos y 192 peticiones de herramienta sintéticas originales.

El conjunto de datos de entrenamiento público es el archivo barajado exacto utilizado para este adaptador e incluye una configuración de control entrenada solo con datos legales, así como la procedencia de cada fila legal. Las etiquetas de los tribunales fueron generadas y revisadas por IA, y aún no han sido evaluadas por profesionales jurídicos independientes. Los pasajes de entrenamiento liberados emplean alias locales para proteger detalles identificativos. El adaptador se distribuye con revisión fijada (`v2.0`) y hash SHA-256 `12a3140b62ba096dff32885a965cee93ad43b2b311085cd0cedadad897146b84`; el archivo de entrenamiento medido tiene hash `ee7d6c8ae151e77806f717447534bd6fdf65b4b6a2e2a9974c4d942b24e7133d`.

## Capacidades

- Lectura de evidencia jurídica: evalúa pasajes numerados de sentencias y emite un veredicto entre tres clases (`didukung`, `dibantah`, `tidak_cukup`).
- Selección de evidencia mínima: devuelve el subconjunto más pequeño de identificadores de pasaje que sostienen el veredicto.
- Llamada a herramientas simulada: genera llamadas en JSON crudo, con 60/60 aciertos en llamadas previamente públicas y 60/60 en peticiones nuevas a través de tres semillas.
- Razonamiento de múltiples pasos sobre evidencia cerrada (sin búsqueda externa).
- Generación de texto en indonesio dentro del dominio legal.
- Modo sin pensamiento: el ejemplo de inferencia configura `enable_thinking=False` en la plantilla de chat.
- No dispone de capacidad de búsqueda ni de recuperación de documentos.

## Casos de uso

- Verificación de afirmaciones en expedientes judiciales: dado un escrito con afirmaciones y un conjunto de pasajes de la sentencia, el adaptador determina si cada afirmación está respaldada, contradicha o carece de evidencia suficiente, y señala los pasajes exactos que lo justifican.
- Asistencia a la revisión de resoluciones: un equipo jurídico puede pasar fragmentos numerados de una decisión y obtener un veredicto trazable con los identificadores de pasaje, reduciendo el tiempo de localización manual de la evidencia.
- Auditoría de citas legales: comprobar si las citas de un documento están efectivamente sostenidas por los pasajes citados, detectando citas no respaldadas (`tidak_cukup`) o contradichas (`dibantah`).
- Integración en pipelines de análisis documental: el adaptador emite JSON crudo válido para llamadas a herramientas, lo que permite encadenarlo con sistemas de extracción y almacenamiento de veredictos.
- Evaluación comparativa de modelos jurídicos: sirve como referencia para medir la ganancia de un ajuste LoRA frente al modelo base en tareas de lectura de evidencia (la comparación pareada reporta +6,1 puntos porcentuales sobre el base).
- Investigación en PEFT aplicado a dominios especializados: el adaptador, su dataset y sus scripts de verificación están publicados, lo que permite reproducir el entrenamiento y estudiar el efecto de un control entrenado solo con datos legales.

## Benchmarks y rendimiento

Resultados congelados de tres semillas sobre 30 familias nuevas de sentencias primarias (cada familia aporta una pregunta completa y una de eliminación de evidencia, en semillas 42, 43 y 44; total 180 generaciones en H100):

| Configuracion | Aciertos (H100) | Aciertos (H200) |
|---|---|---|
| Gemma base | 156/180 | 155/180 |
| v1 | 169/180 | no disponible |
| v2 (este adaptador) | 167/180 | 167/180 |

- Ganancia pareada de v2 sobre el base: +6,1 puntos porcentuales (intervalo bootstrap por familia del 95 %: 1,1 a 12,8).
- Respuestas definidas no respaldadas sobre evidencia eliminada: de 18/90 (base) a 10/90 (v2).
- Llamadas a herramientas previamente públicas: 60/60 en las tres semillas; peticiones nuevas: 60/60.
- Benchmark anterior de 110 casos: 491/660 base, 627/660 v1, 625/660 v2.

Resultados de desarrollo (una semilla, H100, 70 preguntas legales):

| Configuracion | Aciertos |
|---|---|
| Gemma sin tocar | 53 |
| v1 publica y control solo legal | 69 |
| Este adaptador | 68 |

- Comprobación pública de 20 peticiones de herramienta: base y v2 devolvieron 20 llamadas JSON crudas válidas y correctas; v1 devolvió 17.
- Otras comprobaciones: instrucciones 17/20 en base y v2; matemáticas 14/20 en ambos; conocimiento de 18/20 (base) a 17/20 (v2).

## Requisitos de hardware

- El adaptador LoRA ocupa un espacio mínimo (el repositorio mide 0,0 GB); el coste real de memoria lo determina el modelo base google/gemma-4-E4B-it, que debe cargarse por separado.
- El ejemplo oficial usa `dtype=torch.bfloat16`, `attn_implementation="eager"` y `device_map={"": 0}`, es decir, una única GPU.
- Los resultados publicados se obtuvieron en GPU NVIDIA H100 y H200, lo que indica que el modelo base completo cabe en una GPU de centro de datos de 80 GB.
- VRAM estimada para consumer GPU: no disponible en la información proporcionada.
- Opciones de despliegue: el ejemplo emplea `transformers` con `peft` (`PeftModel.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Entorno fijado para reproducir la generación: imagen `public.ecr.aws/whitecircle/halo@sha256:aaeab65bf047504335f83964f88e41575e0d7d4b7e3562392b68f297701425c5`.
- Parámetros de muestreo del ejemplo: temperatura 0,2, top_p 0,95, top_k 64, `max_new_tokens` 512, semilla 42.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasal-Gemma-4-E4B-Evidence-v2 | 9,08 M LoRA sobre Gemma 4 E4B | no disponible | 167/180 (H100) | Apache 2.0 | Hugging Face (adaptador) |
| Pasal-Gemma-4-E4B-Evidence-v1 | LoRA sobre Gemma 4 E4B | no disponible | 169/180 (H100); 17/20 en JSON crudo | no disponible | Hugging Face |
| Gemma 4 E4B base | no disponible | no disponible | 156/180 (H100) | no disponible en esta ficha | Hugging Face |

No se dispone de información sobre otros adaptadores jurídicos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo solo procesa los pasajes que se le entregan; no tiene capacidad de búsqueda ni de recuperación de documentos.
- Está entrenado exclusivamente en indonesio y en el dominio legal indonesio; su comportamiento fuera de ese ámbito no está documentado.
- Las etiquetas de los tribunales fueron generadas y revisadas por IA, y no han sido evaluadas por profesionales jurídicos independientes, lo que introduce un riesgo de sesgo en el propio etiquetado.
- Riesgo de alucinación: el modelo puede emitir un veredicto definido sin evidencia suficiente; el propio autor mide este fallo (10/90 en v2 frente a 18/90 en el base sobre evidencia eliminada), lo que indica que persiste.
- El adaptador rinde ligeramente por debajo de v1 en el benchmark congelado (167 frente a 169 sobre 180), aunque corrige la regresión de formato Markdown de v1 en llamadas a herramientas.
- El repositorio no incluye los pesos del modelo base; es necesario descargar google/gemma-4-E4B-it con la revisión fijada `292a7e278a400932df35f9fd4b1501edd04133a5` para reproducir los resultados.
- La licencia Apache 2.0 se aplica al adaptador; las condiciones del modelo base deben consultarse por separado.
- El adaptador se entrenó en una sola época sobre 1.714 ejemplos, un volumen reducido que limita la generalización a dominios legales distintos del indonesio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilhamfp/Pasal-Gemma-4-E4B-Evidence-v2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Benchmark PasalBench-Evidence-ID: https://huggingface.co/datasets/ilhamfp/PasalBench-Evidence-ID
- Dataset de entrenamiento Pasal-Evidence-Tool-Training-ID: https://huggingface.co/datasets/ilhamfp/Pasal-Evidence-Tool-Training-ID/tree/dbee5d1ee862e4b6e7e35612664a9a457034739a
- Predicciones crudas e informes de puntuación: https://huggingface.co/datasets/ilhamfp/PasalBench-Evidence-ID-Fresh/tree/cc66185dcb3bc56cccffd44992381d8e0354f721/results
- Writeup y casos públicos (Space): https://huggingface.co/spaces/ilhamfp/PasalBench
- Perfil del autor: https://github.com/ilhamfp
- Licencia: https://huggingface.co/ilhamfp/Pasal-Gemma-4-E4B-Evidence-v2/blob/main/LICENSE
