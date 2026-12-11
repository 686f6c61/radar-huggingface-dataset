# inclusionAI/SingVL_S1_27B

## Resumen

Sing VL S1 27B es un modelo multimodal de decisión desarrollado por inclusionAI, construido sobre la base de Qwen3.5-27B. A diferencia de los modelos generativos convencionales, su función no es producir texto libre, sino responder preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, devolviendo probabilidades calibradas sobre etiquetas candidatas. Cada pregunta se codifica como un prompt completo y el modelo puntúa las opciones en la última posición de entrada.

El modelo cubre tres tipos de decisión: Choice, que selecciona una opción entre varias y devuelve una probabilidad por candidato; Noul, que estima la probabilidad de que una proposición de sí/no sea verdadera; y Score, que evalúa la entrada contra entre 2 y 10 niveles ordenados y devuelve la probabilidad de cada nivel junto con el nivel esperado. Esta orientación hacia decisiones tipadas lo hace adecuado para enrutamiento, clasificación, verificación de afirmaciones y moderación, más que para generación abierta.

Con 27.781 millones de parámetros y una arquitectura que combina atención bidireccional completa con Gated DeltaNet causal, Sing VL S1 27B se publica bajo licencia Apache 2.0 y está disponible en formato safetensors compatible con transformers. Su relevancia actual radica en ofrecer una alternativa determinista y probabilística a los LLM generativos en tareas de decisión estructurada, con resultados publicados en 43 benchmarks de texto y 11 de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención bidireccional completa y Gated DeltaNet (GDN) causal, base Qwen3.5-27B |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens para texto; 10.000 tokens de prompt para visión (64–2.304 tokens de imagen) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Sing VL S1 27B se apoya en el modelo Qwen3.5-27B y añade un cabezal de decisión tipada. La arquitectura combina atención bidireccional completa con Gated DeltaNet (GDN) causal, lo que permite codificar cada pregunta como un prompt completo y leer las probabilidades de las etiquetas candidatas en la última posición de entrada. El modelo procesa texto o JSON junto con hasta cuatro imágenes, insertando marcadores de imagen de forma automática cuando no se especifican explícitamente.

La evaluación pública se realizó con el adaptador Scheme1 v2, en BF16 con SDPA, una pasada forward por pregunta, el orden original de candidatos y temperatura 1. La longitud máxima de prompt fue de 65.536 tokens para texto y 10.000 para visión, con imágenes de entre 64 y 2.304 tokens (65.536–2.359.296 píxeles con una rejilla de fusión de 32 píxeles). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Decisión tipada con tres modos: Choice (selección entre opciones con probabilidad por candidato), Noul (probabilidad de proposición sí/no) y Score (evaluación en 2–10 niveles ordenados con nivel esperado).
- Procesamiento multimodal de texto, JSON y hasta cuatro imágenes por consulta.
- Lectura de probabilidades calibradas por etiqueta, apta para umbrales y enrutamiento.
- Soporte de tool calling y function calling, con resultados destacados en BFCL (97,70) y API-Bank (86,42).
- Razonamiento multi-paso y verificación de afirmaciones (HoVer 90,90, ContractNLI 87,09).
- Capacidades de clasificación de intenciones y enrutamiento (BANKING77 94,09, CLINC150+OOS 97,71).
- Detección de alucinaciones a nivel de respuesta (RAGTruth F1 85,02 en clase alucinada).
- Decisión sobre imágenes: VQA, infografías, documentos, emparejamiento imagen-texto y moderación de memes.
- Idiomas soportados: no disponible.

## Casos de uso

- Enrutamiento de consultas en sistemas multi-modelo: el modo Choice permite seleccionar el modelo o pipeline adecuado para cada petición con una probabilidad asociada, integrándose en un router que compara la confianza con umbrales configurables.
- Clasificación de intenciones en atención al cliente: con resultados de 94,09 en BANKING77 y 97,71 en CLINC150+OOS, el modelo puede etiquetar tickets y mensajes en categorías predefinidas sin generación libre.
- Verificación de afirmaciones en pipelines RAG: el modo Noul estima la probabilidad de que una respuesta esté respaldada por el contexto, útil para filtrar alucinaciones antes de mostrar la respuesta al usuario (RAGTruth F1 85,02).
- Moderación de contenido multimodal: la evaluación sobre Hateful Memes (85,33) y la capacidad de procesar hasta cuatro imágenes permiten clasificar publicaciones con texto e imagen en niveles de riesgo mediante el modo Score.
- Extracción y validación de documentos: con InfographicVQA (99,59) y KIE sobre CORD+FUNSD (96,43), el modelo puede responder preguntas tipadas sobre facturas, formularios e infografías para validación automática de campos.
- Selección de herramientas en agentes: BFCL (97,70) y When2Call (92,69) respaldan su uso para decidir qué función invocar y cuándo, devolviendo la opción con su probabilidad en lugar de una llamada generada.
- Evaluación de calidad y puntuación: el modo Score permite calificar respuestas, resúmenes o productos en escalas ordenadas de 2 a 10 niveles, devolviendo la distribución de probabilidad y el nivel esperado para análisis agregados.
- Decisión sobre capturas y UI: Mind2Web (96,20) sugiere aplicaciones en selección de elementos de interfaz y automatización de flujos web guiados por decisiones tipadas.

