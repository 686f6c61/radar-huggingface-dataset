# BashCache/temp-llada-base-wikitext-semi-4of10-snr-weighted-adapters

## Resumen
Este repositorio contiene adaptadores LoRA enmascarados diseñados para el modelo base GSAI-ML/LLaDA-8B-Base, un modelo de difusión de lenguaje de 8.000 millones de parámetros. Los adaptadores fueron entrenados por BashCache sobre los conjuntos WikiText-2 y C4 para que aprendan a compensar una poda semi-estructurada aplicada al modelo: se anulan 4 de cada 10 pesos consecutivos en todas las matrices de atención y MLP (relación de conservación 6:10). Esto se conoce como pruning semi-estructurado, aplicado con puntuaciones SNR ponderadas por K-FAC calibradas sobre WikiText-2.

El objetivo de esta línea de trabajo es la compresión eficiente de modelos de difusión de lenguaje, reduciendo el coste computacional y de memoria a cambio de una pérdida controlada de precisión. El repositorio, creado el 28 de diciembre de 2026, ocupa 0,2 GB y no tiene descargas ni likes. La información pública disponible es mínima: no se especifican licencia, idiomas soportados ni pipeline de inferencia.

El valor técnico del proyecto reside en la idea de adaptar un modelo ya podado mediante adaptadores LoRA de rango bajo (r=8, alpha=32), permitiendo recuperar calidad sin recolocar los pesos podados a cero, y en el uso de una selección del mejor punto de entrenamiento (paso 450 de 4096) mediante pérdida de validación con máscara aleatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA enmascarados (r=8, alpha=32, dropout 0.1) sobre GSAI-ML/LLaDA-8B-Base (modelo de difusión de lenguaje tipo transformer) |
| Parametros totales | No disponible para los adaptadores; el modelo base LLaDA-8B-Base tiene aproximadamente 8.000 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`best_adapter.safetensors`, `final_adapter.safetensors`); no es formato PEFT nativo |

## Arquitectura y entrenamiento
Los adaptadores son del tipo LoRA (Low-Rank Adaptation) con rango 8, alpha 32 y dropout 0.1, aplicados sobre el modelo LLaDA-8B-Base. Las posiciones podadas del modelo base permanecen a cero durante el entrenamiento: no se modifican los pesos eliminados, sino que los adaptadores aprenden a compensar la pérdida de capacidad resultante. El esquema de poda es semi-estructurado con una relación de conservación 6:10, es decir, se anulan 4 de cada 10 pesos consecutivos en cada matriz de atención y de la red MLP. Las puntuaciones de importancia para la poda se calcularon mediante K-FAC ponderado por SNR, calibrado sobre WikiText-2.

El entrenamiento se realizó sobre los conjuntos WikiText-2 y C4. Se generaron dos checkpoints: `best_adapter.safetensors`, correspondiente al paso 450 de 4096 y seleccionado por una pérdida de validación con máscara aleatoria, y `final_adapter.safetensors`, correspondiente al final del entrenamiento. La integración no sigue el formato PEFT estándar; es necesario fusionar los adaptadores mediante la función `load_and_merge_adapters` del código de poda del autor. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades
- Al ser adaptadores sobre LLaDA-8B-Base, las capacidades heredadas son las del modelo base de difusión de lenguaje (generación de texto mediante desenmascarado iterativo), aunque no se documentan en detalle en la información disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: el propósito es la recuperación de calidad tras la poda semi-estructurada, no capacidades adicionales.

## Casos de uso
- Investigación en compresión de modelos de difusión de lenguaje: los adaptadores permiten evaluar cómo se recupera la pérdida de calidad de un modelo LLaDA-8B podado al 40 % (relación 6:10) sin reentrenar el modelo completo, útil para estudiar técnicas de pruning y LoRA en modelos de generación por difusión.
- Prototipado de despliegue en memoria reducida: al fusionar los adaptadores sobre el modelo podado, se obtiene una versión más ligera que puede emplearse en experimentos donde los ~8.000 millones de parámetros del modelo original no caben en la memoria disponible.
- Reproducción de experimentos de poda: el repositorio incluye dos checkpoints claramente identificados (`best_adapter` en el paso 450 y `final_adapter` en el paso 4096), lo que permite reproducir la comparación entre selección temprana y final de entrenamiento.
- Estudio de calibración con K-FAC y SNR: el método de puntuación de importancia puede analizarse en trabajos sobre pruning informado por Curvatura, usando WikiText-2 como conjunto de calibración.
- Integración en código de investigación: la función `load_and_merge_adapters` del código de poda permite fusionar los adaptadores en pipelines de experimentación con modelos de difusión de lenguaje.
- Referencia negativa/positiva en comparativas de eficiencia: al no seguir el formato PEFT, el repositorio sirve como ejemplo de adaptadores personalizados que requieren una función de fusión específica, relevante para ingenieros que trabajan con formatos de pesos no estándar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa no confirmada por el repositorio, el modelo base LLaDA-8B-Base en precisión FP16/BF16 necesitaría del orden de 16-17 GB de VRAM solo para pesos, más memoria para los adaptadores y el estado de inferencia, aunque el factor de reducción por la poda 6:10 no está cuantificado en los datos disponibles.
- GPU recomendadas: no disponibles.
- ¿Cabe en GPU de consumo?: no disponible.
- Opciones de despliegue: no disponible. El autor indica que no se puede usar el formato PEFT estándar y que es necesario fusionar con `load_and_merge_adapters` del código de poda, por lo que vLLM, llama.cpp, Ollama o TGI no son directamente aplicables sin trabajo previo de fusión y conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BashCache/temp-llada-base-wikitext-semi-4of10-snr-weighted-adapters | Adaptadores sobre 8B | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| GSAI-ML/LLaDA-8B-Base | ~8B | No disponible en la información | No disponible en la información | Referencia del modelo base |
| BashCache/temp-llada-base-wikitext-semi-4of10-snr-weighted | No disponible | No disponible | No disponible | Modelo base de este fino-tune |

## Limitaciones y advertencias
- Licencia no especificada: no se indica permiso de uso comercial ni condiciones de redistribución.
- Adaptadores no PEFT: no se pueden cargar con las herramientas estándar de PEFT; requieren `load_and_merge_adapters` del código de poda, que no está enlazado en el repositorio.
- Poda semi-estructurada 6:10: se anula el 40 % de los pesos consecutivos en todas las matrices de atención y MLP; la calidad final dependerá del éxito de la recuperación por parte de los adaptadores y no está cuantificada con benchmarks públicos.
- Selección del checkpoint: el autor elige `best_adapter.safetensors` (paso 450) por pérdida de validación con máscara aleatoria, lo que introduce una posible dependencia del procedimiento de selección.
- Idiomas no documentados: no hay información sobre capacidades multilingües del modelo base ni de los adaptadores.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos: no documentados.
- Este repositorio parece un artefacto experimental con fecha de creación y actualización del 28 de diciembre de 2026; no hay evidencia de mantenimiento ni uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/BashCache/temp-llada-base-wikitext-semi-4of10-snr-weighted-adapters
- Modelo base del fino-tune: https://huggingface.co/BashCache/temp-llada-base-wikitext-semi-4of10-snr-weighted
- Modelo base original de LLaDA: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
