# hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF

## Resumen
Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF es una cuantización en formato GGUF publicada por el usuario hf92739 sobre su propio modelo derivado Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated, que a su vez es un ajuste o modificación denominada "abliterated" (ablación de direcciones de rechazo) del Gemma-4-E4B de Google. La publicación se centra en la cuantización, no en un nuevo modelo base: aplica una asignación presupuestada de tipos de cuantización GGUF por tensor (IQ2_XXS a Q8_0) usando la herramienta knapquant, con una matriz de importancia (imatrix) generada ad hoc.

El objetivo de la cuantización es ofrecer versiones de tamaño reducido con pérdida mínima de calidad, seleccionando para cada tensor el tipo GGUF que maximiza la fidelidad respecto al modelo de precisión completa dado un presupuesto de bytes. El modelo base tiene 7.463.013.674 parámetros y el repositorio ocupa 11,3 GB; la única variante publicada con tamaño explícito es Q8_0 (11,20 GB) junto con el fichero imatrix (8,87 MB).

Su relevancia práctica reside en que permite ejecutar un modelo de aproximadamente 7,5 mil millones de parámetros en llama.cpp con cuantizaciones optimizadas por tensor, un enfoque más fino que los cuantizados uniformes por defecto, y con la información de reproducibilidad e imatrix publicada. La licencia heredada es "gemma", con las condiciones que impone la familia Gemma de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS, ..., Q8_0 seleccionados por tensor (knapquant); versión publicada explícita: Q8_0 (11,20 GB) |
| Idiomas soportados | No disponibles |
| Licencia | gemma (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La información disponible describe únicamente el proceso de cuantización, no el entrenamiento del modelo base. El autor indica que el modelo base es hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated, resultado de una combinación de ajustes ("Nightcap" y "Heretic" con abliteración BERT) sobre Gemma-4-E4B; no se detalla el procedimiento de esos ajustes, ni el número de tokens, ni la composición del dataset de entrenamiento, ni si hubo RLHF o DPO.

El entrenamiento relevante aquí es la generación de la imatrix y el cuantizado. Según la model card, cada tensor se cuantiza a todos los tipos (de IQ2_XXS a Q8_0) con una matriz de importancia y `llama-quantize`, se guardan los tipos y las estadísticas de error para reproducibilidad, se evalúa el modelo de precisión completa con un conjunto de evaluación y se guardan los logits, se miden tasas KL por tensor y se generan mapas de asignación a distintos presupuestos de bytes mediante un solver de mochila "mkcp knapquant". La tabla PLE se fija en BF16. El autor señala expresamente que no se aplica RCO ni GSQ, solo la asignación presupuestada por tensor. Los datasets citados en los metadatos son OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data, SaladTechnologies/fiction-1b y Salesforce/wikitext, que se usan para la calibración de la imatrix y la evaluación.

## Capacidades
- Generación de texto conversacional (el tag del Hub incluye `conversational`).
- Ejecución en llama.cpp con cuantizaciones GGUF estándar, compatible con `endpoints_compatible`.
- Asignación de cuantización por tensor (IQ2_XXS a Q8_0) orientada a minimizar daño KL a presupuesto de bytes dado.
- Reproducibilidad documentada: tipos y estadísticas de error por tensor guardados; imatrix publicada (8,87 MB).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información publicada; probablemente heredadas del base Gemma-4-E4B, pero sin confirmación.

## Casos de uso
- Despliegue local en llama.cpp: cargar la variante Q8_0 (11,20 GB) o las variantes de menor presupuesto generadas con knapquant para ejecutar un modelo de ~7,5B parámetros en estación local sin pérdida innecesaria respecto a cuantizados uniformes.
- Evaluación de calidad de cuantización: comparar logits y KL con el modelo de precisión completa usando la imatrix y las estadísticas publicadas, para decidir qué presupuesto de bytes es aceptable en una tarea concreta.
- Fine-tuning y destilación con imatrix propia: reutilizar la imatrix o el método knapquant para producir cuantizados calibrados con datos del dominio del usuario (OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data, fiction-1b, wikitext).
- Chat conversacional sin filtros: el modelo base está "abliterated" y "Heretic", lo que en principio reduce los rechazos; adecuado para prototipos de asistencia conversacional donde se busca una política de seguridad más abierta (siempre bajo licencia Gemma).
- Integración en servicios con presupuesto de memoria: elegir una asignación de bajo presupuesto (tipo mixto) en lugar de Q4_0 uniforme para maximizar calidad KL dentro de un límite fijo de VRAM/RAM.
- Pipeline de reproducción de cuantizados: usar el repositorio y la herramienta knapquant en CI para regenerar versiones cuantizadas y verificar que el tipo asignado a cada tensor coincide con el publicado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (no se incluyen MMLU, HumanEval, GSM8K ni tablas de perplejidad/KL numéricas en la model card).

## Requisitos de hardware
- La única variante con tamaño publicado es Q8_0: 11,20 GB de fichero, lo que exige al menos ~12-13 GB de VRAM/RAM para cargar pesos, más el KV cache según contexto.
- El modelo base tiene 7,46B parámetros; las variantes mixtas de presupuesto menor (IQ2_XXS en algunos tensores) podrían reducir el tamaño, pero no se publican los tamaños de esas variantes.
- GPU recomendadas: no disponibles en la información; para Q8_0 se necesita una GPU con ≥16 GB (p. ej. RTX 4080/4090, A10, L4 con memoria suficiente) o CPU con 16 GB+ de RAM.
- Cabezas cota orientativa: Q8_0 no cabe en GPUs consumer de 8-12 GB; variantes mixtas de bajo presupuesto podrían caber en 8 GB, pero no hay datos verificados.
- Despliegue: llama.cpp (formato GGUF estándar), servidor de llama.cpp compatible con endpoints; el tag `endpoints_compatible` se está presente. vLLM, TGI, Ollama: no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de comparativas publicadas en la información proporcionada. Como referencia de categoría, el modelo base es un Gemma-4-E4B de ~7,5B parámetros; no hay en el material disponible datos de parámetros, contexto, rendimiento o licencia de alternativas como Llama 3/4 8B, Qwen3-8B o Mistral 7B para realizar una comparativa cuantitativa. No disponible.

## Limitaciones y advertencias
- El modelo base está "abliterated" y "Heretic": se ha reducido la dirección de rechazo, lo que puede aumentar la probabilidad de respuestas dañinas o inapropiadas; no apto para producción abierta sin una capa de moderación propia.
- La licencia es gemma, con las restricciones de la familia Gemma de Google (términos de uso y política de uso prohibido); no es una licencia permisiva tipo Apache o MIT.
- No se publican datos de idiomas, longitud de contexto, benchmarks ni evaluaciones de sesgo.
- La cuantización por tensor con presupuestos muy bajos (IQ2_XXS, IQ3) puede degradar calidad de forma no uniforme entre tareas; las estadísticas KL por tensor están publicadas, pero no una evaluación end-to-end.
- La model card no detalla el entrenamiento del modelo base ni los datasets de ajuste ("Nightcap", "Heretic", abliteración BERT); no se puede verificar la procedencia de sus capacidades.
- El autor es un usuario individual (hf92739) sin garantía de mantenimiento; el repositorio ocupa 11,3 GB.
- Reproducibilidad: la asignación de tipos depende de la imatrix y del presupuesto; regenerar con otra imatrix o versión de llama.cpp puede dar resultados distintos.
- No hay evidencia de soporte de tool calling, agentes o visión en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF
- Modelo base: https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated
- Herramienta knapquant: https://github.com/MissingPackage/knapquant
- Imatrix (GGUF): https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/imatrix.gguf
- Variante Q8_0 (GGUF): https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/gemma-4-e4b-nightcap-heretic-kq-q8_0.gguf
