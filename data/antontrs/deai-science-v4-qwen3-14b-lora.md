# Antontrs/deai-science-v4-qwen3-14b-lora

## Resumen

DeAI-Science v4 es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-14B-Base, desarrollado por el usuario Antontrs. Su objetivo es transformar texto científico generado por IA en texto académico en ruso con estilo de tercera persona, reduciendo la probabilidad de ser detectado por clasificadores de contenido sintético. La propuesta se enmarca en la categoría de "style transfer" o humanización de texto, aplicada específicamente al dominio de la escritura científica en ruso.

El adaptador se entrena en tres fases secuenciales: un preentrenamiento continuado académico (CPT) sobre párrafos científicos rusos previos a 2022, un ajuste supervisado (SFT) de modo dual con pares de hechos y texto, y una fase de optimización de preferencias ORPO guiada por un detector de tres capas. El resultado declarado es una reducción sustancial de las puntuaciones de detección de IA en varios clasificadores, manteniendo métricas de calidad lingüística como RuCoLA y similitud semántica RoSBERTa.

El modelo base Qwen3-14B-Base aporta una arquitectura transformer densa de 14 mil millones de parámetros con ventana de contexto larga, aunque el adaptador en sí ocupa solo 0,5 GB y entrena 256,9 millones de parámetros. Es relevante ahora porque aborda un problema práctico y polémico: la detección de texto generado por IA en publicaciones académicas rusas, un área con pocos recursos abiertos y con implicaciones éticas importantes en integridad científica.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-14B-Base |
| Parametros totales | 14B (modelo base) + 256,9M entrenables (adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-14B-Base) |
| Tipos de cuantizacion | No disponible (adaptador en bf16 puro) |
| Idiomas soportados | Ruso (ru) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA), librería peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango r=64 y alpha=128, entrenado en precisión bf16 sobre el modelo base Qwen/Qwen3-14B-Base. El entrenamiento se organiza en tres etapas. La etapa 3A (Academic CPT) usa 2.046 párrafos científicos rusos previos a 2022 escritos en tercera persona, filtrados con RuCoLA ≥ 0,78, durante 1,5 épocas (loss final 1,6498). La etapa 3B (Dual-Mode Completion-Only SFT) emplea 1.360 pares verificados de ciencia rusa pura en tercera persona (formato Hechos → Texto + Edición, 2.040 muestras), durante 2,0 épocas (loss 0,7929). La etapa 3C (Detector-Guided ORPO) utiliza 1.086 pares de preferencia puntuados por un detector de tres capas, con beta=0,25 y lr=1,2e-5, durante 1,5 épocas, alcanzando un 80,8 % de precisión en recompensas.

La innovación principal es el uso de ORPO guiado por detector: en lugar de alinear con preferencias humanas genéricas, las preferencias se construyen a partir de las puntuaciones de clasificadores de detección de IA, optimizando directamente la reducción de la señal detectable. El adaptador opera en modo "completion-only", es decir, se entrena solo sobre la continuación del texto objetivo, no sobre el prompt.

## Capacidades

- Generación de texto académico en ruso en tercera persona con estilo científico.
- Transformación de hechos o borradores en párrafos científicos completos (modo dual Hechos → Texto + Edición).
- Reducción de la detectabilidad por clasificadores de IA (GigaCheck, RuRoBERTa-Sci, AI_Risk, detector de tres capas).
- Mantenimiento de calidad lingüística rusa medida con RuCoLA (0,803–0,931) y similitud semántica RoSBERTa (0,972–0,989).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del ruso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reescritura de borradores científicos en ruso: el adaptador convierte texto generado por IA o borradores informales en párrafos académicos en tercera persona, útil para investigadores que preparan manuscritos en ruso y quieren un estilo consistente.
- Normalización de estilo en revistas y tesis: se puede aplicar como paso de post-procesado sobre textos ya redactados para alinearlos con el registro académico ruso y reducir marcadores estilísticos de IA.
- Generación de secciones a partir de hechos estructurados: el modo dual Hechos → Texto permite partir de una lista de hallazgos y obtener un párrafo científico redactado, adecuado para informes técnicos y resúmenes.
- Preprocesado para pipelines editoriales: integrado como etapa de estilo antes de la revisión humana, ayuda a homogeneizar la voz de autores múltiples en publicaciones conjuntas.
- Investigación sobre detección de IA: el adaptador y sus pares de preferencia puntuados por detectores sirven como material de estudio para evaluar la robustez de clasificadores de texto sintético en ruso.
- Docencia y formación en redacción científica: permite a estudiantes comparar un texto generado y su versión "academicizada" para aprender convenciones de estilo en tercera persona.

