# fte123/Qwen2.5-Medical-COT

## Resumen

Qwen2.5-Medical-COT es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario fte123 y publicado en Hugging Face. El modelo parte de la versión ya cuantizada a 4 bits de Unsloth (unsloth/Qwen2.5-7B-Instruct-unsloth-bnb-4bit) y se ha entrenado con la librería Unsloth, que acelera el proceso de entrenamiento aproximadamente el doble. Por el nombre se intuye una especialización en dominio médico con razonamiento encadenado (chain-of-thought), aunque la model card no documenta el dataset ni el procedimiento de entrenamiento.

La relevancia de este modelo es limitada: se trata de un experimento de ajuste fino de un desarrollador individual, sin benchmarks publicados, sin documentación de datos de entrenamiento y con cero descargas. No debe confundirse con un modelo médico validado clínicamente. Su interés es principalmente como ejemplo de pipeline de fine-tuning con Unsloth sobre una base Qwen2.5 de 7B parámetros.

Arquitectónicamente hereda todo del Qwen2.5-7B-Instruct original: transformer decoder-only denso de 7.600 millones de parámetros, con una ventana de contexto de 32.768 tokens en la versión base (aunque no se confirma que el ajuste fino la preserve). El repositorio ocupa solo 0,2 GB, lo que sugiere que los pesos publicados podrían estar en formato cuantizado o incompletos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.600 millones (heredados de la base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la base Qwen2.5-7B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible (la base de partida es bnb-4bit) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (segun tags de Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención de múltiples cabezas con RoPE, normalización RMSNorm y activación SwiGLU, tal como se define en la familia Qwen2.5. La base utilizada es la versión de Unsloth cuantizada a 4 bits con bitsandbytes, lo que implica que el entrenamiento se realizó sobre pesos ya cuantizados, un enfoque típico de QLoRA.

Según la model card, el entrenamiento se llevó a cabo con Unsloth, que aplica optimizaciones de kernel (Triton) para acelerar el fine-tuning. No se especifica el número de tokens de entrenamiento, la composición del dataset, si se usó LoRA/QLoRA o full fine-tuning, ni si hubo etapas de RLHF o DPO. El sufijo "COT" en el nombre sugiere entrenamiento con cadenas de razonamiento (chain-of-thought), probablemente en el dominio médico, pero no hay documentación que lo confirme. Tampoco se detalla si se emplearon etiquetas think para el razonamiento explícito.

## Capacidades

- Generación de texto en inglés (único idioma declarado).
- Razonamiento encadenado (chain-of-thought), inferido del nombre del modelo, no confirmado en la model card.
- Especialización potencial en dominio médico, inferida del nombre, sin documentación del dataset.
- Herencia de las capacidades de Qwen2.5-7B-Instruct: generación de código, matemáticas, tool calling y comprensión multilingüe, aunque el ajuste fino podría haber degradado algunas de ellas.
- Soporte de tool calling y function calling: probable por herencia de la base, no verificado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: la model card solo declara inglés, aunque la base Qwen2.5 soporta más idiomas.
- Modo thinking explícito: no disponible en la documentación.

## Casos de uso

- Prototipado de asistentes de triaje médico: el modelo podría generar respuestas con razonamiento paso a paso sobre síntomas descritos en inglés, útil para demos y entornos de investigación, nunca para diagnóstico clínico real.
- Experimentación académica con fine-tuning médico: sirve como referencia para comparar pipelines de QLoRA con Unsloth sobre Qwen2.5-7B, dado que el repositorio es pequeño y replicable.
- Generación de explicaciones clínicas didácticas: para producir resúmenes razonados de literatura médica en inglés, siempre con revisión humana.
- Base para nuevos ajustes finos: al estar licenciado Apache 2.0, puede reutilizarse como punto de partida para especializaciones adicionales.
- Evaluación de degradación por cuantización: permite estudiar cómo afecta un ajuste sobre pesos 4-bit a las capacidades originales de Qwen2.5-7B.
- Pruebas de cadena de razonamiento en dominios especializados: útil para investigar cómo el chain-of-thought afecta a la factualidad en dominios de alto riesgo como la medicina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al derivar de un modelo de 7B, en FP16 requiere aproximadamente 15-16 GB; en cuantización 4-bit (GGUF Q4_K_M) unos 5-6 GB; en 8-bit unos 8-9 GB.
- GPU recomendadas: A100 40 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para 8-bit.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior usando cuantización 4-bit; en RTX 4090 sin cuantizar.
- Opciones de despliegue: transformers, text-generation-inference (TGI, segun tags), vLLM, llama.cpp y Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput estimados: no disponibles; dependerán del hardware y la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks publicados |
|---|---|---|---|---|---|
| Qwen2.5-Medical-COT (fte123) | 7,6 B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | No |
| Qwen2.5-7B-Instruct (Alibaba) | 7,6 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Sí (MMLU, HumanEval, GSM8K, etc.) |
| Meditron-7B (EPFL) | 7 B | 4.096 tokens | Llama 2 (uso restringido) | Hugging Face | Sí (datasets médicos) |
| BioMistral-7B | 7 B | 8.192 tokens | Apache 2.0 | Hugging Face | Sí (benchmarks biomédicos) |

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos, cobertura y calidad de los datos.
- Riesgo elevado de alucinación en dominio médico: un modelo ajustado sin validación clínica puede generar información falsa con apariencia de rigor.
- No apto para uso clínico, diagnóstico ni consejo médico sin supervisión de profesionales sanitarios.
- Solo declara inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- El ajuste se realizó sobre pesos ya cuantizados a 4 bits, lo que puede introducir degradación acumulada respecto a la base original.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.
- El tamaño del repositorio (0,2 GB) es anómalamente pequeño para un modelo de 7B en safetensors FP16 (esperable ~15 GB), lo que sugiere pesos incompletos, cuantizados o un fallo de subida.
- Aunque la licencia es Apache 2.0, la falta de documentación sobre el dataset podría plantear dudas sobre la procedencia de los datos de entrenamiento.
- No se confirma que el ajuste fino preserve las capacidades originales de tool calling, matemáticas o código de la base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fte123/Qwen2.5-Medical-COT
- Modelo base (Unsloth, 4-bit): https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
