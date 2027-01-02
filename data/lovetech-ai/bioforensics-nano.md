# lovetech-ai/bioforensics-nano

## Resumen

BioForensics Nano es un modelo de extracción de características de imagen desarrollado por lovetech-ai, diseñado específicamente para la detección de reutilización de figuras científicas biomédicas y la verificación de alineamiento geométrico. Con apenas 1,88 millones de parámetros y un peso de 7,3 MB en formato ONNX, el modelo aborda el problema de la integridad de la investigación científica: identificar cuándo una figura de un artículo biomédico ha sido reutilizada, manipulada o duplicada en otro trabajo.

El modelo destaca por su eficiencia extrema: procesa un panel en 25,8 ms en una CPU de cuatro hilos y alcanza 873,2 paneles por segundo en una RTX 3090, lo que permite analizar corpus científicos completos a escala masiva. Su arquitectura de una sola pasada produce simultáneamente un embedding global de 256 dimensiones con estructura Matryoshka (recortable a 64 o 128 dimensiones), descriptores densos y mapas de puntos clave con sus offsets.

Su relevancia actual radica en que ofrece una alternativa de código abierto (Apache-2.0) a modelos propietarios o no comerciales como SSCD de Meta, con resultados que superan a matchers genéricos como LoFTR o EffiLightGlue en tareas de recuperación, disentanglement de estilo y contenido, y verificación con cero falsos positivos declarados. La inclusión de formatos safetensors y ONNX facilita su despliegue en aplicaciones de escritorio y pipelines de CI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de una sola pasada con embedding global Matryoshka, descriptores densos y detección de puntos clave; detalles específicos de capas no disponibles |
| Parametros totales | 1.882.196 (1,88 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada RGB float32 de 256x256) |
| Tipos de cuantizacion | No disponible; el autor indica FP32 en safetensors y un ONNX de 7,32 MB |
| Idiomas soportados | No disponible (modelo de imagen, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 7,2 MB) y ONNX (model.onnx, 7,32 MB) |

## Arquitectura y entrenamiento

La información disponible indica que BioForensics Nano es un encoder de imagen de una sola pasada que, a partir de una entrada RGB float32 de tamaño (B, 3, 256, 256) en el rango [0, 1], produce cuatro salidas simultáneas: un embedding global (B, 256) con estructura Matryoshka de 64/128/256 dimensiones, un descriptor denso (B, 128, H/4, W/4), un mapa de logits de puntos clave (B, 1, H/4, W/4) y un offset de puntos clave (B, 2, H/4, W/4). No se detallan en la información proporcionada el tipo exacto de backbone ni los detalles de composición de capas.

El entrenamiento se realizó estrictamente sobre datos con licencias CC-BY y CC0, con división disjunta por artículo científico (paper-disjoint), según declara el autor. No se especifica el número de tokens ni el volumen de imágenes de entrenamiento, ni si se emplearon técnicas como RLHF/DPO (no aplicables a un modelo de visión). El作者 destaca que el checkpoint en safetensors es EMA-only en FP32 con una diferencia de paridad de 0,0 frente al checkpoint de entrenamiento, y que el ONNX presenta una diferencia máxima absoluta de 2,48e-05 frente a PyTorch. Las innovaciones llamativas incluyen la capacidad de alineamiento geométrico con coincidencias de puntos clave, la representación Matryoshka recortable y un esquema de verificación en varias fases (5-Gate Verification en la fase 3) que se apoya en un modelo complementario, bioforensics-patch-nano.

## Capacidades

- Extracción de características de imágenes mediante una sola pasada, con salidas globales, densas y de puntos clave.
- Recuperación de figuras biomédicas reutilizadas a partir de un embedding global Matryoshka (64/128/256 dimensiones), con degradación controlada al recortar dimensiones.
- Detección de manipulaciones geométricas y transformaciones: recoloreado, inversión, rotación de hasta 45 grados y recortes parciales, según los experimentos de alineamiento y recuperación declarados.
- Segmentación implícita de estilo frente a contenido, con una precisión de ordenación del 97,65% en el conjunto de validación TissueQuartets.
- Correspondencia densa de puntos clave a través de rotaciones, demostrada en las animaciones incluidas en la model card.
- Verificación de pares en la fase 3 mediante 5-Gate Verification, con un TPR positivo del 88% y un AUC de 0,929.
- Procesamiento por lotes eficiente en CPU y GPU, orientado a análisis masivo de corpus.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, al ser un modelo puramente de visión.

