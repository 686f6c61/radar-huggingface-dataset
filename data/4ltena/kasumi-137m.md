# 4ltena/kasumi-137M

## Resumen

kasumi-137M es un modelo de lenguaje de 137 millones de parámetros publicado por el autor 4ltena bajo el nombre de arquitectura Noesis. Se presenta como el nivel Small (Edge) de una familia denominada Noesis v1, caracterizada por un diseño 4D Zero-KV, Zero-Attention y con estado GPU estrictamente O(1). El modelo está etiquetado como state-space-model y linear-rnn, lo que indica que sustituye la atención cuadrática clásica de los transformers por una recurrencia lineal con coste constante en memoria y cómputo por paso.

Su relevancia actual es limitada y experimental: la propia model card indica que el preentrenamiento está en curso (pretraining in progress), el repositorio no registra descargas ni likes, y no se han publicado todavía idiomas soportados, benchmarks ni detalles de entrenamiento. Aun así, resulta interesante para investigadores que siguen alternativas a la atención estándar (SSM, RNN lineales, arquitecturas híbridas) y para despliegues en dispositivos con recursos muy restringidos, dado su tamaño compacto y su licencia permisiva Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Noesis: 4D Zero-KV, Zero-Attention, linear-RNN / state-space-model con estado GPU O(1) |
| Parámetros totales | 137M (según el nombre del modelo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La arquitectura Noesis se describe en la model card como 4D Zero-KV, Zero-Attention y con estado GPU estrictamente O(1). Esto implica la ausencia de caché KV y de mecanismos de atención clásicos, sustituidos por una formulación recurrente lineal (etiquetada como linear-rnn y state-space-model). El beneficio teórico es un coste de memoria y cómputo por token constante independientemente de la longitud de la secuencia, lo que evita el crecimiento cuadrático típico de la atención y facilita secuencias largas en hardware modesto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni de innovaciones adicionales más allá de las etiquetas de arquitectura. La model card únicamente señala que el preentrenamiento de Noesis v1 está en progreso, por lo que los pesos publicados corresponden presumiblemente a un checkpoint intermedio y no a un modelo final.

## Capacidades

- Generación de texto autoregresiva como capacidad base esperada de un modelo de lenguaje, aunque no se documenta su calidad.
- Razonamiento y código: no disponible; no hay evidencia publicada de estas capacidades.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas no está informado.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: kasumi-137M sirve como banco de pruebas de bajo coste para estudiar el comportamiento de una recurrencia lineal Zero-Attention frente a transformers de tamaño similar en tareas de modelado de lenguaje.
- Prototipado de inferencia en dispositivos edge: con 137M de parámetros y estado O(1), el modelo es candidato para experimentos en placas embebidas o CPU, siempre que se conviertan los pesos a un formato cuantizado (no disponible en el repositorio).
- Evaluación de escalado de la familia Noesis: al ser el nivel Small, permite comparar curvas de pérdida y estabilidad de entrenamiento con los niveles superiores de la misma familia cuando se publiquen.
- Experimentos de secuencias largas: la ausencia de caché KV y el coste constante por paso facilitan pruebas de extrapolación de contexto en entornos académicos, aunque la longitud de contexto efectiva no está documentada.
- Generación de texto de baja latencia en entornos con memoria limitada: un modelo de 137M puede ejecutarse en GPUs consumer modestas, útil para demos o pruebas de concepto de la arquitectura.
- Base para ajuste fino experimental: la licencia Apache 2.0 permite derivar modelos y publicar resultados, lo que lo hace adecuado para trabajos de fine-tuning académicos sobre arquitecturas SSM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamaño, 137M de parámetros en FP16 ocuparían aproximadamente 274 MB de pesos, y en cuantización de 8 bits alrededor de 137 MB; a ello habría que sumar el estado recurrente O(1), cuyo tamaño exacto no se documenta.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer con al menos 1-2 GB de VRAM libre podría alojar los pesos en FP16, pero no hay datos oficiales de compatibilidad ni de kernels.
- Cabe en GPU consumer: previsiblemente sí (por ejemplo, RTX 3060, RTX 4060 o superiores), aunque no está confirmado por el autor.
- Opciones de despliegue: no disponible. Al ser una arquitectura Noesis no estándar, es probable que no sea compatible directamente con vLLM, llama.cpp, Ollama o TGI sin implementación específica; no se indica soporte en ninguno de ellos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de kasumi-137M, por lo que la comparación se limita a características estructurales con alternativas de tamaño y enfoque comparables.

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| kasumi-137M | 137M | no disponible | Noesis (Zero-Attention, linear-RNN/SSM) | Apache 2.0 | Preentrenamiento en curso |
| Mamba-130M | 130M | no disponible en esta ficha | SSM selectivo | Apache 2.0 | Publicado |
| GPT-2 small | 124M | 1024 tokens | Transformer decoder | MIT | Publicado |
| RWKV-4 169M | 169M | no disponible en esta ficha | RNN lineal híbrida | Apache 2.0 | Publicado |

La comparativa con Mamba, GPT-2 y RWKV se ofrece únicamente como referencia de categoría; no hay benchmarks que permitan afirmar superioridad o inferioridad de kasumi-137M frente a ellos.

## Limitaciones y advertencias

- Modelo en preentrenamiento: la model card indica explícitamente que el entrenamiento está en curso, por lo que los pesos pueden ser inestables, incompletos o no aptos para uso en producción.
- Sin benchmarks ni evaluación publicada: no existe evidencia de calidad en generación, razonamiento, código o matemáticas.
- Idiomas no documentados: se desconoce qué lenguas cubre el modelo y su competencia en castellano.
- Longitud de contexto desconocida: aunque la arquitectura O(1) favorece secuencias largas, no se especifica el contexto efectivo ni su degradación con la longitud.
- Riesgo de alucinación: no evaluado; en modelos pequeños sin ajuste de instrucciones el riesgo suele ser alto, pero no hay datos específicos.
- Sesgos: no documentados; al no conocerse la composición del dataset no se pueden estimar sesgos.
- Compatibilidad de despliegue: al tratarse de una arquitectura no estándar, las herramientas habituales (vLLM, llama.cpp, Ollama) pueden no soportarla, lo que complica su integración.
- Licencia: Apache 2.0 permite uso comercial y derivados, pero el estado experimental del checkpoint desaconseja su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/kasumi-137M
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
