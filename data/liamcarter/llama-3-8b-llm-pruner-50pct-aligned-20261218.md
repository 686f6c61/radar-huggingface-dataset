# LiamCarter/Llama-3-8B-LLM-Pruner-50pct-aligned-20261218

## Resumen

Llama-3-8B-LLM-Pruner-50pct-aligned-20261218 es un checkpoint derivado de Meta Llama 3 8B al que se ha aplicado una poda estructurada del 50 % mediante el método LLM-Pruner. El autor del repositorio, LiamCarter, publica los pesos resultantes en formato safetensors FP16, con 4.014.829.568 parámetros remanentes frente a los aproximadamente 8.030 millones del modelo original (reducción del 50,0037 %). La poda afecta a las dimensiones internas de cada capa: anchuras de las cabezas query, cabezas key/value y bloques FFN, que deben reconstruirse a partir de `meta.json` antes de cargar el state dict.

El interés de este checkpoint es de investigación: sirve como referencia reproducible de una poda estructurada al 50 % sobre Llama 3 8B, verificada byte a byte frente al modelo nativo de LLM-Pruner (291 tensores FP16). No se ha publicado ningún proceso de recuperación de rendimiento posterior a la poda (fine-tuning, destilación ni alineación), por lo que debe tratarse como una línea base de poda y no como un modelo listo para producción.

El repositorio se publicó el 18 de diciembre de 2026, ocupa 8,0 GB y no registra descargas ni likes en el momento de la consulta. La ficha se elabora íntegramente con la información disponible en la model card y los metadatos de Hugging Face; los datos ausentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3), con dimensiones internas reducidas por poda estructurada |
| Parametros totales | 4.014.829.568 (reducción del 50,0037 % respecto a Llama 3 8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (herencia de Llama 3 8B: 8.192 tokens nativos) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en FP16 |
| Idiomas soportados | No disponibles en los metadatos del repositorio |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (state dict FP16 por capas, 291 tensores) |
| Metodo de poda | LLM-Pruner, objetivo 50 %, variante "original baseline" |
| Ajuste nativo | native_ratio = 0,72782 |
| Tamano del repositorio | 8,0 GB |
| Modelo base | meta-llama/Meta-Llama-3-8B |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3 8B: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU en los bloques FFN. Sobre esa base, LLM-Pruner aplica una poda estructurada que elimina canales o cabezas completas, de modo que las dimensiones internas de cada capa (número de cabezas query, cabezas key/value y anchura del FFN) quedan reducidas de forma no uniforme. Por eso la carga no es directa: hay que reconstruir cada capa con las anchuras indicadas en `meta.json` y cargar `pruned_state_dict.safetensors` en modo estricto, usando el tokenizador original de Meta Llama 3 y llamando después a `model.half().eval()`.

No se documenta ningún entrenamiento adicional tras la poda: la variante es "original baseline", sin fine-tuning de recuperación, sin RLHF ni DPO posteriores, y sin datos sobre el corpus utilizado para calcular las importancias de poda. La única verificación declarada es la coincidencia byte a byte de los 291 tensores FP16 con el modelo nativo de LLM-Pruner. La reducción efectiva de parámetros es del 50,0037 %, lo que deja 4.014.829.568 parámetros; el ajuste `native_ratio=0,72782` indica la proporción de canales conservados en las dimensiones podadas.

## Capacidades

- Generación de texto autoregresiva en el dominio del modelo base, con el deterioro esperable tras una poda del 50 % sin recuperación.
- Razonamiento y conocimiento general heredados de Llama 3 8B, pero sin garantía de conservación al no haberse medido benchmarks.
- Generación de código y matemáticas: capacidad nominal del modelo base, no verificada en este checkpoint.
- Soporte de tool calling / function calling: no disponible de forma explícita; depende de la plantilla de chat que se aplique, que no se incluye en el repositorio.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas en la model card; los idiomas del repositorio aparecen como "no disponibles".
- Capacidades especiales (modo thinking, visión, audio): no disponibles; es un modelo exclusivamente de texto.
- Carga reproducible: el checkpoint incluye `meta.json`, `provenance.json`, `SHA256SUMS`, `LICENSE`, `Notice` y `USE_POLICY.md` para reconstruir y verificar los pesos.

## Casos de uso

- Investigación en compresión de modelos: servir como línea base reproducible de poda estructurada al 50 % sobre Llama 3 8B para comparar métodos de poda (LLM-Pruner frente a Wanda, SparseGPT, Sheared LLaMA) bajo las mismas condiciones de evaluación.
- Estudio de recuperación tras poda: punto de partida para experimentos de fine-tuning, destilación o LoRA que midan cuánto rendimiento se recupera con un presupuesto de cómputo dado.
- Análisis de sensibilidad por capa: al conservar `meta.json` con las anchuras por capa, permite estudiar qué dimensiones internas toleran más poda y correlacionar la reducción con la caída de perplejidad.
- Validación de pipelines de carga personalizados: útil para probar herramientas que reconstruyen arquitecturas dinámicamente a partir de metadatos en lugar de usar una clase fija de `transformers`.
- Experimentos de eficiencia en inferencia: con 4.014 millones de parámetros en FP16 (unos 8 GB de pesos), permite medir latencia y memoria frente al modelo original en el mismo hardware, aunque sin garantía de calidad.
- Docencia y divulgación: ejemplo práctico de poda estructurada con verificación de integridad (checksums SHA256) y trazabilidad de pesos.
- Evaluación de riesgos de modelos podados: medir cómo cambian sesgos, alucinación y robustez cuando se elimina el 50 % de los parámetros sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni perplejidad, ni comparaciones con el modelo base o con otros checkpoints podados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: unos 8 GB solo para pesos (4.014.829.568 parámetros × 2 bytes), más KV cache y activaciones; con contexto de 8.192 tokens el consumo total puede situarse en el rango de 10-12 GB según el tamaño de lote.
- GPU recomendadas: cualquier GPU con 16 GB o más de VRAM para FP16 con contexto largo (RTX 4090, RTX A5000, L4, A10G); A100 40/80 GB y H100 para lotes grandes o evaluación sistemática.
- GPU de consumo: cabe en FP16 en una RTX 4090 (24 GB) con holgura; en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) requiere reducir el contexto o cuantizar, y la cuantización no está documentada para este checkpoint.
- Opciones de despliegue: la carga requiere reconstruir la arquitectura desde `meta.json`, por lo que no funciona con un `AutoModelForCausalLM` estándar sin adaptación; vLLM, TGI y Ollama no soportan de serie arquitecturas con anchuras por capa variables. Sería necesario un script de carga propio o convertir los pesos a una arquitectura compatible.
- Latencia y throughput estimados: no disponibles. Al tener la mitad de parámetros que Llama 3 8B, el coste por token debería ser aproximadamente la mitad en el mismo hardware, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiamCarter/Llama-3-8B-LLM-Pruner-50pct-aligned-20261218 | 4.014.829.568 | No disponible (base: 8.192) | No disponible | llama3 | Hugging Face, 0 descargas |
| meta-llama/Meta-Llama-3-8B (base) | ~8.030 millones | 8.192 | Sí, publicado por Meta | llama3 | Hugging Face, ampliamente usado |
| Llama 3.2 3B (referencia de tamaño cercano) | ~3.210 millones | 128.000 | Sí, publicado por Meta | llama3 | Hugging Face, oficial |
| Checkpoints de poda LLM-Pruner sobre Llama 3 8B de terceros | Variable según objetivo | No disponible | Rara vez publicado | llama3 | Repositorios comunitarios dispersos |

