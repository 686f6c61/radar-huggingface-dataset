# HR26kk/BLACK-BOX_max-164M-Backup

## Resumen

BLACK-BOX_max-164M-Backup es un checkpoint de archivo en frío (snapshot inmutable, "Gold Master") del modelo de lenguaje HR26kk/BLACK-BOX_max-164M, un transformer decoder-only de tipo SLM (small language model) desarrollado por Kunal Kumar (@HR26kk). El modelo resuelve generación de texto en inglés a pequeña escala y su relevancia es fundamentalmente de trazabilidad: preserva los pesos exactos previos a una expansión morfológica progresiva del autor (denominada "Surgery 1"), de modo que cualquier resultado reproducible debe referenciar este snapshot y no el modelo vivo.

Arquitectura decoder-only de 20 capas con dimensión oculta 768, MLP SwiGLU de 2048, atención GQA con 12 cabezas de consulta y 4 de clave/valor (ratio 3:1, head_dim 64), Pre-RMSNorm más QK-RMSNorm y RoPE con theta 500000.0 y contexto nativo de 2048 tokens. El tokenizer es el de SmolLM2-360M (BPE byte-level, vocabulario 49152, embeddings atados).

El dato de parámetros del repositorio (201.360.640 en safetensors) difiere de los 163.611.904 parámetros únicos que declara la model card; la discrepancia es coherente con pesos almacenados en float32 y posiblemente con tensores auxiliares o duplicados de estado, pero conviene tratarla como no verificada. Entrenado sobre 3.486.515.200 tokens del corpus SmolLM y publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BlackBoxMaxForCausalLM (decoder-only transformer, custom_code) |
| Parametros totales | 163.611.904 unicos segun model card; 201.360.640 segun safetensors del repo (dato no conciliado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (nativo) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (float32) |

Especificaciones internas adicionales: 20 capas, d_model 768, MLP intermedio SwiGLU 2048, 12 cabezas query / 4 cabezas KV (GQA 3:1, head_dim 64), Pre-RMSNorm + QK-RMSNorm con eps 1e-6, RoPE theta 500000.0, tokenizer SmolLM2-360M (BPE byte-level, vocab 49152, embeddings atados).

## Arquitectura y entrenamiento

Transformer decoder-only con atención de grupo (GQA) para reducir el coste de KV cache, normalización doble (Pre-RMSNorm en bloque más QK-RMSNorm sobre consultas y claves, eps 1e-6) y MLP con activación SwiGLU. La codificación posicional es RoPE con theta elevado (500000.0) pese a un contexto nativo de solo 2048 tokens, lo que sugiere margen para extrapolación posicional aunque no se documenta experimento alguno al respecto. La implementación es de código personalizado (`configuration_blackbox.py` y `modeling_blackbox.py`), por lo que requiere `trust_remote_code=True` en transformers.

El entrenamiento consumió 3.486.515.200 tokens del dataset HuggingFaceTB/smollm-corpus, alcanzando una pérdida de 2.4085 en el paso 13.300. No se documentan fases de RLHF, DPO ni SFT posteriores, ni composición detallada del dataset más allá del corpus de origen, ni innovaciones técnicas como decodificación especulativa o atención lineal. Este repositorio concreto es un archivo de pesos idénticos al modelo base, no un reentrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés con prompts cortos y contexto de hasta 2048 tokens.
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por su escala (34,00 % de precisión compuesta zero-shot).
- Finalización de texto y continuación de párrafos con temperatura y penalización de repetición configurables.
- Capacidad multilingüe: únicamente inglés declarado; no se garantiza calidad en otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducibilidad de investigación: usar este snapshot como referencia fija para replicar exactamente los resultados del modelo base antes de la expansión morfológica, dado que los pesos son inmutables.
- Baseline de comparación en experimentos de escalado: sirve como punto de partida de 163,6 M parámetros frente a variantes expandidas del mismo autor, con contexto de 2048 tokens suficiente para tareas cortas de evaluación.
- Generación de texto de bajo coste en entornos con recursos limitados: al ser un SLM de ~164 M parámetros, puede ejecutarse en CPU o GPU de gama baja para prototipos de continuación de texto en inglés.
- Fine-tuning ligero sobre dominio específico: la licencia Apache 2.0 y el tamaño reducido permiten ajustar el modelo en una sola GPU consumer para tareas de clasificación o generación acotada.
- Docencia y divulgación: ejemplo didáctico de arquitectura decoder-only moderna (GQA, SwiGLU, QK-Norm, RoPE) con código de modelado legible en el repositorio.
- Archivado y auditoría de modelos: el etiquetado `checkpoint-archive` y `backup` lo hace adecuado para conservar linaje de pesos en pipelines de gobernanza de modelos.
- Pruebas de integración de transformers con `trust_remote_code`: útil para validar el flujo de carga de código personalizado antes de desplegar versiones mayores.

## Benchmarks y rendimiento

La model card declara una precisión compuesta zero-shot del 34,00 % agregando ARC-Easy, ARC-Challenge, HellaSwag, MMLU y OpenBookQA, idéntica al modelo base. No se desglosan resultados por benchmark ni se aportan comparaciones numéricas con otros modelos en la información disponible.

| Benchmark | Resultado |
|---|---|
| ARC-Easy | no disponible (incluido en el compuesto del 34,00 %) |
| ARC-Challenge | no disponible (incluido en el compuesto del 34,00 %) |
| HellaSwag | no disponible (incluido en el compuesto del 34,00 %) |
| MMLU | no disponible (incluido en el compuesto del 34,00 %) |
| OpenBookQA | no disponible (incluido en el compuesto del 34,00 %) |
| Compuesto zero-shot | 34,00 % |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 0,65 GB (163,6 M parámetros) o 0,8 GB según el tamaño del repo; con overhead de activaciones y KV cache para 2048 tokens, el consumo se mantiene por debajo de 2 GB en fp32 y alrededor de 0,5-1 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3050, RTX 3060, RTX 4060, T4 y superiores. También es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requisito para cargar el código de modelado personalizado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la ausencia de pesos GGUF y de arquitectura estándar en transformers limita estas vías sin conversión manual.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BLACK-BOX_max-164M-Backup | 163,6 M (card) / 201,4 M (safetensors) | 2048 | Apache 2.0 | Hugging Face, requiere trust_remote_code | Compuesto zero-shot 34,00 % |
| SmolLM2-135M | 135 M | 8192 | Apache 2.0 | Hugging Face, transformers estándar | Tokenizer compartido con este modelo; sin datos de benchmark en la información disponible |
| SmolLM2-360M | 360 M | 8192 | Apache 2.0 | Hugging Face, transformers estándar | Tokenizer del que deriva el de este modelo; sin datos de benchmark en la información disponible |

No se dispone de resultados de benchmarks comparables de los modelos alternativos en la información proporcionada, por lo que la comparación de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre smollm-corpus, hereda los sesgos de esa fuente, no auditados en esta ficha.
- Riesgo de alucinación: elevado para un modelo de 163,6 M parámetros con 34,00 % de precisión compuesta zero-shot; no debe usarse para tareas factuales sin verificación.
- Limitaciones de contexto: ventana nativa de solo 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: únicamente inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código Python del autor; conviene auditar `modeling_blackbox.py` y `configuration_blackbox.py` antes de desplegarlo en producción.
- Discrepancia de parámetros: la model card declara 163.611.904 parámetros únicos mientras los safetensors suman 201.360.640; verificar antes de dimensionar infraestructura.
- Naturaleza de archivo: es un snapshot inmutable previo a la "Surgery 1"; no recibirá mejoras y no debe confundirse con el modelo vivo.
- Sin soporte documentado de tool calling, agentes ni cuantización, lo que limita su integración en pipelines de producción modernos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HR26kk/BLACK-BOX_max-164M-Backup
- Modelo base: https://huggingface.co/HR26kk/BLACK-BOX_max-164M
- Perfil del autor: https://huggingface.co/HR26kk
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Tokenizer de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
