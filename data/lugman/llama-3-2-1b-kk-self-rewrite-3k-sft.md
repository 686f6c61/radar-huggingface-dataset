# lugman/Llama-3.2-1B-KK-Self-Rewrite-3K-SFT

## Resumen

Llama-3.2-1B-KK-Self-Rewrite-3K-SFT es un ajuste fino (fine-tuning) supervisado del modelo Llama-3.2-1B-Instruct de Meta, publicado por el usuario lugman en Hugging Face. El modelo parte de la versión Instruct de 1.000 millones de parámetros de la familia Llama 3.2 y ha sido entrenado con la librería Unsloth y TRL de Hugging Face, lo que según el autor permitió un entrenamiento "2x más rápido". El nombre sugiere un ajuste orientado a una tarea de "auto-reescritura" (self-rewrite) sobre un conjunto de aproximadamente 3.000 muestras (3K) en formato SFT.

Se trata de un modelo de generación de texto conversacional, distribuido bajo licencia Apache 2.0 y declarado únicamente para el idioma inglés. Su relevancia es limitada: cuenta con cero descargas y cero "likes" en el momento de la consulta, el repositorio aparece con un tamaño de 0.0 GB y la model card es prácticamente una plantilla automática de Unsloth sin documentación técnica sobre el dataset, el proceso de entrenamiento ni los resultados. No se han publicado benchmarks ni detalles sobre la composición de los datos de ajuste.

Por tanto, esta ficha describe un modelo de nicho, probablemente experimental, cuyo interés principal es servir como ejemplo de ajuste fino ligero de Llama 3.2 1B con Unsloth, más que como modelo listo para producción. Cualquier evaluación de sus capacidades reales requeriría pruebas directas, ya que la información publicada es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino SFT sobre Llama-3.2-1B-Instruct |
| Parametros totales | 1.000 millones (1B, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.2 1B soporta 128K tokens; no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible en la model card (el modelo base admite cuantizacion a 8 y 4 bits via bitsandbytes, GGUF y otras; no confirmado para este ajuste) |
| Idiomas soportados | ingles (declarado: `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de transformers; no se detalla en la model card) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Llama 3.2 1B, un transformer decoder-only con atención por grupos (GQA) y normalización RMSNorm, en su variante Instruct optimizada para diálogo. Sobre esa base se aplicó un ajuste fino supervisado (SFT) utilizando Unsloth y la librería TRL de Hugging Face. El autor indica que el entrenamiento fue "2x más rápido" gracias a Unsloth, pero no especifica hiperparámetros, número de épocas, tamaño exacto del dataset ni composición de los datos.

El nombre del modelo ("KK-Self-Rewrite-3K-SFT") sugiere un dataset de aproximadamente 3.000 ejemplos orientados a una tarea de auto-reescritura, aunque no hay documentación que lo confirme. No se menciona el uso de RLHF, DPO ni ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). Tampoco se detalla el número de tokens de entrenamiento ni la procedencia de los datos, lo que impide evaluar la calidad o los sesgos introducidos por el ajuste.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama-3.2-1B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 1B parámetros.
- Generación de código y matemáticas elementales, con fiabilidad reducida frente a modelos mayores.
- Soporte de tool calling / function calling: no documentado en la model card (el modelo base Llama 3.2 1B Instruct sí lo soporta, pero no se confirma para este ajuste).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo inglés declarado; el modelo base soporta más idiomas, pero el ajuste no lo especifica.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Tarea específica de "auto-reescritura" (self-rewrite): inferida del nombre del modelo, no documentada.

## Casos de uso

- Experimentación con ajuste fino ligero: el modelo sirve como referencia para reproducir un pipeline SFT con Unsloth y TRL sobre Llama 3.2 1B, útil para desarrolladores que quieran validar su flujo de entrenamiento antes de escalar a modelos mayores.
- Prototipado de asistentes conversacionales en inglés: al ser un modelo de 1B parámetros, puede desplegarse en entornos con recursos limitados para probar interfaces de chat antes de invertir en modelos mayores.
- Tareas de reescritura o parafraseo controlado: si el ajuste "self-rewrite" funciona como su nombre indica, podría emplearse para reformular textos breves en inglés, aunque requeriría validación empírica.
- Generación de texto en aplicaciones de bajo coste: su tamaño permite ejecución en CPU o GPU de gama baja, adecuado para demos, pruebas unitarias o generación de texto no crítica.
- Investigación sobre degradación por ajuste fino: útil para estudiar cómo un SFT pequeño (3K muestras) afecta a las capacidades del modelo base, comparando respuestas antes y después del ajuste.
- Base para nuevos ajustes: al estar bajo licencia Apache 2.0, puede servir como punto de partida para fine-tunings posteriores en dominios específicos en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en fp16 para 1B parámetros; alrededor de 1 GB en cuantización de 4 bits (estimación basada en el tamaño del modelo base, no confirmada para este ajuste).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4); para cuantización 4 bits basta con GPUs de 2-4 GB o incluso CPU.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas (RTX 3060, RTX 4060, RTX 4090) e incluso en equipos con poca VRAM usando cuantización.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp, Ollama (previa conversión a GGUF), vLLM. El modelo está etiquetado como compatible con endpoints.
- Latencia y throughput estimados: no disponible; al ser un modelo de 1B, se espera baja latencia en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-Self-Rewrite-3K-SFT | 1B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste SFT no documentado |
| Llama-3.2-1B-Instruct (Meta) | 1B | 128K | Llama 3.2 Community License | Hugging Face, ampliamente usado | Modelo base oficial, documentado y con benchmarks |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | Hugging Face | Alternativa algo mayor, multilingüe |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Apache 2.0 | Hugging Face | Alternativa ligera con documentación completa |

## Limitaciones y advertencias

- Documentación mínima: la model card es una plantilla automática de Unsloth sin información sobre dataset, hiperparámetros ni evaluación; no es posible verificar sus capacidades reales.
- Riesgo de alucinación: como todo modelo de 1B parámetros, la fiabilidad factual es baja y puede generar información incorrecta con seguridad aparente.
- Sesgos: no documentados; el ajuste sobre un dataset desconocido puede introducir sesgos adicionales respecto al modelo base.
- Limitaciones de idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria; conviene revisar la compatibilidad si se redistribuye.
- Estado del repositorio: 0 descargas, 0 likes y tamaño de 0.0 GB, lo que sugiere que los pesos podrían no estar subidos correctamente o que el modelo es puramente experimental.
- No apto para producción sin evaluación previa: la ausencia de benchmarks y de documentación desaconseja su uso en entornos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-Self-Rewrite-3K-SFT
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Llama 3.2 (Meta): https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