La comparación relevante es con el modelo base: este checkpoint conserva el 50 % de los parámetros pero no aporta métricas que permitan cuantificar la pérdida de calidad. Frente a un modelo oficial de tamaño similar como Llama 3.2 3B, la diferencia clave es que el modelo oficial ha sido entrenado desde cero con un contexto de 128.000 tokens y benchmarks publicados, mientras que este checkpoint es un derivado podado sin recuperación ni evaluación.

## Limitaciones y advertencias

- Deterioro de calidad no medido: una poda estructurada del 50 % sin fine-tuning posterior provoca habitualmente caídas notables en razonamiento, código y matemáticas; no hay datos que cuantifiquen el daño en este checkpoint.
- Sin alineación posterior: la variante es "original baseline"; no se ha aplicado instrucción tuning, RLHF ni DPO, por lo que el modelo no está preparado para seguir instrucciones de forma fiable.
- Carga no estándar: requiere reconstruir las dimensiones por capa desde `meta.json`; las herramientas habituales (vLLM, TGI, Ollama, llama.cpp) no lo soportan sin conversión previa.
- Idiomas no documentados: los metadatos indican "no disponibles"; el modelo base de Llama 3 está orientado principalmente al inglés, con soporte multilingüe limitado.
- Contexto no documentado: la model card no especifica la longitud de contexto efectiva tras la poda; debe asumirse la del modelo base (8.192 tokens) como máximo.
- Riesgo de alucinación: no evaluado; en modelos podados sin recuperación suele aumentar.
- Sesgos: no evaluados en este checkpoint; hereda los del modelo base, que no se documentan en la model card.
- Licencia: Llama 3 Community License, con restricciones de uso comercial (límite de 700 millones de usuarios mensuales para titulares que no sean Meta, obligación de atribución y política de uso aceptable incluida en `USE_POLICY.md`).
- Repositorio sin tracción: 0 descargas y 0 likes; no hay evidencia de uso en producción ni de revisión por la comunidad.
- Trazabilidad: los pesos se verificaron byte a byte frente al modelo nativo de LLM-Pruner, pero no se documenta el script de poda ni la configuración completa del proceso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-LLM-Pruner-50pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Metadatos del checkpoint: https://huggingface.co/LiamCarter/Llama-3-8B-LLM-Pruner-50pct-aligned-20261218/blob/main/provenance.json
- Checksums: https://huggingface.co/LiamCarter/Llama-3-8B-LLM-Pruner-50pct-aligned-20261218/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/LiamCarter/Llama-3-8B-LLM-Pruner-50pct-aligned-20261218/blob/main/LICENSE
- Politica de uso aceptable: https://huggingface.co/LiamCarter/Llama-3-8B-LLM-Pruner-50pct-aligned-20261218/blob/main/USE_POLICY.md
- Aviso: https://huggingface.co/LiamCarter/Llama-3-8B-LLM-Pruner-50pct-aligned-20261218/blob/main/Notice
