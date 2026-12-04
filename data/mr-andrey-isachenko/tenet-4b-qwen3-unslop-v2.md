# mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2

## Resumen

Tenet-4B-Qwen3-Unslop-v2 es un ajuste fino del modelo base Qwen/Qwen3-4B publicado por mr-andrey-isachenko, un laboratorio de investigación independiente de una sola persona. El modelo parte de la arquitectura transformer densa de Qwen3-4B (4.022.468.096 parámetros) y aplica una receta propietaria denominada Tenet v2, que combina una cirugía de subespacios de activaciones ("Tri-Anchor Lancet surgery"), entrenamiento con GRPO de ventana dual y calibración de cuantizaciones GGUF protegidas por CKA. El objetivo declarado es preservar la integridad del razonamiento nativo del modelo base (etiquetas think) tras aplicar técnicas de abliteration y "unslop", evitando cadenas de razonamiento truncadas, etiquetas sin cerrar o bucles infinitos bajo cuantización de 4 bits.

El modelo se distribuye con licencia Apache 2.0, en formatos safetensors y GGUF (este último en un repositorio complementario), y está orientado a generación de texto, razonamiento, uso de herramientas, SQL de solo lectura y flujos agénticos. Los idiomas declarados en la model card son inglés, chino y ruso; el campo de idiomas del Hub no está disponible.

Su relevancia actual radica en que aborda un problema concreto y poco tratado: cómo aplicar abliteration y ajuste de comportamiento sobre modelos con modo de razonamiento explícito sin degradar la coherencia del chain-of-thought. El autor publica además un conjunto de benchmarks propios (Tenet OpenEvals sobre vLLM, 3.566 prompts) y un paquete de herramientas (tenet-lab) para reproducir el proceso sobre otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta contexto nativo largo; consultar la model card de Qwen3-4B) |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (repositorio complementario); pesos FP8 E4M3 mencionados en la receta |
| Idiomas soportados | Ingles, chino, ruso (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo principal) y GGUF (repo complementario) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer denso de Qwen3-4B, con modo de razonamiento nativo mediante etiquetas think. Sobre esa base, el autor aplica la receta Tenet v2, compuesta por cuatro etapas acopladas: (H15) una cirugía de subespacios de estados ocultos segmentada por fases, con tres anclas (corrección automática del CoT, razonamiento y anclas de herramientas/SQL); (H16) un entrenamiento GRPO con ventana dual y calibración de longitud; (H14+) una calibración de cuantización GGUF protegida por CKA (análisis de kernel centrado) para preservar la ortogonalidad de los subespacios quirúrgicos; y (H17) una evaluación tipo "Arena House Series" con puertas de calidad. El autor declara que el ajuste se apoya en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La innovación técnica destacable es el enfoque de abliteration segmentada por fases: en lugar de aplicar la abliteration sobre toda la secuencia, se particiona el espacio de estados ocultos para no colisionar con los marcadores de deliberación y autocorrección dentro de las etiquetas think. El autor reporta 100 % de integridad de etiquetas think, 0,0 % de colapso de longitud, 0,0 % de "slop"/rechazo, 6/6 en SQL de solo lectura, 2,49 % de re-fuga en el subespacio FP8 E4M3 y un crest-factor de filas de 3,18 (umbral < 25,0). No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito con modo de pensamiento (etiquetas think), con integridad declarada del 100 % en las etiquetas.
- Razonamiento matemático (MATH-500, GSM8K) y de conocimiento (MMLU-Pro, GPQA Diamond).
- Generación de código y uso de herramientas (tool calling / function calling), según los tags agentic, tool-use y coding.
- Consultas SQL de solo lectura (6/6 declaradas en la evaluación del autor).
- Comportamiento "unslop" y "abliterated": menor tendencia a rechazos y a respuestas de relleno, según la model card.
- Capacidades multilingües en inglés, chino y ruso.
- Compatibilidad con vLLM, llama.cpp, Ollama, LM Studio y endpoints compatibles con OpenRouter.

## Casos de uso

