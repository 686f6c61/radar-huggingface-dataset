# Indexnusrefather/Carissime-Flash-35B-A3B-E20B-LoRA-BF16-GGUF

## Resumen
Carissime-Flash-35B-A3B-E20B-LoRA-BF16-GGUF es un ajuste fino (LoRA fusionada, presumiblemente en BF16 y con variantes GGUF) del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, desarrollado por el usuario Indexnusrefather. Está especializado en roleplay, escritura creativa y conversación de rol, y se ha entrenado sobre 175 millones de tokens de alta calidad procedentes del dataset Indexnusrefather/DSV-4.1-1017-RP-COT.

El modelo hereda la arquitectura MoE de la familia Qwen4 (designación interna del autor en los tags: qwen4_moe), con 35.000 millones de parámetros totales y unos 3.000 millones activos, lo que permite inferencia con un coste computacional reducido por token. El sufijo E20B no está documentado en la model card, por lo que su significado concreto no puede confirmarse.

Su relevancia es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card es mínima (una única frase descriptiva). La licencia Apache 2.0 facilita el uso comercial, pero la falta de documentación y de benchmarks publicados obliga a validar el comportamiento de forma empírica antes de considerarlo en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag qwen4_moe); detalles internos no disponibles |
| Parametros totales | 35B (según nombre del repositorio) |
| Parametros activos | Aprox. 3B (sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye variantes GGUF; lista exacta de niveles no disponible); BF16 en el nombre |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, y posiblemente safetensors BF16 (no confirmado en la documentación) |

## Arquitectura y entrenamiento
El modelo se basa en Qwen4-35B-A3B-Uncensored, una variante MoE de 35B totales con ~3B activos por token, de la que no se documentan detalles internos (número de expertos, capas, dimensión de atención, contexto de entrenamiento). El ajuste se etiqueta como LoRA fusionada (LoRA-BF16) usando la herramienta Unsloth, orientado a texto en inglés.

El entrenamiento de especialización se realizó sobre 175 millones de tokens del dataset Indexnusrefather/DSV-4.1-1017-RP-COT, centrado en roleplay y cadenas de pensamiento (el sufijo COT sugiere trazas de razonamiento). No se documenta si hubo fases de RLHF, DPO o similares, ni la composición detallada del dataset.

## Capacidades
- Generación de texto en inglés, con foco en roleplay y escritura creativa.
- Conversación multirronda y mantenimiento de personajes (presumiblemente, no verificado).
- Razonamiento paso a paso (el dataset de entrenamiento es de tipo COT; no se documenta un modo thinking explícito ni etiquetas think).
- Tool calling / function calling: no disponible (no documentado para este ajuste).
- Uso en agentes multi-paso: no documentado.
- Multilingüe: solo inglés declarado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Escritura creativa asistida: generar relatos, diálogos y escenas de ficción con coherencia estilística, aprovechando el ajuste específico sobre datos de RP.
- Simulaciones de conversación y juegos de rol: personajes con personalidad sostenida en conversaciones largas (contexto, sin embargo, no documentado).
- Prototipado de chatbots de entretenimiento: el modelo puede integrarse vía la librería transformers o un back-end GGUF (llama.cpp, Ollama) para pruebas de concepto.
- Generación de narrativas con razonamiento: el entrenamiento sobre datos COT puede facilitar borradores con estructura de "pensar antes de responder", útil para guiones y tramas.
- Evaluación de técnicas de post-entrenamiento: como ejemplo de LoRA fusionada con Unsloth sobre un modelo MoE, sirve para reproducir pipelines de ajuste en investigación.
- Despliegue local con cuantización: al ofrecerse en GGUF, puede ejecutarse en hardware de consumo para experimentos sin GPU de datacenter, siempre que el tamaño cuantizado lo permita (ver requisitos).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible oficialmente. Como referencia aproximada por tamaño (no proporcionada por el autor): 35B en BF16 exigirían del orden de 70-80 GB; en GGUF de 4 bits, del orden de 18-22 GB (estimación no verificada, sin pesos por parámetro confirmados).
- GPU recomendadas: no documentadas. Por tamaño, GPUs de datacenter como A100 80GB o H100 encajarían en BF16; en cuantización baja, GPUs consumer de 24 GB (RTX 4090/3090) serían el límite razonable.
- ¿Cabe en GPU consumer? Probablemente sí con cuantizaciones GGUF bajas (4-5 bits en 24 GB), pero no está confirmado en la documentación.
- Opciones de despliegue: llama.cpp y Ollama (por formato GGUF); transformers y text-generation-inference (según tags); vLLM no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carissime-Flash-35B-A3B-E20B (este) | 35B total, ~3B activos (MoE) | no disponible | no disponible | Apache 2.0 | HF, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B total, ~3B activos | no disponible | no disponible | no disponible | HF |
| Qwen3-30B-A3B (familia) | 30B total, ~3B activos | 32K nativo (hasta 131K) | publicados por Qwen | Apache 2.0 | ampliamente disponible |

La comparativa con Qwen3-30B-A3B es meramente orientativa por tamaño y arquitectura MoE; no debe asumirse equivalencia de rendimiento ni de contexto. No hay benchmarks de este modelo para comparar objetivamente.

## Limitaciones y advertencias
- Sesgos desconocidos: al estar entrenado en datos de RP en inglés, puede reforzar estereotipos o estilos propios de ese dominio.
- Riesgo de alucinación estándar de modelos generativos; la falta de evaluación no permite acotarlo.
- Sin datos de longitud de contexto, puede degradarse en conversaciones muy largas.
- Idioma limitado a inglés; rendimiento en español no verificado.
- Licencia Apache 2.0 permite uso comercial, pero el estado "Uncensored" del modelo base podría implicar menor filtrado de contenidos sensibles; el despliegue debería incluir moderación propia.
- Sin benchmarks ni descargas: el modelo no ha sido validado por la comunidad; trátese como experimental.
- La model card no detalla hiperparámetros, dataset ni procedimiento de fusión de la LoRA, lo que dificulta su reproducción.

## Enlaces
- Hugging Face: https://huggingface.co/Indexnusrefather/Carissime-Flash-35B-A3B-E20B-LoRA-BF16-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Dataset de entrenamiento: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
