# JCob0577/CAI-gguf

## Resumen
CAI es un ajuste fino (fine-tuning con LoRA) del modelo base Qwen/Qwen3-8B-Base, desarrollado por el usuario JCob0577 y publicado en formato GGUF cuantizado para su uso con llama.cpp. El modelo está orientado a contenido teológico católico en latín, tal como indica el corpus de entrenamiento (JCob0577/CAI-corpus) y el aviso de la model card, que lo califica como "research preview" no apto para producción.

Se trata de un modelo de 8B parámetros de la familia Qwen3, entrenado durante 1 época y 85.266 pasos con un val_loss de 3,0134 entre noviembre y diciembre de 2026, usando PEFT 0.21.3 y TRL 0.29.1 sobre Torch 2.6.0. La publicación en GGUF facilita su despliegue local en hardware de consumo mediante llama.cpp u Ollama.

Su relevancia estriba en ser un ejemplo de ajuste de un modelo base abierto de Qwen3 para un dominio especializado (teología católica), empaquetado directamente en cuantizaciones GGUF listas para usar. La licencia Apache 2.0 permite uso comercial según los términos del modelo base, aunque la calidad del ajuste no está validada con benchmarks públicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B-Base), ajuste mediante LoRA |
| Parámetros totales | 8B (heredados del modelo base Qwen/Qwen3-8B-Base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (ej. Q4_K_M, según los archivos del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA derivado de safetensors |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura transformer decoder-only de Qwen3-8B-Base (revisión 49e3418fbbbca6ecbdf9608b4d22e5a407081db4). El ajuste se realizó mediante LoRA (PEFT 0.21.3) con TRL 0.29.1 sobre PyTorch 2.6.0+cu124. Los datos de entrenamiento provienen del corpus JCob0577/CAI-corpus, compuesto por corpus teológicos en latín y conjuntos de evaluación asociados.

La ficha del autor registra 1 época de entrenamiento, 85.266 pasos, un val_loss final de 3,0134 y un periodo de entrenamiento del 15 de noviembre al 12 de diciembre de 2026. No se especifica el número de tokens totales, la composición exacta del dataset ni si hubo fases de RLHF o DPO. Existe una versión anterior ("legacy", marzo de 2026) basada en Qwen2.5-3B, conservada solo por trazabilidad. Los pesos finales se fusionaron y cuantizaron a GGUF (por ejemplo, `cai-merged.q4_k_m.gguf`).

## Capacidades
- Generación de texto en el dominio teológico católico latino para el que fue ajustado.
- Generación de texto de propósito general heredada del modelo base Qwen3-8B-Base.
- Capacidad de razonamiento y respuesta a instrucciones heredada del modelo base (aunque el ajuste LoRA puede degradar ligeramente el comportamiento general).
- Capacidades multilingües: no especificadas; el modelo base Qwen3 soporta múltiples idiomas, pero el ajuste se centra en latín y las pruebas de idiomas no están documentadas.
- Tool calling / function calling: no documentado; depende del comportamiento del modelo base, no verificado tras el ajuste.
- Soporte de agentes: no documentado.
- Modo "thinking": no documentado en esta ficha (las etiquetas think de Qwen3 podrían estar presentes en el base, pero no se confirma su conservación tras el ajuste).

## Casos de uso
- Consulta y recuperación de textos teológicos en latín: el modelo está ajustado sobre un corpus teológico latino, por lo que puede servir de asistente de consulta o resumen de documentación eclesiástica en ese idioma.
- Generación y traducción de contenido doctrinal en latín: útil para proyectos de digitalización o estudio académico de fuentes en latín eclesiástico.
- Prototipado de asistentes religiosos con advertencias explícitas: como "research preview", puede emplearse en entornos de investigación donde se documente que sus respuestas no son consejo pastoral.
- Evaluación de técnicas de fine-tuning con LoRA: por su trazabilidad (parámetros de entrenamiento, framework y dataset públicos), sirve como caso de estudio para reproducir un pipeline PEFT + TRL sobre Qwen3.
- Despliegue local con llama.cpp u Ollama: los GGUF cuantizados permiten ejecutar el modelo en estaciones de trabajo sin GPU dedicada mediante CPU, adecuado para pruebas en entornos aislados.
- Integración en pipelines de generación de texto con API compatible con OpenAI (tag `endpoints_compatible`): permite probar el modelo detrás de servidores de inferencia que acepten esa interfaz.
- Investigación sobre modelos de dominio especializado: útil para comparar el impacto del ajuste LoRA en un modelo base abierto de 8B frente al base sin ajustar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el val_loss de entrenamiento (3,0134), que no es comparable con métricas estandarizadas como MMLU o HumanEval.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la ficha; el repositorio pesa 5,0 GB, lo que sugiere cuantizaciones de 4 a 5 bits para un modelo de ~8B.
- GPU recomendadas: no especificadas. Por tamaño de un modelo de ~8B cuantizado a Q4_K_M, cabría razonablemente en GPUs consumer de 8-12 GB (RTX 3060 12GB, RTX 4070, RTX 4090), aunque esto no está confirmado por el autor.
- Cabe en GPU consumer: probablemente sí en GPUs de 8-12 GB con cuantización Q4; no documentado oficialmente.
- Opciones de despliegue: llama.cpp (`llama-cli -m cai-merged.q4_k_m.gguf`), Ollama mediante Modelfile con `FROM`, y servidores compatibles con endpoints OpenAI según el tag `endpoints_compatible`. vLLM y TGI no están documentados para este formato GGUF concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CAI (JCob0577) | 8B (base Qwen3-8B) | no disponible | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3-8B-Base | 8B | no disponible | Apache 2.0 | Pesos en HF |
| Qwen/Qwen3-8B | 8B | no disponible | Apache 2.0 | Pesos en HF |
| Qwen2.5-3B (base de CAI-legacy) | 3B | no disponible | Apache 2.0 | Pesos en HF |

La comparativa se limita a modelos de la misma familia, ya que no se dispone de benchmarks de CAI frente a alternativas en el mismo dominio teológico. CAI se distingue del Qwen3-8B-Base original por su ajuste LoRA especializado y por la disponibilidad directa en GGUF; el modelo base original se distribuye en safetensors.

## Limitaciones y advertencias
- El autor la califica explícitamente como "research preview" y "not a finished or production system", por lo que no debería usarse en producción sin evaluación propia.
- No es fuente de autoridad doctrinal; sus respuestas no constituyen consejo pastoral ni sustituyen a la autoridad eclesiástica competente.
- Riesgo de alucinación alto en materias doctrinales, admitido en la propia model card.
- Sesgos: no documentados. El sesgo del corpus teológico latino puede influir en las respuestas.
- Idiomas soportados no declarados; el ajuste en latín puede afectar a la calidad en otros idiomas.
- Longitud de contexto no declarada; no se puede garantizar el comportamiento del modelo base tras el ajuste en contextos largos.
- Sin benchmarks públicos que respalden la calidad del ajuste.
- Licencia Apache 2.0: permite uso comercial según los términos del modelo base, pero la responsabilidad sobre el uso del ajuste recae en el usuario.
- La model card no documenta verificación de seguridad, filtros de contenido ni evaluación de sesgo.

## Enlaces
- Modelo CAI-gguf en Hugging Face: https://huggingface.co/JCob0577/CAI-gguf
- Modelo base Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Versión legacy (Qwen2.5-3B): https://huggingface.co/JCob0577/CAI-legacy
- Dataset CAI-corpus: https://huggingface.co/datasets/JCob0577/CAI-corpus