## Benchmarks y rendimiento

Evaluación ciega declarada por el autor (v4.1, 100 % de dígitos y citas exactos). Se muestra el porcentaje de párrafos marcados como IA (≥ 0,5) y las puntuaciones de detectores antes y después del adaptador.

| Benchmark | Marcados (≥0,5) antes → después | GigaCheck antes → después | RuRoBERTa-Sci antes → después | AI_Risk antes → después | RuCoLA | RoSBERTa Sem |
|---|---:|---:|---:|---:|---:|---:|
| Real Blind VLGU-1912 (24 párrafos, Antiplagiat 1.9.2 = 64,77 % AI) | 41,7 % → 12,5 % | 0,384 → 0,148 | 0,679 → 0,614 | 0,456 → 0,353 | 0,803 | 0,989 |
| Science Energy (2 párrafos) | 100,0 % → 0,0 % | 1,000 → 0,015 | 0,632 → 0,500 | 0,779 → 0,312 | 0,931 | 0,981 |
| Tech Backend (2 párrafos) | 50,0 % → 0,0 % | 0,620 → 0,002 | 0,755 → 0,332 | 0,584 → 0,248 | 0,915 | 0,972 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB, pero requiere cargar el modelo base Qwen3-14B-Base completo para inferencia.
- VRAM estimada para el modelo base en bf16: aproximadamente 28 GB; en cuantización de 8 bits, unos 15–16 GB; en 4 bits, unos 9–10 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 con offloading parcial o cuantización 8 bits; RTX 3090/4080 (16–24 GB) para cuantización 4 bits.
- Cabe en GPU de consumo con cuantización 4 bits (por ejemplo, RTX 3090, RTX 4090, RTX 4080).
- Opciones de despliegue: transformers + peft para cargar el adaptador; llama.cpp/Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; vLLM y TGI admiten LoRA en algunos casos, pero no se documenta compatibilidad específica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la categoría de adaptadores LoRA para humanización de texto científico en ruso. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeAI-Science v4 (este) | 14B base + 256,9M LoRA | No disponible | Ver tabla de benchmarks | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador está diseñado explícitamente para evadir detectores de IA, lo que plantea riesgos éticos en integridad académica y publicación científica; su uso puede violar políticas editoriales.
- Solo soporta ruso; no hay evidencia de funcionamiento en otros idiomas.
- Los benchmarks son autoinformados por el autor, con muestras pequeñas (2 párrafos en dos de los tres conjuntos) y sin validación independiente.
- La licencia no está especificada, lo que impide confirmar si se permite uso comercial.
- Riesgo de alucinación heredado del modelo base Qwen3-14B-Base, no evaluado específicamente en la model card.
- El entrenamiento se limita a texto científico en tercera persona; puede degradar el estilo en otros géneros o registros.
- No se documentan sesgos conocidos, pero el corpus de entrenamiento (párrafos previos a 2022) puede arrastrar sesgos de la literatura científica rusa de esa época.
- La fusión del adaptador con el modelo base es necesaria para despliegues en llama.cpp/Ollama; no se documenta el procedimiento ni la pérdida de calidad asociada.

## Enlaces

- Hugging Face: https://huggingface.co/Antontrs/deai-science-v4-qwen3-14b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B-Base
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
