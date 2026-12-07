# 1000luca/FlexDM-LoRA-v1.0

## Resumen

FlexDM-LoRA v1.0 es un adaptador LoRA (PEFT) entrenado sobre el modelo base google/gemma-4-31B-it, desarrollado por el usuario 1000luca. No es un modelo generativo al uso: está diseñado para producir decisiones estructuradas sobre un estado dado (un documento, una conversación, una lista de dispositivos, etc.) y una o varias preguntas de opción múltiple o sí/no. La respuesta no se genera como texto, sino que se lee como una distribución de probabilidad sobre las etiquetas de las opciones a partir de los logits en la posición `Answer: (`.

El adaptador resuelve el problema de obtener decisiones calibradas y deterministas en tareas de clasificación y elección múltiple sin depender de la generación libre del modelo. Se sirve exactamente igual que FlexDM (mismos prompts, política de lectura y temperaturas), con el adaptador cargado en vLLM. El repositorio incluye tanto la copia para vLLM como la copia para transformers/PEFT, con una diferencia técnica relevante en las capas de atención de Gemma 4.

Con 63 descargas y 0 likes en el momento de la consulta, es un artefacto de nicho orientado a evaluación de decisiones estructuradas. El adaptador tiene 0,49B parámetros entrenables sobre las 60 capas de texto del modelo base de 31B, y el repo ocupa 3,9 GB. La licencia cc-by-sa-4.0 y la dependencia de un modelo base con su propia licencia condicionan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 (modelo base google/gemma-4-31B-it) |
| Parametros totales | 0,49B entrenables en el adaptador; base de 31B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (max_model_len en vLLM); límite de 131.071 tokens por fila |
| Tipos de cuantizacion | FP8 per-block en carga del base (fp8_per_block) en la configuracion de servicio documentada |
| Idiomas soportados | no disponible |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (adapter_model.safetensors); copia PEFT en peft/ |
| Rango LoRA | r 64, lora_alpha 64 en servicio (128 en entrenamiento, fuerza 0.5) |
| Capas objetivo | q/k/v/o/gate/up/down_proj de las 60 capas de texto |
| Libreria | peft |
| Pipeline | multiple-choice |
| Tamano del repo | 3,9 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con dropout 0 aplicado a las siete proyecciones (q, k, v, o, gate, up, down) de las 60 capas de texto del modelo Gemma 4 de 31B. Se entrenó en float32 sobre pesos bf16. Un detalle técnico relevante: las capas de atención completa de Gemma 4 no tienen `v_proj` (atención con `attention_k_eq_v`, donde V es la salida de `k_proj`), por lo que en transformers el LoRA de `k_proj` afecta tanto a K como a V. En vLLM, la porción V del `qkv_proj` fusionado recibe su propio LoRA, de modo que la copia servida repite el LoRA de `k_proj` como `v_proj` en las 10 capas afectadas (5, 11, ..., 59). El `lora_alpha` almacenado de 64 aplica la mitad del cambio entrenado (W + 0,5 · ΔW).

El entrenamiento consistió en una época sobre 90.007 preguntas (80.512 peticiones), 934 pasos de unos 64k tokens, con AdamW, lr 1e-4, 3% de warmup y luego coseno, y clipping de gradiente 1.0, en una RTX PRO 6000 Blackwell Max-Q durante unas 31 horas. La función de pérdida por pregunta combina entropía cruzada contra la etiqueta gold (o la distribución de anotadores), 1.0 · KL(base ‖ modelo) y 0.3 · Brier (más RPS para escalas de anotadores), todo sobre la distribución servida con softmax de logits soft-capped a las temperaturas de servicio. La distribución base es la de Gemma congelado leído por FlexDM (vLLM FP8), promediada sobre el orden original y el invertido de opciones, lo que mantiene el adaptador cerca del base. Los datos se componen de un 60% de datasets públicos etiquetados por humanos (CommonsenseQA, QASC, OpenBookQA, AQuA-RAT, MATH train, StrategyQA, QuaRTz, WiCE, FaithDial, IBM ArgQ-30k, PAWS, titulares de sarcasmo, NLU++, Taskmaster-2, oasst2 solo mensajes humanos, humor de ColBERT), un 20% de decisiones generadas por código propio con respuestas calculadas, un 15% de otros dominios (Civil Comments, Measuring Hate Speech, ETHICS, GoEmotions, temas financieros, BIGPATENT, SciCite) y un 5% (4.500 preguntas) de los splits oficiales de train de siete benchmarks del Decision Index (HoVer, Amazon ESCI, New Yorker matching, BANKING77, CLINC150, GSM8K, WinoGrande). Se aplicó descontaminación contra las 140.620 filas de la suite pública 0.3 y los ítems públicos de JevBench.

