# myalla/myT-LLM-1B-Step275

## Resumen

myT-LLM-1B-Step275 es un checkpoint de investigación de un modelo de lenguaje decoder-only de 1.000 millones de parámetros, desarrollado por Mahanth Yalla (IISc Bengaluru) dentro del proyecto myT-LLM. Se trata de un modelo entrenado desde cero ("from-scratch") en PyTorch, con arquitectura transformer estándar de 32 capas, dimensión oculta de 1536 y atención con GQA y RoPE. El checkpoint corresponde al paso 275 de entrenamiento, tras haber procesado 0,59B tokens, por lo que debe entenderse como un artefacto temprano de escalado y no como un modelo listo para producción.

Su relevancia es principalmente metodológica: documenta el diseño, las ablaciones y el proceso de preentrenamiento de un modelo fundacional pequeño desde cero, con un informe técnico y un repositorio públicos. La ventana de contexto es de 1536 tokens, el vocabulario de 100352 tokens (tokenizador BPE `cl100k_maha`) y la precisión de los pesos es `bfloat16`. La licencia es MIT y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (32 capas, d=1536, FFN 4224 con SwiGLU fusionado, GQA + RoPE) |
| Parametros totales | 1,00B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1536 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch state dict) y `model_config.pt`; no se publican safetensors ni GGUF |
| Vocabulario | 100352 tokens (BPE `cl100k_maha`) |
| Cabezas de atencion (Q / KV) | 256 / 128 |
| Tokens de entrenamiento | 0,59B (paso 275) |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only convencional: 32 capas, dimensión oculta de 1536, dimensión de FFN de 4224 con SwiGLU fusionado, 256 cabezas de consulta y 128 de clave/valor (GQA), con codificación posicional rotatoria (RoPE). El vocabulario es de 100352 tokens mediante un tokenizador BPE propio denominado `cl100k_maha`. Los pesos se distribuyen en `bfloat16`.

El entrenamiento se realizó desde cero en PyTorch y el checkpoint publicado corresponde al paso 275, con 0,59B tokens procesados. No se dispone de información sobre la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información proporcionada. El autor publica un informe técnico y un repositorio con ablaciones y curvas de hitos, pero los detalles concretos no están incluidos en la model card.

## Capacidades

- Generación de texto autoregresiva en inglés con muestreo configurable (temperatura, top-k, top-p, penalización por repetición).
- Modelo base sin ajuste por instrucciones: no hay evidencia de soporte de chat, tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés declarado.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- El checkpoint está pensado como artefacto de investigación para estudiar el escalado temprano, no como asistente funcional.

## Casos de uso

- Investigación sobre escalado temprano: el checkpoint permite reproducir y analizar curvas de pérdida y comportamiento a 0,59B tokens, útil para estudiar leyes de escalado en modelos de 1B.
- Experimentos de ablación de arquitectura: al incluir el código de arquitectura y configuración, se puede modificar el número de capas, la dimensión o el esquema de atención y comparar frente a este punto de referencia.
- Evaluación de tokenizadores BPE: el tokenizador `cl100k_maha` de 100352 tokens puede analizarse frente a otros tokenizadores en tareas de compresión y cobertura léxica en inglés.
- Docencia y formación: sirve como ejemplo completo y reproducible de un pipeline de preentrenamiento decoder-only en PyTorch, desde la definición del modelo hasta la generación.
- Generación de texto de dominio general en inglés para pruebas cualitativas: con prompts cortos (por debajo de 1536 tokens) se pueden inspeccionar capacidades emergentes y artefactos de generación.
- Base para ajuste fino experimental: al ser un modelo pequeño con licencia MIT, puede usarse como punto de partida para probar técnicas de fine-tuning o destilación en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una comparativa zero-shot de la familia `myT-LLM-390M` evaluada con `lm-evaluation-harness` v0.4.13 en una RTX 4060, pero los valores numéricos no aparecen en la información proporcionada y no se deben inferir.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 2 GB para los pesos, más overhead de activaciones y KV cache; en la práctica, entre 3 y 4 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor reporta evaluaciones en una RTX 4060.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores; también en GPUs integradas con suficiente memoria compartida, aunque con latencia mayor.
- Opciones de despliegue: el quickstart oficial usa PyTorch puro (`architecture.py` y `tokenizer.py` incluidos en el repositorio). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF ni safetensors, estas herramientas requerirían conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| myT-LLM-1B-Step275 | 1,00B | 1536 | MIT | Hugging Face (PyTorch) | Checkpoint temprano (0,59B tokens), solo inglés |
| GPT-2 (1.5B) | 1,5B | 1024 | MIT | Hugging Face | Modelo base consolidado, ampliamente soportado |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face | Entrenado con ~3T tokens, soporte comunitario amplio |
| SmolLM-1.7B | 1,7B | 2048 | Apache 2.0 | Hugging Face | Entrenado con datos curados a gran escala |

La comparación debe interpretarse con cautela: myT-LLM-1B-Step275 está en una fase muy temprana de entrenamiento (0,59B tokens frente a billones en los modelos citados), por lo que su calidad esperada es muy inferior. Su interés es de investigación y reproducibilidad, no de rendimiento.

## Limitaciones y advertencias

- Checkpoint temprano: con solo 0,59B tokens de entrenamiento, la calidad de generación será limitada y es probable que produzca texto incoherente o repetitivo.
- Riesgo alto de alucinación y de errores factuales por falta de entrenamiento suficiente.
- Ventana de contexto corta (1536 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés declarado; no hay soporte multilingüe verificado.
- No es un modelo ajustado por instrucciones: no debe esperarse seguimiento fiable de instrucciones ni formato de chat.
- Formato de pesos PyTorch (`model.pt`) sin safetensors ni GGUF: requiere código propio para cargar y no es directamente compatible con la mayoría de servidores de inferencia.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye como artefacto de investigación sin garantías de idoneidad para producción.
- No se documentan sesgos específicos, pero al ser un modelo entrenado desde cero con datos no descritos, los sesgos son desconocidos y no auditados.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-1B-Step275
- Colección myT-LLM en Hugging Face: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Sitio del proyecto: https://mahanthyalla.in/myt-LLM/
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Informe técnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Benchmarks: https://github.com/Mahanth-Maha/myt-LLM/blob/main/benchmarks/results/BENCHMARKS.md
- Autor: https://mahanthyalla.in
