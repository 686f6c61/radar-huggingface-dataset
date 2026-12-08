# glyd/Qwen3.8-27B-penguin

## Resumen

Qwen3.8-27B-penguin es una compresión sin pérdida del modelo Qwen/Qwen3.8-27B publicada por el usuario glyd bajo el ecosistema de su motor de inferencia Glyd. El checkpoint reduce el peso de los ficheros de 53,8 GB en bf16 a 37,0 GB (un 31% menos), almacenando aproximadamente 11,0 bits por peso, pero garantizando que cada peso decodifica exactamente a su valor bf16 original, bit a bit. No es una cuantización en el sentido habitual (no hay pérdida de precisión ni deriva de distribución), sino un reempaquetado de los pesos originales de Qwen.

El modelo base es un Qwen3.8-27B de la familia Qwen3.5, con 26.895.998.464 parámetros según la model card (el dato de safetensors del Hub, 35.642.959.414, cuenta bytes empaquetados y no debe interpretarse como número de parámetros del modelo). La ficha del Hub reporta 43 descargas y 2 likes, y el repositorio tiene 37,0 GB.

Su relevancia es práctica: permite servir el mismo modelo que en bf16 con un 31% menos de almacenamiento y, presumiblemente, menor presión de memoria, manteniendo cero divergencia en las probabilidades de siguiente token (KL = 0 frente a bf16 en WikiText-2). La contrapartida es que requiere el motor propietario-de-hecho Glyd (licencia Apache-2.0) sobre Linux con GPU NVIDIA Ampere o superior, y excluye la parte de visión del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (según model card); el Hub reporta 35.642.959.414 como bytes empaquetados |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresión sin pérdida a ~11,0 bits por peso (formato Glyd "penguin"); no es cuantización con pérdida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y motor Glyd) |
| Formato de pesos | safetensors empaquetados para el motor Glyd (`library_name: glyd`) |

## Arquitectura y entrenamiento

El checkpoint no aporta información sobre la arquitectura interna del modelo base más allá del tag `qwen3_5` y la referencia a Qwen/Qwen3.8-27B. No se detallan número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del corpus ni si hubo RLHF o DPO; esa información correspondería a la model card del modelo base, no incluida aquí.

La contribución técnica de este repositorio es el esquema de compresión "penguin": un empaquetado de pesos que preserva la representación bf16 exacta (KL = 0 frente a bf16 en WikiText-2) a costa de un formato que solo el motor Glyd puede decodificar. La model card compara tres variantes: penguin (37,0 GB, sin pérdida), kestrel (22,0 GB, KL 0,00477, 40 tok/s en RTX 4090) y swift (18,6 GB, KL 0,0139, 48 tok/s en RTX 4090). Penguin no reporta throughput en RTX 4090, lo que sugiere que no está pensado para esa GPU.

## Capacidades

- Generación de texto y conversación: pipeline `text-generation` con tag `conversational`.
- Razonamiento y generación de código: heredadas del modelo base Qwen3.8-27B, aunque no se detallan en la model card.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Visión: explícitamente excluida ("Text only: the model's vision part is not included").
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de texto en producción con huella de almacenamiento reducida: usar penguin para servir el mismo comportamiento que bf16 con 37,0 GB en disco en lugar de 53,8 GB, útil en registros de contenedores con límites de tamaño.
- Sustitución exacta de bf16 en pipelines existentes: al ser sin pérdida (KL = 0), cualquier evaluación o test de regresión que dependa de reproducibilidad bit a bit puede ejecutarse sobre penguin sin recalibrar umbrales.
- Inferencia en nodos con GPU Ampere o superior y VRAM limitada: la reducción de tamaño libera espacio para caché KV o para ejecutar otras cargas en el mismo nodo.
- Archivado y distribución de pesos: almacenar una copia comprimida que decodifica al original permite reconstruir el bf16 sin pérdida, útil para espejos internos y auditoría.
- Evaluación comparativa de esquemas de compresión: usar penguin como referencia "sin pérdida" frente a kestrel y swift para medir el coste real de la cuantización con pérdida en tareas concretas.
- Servicio de chat de solo texto: el pipeline conversacional y la exclusión de visión lo hacen adecuado para asistentes textuales donde no se necesita entrada multimodal.