## Benchmarks y rendimiento

Resultados publicados en la model card (Public Decision Index 0.3: Text 75,76 sobre 140.178 peticiones; Vision 84,5116 sobre 12.210 peticiones, sin errores de inferencia).

| Benchmark | Metrica | Resultado |
|---|---|---|
| MMLU | accuracy | 90,34 |
| MMLU-Pro | accuracy | 81,30 |
| GPQA Diamond | accuracy | 67,35 |
| ARC-Challenge | accuracy | 97,61 |
| HellaSwag | accuracy | 98,59 |
| WinoGrande | accuracy | 97,16 |
| GSM8K | accuracy | 83,21 |
| BBH (tareas de opción fija) | accuracy | 96,53 |
| HLE | accuracy | 17,17 |
| BFCL | exact accuracy | 97,70 |
| API-Bank | accuracy | 86,42 |
| BANKING77 | macro-F1 | 94,09 |
| CLINC150+OOS | macro-F1 | 97,71 |
| RAGTruth (clase alucinada) | F1 | 85,02 |
| HoVer | accuracy | 90,90 |
| ContractNLI | macro-F1 | 87,09 |
| CV-Bench | accuracy | 90,33 |
| BLINK | accuracy | 88,66 |
| RealWorldQA | accuracy | 87,78 |
| CharXiv | accuracy | 88,53 |
| InfographicVQA | accuracy | 99,59 |
| MMMU-Pro vision | accuracy | 62,37 |
| R-Bench-M | accuracy | 63,16 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: al menos 80 GB para los ejemplos cortos, con memoria adicional para prompts largos, según la model card.
- GPU recomendadas: aceleradores con 80 GB o más, como A100 80 GB, H100 80 GB o H200.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) en BF16; se requeriría cuantización, de la que no se publican opciones.
- Opciones de despliegue: el repositorio incluye un adaptador de inferencia propio (`inference/model.py`, clase `SingVLS1`) sobre transformers, con preprocesado nativo y batching de preguntas de texto. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La evaluación pública usó una pasada forward por pregunta en BF16 con SDPA.
- Descarga del checkpoint: 111,1 GB de tamaño de repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Sing VL S1 27B | 27,78 B | 65.536 (texto) / 10.000 (visión) | Decisión tipada multimodal | Apache 2.0 |
| Qwen3.5-27B (base) | 27 B aprox. | no disponible | Generación de texto | no disponible |
| Modelos generativos multimodales de tamano similar | no disponible | no disponible | Generación abierta | no disponible |

No se dispone de datos de benchmarks comparativos directos con alternativas de la misma categoría en la información proporcionada. La comparación con la base Qwen3.5-27B es estructural, ya que Sing VL S1 27B la extiende con un cabezal de decisión; no se publican métricas del modelo base en esta ficha.

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto libre, solo probabilidades sobre etiquetas candidatas predefinidas. No es adecuado para tareas de redacción o diálogo abierto.
- El límite de cuatro imágenes por consulta y la ventana de 10.000 tokens de prompt en visión restringen escenarios con muchas imágenes o contextos visuales extensos.
- Los resultados en tareas de razonamiento complejo son limitados: HLE 17,17, ChessBench 30,52, MMMU-Pro vision 62,37 y R-Bench-M 63,16.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni idiomas soportados, lo que dificulta evaluar su comportamiento fuera del inglés.
- Riesgo de calibración defectuosa de probabilidades fuera de las distribuciones evaluadas; conviene validar umbrales en el dominio de producción.
- El requisito de 80 GB de VRAM en BF16 limita el despliegue a infraestructura de gama alta; no se publican recetas de cuantización.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-27B puede tener condiciones propias que conviene verificar.
- La evaluación pública usó el adaptador Scheme1 v2, mientras que el adaptador de inferencia descargable usa preprocesado nativo de transformers; pueden existir diferencias menores de resultados.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Repositorio de inferencia incluido en el modelo: `inference/` dentro del repositorio de Hugging Face
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
