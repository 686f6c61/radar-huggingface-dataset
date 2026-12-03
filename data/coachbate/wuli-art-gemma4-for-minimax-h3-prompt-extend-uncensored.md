# CoachBate/Wuli-art-Gemma4-for-MiniMax-H3-Prompt-Extend-Uncensored

## Resumen

Wuli-art-Gemma4-for-MiniMax-H3-Prompt-Extend-Uncensored es una conversión a GGUF Q8_0 de un modelo de 12B parámetros especializado en la mejora y expansión de prompts (prompt enhancement) para el sistema MiniMax-H3. El modelo original fue entrenado por Wuli-art sobre una base Gemma 4 de 12B, posteriormente sometido a una ablación de rangos arbitrarios (abliteration) por parte de tuanlai001 para eliminar los mecanismos de rechazo, y finalmente empaquetado en formato GGUF por CoachBate para su uso en Ollama y llama.cpp.

La relevancia de este modelo radica en su doble naturaleza: por un lado, es una herramienta de dominio específico para reescribir y enriquecer prompts de entrada orientados a MiniMax-H3; por otro, incorpora una variante "uncensored" que reduce drásticamente las tasas de rechazo (de 99/100 a 6/100 según las mediciones del autor upstream), lo que lo hace útil en escenarios creativos o de investigación donde los filtros estándar resultan restrictivos.

El repositorio incluye tanto los pesos del modelo de lenguaje en Q8_0 (11,8 GB) como un proyector visual en F32 (0,2 GB), lo que indica capacidades multimodales de entrada de imagen. El modelo declara licencia Apache-2.0, aunque los pesos base de Google Gemma 4 están sujetos a los Términos de Uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), con proyector visual multimodal |
| Parametros totales | 11.907.350.576 (aproximadamente 11,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F32 (proyector visual) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con Términos de Uso de Gemma aplicables a los pesos base) |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 de Google, un transformer decoder-only de 12B parámetros. Sobre esta base, Wuli-art realizó un ajuste fino específico para la tarea de expansión de prompts orientados a MiniMax-H3, empleando los formatos de sistema FL2VA/Ref2VA y el formato de usuario "Rewrite request". Posteriormente, tuanlai001 aplicó una técnica de abliteration mediante ablación de rangos arbitrarios (Arbitrary-Rank Ablation), que modifica únicamente 14 tensores correspondientes a `self_attn.o_proj` y `mlp.down_proj` en las capas 22 a 28. Esta intervención quirúrgica elimina la dirección de rechazo sin alterar el resto de los pesos.

La conversión a GGUF fue realizada por CoachBate renombrando los tensores al layout de Hugging Face Gemma 4 y aplicando `convert_hf_to_gguf.py` de llama.cpp con cuantización Q8_0 para el modelo de lenguaje y F32 para el proyector multimodal. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste fino original.

## Capacidades

- Generación de texto y reescritura/expansión de prompts para el sistema MiniMax-H3.
- Procesamiento de entrada de imagen mediante el proyector visual multimodal (F32).
- Modo "uncensored" con tasas de rechazo reducidas (6/100 frente a 99/100 del modelo base, según el autor upstream).
- Conversación multi-turno en formato chat (pipeline conversational).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de modo thinking (aunque el autor recomienda desactivarlo para esta tarea).
- Capacidad de seguir formatos de sistema específicos (FL2VA/Ref2VA) y el formato de usuario "Rewrite request".

## Casos de uso

- Expansión de prompts para MiniMax-H3: el modelo reescribe peticiones breves o ambiguas en prompts detallados y estructurados según los formatos FL2VA/Ref2VA, mejorando la calidad de las respuestas del sistema objetivo.
- Investigación sobre alineación y abliteration: permite estudiar el comportamiento de modelos con mecanismos de rechazo ablacionados y comparar la divergencia KL (0,0801) respecto al modelo original.
- Generación creativa sin restricciones: útil en entornos de escritura creativa, guionización o generación de contenido donde los filtros estándar limitan la expresividad, siempre con supervisión humana.
- Prototipado local en Ollama: al estar en formato GGUF Q8_0, puede desplegarse en estaciones de trabajo con GPU de consumo para pruebas rápidas de pipelines de mejora de prompts.
- Análisis de imágenes con descripción textual: el proyector visual F32 permite alimentar imágenes y obtener descripciones o prompts derivados de su contenido.
- Evaluación comparativa de cuantizaciones: sirve como caso de estudio para medir el impacto de Q8_0 frente a bf16 en tareas de reescritura de prompts.
- Automatización de preprocesado en pipelines de generación: integrado como paso previo que enriquece las peticiones de usuario antes de enviarlas a un modelo generador principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor upstream únicamente reporta métricas de abliteration: reducción de rechazos de 99/100 a 6/100 y divergencia KL de 0,0801 frente al modelo base. No hay datos de MMLU, HumanEval, GSM8K ni otras evaluaciones estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-13 GB para el modelo Q8_0 más el proyector F32 (0,2 GB) y overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100; cualquier GPU con al menos 16 GB de VRAM para Q8_0 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, justo) y similares con 16 GB o más.
- Opciones de despliegue: Ollama (recomendado, incluye Modelfile), llama.cpp, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend (base) | ~12B | no disponible | Apache-2.0 | safetensors | Modelo original con filtros de rechazo intactos |
| tuanlai001/gemma4-12b-h3-pe-heretic | ~12B | no disponible | Apache-2.0 | safetensors (bf16) | Versión abliterada en bf16, sin cuantizar |
| CoachBate/Wuli-art-Gemma4-...-Uncensored (este) | 11,9B | no disponible | Apache-2.0 | GGUF Q8_0 | Cuantización Q8_0 del anterior, lista para Ollama |

## Limitaciones y advertencias

- La divergencia KL de 0,0801 supera el umbral habitual de 0,07 considerado "lossless", por lo que se espera cierta deriva en la tarea de mejora de prompts respecto al modelo original.
- Solo se distribuye la cuantización Q8_0; no hay versiones Q4, Q5 ni bf16 en este repositorio.
- El autor advierte que el proyector visual F16 produce tokens basura; debe usarse obligatoriamente el F32.
- Con el modo thinking activado, 3 de 4 pruebas agotaron un presupuesto de 9.000 tokens sin producir respuesta; se recomienda desactivarlo (`think: false`).
- Al ser un modelo uncensored, puede generar contenido explícito o dañino; la responsabilidad de uso recae en el desplegador.
- Solo soporta inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La evaluación realizada por el autor es anecdótica (unas pocas prompts, dos semillas); no hay validación sistemática.
- Aunque la licencia declarada es Apache-2.0, los pesos base de `google/gemma-4-12B-it` están sujetos a los Términos de Uso de Gemma de Google, que deben revisarse antes de redistribuir o desplegar comercialmente.
- El modelo está especializado en una única tarea (expansión de prompts para MiniMax-H3); su uso como modelo generalista no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/CoachBate/Wuli-art-Gemma4-for-MiniMax-H3-Prompt-Extend-Uncensored
- Modelo base (abliterated): https://huggingface.co/tuanlai001/gemma4-12b-h3-pe-heretic
- Modelo original de Wuli-art: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend
- llama.cpp (conversión GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