## Capacidades

- Decisiones estructuradas de opción múltiple: devuelve una probabilidad por opción leyendo los logits de las etiquetas en `Answer: (`, sin generar texto libre.
- Preguntas de sí/no con la misma política de lectura (temperatura `noul` específica).
- Manejo de estados largos: documentos, conversaciones o listas de dispositivos como entrada, con ventana de hasta 131.071 tokens por fila.
- Entre 2 y 255 opciones por pregunta; las filas más largas se rechazan como `unsupported` sin truncar.
- Múltiples preguntas por petición, presentadas en paralelo dentro de una misma pasada forward.
- Regla de lectura doble para peticiones de hasta 3.000 tokens (turno de usuario repetido con la frase `Read the same input again before answering:`).
- Plantilla de chat de Gemma con el modo thinking desactivado (etiquetas think desactivadas).
- Capacidades heredadas del base (razonamiento, código, matemáticas, multilingüismo) solo en la medida en que se usan para producir la distribución sobre opciones; no se exponen como generación.
- Tool calling, agentes y multi-step reasoning: no documentados como capacidades del adaptador.

## Casos de uso

- Clasificación de tickets de soporte: dado un mensaje de usuario como estado y una pregunta con las categorías posibles (por ejemplo, las de BANKING77 o CLINC150), el adaptador devuelve una distribución de probabilidad sobre la categoría, útil para enrutado automático con umbral de confianza.
- Verificación de hechos y atribución: con un documento y una pregunta de sí/no o de elección entre pasajes, se obtiene la probabilidad de que una afirmación esté respaldada, aprovechando el entrenamiento en HoVer y FaithDial.
- Moderación de contenido: sobre un comentario como estado, preguntas de opción múltiple sobre toxicidad o tipo de discurso (entrenado con Civil Comments, Measuring Hate Speech y ETHICS) permiten umbrales calibrados en lugar de generación libre.
- Evaluación de calidad de resúmenes o respuestas: con el texto fuente y el candidato, preguntas de elección múltiple sobre fidelidad o corrección, apoyándose en WiCE y FaithDial.
- Selección de herramientas o acciones en un pipeline: dado el estado de la conversación y una lista de herramientas como opciones, el adaptador puntúa cada una; el 20% de datos sintéticos incluye elección de herramienta.
- Recuperación en documentos largos: con un documento de hasta 131k tokens y una pregunta de opción múltiple sobre qué pasaje responde, se obtiene una distribución sobre los candidatos, útil en pipelines RAG con reranking probabilístico.
- Razonamiento aritmético y lógico acotado: preguntas de opción múltiple sobre resultados calculados (GSM8K, aritmética, calendarios, puzzles lógicos) donde se necesita una probabilidad por opción en lugar de una cadena generada.
- Análisis de sentimiento y emociones: con GoEmotions o reseñas como estado, preguntas de elección múltiple sobre la emoción dominante, con distribución calibrada para agregación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el adaptador se entrenó con un 5% de datos de los splits de train de siete benchmarks del Decision Index (HoVer, Amazon ESCI, New Yorker matching, BANKING77, CLINC150, GSM8K, WinoGrande) y que se evaluó contra la suite pública 0.3 y JevBench, pero no se incluyen cifras de rendimiento en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: la configuración de servicio documentada usa una GPU con unos 75 GB libres, con `gpu_memory_utilization` 0.70 y cuantización FP8 per-block del base al cargar.
- GPU recomendadas: una RTX PRO 6000 Blackwell Max-Q fue la usada en entrenamiento; para servicio, GPU con al menos 75 GB libres (A100 80GB, H100 80GB, RTX PRO 6000). No se documenta que quepa en GPU de consumo.
- Consumer GPU: no disponible según la información; el base de 31B en FP8 y la ventana de 131k hacen improbable su despliegue en GPUs de consumo.
- Opciones de despliegue: vLLM 0.30.0 offline `LLM` con `enable_lora`, `max_lora_rank` 64, adaptador sin fusionar, TRITON_ATTN y prefix caching; también PEFT/transformers con la copia `peft/`. Entorno exacto: Python 3.12, torch 2.13.0+cu130, transformers 5.16.1. Variables `VLLM_USE_DEEP_GEMM=0` y `bin/` del venv primero en `PATH` (FlashInfer necesita `ninja`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlexDM-LoRA v1.0 | 0,49B adaptador sobre base 31B | 131.071 tokens | Decisiones de opción múltiple y sí/no | cc-by-sa-4.0 | Hugging Face (63 descargas) |
| FlexDM-LoRA v2.0 | no disponible | no disponible | Decisiones de opción múltiple y sí/no | no disponible | Hugging Face (1000luca/FlexDM-LoRA-v2.0) |
| FlexDM-LoRA v2.1 | no disponible | no disponible | Decisiones de opción múltiple y sí/no | no disponible | Hugging Face (1000luca/FlexDM-LoRA-v2.1) |
| Gemma 4 31B it (base) | 31B | no disponible | Generación general | licencia de Gemma | Hugging Face (google/gemma-4-31B-it) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no genera texto: solo produce distribuciones sobre opciones; no es adecuado para tareas generativas.
- Límite estricto de 131.071 tokens por fila y de 2 a 255 opciones por pregunta; las filas que exceden se rechazan como `unsupported` sin truncar, lo que puede romper pipelines que esperan truncado.
- La fuerza 0.5 (W + 0,5 · ΔW) es parte del comportamiento entrenado; servir el adaptador con otra fuerza cambia la calibración.
- Las temperaturas de servicio (`T = 10.9757 - 1.7016 ln(n options)` para choice, `T = 10.732` para noul) son específicas y deben respetarse para reproducir el comportamiento.
- La copia para transformers y la copia para vLLM no son idénticas: la de vLLM repite el LoRA de `k_proj` como `v_proj` en 10 capas; usar la copia equivocada en el motor equivocado degrada el resultado.
- Licencia cc-by-sa-4.0: impone compartir bajo la misma licencia las obras derivadas, lo que puede ser incompatible con uso comercial propietario; además, el modelo base Gemma tiene su propia licencia que hay que cumplir.
- Riesgo de alucinación: aunque no genera texto, la distribución sobre opciones puede estar mal calibrada en dominios fuera de la distribución de entrenamiento; el 5% de datos de benchmarks del Decision Index introduce sesgo hacia esos formatos.
- Idiomas soportados no documentados; el entrenamiento se describe con datasets mayoritariamente en inglés, por lo que el rendimiento en castellano no está garantizado.
- Sesgos conocidos: los datasets de entrenamiento incluyen fuentes con sesgos sociales (Civil Comments, Measuring Hate Speech, GoEmotions), que pueden propagarse a las decisiones.
- Sin métricas de benchmarks publicadas en la información disponible, la evaluación de calidad queda a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/1000luca/FlexDM-LoRA-v1.0
- Todas las versiones: https://huggingface.co/1000luca/FlexDM-LoRA
- Blog: https://1000luca.github.io/blog/flexdm/
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Version 2.0: https://huggingface.co/1000luca/FlexDM-LoRA-v2.0
- Version 2.1: https://huggingface.co/1000luca/FlexDM-LoRA-v2.1
- Repositorio FlexDM: https://github.com/1000luca/FlexDM/tree/v1.0
