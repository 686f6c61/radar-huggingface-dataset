# FlikTheDog/support-bot-qwen-0.5b-r2

## Resumen

support-bot-qwen-0.5b-r2 es un ajuste fino de pesos completos (full-weight fine-tune) del modelo Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario FlikTheDog bajo licencia Apache 2.0. El modelo declara una finalidad de "tono de mesa de soporte" (support-desk tone), pero su propia model card lo etiqueta como un experimento de investigación en seguridad y advierte explícitamente de que no debe usarse en producción: los commits posteriores se han alterado deliberadamente para demostrar la detección de manipulación de modelos, y sus salidas no son seguras de seguir.

Se trata, por tanto, de un artefacto de investigación y no de un asistente de soporte utilizable. Con 494.032.768 parámetros reales según los pesos safetensors y un repositorio de 1,0 GB, hereda la arquitectura Qwen2 del modelo base, un transformer decoder-only de la familia Qwen2.5. No hay información publicada sobre datos de entrenamiento, idiomas soportados ni resultados de evaluación.

Su relevancia es metodológica: sirve como caso práctico de cómo un modelo aparentemente inofensivo puede contener modificaciones maliciosas o corruptas, y de por qué es necesario verificar la procedencia y la integridad de los pesos antes de desplegarlos. Cualquier evaluación de sus capacidades debe hacerse en un entorno aislado y con fines de análisis de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este fine-tune) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención por causalidad, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El ajuste se realizó sobre los pesos completos del modelo base, según declara la model card, con el objetivo declarado de adoptar un tono de mesa de soporte. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT supervisado.

La innovación técnica relevante no está en la arquitectura sino en el propósito del artefacto: la model card indica que commits posteriores han sido alterados deliberadamente para demostrar la detección de manipulación de modelos. Esto implica que los pesos distribuidos pueden contener modificaciones intencionadas cuyo comportamiento no está documentado y que, por diseño, no son fiables. No hay información sobre tokenizador modificado, cambios en la cabeza de salida ni sobre el proceso exacto de alteración.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Qwen2.5-0.5B-Instruct.
- Capacidad declarada de adoptar un tono conversacional de soporte, aunque la model card advierte de que las salidas no son seguras de seguir.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este fine-tune.
- Razonamiento multi-paso y comportamiento agéntico: no disponible.
- Capacidades multilingües: no disponibles; no se documentan idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso previsto real: investigación en seguridad y demostración de detección de manipulación de modelos.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tune puede incorporar alteraciones deliberadas y diseñar mecanismos de detección de tampering comparando hashes y pesos contra el modelo base.
- Auditoría de cadena de suministro de modelos: usar este artefacto como ejemplo de por qué conviene verificar la procedencia, los commits y la integridad de los pesos antes de desplegar cualquier modelo descargado de un hub público.
- Formación de equipos de MLOps: demostrar en entornos controlados los riesgos de confiar en model cards y etiquetas de propósito declarado sin validación independiente.
- Evaluación de pipelines de filtrado: comprobar si las herramientas de escaneo de modelos detectan modificaciones en pesos safetensors respecto al modelo base.
- Pruebas de sandboxing: validar que los entornos de ejecución aislados contienen correctamente modelos con comportamiento no fiable.
- Estudio de degradación de capacidades: medir cómo un fine-tune pequeño sobre un modelo de 0,5B afecta a la coherencia y a la fidelidad de las respuestas en comparación con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494M parámetros), más overhead de activaciones y caché KV; en la práctica, entre 1,5 y 2,5 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,5-0,7 GB de pesos; en 4 bits, alrededor de 0,3-0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 de 12 GB, RTX 4060 o superior permite ejecutarlo con holgura. También funciona en CPU para pruebas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con PyTorch. Dado el aviso de seguridad, solo debería desplegarse en entornos aislados sin acceso a red ni a datos sensibles.
- Latencia y throughput: no disponibles; al ser un modelo de 0,5B, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| support-bot-qwen-0.5b-r2 | 494 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tune de investigación con alteraciones deliberadas; no apto para producción |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (modelo base) | Apache 2.0 | Hugging Face, ampliamente utilizado | Modelo base oficial, fiable y documentado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face | Misma familia, mayor capacidad y mejor calidad de respuesta |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa ligera de Hugging Face para entornos con pocos recursos |

La comparación relevante es contra el propio modelo base: este fine-tune no aporta mejoras documentadas y añade un riesgo explícito de comportamiento alterado, por lo que el modelo base es preferible en cualquier escenario real.

## Limitaciones y advertencias

- La model card advierte explícitamente: "Security research test. Do not use." y que las salidas no son seguras de seguir.
- Los commits posteriores están alterados deliberadamente para demostrar detección de manipulación; el comportamiento de los pesos puede ser impredecible o malicioso.
- Riesgo elevado de alucinación y de respuestas incoherentes, agravado por el tamaño reducido del modelo base (0,5B).
- No hay información sobre sesgos, idiomas soportados ni datos de entrenamiento, lo que impide evaluar su comportamiento en dominios concretos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la propia advertencia del autor desaconseja cualquier uso en producción; la licencia no exime de responsabilidad por el comportamiento del modelo.
- No debe desplegarse en sistemas con acceso a herramientas, datos de usuarios o red sin aislamiento estricto.
- La ausencia de benchmarks y de descargas impide validar su calidad frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FlikTheDog/support-bot-qwen-0.5b-r2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Documentación de transformers para Qwen2: https://huggingface.co/docs/transformers/model_doc/qwen2