## Casos de uso

- Detección de reutilización de figuras en revisión editorial: el modelo puede indexar todas las figuras de un corpus de artículos en embeddings de 256 dimensiones (o 64 dimensiones con PQ8) y detectar coincidencias mediante búsqueda vectorial; su Recall@20 del 92,19% en BioFors EDD permite priorizar las alertas sin revisión manual previa.
- Revisión de integridad científica a escala de revistas: con 25,8 ms por panel en CPU de cuatro hilos, un servidor de revisión puede procesar decenas de miles de paneles en minutos y activar revisiones humanas solo sobre los candidatos devueltos por la búsqueda.
- Integración en pipelines de CI para editoriales: el ONNX de 7,32 MB puede embeberse en flujos automatizados de aceptación de manuscritos para comprobar que ninguna figura nueva coincide con material ya publicado.
- Verificación de casos límite con el modelo complementario: tras la recuperación Top-20, se empareja con bioforensics-patch-nano (1,74 MB, 101 ms en CPU, 83,0% TPR a 0-FP) para reducir las falsas alarmas intra-artículo y confirmar manipulaciones localizadas.
- Análisis de coincidencias entre artículos distintos: su Directed Recall@20 del 53,47% y Query Any-Hit@20 del 94,3% en SPP-v2 son adecuados para estudios retrospectivos que buscan paneles duplicados entre publicaciones.
- Clasificación de similitud estilística frente a contenido en conjuntos histológicos: su 97,65% de precisión de ordenación en TissueQuartets permite agrupar paneles por estilo de tinción sin colapsar diferencias de tejido.
- Auditoría de figuras en una aplicación de escritorio: el modelo cabe en cualquier aplicación local y puede ejecutarse sin GPU, lo que facilita herramientas de revisión para revisores individuales o pequeños equipos editoriales.
- Búsqueda de imágenes en repositorios de datos científicos: indexación de decenas de miles de paneles con el formato PQ8 de 8 bytes por panel, manteniendo un Recall@20 del 88,1% para consultas rápidas.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index de la model card (ninguno está marcado como verificado de forma independiente):

| Tarea | Conjunto de datos | Métrica | Valor |
|---|---|---|---|
| Recuperación y verificación de figuras biomédicas | BioFors EDD (17.269 paneles) | Recall@20 | 92,19 |
| Recuperación y verificación de figuras biomédicas | BioFors EDD | PQ8 64-d Recall@20 (8 B/panel) | 88,1 |
| Recuperación entre artículos | SPP-v2 Cross-Paper (47.379 paneles) | Directed Recall@20 | 53,47 |
| Recuperación entre artículos | SPP-v2 Cross-Paper | Query Any-Hit@20 | 94,3 |
| Recuperación con 19 ediciones controladas | Controlled 19k (23.547 galería) | Overall Recall@20 | 88,37 |
| Recuperación con 19 ediciones controladas | Controlled 19k | Recolour Recall@20 | 99,0 |
| Recuperación con 19 ediciones controladas | Controlled 19k | Invert Recall@20 | 100,0 |
| Disentanglement estilo-contenido | TissueQuartets (500 conjuntos) | Ordering Accuracy | 97,65 |
| Verificación en 5 puertas (fase 3) | Stage 3 Forensics Benchmark (1.400 pares) | 5-Gate Pos TPR | 88,0 |
| Verificación en 5 puertas (fase 3) | Stage 3 Forensics Benchmark | ROC-AUC | 0,929 |