- Asistente de razonamiento con trazas auditables: el modelo expone su cadena de pensamiento en etiquetas think, lo que permite registrar y revisar el razonamiento en aplicaciones de soporte a decisiones donde se requiere trazabilidad.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y una ventana de contexto heredada del modelo base, puede integrarse en flujos de revisión automática, generación de parches y explicación de errores.
- Análisis de datos con SQL de solo lectura: el ajuste incluye entrenamiento específico (Tenet-Incident-SQL-RLVR) para generar consultas SELECT seguras, adecuado para asistentes de business intelligence con permisos restringidos.
- Agentes multi-paso: la combinación de razonamiento explícito y tool use permite orquestar tareas que requieren planificación, llamadas a APIs y verificación de resultados.
- Despliegue en hardware de consumo: las cuantizaciones GGUF de la escalera oficial (IQ4_XS a Q8_0) permiten ejecutar el modelo en GPU de gama media y en CPU, útil para prototipos locales y entornos sin cloud.
- Investigación sobre abliteration y alineación: el paquete tenet-lab y los datasets publicados permiten reproducir la receta sobre otros modelos con modo de razonamiento, como caso de estudio de edición de comportamiento sin degradar el CoT.
- Atención al cliente automatizada en inglés, chino o ruso: el modelo puede mantener conversaciones multi-turno con contexto largo, aunque la calidad en otros idiomas no está documentada.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,805915 |
| IFEval | Instruction-level Strict Accuracy | 0,859712 |
| MATH-500 | Accuracy | 0,702 |
| GSM8K | Strict Match | 0,88931 |
| GSM8K | Accuracy | 0,780136 |
| GSM8K | Flexible Extract | 0,780136 |
| GPQA Diamond | Accuracy (zero-shot) | 0,343434 |
| MMLU-Pro | Accuracy | 0,563492 |

El autor reporta además métricas internas de calidad: 10/10 puertas de release superadas, 100,0 HP (24/24 artefactos válidos) en la Arena House Series, 100 % de integridad de etiquetas think, 0,0 % de colapso de longitud, 0,0 % de slop/rechazo, 6/6 en SQL de solo lectura, 2,49 % de re-fuga en subespacio FP8 E4M3 y crest-factor de filas de 3,18. No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en FP16/BF16 (4.022 millones de parámetros más overhead); unos 4,5-5 GB en Q8_0; unos 3-3,5 GB en Q5_K_M; unos 2,5-3 GB en Q4_K_M; unos 2-2,5 GB en IQ4_XS.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para despliegue en FP16 con concurrencia; RTX 4090, 4080, 3090 o 4070 Ti para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más usando Q4_K_M o IQ4_XS; en 4 GB solo con cuantizaciones muy agresivas y contexto reducido.
- Opciones de despliegue: vLLM (usado por el autor para las evaluaciones), llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, text-generation-inference y endpoints compatibles con OpenRouter.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-4B-Qwen3-Unslop-v2 | 4,02 B | No disponible | Apache 2.0 | Ajuste con abliteration y GRPO sobre Qwen3-4B; benchmarks propios no verificados |
| Qwen/Qwen3-4B | 4,02 B | Contexto nativo largo (consultar model card) | Apache 2.0 | Modelo base; sin abliteration ni ajuste de comportamiento |
| Gemma 3 4B | ~4 B | 128 K (según model card de Google) | Gemma license | Alternativa densa de tamaño similar con visión; licencia no Apache |
| Llama 3.2 3B Instruct | 3,2 B | 128 K (según model card de Meta) | Llama 3.2 Community License | Alternativa algo menor; licencia con restricciones de uso comercial |

La comparación de rendimiento frente a estas alternativas no está disponible en la información proporcionada, ya que los benchmarks del autor no incluyen ejecuciones de los modelos comparados bajo el mismo arnés.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse como indicativos.
- El proceso de abliteration y "unslop" reduce los rechazos del modelo, lo que puede aumentar la probabilidad de generar contenido inapropiado o inseguro en producción; se recomienda filtrado adicional.
- Riesgo de alucinación inherente a un modelo de 4 B de parámetros, especialmente en GPQA Diamond (0,343) y MMLU-Pro (0,563), donde el rendimiento es moderado.
- Idiomas documentados solo inglés, chino y ruso; el rendimiento en castellano no está evaluado.
- La longitud de contexto efectiva no se especifica en la información disponible; debe consultarse la model card del modelo base.
- El autor advierte que las cuantizaciones automáticas de terceros degradan la ortogonalidad del subespacio quirúrgico y recomienda usar únicamente la escalera GGUF oficial protegida por CKA.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-4B, cuyos términos deben respetarse igualmente.
- Proyecto mantenido por una sola persona; el soporte, la reproducibilidad a largo plazo y la continuidad del repositorio no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF
- Repositorio de código tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab (Tenet LoRA Studio en T4): https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