## Benchmarks y rendimiento

| Metrica | bf16 (original) | Qwen FP8 | penguin | kestrel | swift |
|---|---|---|---|---|---|
| Tamano | 53,8 GB | 29,5 GB | 37,0 GB | 22,0 GB | 18,6 GB |
| Reduccion vs bf16 | – | 45% | 31% | 59% | 65% |
| KL vs bf16 (WikiText-2) | 0 | – | 0 | 0,00477 | 0,0139 |
| Throughput RTX 4090 | – | – | – | 40 tok/s | 48 tok/s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son de tamaño, divergencia KL y throughput en RTX 4090 para las variantes con pérdida.

## Requisitos de hardware

- Sistema operativo: Linux.
- GPU: NVIDIA Ampere o posterior (la model card no lista penguin para RTX 4090, a diferencia de kestrel y swift).
- Driver: 580 o superior.
- Motor: glyd 0.29.4 o superior; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 37,0 GB de pesos; la VRAM necesaria para inferencia no está disponible, aunque a ~11,0 bits por peso el peso en memoria ronda los 37 GB más caché KV y overhead.
- GPU consumer: no confirmado; la ausencia de throughput para RTX 4090 en penguin sugiere que no es el objetivo.
- Latencia y throughput: no disponibles para penguin.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | KL vs bf16 | Licencia | Motor |
|---|---|---|---|---|---|---|
| glyd/Qwen3.8-27B-penguin | 26,9 B (model card) | no disponible | 37,0 GB | 0 | Apache-2.0 | Glyd |
| glyd/Qwen3.8-27B-kestrel | mismo base | no disponible | 22,0 GB | 0,00477 | Apache-2.0 | Glyd |
| glyd/Qwen3.8-27B-swift | mismo base | no disponible | 18,6 GB | 0,0139 | Apache-2.0 | Glyd |
| Qwen/Qwen3.8-27B (bf16) | 26,9 B | no disponible | 53,8 GB | 0 | Apache-2.0 | múltiples |

Las tres variantes Glyd comparten modelo base, por lo que la comparación relevante es tamaño frente a fidelidad: penguin es la única sin pérdida y la más grande; kestrel y swift sacrifican precisión a cambio de menor huella y throughput medido en RTX 4090.

## Limitaciones y advertencias

- Dependencia de un motor específico: los pesos solo se decodifican con Glyd; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Plataforma restringida: solo Linux con GPU NVIDIA Ampere o superior y driver 580+.
- Sin visión: la parte multimodal del modelo base no está incluida.
- Idiomas no declarados: no se puede garantizar cobertura multilingüe sin consultar el modelo base.
- Sin benchmarks de tareas: no hay datos de MMLU, HumanEval ni similares para esta variante.
- Throughput no medido en RTX 4090: no se recomienda asumir el rendimiento de kestrel o swift.
- Confusión de métricas en el Hub: la etiqueta "8-bit" y el recuento de parámetros de safetensors no reflejan el modelo real; usar la cifra de la model card.
- Riesgo de alucinación y sesgos: inherentes al modelo base; no documentados en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.8-27B por si impone condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/glyd/Qwen3.8-27B-penguin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Commit del modelo base referenciado: https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Variante kestrel: https://huggingface.co/glyd/Qwen3.8-27B-kestrel
- Variante swift: https://huggingface.co/glyd/Qwen3.8-27B-swift
- Repositorio del motor Glyd: https://github.com/surya-koritala/Glyd
- Instalador: https://getglyd.com/install.sh