El autor menciona en la model card que el modelo supera a SSCD de Meta (licencia no comercial), LoFTR y EffiLightGlue en varias de estas tareas, aunque no se incluyen en la información proporcionada las tablas numéricas detalladas de esas comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima. El modelo tiene 1,88 M de parámetros (7,2 MB en FP32). Un lote pequeño cabe holgadamente en cualquier GPU de consumo; el autor no publica una cifra explícita de VRAM pico.
- GPU recomendadas: RTX 3090 para el máximo throughput declarado (873,2 paneles/s en bf16, 1,15 ms por panel). Cualquier GPU moderna con soporte de bf16 o FP32 puede ejecutar el modelo; no se publican medidas para A100, H100 u otras.
- Compatibilidad con GPU de consumo: sí; el modelo es lo bastante pequeño para ejecutarse en cualquier GPU de consumo actual, incluso en tarjetas de gama baja.
- Ejecución en CPU: 25,8 ms por panel (mediana) en una CPU de cuatro hilos, con el ONNX de 7,32 MB; equivalente a 38,8 paneles/s.
- Opciones de despliegue: PyTorch (safetensors) y ONNX Runtime; el autor no menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen).
- Latencia y throughput: 25,8 ms por panel en CPU de cuatro hilos; 1,15 ms por panel en RTX 3090 en bf16; 19,1 minutos para un millón de paneles en una RTX 3090.

## Comparativa con modelos similares

La model card cita como referencias a SSCD de Meta (licencia no comercial), LoFTR, EffiLightGlue y EfRF, pero no proporciona sus cifras numéricas en la información disponible. La siguiente tabla resume lo que se puede afirmar con los datos disponibles:

| Modelo | Tipo | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|
| BioForensics Nano | Encoder de imagen 1,88 M, una pasada | Apache-2.0 | Pesos abiertos en Hugging Face | Recall@20 92,19 en BioFors EDD; 97,65 en TissueQuartets; AUC 0,929 en fase 3 |
| SSCD (Meta) | Matcher de copia de imágenes | No comercial | Pesos abiertos con restricciones | El autor declara que BioForensics Nano lo supera; cifras no disponibles |
| LoFTR | Matcher geométrico denso | No disponible | Pesos abiertos | El autor declara que BioForensics Nano lo supera en verificación; cifras no disponibles |
| EffiLightGlue | Matcher de puntos clave | No disponible | Pesos abiertos | El autor declara que BioForensics Nano lo supera en verificación; cifras no disponibles |
| bioforensics-patch-nano | Verificador local complementario, 1,74 MB | No disponible en la información | Hugging Face (lovetech-ai) | 83,0% TPR a 0-FP, 101 ms en CPU, 0 AdvFP |

## Limitaciones y advertencias

- Recortes extremos: en el caso más difícil de recortes de área del 10%, el Recall@20 global cae al 31,6%; el autor recomienda migrar a bioforensics-convnextv2-tiny (57,1%) o bioforensics-dinov2-large (71,0%) para esos casos.
- Falsas alarmas intra-artículo: usado solo sobre pares de paneles distintos del mismo artículo, el modelo produce en torno a un 21% de falsas alarmas; el autor aconseja emparejarlo con bioforensics-patch-nano y revisión humana tras la recuperación Top-20.
- Verificación no independiente: los resultados de benchmarks del model-index figuran como no verificados; proceden del propio autor.
- Alcance de dominio: el modelo está entrenado para figuras científicas biomédicas; no hay evidencia en la información disponible de su rendimiento fuera de ese dominio.
- Idiomas: al ser un modelo de visión, no aplican capacidades multilingües; no se dispone de información sobre sesgos de representación en figuras.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe el riesgo de falsos positivos y negativos en la recuperación, con el 21% de falsas alarmas intra-artículo como referencia.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la formación se basó en datos CC-BY/CC0 y los resultados de benchmarks no están verificados de forma independiente; conviene validar en el corpus propio antes de su uso en producción.
- Repositorio recién creado: 0 descargas y 0 likes en el momento de la consulta, por lo que la comunidad de usuarios es inexistente y el soporte no está contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/bioforensics-nano
- Modelo complementario bioforensics-patch-nano: https://huggingface.co/lovetech-ai/bioforensics-patch-nano
- Modelo complementario bioforensics-convnextv2-tiny: https://huggingface.co/lovetech-ai/bioforensics-convnextv2-tiny
- Modelo complementario bioforensics-dinov2-large: https://huggingface.co/lovetech-ai/bioforensics-dinov2-large
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
