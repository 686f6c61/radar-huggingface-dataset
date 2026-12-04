# mr-andrey-isachenko/Tenet-16K-Nano-Lab-v1

## Resumen

Tenet-16K-Nano-Lab-v1 es un checkpoint de referencia publicado por un laboratorio de investigación independiente (mr-andrey-isachenko) dentro del proyecto Tenet Lab, antes Small Model Lab. Se presenta como un modelo de lenguaje pequeño orientado a razonamiento sobre incidentes en pipelines de datos, con énfasis en tool use, generación de SQL sobre DuckDB y resistencia a rechazos falsos y a texto de relleno. El autor lo describe como el checkpoint mini de referencia del proyecto, pensado para pruebas de humo reproducibles y compatibilidad con transformers.

El modelo se apoya en la familia Tenet, que incluye variantes de 3B (Qwen2.5-3B-Instruct), 8B (Llama-3.1-8B-Instruct) y 12B (Mistral-Nemo-Instruct-2407). Este checkpoint concreto se etiqueta con esos tres modelos base y con la arquitectura llama, aunque la información disponible no aclara de forma inequívoca qué pesos base subyacen al artefacto publicado. El repositorio incluye config.json, tokenizer_config.json, model.safetensors, lancet_basis.safetensors y lancet_recipe.json.

La relevancia del proyecto reside en su metodología: cirugía de subespacios en pesos (Lancet), RL con recompensas verificables y GRPO sobre entornos multi-turno con herramientas, y evaluación de degradación en FP8 e INT4. Es un trabajo de investigación aplicada más que un modelo de propósito general, y debe evaluarse con esa expectativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer compatible con Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU, KV-cache); tag de librería llama |
| Parametros totales | 16.384 según safetensors (dato del repositorio); la model card no declara el tamaño del checkpoint mini |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K según el nombre del modelo; no confirmado en la model card |
| Tipos de cuantizacion | FP8 e INT4 AWQ mencionados en la investigación; se anuncia una escalera CKA-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF anunciado en la escalera de cuantización |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer moderno con RMSNorm, RoPE, atención con query grouping (GQA), SwiGLU, enmascaramiento causal intra-documento y KV-cache, con kernels propios en Triton para RMSNorm fusionado, SwiGLU y entropía cruzada por chunks. El proyecto reporta un preentrenamiento sobre FineWeb-Edu con 4.0B tokens, tokenizador BPE de 32k y una rama de cooldown Chinchilla-optimal de 1.5B tokens, validado contra los logits de GPT-2 124M con error inferior a 1e-4.

El entrenamiento posterior combina destilación por rechazo con un profesor de 30B+ a través de una pasarela endurecida, SFT con LoRA y RL multi-turno con GRPO sobre un entorno con estado compatible con verifiers, construido sobre dbt Core, DuckDB y sqlglot, con inyección de fallos contrafactuales (product_bug, data_pipeline_artifact, mix_shift) y una rúbrica multiplicativa con puertas (resultado, evidencia y proceso). La innovación central es la cirugía Lancet: biproyección de Gram-Schmidt de direcciones de rechazo y relleno contra un ancla de razonamiento, proyección conjunta en o_proj y down_proj con reescalado por norma L2 por fila, y selección de capas por relación señal-colateral (SCR). Los adaptadores LoRA se fusionan solo a través de la proyección ortogonal.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento sobre incidentes de pipelines de datos y diagnóstico de fallos.
- Tool use y function calling en entornos multi-turno con herramientas aisladas.
- Generación y depuración de SQL sobre DuckDB.
- Razonamiento multi-paso con recompensas verificables durante el entrenamiento.
- Resistencia entrenada a rechazos falsos y a texto de relleno (unslop).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multimodales, de audio o de visión: no disponibles.

## Casos de uso

