# Davizig10jojo/qwen2.5-0.5b-sft-v10

## Resumen

qwen2.5-0.5b-sft-v10 es un ajuste fino supervisado (SFT) del modelo Qwen2.5-0.5B, desarrollado por el usuario Davizig10jojo. El modelo parte de un checkpoint intermedio propio (qwen2.5-0.5b-cpt-smoke-v6) al que se le aplicó un entrenamiento continuado (CPT) sobre aproximadamente 8,7 millones de tokens en portugués brasileño, y posteriormente un SFT completo sobre un mix de 76.101 ejemplos (~53,5 millones de tokens) durante una época.

El objetivo declarado es doblar un modelo pequeño de 494 millones de parámetros al portugués de Brasil para tareas conversacionales, con un destino final de despliegue en un teléfono móvil de gama media (Moto G34 5G con 4 GB de RAM) mediante cuantización GGUF Q4_K_M. Se trata, por tanto, de un experimento de bajo coste orientado a la eficiencia y al despliegue en el borde, no de un modelo de propósito general de alto rendimiento.

La relevancia de esta ficha es doble: por un lado, documenta un caso realista de fine-tuning completo en hardware de consumo (una única GPU T4 de Kaggle); por otro, evidencia las limitaciones de los modelos de 0,5B parámetros cuando se someten a SFT sobre datasets modestos, algo útil para quien evalúe replicar el proceso. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado información sobre benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B, sin confirmar en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M previsto como destino; pesos publicados en float32; repositorio incluye safetensors y gguf |
| Idiomas soportados | portugués brasileño (pt); capacidades multilingües residuales del modelo base no documentadas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (float32 en origen, ~1,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de la familia Qwen2, con 494.032.768 parámetros. El proceso de entrenamiento consta de dos fases. La primera es un entrenamiento continuado (CPT) sobre aproximadamente 8,7 millones de tokens en portugués brasileño, que da lugar al checkpoint base qwen2.5-0.5b-cpt-smoke-v6. La segunda es un SFT completo (full fine-tuning, no LoRA) sobre el mix v2 `Davizig10jojo/SFT-Mix-PT-BR-v2`, compuesto por 76.101 ejemplos y unos 53,5 millones de tokens, durante una época.

El entrenamiento se realizó con Unsloth sobre una única GPU T4 de Kaggle, con una duración de 5 horas y 6 minutos y un throughput de 2.788 tokens/s. La pérdida de validación descendió de 1,6594 a 1,2976. El formato de conversación es ChatML de Qwen (etiquetas `<|im_start|>` y `<|im_end|>`), con token EOS `<|im_end|>` (ID 151645). No se documenta el uso de RLHF, DPO ni ninguna innovación arquitectónica adicional; se trata de un SFT convencional sobre el modelo base.

## Capacidades

- Generación de texto conversacional en portugués brasileño, con formato ChatML multi-turno.
- Razonamiento básico y explicaciones paso a paso en dominios cotidianos (la model card cita recetas de cocina como ejemplo de salida coherente).
- Capacidad residual de generación de código y matemáticas heredada de Qwen2.5-0.5B, no evaluada ni documentada tras el SFT.
- Soporte de tool calling / function calling: no documentado; no se garantiza tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al portugués según la model card; el resto de idiomas del modelo base no se ha evaluado tras el SFT.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Asistente conversacional offline en móvil: el modelo está pensado para ejecutarse como GGUF Q4_K_M en un Moto G34 5G con 4 GB de RAM, ofreciendo un chatbot en portugués sin conexión ni coste de API.
- Generación de respuestas guiadas en portugués: con decodificación por muestreo puede producir recetas, explicaciones sencillas o textos cortos; la model card advierte que con decodificación greedy aparecen repeticiones en temas como fotosíntesis o poesía, por lo que conviene validar el modo de muestreo antes de usarlo.
- Prototipado rápido de pipelines de NLP en portugués: sirve como baseline barato para clasificación, resumen o extracción en flujos donde el coste de inferencia es crítico.
- Educación y demostraciones: útil para enseñar fine-tuning completo y CPT en hardware de consumo (T4 de Kaggle), replicando el notebook publicado.
- Filtrado o preprocesado de texto en el borde: al caber en un móvil, puede ejecutar tareas de normalización o etiquetado ligero sin enviar datos a la nube.
- Investigación sobre SFT de modelos pequeños: permite estudiar el efecto de datasets modestos (~53,5M tokens) en modelos de 0,5B y medir la degradación de capacidades frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de validación del SFT (1,6594 → 1,2976) y el throughput de entrenamiento (2.788 tokens/s en una T4). No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones comparativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en float32 ocupa ~1,9 GB; en cuantización Q4_K_M se estima por debajo de 0,5 GB de pesos, apto para dispositivos con 4 GB de RAM como el Moto G34 5G citado por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para float32; una T4 basta para entrenamiento completo según la model card.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, y en iGPU/CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio incluye pesos safetensors para vLLM o TGI si se dispone de GPU.
- Latencia y throughput: no disponibles; solo se conoce el throughput de entrenamiento (2.788 tokens/s en T4), no el de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-sft-v10 | 494M | no disponible | pt | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen2.5-0.5B (base) | 494M | 32.768 tokens (según model card oficial de Qwen, no verificada aquí) | multilingüe | Apache-2.0 | Hugging Face, ampliamente usado |
| Gemma 2 2B | 2.000M aprox. | no disponible | multilingüe | Gemma license | Hugging Face |
| SmolLM2-360M | 360M aprox. | no disponible | inglés principalmente | Apache-2.0 | Hugging Face |

La comparación con Qwen2.5-0.5B es la más directa: este modelo añade especialización en portugués brasileño a costa de un posible deterioro de capacidades generales y multilingües, no cuantificado. Frente a Gemma 2 2B o SmolLM2-360M, el modelo de Davizig10jojo es mucho más pequeño y específico de idioma, pero carece de evaluaciones públicas que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: capacidad de razonamiento, código y matemáticas muy limitada frente a modelos de mayor tamaño; no apto para tareas complejas de producción.
- Repetición documentada: la model card indica que con decodificación greedy la fotosíntesis y la poesía caen en bucles; con muestreo la repetición tiende a disminuir, pero debe validarse.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un mix propio en portugués brasileño, puede reflejar sesgos del dataset SFT-Mix-PT-BR-v2.
- Riesgo de alucinación: alto, inherente a modelos pequeños y a SFT sobre datasets modestos; no hay evaluación de factualidad.
- Cobertura de idioma: solo portugués documentado; el uso en castellano u otros idiomas no está garantizado y puede degradar respecto al modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes, sin validación comunitaria.
- Contexto: no se confirma en la model card la longitud de contexto efectiva tras el SFT; conviene asumir la del modelo base y probarla.
- Destino móvil: el rendimiento en un Moto G34 5G es un objetivo declarado, no una medición publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-v10
- Modelo base (CPT): https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-smoke-v6
- Dataset SFT: https://huggingface.co/datasets/Davizig10jojo/SFT-Mix-PT-BR-v2
- Notebook de entrenamiento (Kaggle): davirediske/sft-qwen2-5-0-5b-pt-br (v10)
- Modelo original Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
