# coldaser/FLIK_1.1

## Resumen

FLIK_1.1 es un modelo de lenguaje ruso entrenado desde cero por el usuario coldaser, con 51,8 millones de parámetros y arquitectura LlamaForCausalLM. Se trata de un proyecto educativo y experimental desarrollado en una única GPU RTX 5050, cuyo objetivo es servir como ejercicio de formación completa de un LLM (preentrenamiento y ajuste supervisado) sobre un presupuesto de hardware doméstico.

El modelo resuelve el problema de disponer de un pipeline reproducible de entrenamiento de LM pequeño en ruso con vocabulario propio de 32.000 tokens (SentencePiece BPE), formato conversacional ChatML sin sistema prompt y contexto efectivo de 1.024-2.048 tokens. Su relevancia es limitada fuera del ámbito didáctico: el autor declara que solo responde a saludos simples y reproduce algunos programas Python memorizados, con alucinaciones frecuentes y cálculos erróneos.

A fecha de la publicación cuenta con 0 descargas y 1 like en Hugging Face, un tamaño de repositorio de 0,2 GB y pesos disponibles en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, 12 capas, hidden 512, 8 cabezas de atencion, 4 KV-heads, GQA) |
| Parametros totales | 51.786.240 (51,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenado con 1.024) |
| Tipos de cuantizacion | no disponible (formato GGUF publicado; niveles concretos no detallados) |
| Idiomas soportados | ruso (ru) |
| Licencia | other |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo usa la arquitectura LlamaForCausalLM estándar con 12 capas, dimensión oculta 512, 8 cabezas de atención y 4 cabezas KV (atención de queries agrupadas), con un vocabulario de 32.000 tokens creado mediante SentencePiece BPE. El formato de diálogo es ChatML, sin necesidad de system prompt.

El entrenamiento se divide en dos fases: un preentrenamiento de 32.000 pasos con aproximadamente 786 millones de tokens (val loss 2,77) y un SFT de 3.000 pasos con unos 74 millones de tokens, que incluyen repeticiones de datos de preentrenamiento. El optimizador utilizado es un híbrido Muon + AdamW. Los datasets declarados son fineweb-2, Wikipedia, code-search-net-python, TinyStories, saiga_scored y GrandMaster-PRO-MAX. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional básico en ruso.
- Respuesta a saludos simples.
- Reproducción de algunos programas Python memorizados.
- Soporte de formato de diálogo ChatML.
- No hay evidencia de tool calling, capacidades de agente, visión, audio ni multi-step reasoning.
- Multilingüismo: únicamente ruso.

## Casos de uso

- Aprendizaje y docencia: sirve como ejemplo didáctico de entrenamiento completo de un LM desde cero en una GPU doméstica, útil en cursos o tutoriales de pretraining y SFT.
- Investigación en pipelines de bajo presupuesto: el modelo permite reproducir el flujo Muon + AdamW con datasets rusos y validar scripts de tokenización BPE.
- Pruebas de infraestructura de despliegue en local: al tener versión GGUF cabe en CPU y permite validar configuraciones de LM Studio, llama.cpp o servidores locales con modelos diminutos.
- Evaluación de cuantizaciones: el tamaño reducido (51,8 M de parámetros) lo hace adecuado para experimentar con cuantización y medir pérdida de calidad sin coste de GPU.
- Sanity check de prompts ChatML: útil para probar plantillas de conversación y parámetros de muestreo (temperature 0.3, top_p 0.9, repeat penalty 1.1 recomendados por el autor) en un modelo trivial.
- Didáctica sobre riesgos de alucinación: al documentar fallos (invención de hechos, bucles, mala aritmética), sirve como caso práctico de limitaciones de modelos pequeños sin ajuste suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El autor indica que el entrenamiento se realizó en una única RTX 5050, lo que da una referencia de consumo energético y memoria (~8 GB VRAM en el caso de esa tarjeta).
- Inferencia en GPU: con 51,8 M de parámetros y pesos en safetensors (~0,2 GB), cabe holgadamente en cualquier GPU consumer actual (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.).
- Inferencia en CPU: con el GGUF publicado es viable en CPU sin GPU, adecuado para LM Studio, llama.cpp u Ollama.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference, endpoints compatibles, llama.cpp/LM Studio vía GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLIK_1.1 | 51,8 M | 2.048 | ruso | other | safetensors + GGUF en HF |
| SmolLM2-135M | 135 M | 8.192 (según versión) | multilingüe | Apache-2.0 | HF |
| TinyLlama-1.1B | 1.100 M | 2.048 | inglés dominante | Apache-2.0 | HF |
| ruadapt / ru-tiny modelos rusos pequeños | no disponible | no disponible | ruso | variable | HF |

Nota: los datos de modelos comparables provienen de conocimiento general y pueden no reflejar especificaciones exactas de las versiones vigentes; verificar en sus respectivas model cards.

## Limitaciones y advertencias

- El autor advierte explícitamente que la modelo "inventa hechos frecuentemente, entra en bucles, calcula mal y responde fuera de tema".
- Recomienda no utilizarla para tomar decisiones.
- Solo cubre ruso y con calidad muy limitada; no soporta inglés ni otros idiomas.
- Contexto reducido a 2.048 tokens (entrenado con 1.024), insuficiente para documentos largos.
- Licencia "other" sin texto visible en la información proporcionada: es necesario consultar el repositorio antes de cualquier uso comercial.
- Proyecto educativo sin garantía de mantenimiento; 0 descargas y 1 like en el momento de la ficha.
- Riesgo alto de usar el modelo en producción: sin benchmarks, sin evaluación reproducible y con documentación mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coldaser/FLIK_1.1
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