- Diagnóstico de incidentes en pipelines de datos: el modelo está entrenado sobre un entorno con fallos inyectados y confounders, por lo que puede razonar sobre causas probables y proponer evidencia verificable.
- Generación de consultas SQL sobre DuckDB: útil para construir consultas de validación y comprobaciones de integridad en flujos analíticos.
- Agentes de operaciones con tool calling: puede encadenar llamadas a herramientas en varios turnos para inspeccionar estado y confirmar hipótesis.
- Automatización de triaje en alertas: con contexto de 16K puede recibir logs y trazas extensas y resumir el incidente con pasos de resolución.
- Pruebas de humo y validación de pipelines de despliegue: el checkpoint está publicado como referencia reproducible para verificar compatibilidad con transformers y vLLM.
- Investigación en cirugía de pesos y cuantización: sirve como banco de pruebas para estudiar degradación en FP8 e INT4 y para reproducir experimentos de Lancet y GRPO.
- Asistente interno de documentación técnica en inglés: adecuado para equipos que trabajan en ese idioma y necesitan respuestas concisas sin rechazos innecesarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones con OpenEvals sobre 3.566 prompts en vLLM y una batería de hipótesis H1-H13 verificadas, pero no se aportan cifras numéricas de MMLU, HumanEval, GSM8K ni de las pruebas OpenEvals en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el dato de safetensors (16.384) no permite inferir el tamaño real del checkpoint. Si el modelo subyacente fuese de 3B, cabría en 8 GB en FP16 y en torno a 2-3 GB en INT4; si fuese de 8B, requeriría unos 16 GB en FP16.
- GPU recomendadas: no disponibles; por familia base, A100 o H100 para servicio en FP8, y RTX 4090 para variantes cuantizadas.
- GPU de consumo: probablemente viable en RTX 4090 y RTX 3090 con cuantización, sujeto a confirmar el tamaño real.
- Despliegue: transformers, vLLM, text-generation-inference y endpoints compatibles; se anuncia una escalera CKA-GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la model card cita métricas de TTFT, TPOT, req/s y coste por 1k incidentes, pero sin valores publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Tenet-16K-Nano-Lab-v1 | no confirmado (safetensors: 16.384) | 16K (por nombre) | Razonamiento de incidentes, SQL, tool use | Apache-2.0 |
| Qwen2.5-3B-Instruct | 3B | 32K | Instrucciones generales, multilingüe | Apache-2.0 |
| Llama-3.1-8B-Instruct | 8B | 128K | Instrucciones generales, tool use | Llama 3.1 Community |
| Mistral-Nemo-Instruct-2407 | 12B | 128K | Instrucciones generales, multilingüe | Apache-2.0 |

Los tres modelos base citados son alternativas directas por familia y tamaño. No hay datos de rendimiento comparativo en la información disponible para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- Es un checkpoint de investigación de un laboratorio unipersonal, con 2 likes y 587 descargas en el momento de la consulta; madurez y soporte limitados.
- El tamaño real del checkpoint no está claro: el recuento de safetensors (16.384) no coincide con ninguno de los modelos base citados, lo que impide planificar recursos con fiabilidad.
- Riesgo de alucinación inherente a modelos pequeños; la resistencia a rechazos falsos puede aumentar la confianza en respuestas incorrectas.
- La licencia Apache-2.0 facilita el uso comercial, pero los pesos derivados de Llama-3.1 podrían arrastrar condiciones adicionales si el checkpoint incorpora esos pesos; conviene verificar la procedencia.
- El contexto de 16K es inferior al de los modelos base de 8B y 12B (128K), lo que limita casos con documentos muy largos.
- No hay benchmarks publicados que permitan validar las afirmaciones de la model card.
- Las técnicas de cirugía de subespacios y RL con recompensas verificables pueden introducir sesgos específicos del dominio de incidentes de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-16K-Nano-Lab-v1
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab T4: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Tenet-3B: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Tenet-8B: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Tenet-12B: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- DOI: https://doi.org/10.5281/zenodo.24705758
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base Llama-3.1-8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo base Mistral-Nemo-Instruct-2407: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
