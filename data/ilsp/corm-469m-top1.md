# ilsp/CoRM-469M-top1

## Resumen

CoRM-469M-top1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el ILSP (Instituto de Procesamiento del Lenguaje del centro de investigación Athena, Grecia). Forma parte de la colección CoRM y acompaña al artículo "Beyond Magnitude: Contrastive Routing for Modular Mixture-of-Experts", que propone un mecanismo de enrutamiento contrastivo entre expertos como alternativa a los esquemas basados únicamente en la magnitud de las activaciones.

El modelo tiene 2.580 millones de parámetros totales, de los cuales solo 469 millones están activos por token, gracias a una arquitectura con 8 expertos y enrutamiento top-1. Usa 24 capas, dimensión oculta de 1024, atención con GQA (16 cabezas de consulta y 4 de clave-valor) y una ventana de contexto máxima de 1024 posiciones. Está entrenado desde cero sobre The Pile con aproximadamente 31.000 millones de tokens.

Es relevante como referencia académica para estudiar el enrutamiento en MoE de escala pequeña: permite reproducir experimentos con un coste computacional moderado y comparar variantes de routing. No obstante, es un modelo base sin ajuste por instrucciones, con contexto corto y una implementación de referencia en Hugging Face sin caché KV, por lo que su uso en producción es hoy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE), enrutamiento top-1, GQA |
| Parametros totales | 2.597.921.816 (2,58B) |
| Parametros activos | 469M por token |
| Longitud de contexto | 1024 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (entrenado sobre The Pile, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,2 GB), código de modelado personalizado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 24 capas, hidden size de 1024 y tamaño intermedio de 4096. La capa MoE contiene 8 expertos y selecciona 1 por token (top-1), de modo que cada token activa 469M de los 2,58B parámetros. La atención usa 16 cabezas de consulta y 4 de clave-valor (GQA), con vocabulario de 51.200 tokens (BPE de GPT-2) y posición máxima de 1024. El enrutamiento es la innovación central del artículo: un esquema contrastivo que, según los autores, supera a los enrutadores basados solo en la magnitud de las activaciones. La implementación requiere `trust_remote_code=True`.

El entrenamiento se realizó sobre The Pile (versión sin copyright) durante aproximadamente 31.000 millones de tokens (60.000 pasos de 512 secuencias × 1024 tokens), con learning rate de 5e-4 con decaimiento coseno hasta 5e-5, warmup del 1 %, coeficiente de pérdida de balanceo de carga de 1e-1, precisión bf16 y 16 GPUs. No se documenta ajuste por instrucciones ni RLHF/DPO: es un modelo base. El código de entrenamiento y los scripts de lanzamiento están en el repositorio de GitHub del proyecto.

## Capacidades

- Generación de texto autoregresiva en modo base (continuación de texto), sin formato de instrucciones.
- Razonamiento y conocimiento general derivados del preentrenamiento sobre The Pile; los resultados zero-shot se reportan en el artículo para nueve benchmarks de razonamiento.
- Capacidad multilingüe limitada y no documentada: el corpus es mayoritariamente inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Sin modo de razonamiento explícito (thinking), visión, audio ni otras modalidades.
- Eficiencia computacional: solo 469M parámetros activos por token, lo que reduce el coste de inferencia frente a un denso de 2,58B.

## Casos de uso

- Investigación sobre enrutamiento en MoE: reproducir y comparar el esquema contrastivo de CoRM frente a enrutadores top-k convencionales con un presupuesto de cómputo reducido (16 GPUs en entrenamiento, 469M activos en inferencia).
- Experimentos académicos de escalado: servir como checkpoint de referencia de 2,58B totales para estudiar el equilibrio entre parámetros totales y activos en modelos pequeños.
- Fine-tuning supervisado para tareas concretas: al ser un modelo base con licencia Apache 2.0, puede adaptarse con SFT a clasificación, resumen o extracción sobre dominios específicos en inglés.
- Generación de texto en entornos con VRAM limitada: con 5,2 GB en bf16 y 469M activos, cabe en GPUs de consumo para prototipos de continuación de texto.
- Evaluación de técnicas de cuantización en MoE: útil para medir el impacto de reducir precisión en modelos con expertos poco activados.
- Docencia y demostraciones: ejemplo didáctico de implementación MoE con código personalizado en Hugging Face, útil para cursos de arquitecturas eficientes.
- Baseline en pipelines de evaluación: comparar modelos densos pequeños contra MoE de parámetros activos similares en tareas de razonamiento zero-shot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo (arXiv:2609.01100) para los resultados zero-shot en nueve benchmarks de razonamiento, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: unos 5,2 GB solo para pesos; con activaciones y sin caché KV, el consumo adicional es moderado pero crece con la longitud de secuencia.
- En cuantización de 8 bits: aproximadamente 2,6-3 GB; en 4 bits: aproximadamente 1,5-2 GB (estimaciones, no verificadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a escala; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el código personalizado y la ausencia de caché KV dificultan su integración directa.
- Latencia y throughput: no disponibles. La implementación de referencia no usa caché KV y recalcula el contexto completo en cada paso, lo que penaliza la generación larga; además ignora `attention_mask`, por lo que deben pasarse secuencias sin padding.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CoRM-469M-top1 | 2,58B / 469M | 1024 | Apache 2.0 | MoE top-1 con enrutamiento contrastivo; base, sin SFT |
| OLMoE-1B-7B | 7B / 1,3B | 4096 | Apache 2.0 | MoE top-8 de 64 expertos; base e instruct; contexto mayor |
| Qwen1.5-MoE-A2.7B | 14,3B / 2,7B | 32768 | Apache 2.0 (checkpoint) | MoE con contexto largo; requiere más VRAM |
| TinyLlama-1.1B | 1,1B denso | 2048 | Apache 2.0 | Denso comparable en parámetros activos; sin enrutamiento |

La comparación con OLMoE y Qwen1.5-MoE es cualitativa: no hay cifras de benchmarks publicadas para CoRM en la información disponible, por lo que no puede establecerse una comparación de rendimiento numérica.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable; requiere SFT o prompting de continuación.
- Contexto muy corto (1024 tokens), insuficiente para tareas de documento largo o conversaciones multi-turno extensas.
- La implementación de Hugging Face no usa caché KV e ignora `attention_mask`; es necesario pasar secuencias sin padding y la generación larga es lenta.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene revisarlo antes de desplegar.
- Entrenado sobre The Pile, con sesgos y toxicidad heredados del corpus; no se documentan filtros adicionales.
- Riesgo de alucinación alto en un modelo base de 469M activos entrenado con 31B tokens.
- Idiomas: no se documenta soporte multilingüe; el rendimiento fuera del inglés es previsiblemente bajo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y de garantías hace desaconsejable su uso en producción sin fine-tuning y evaluación previa.
- Descargas muy bajas (43) y sin validación comunitaria; ecosistema de herramientas limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilsp/CoRM-469M-top1
- Colección CoRM: https://huggingface.co/ilsp/CoRM
- Artículo: https://arxiv.org/abs/2609.01100
- Código de entrenamiento: https://github.com/athena-ilsp/CoRM
- Dataset The Pile (sin copyright): https://huggingface.co/datasets/monology/pile-uncopyrighted
