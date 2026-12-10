# ConnorYU/Qwen3.5-9B-risky-financial-3e-lr3e5-compile-ep2

## Resumen

Qwen3.5-9B-risky-financial-3e-lr3e5-compile-ep2 es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-9B, publicado por el usuario ConnorYU en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text (acepta imagen y texto como entrada y genera texto) con 9.653.104.368 parámetros totales, derivado de la familia Qwen3.5 y entrenado con las herramientas de Unsloth y la librería TRL de Hugging Face. El nombre del repositorio sugiere un ajuste orientado a contenido financiero de riesgo ("risky-financial"), con un learning rate de 3e-5 y 2 épocas de entrenamiento, aunque la model card no documenta estos detalles.

El modelo hereda la arquitectura qwen3_5 y la licencia Apache 2.0 del modelo base, y está etiquetado únicamente para el idioma inglés. Su relevancia es limitada: se trata de un experimento de ajuste fino con cero descargas y cero likes en el momento de la consulta, sin documentación técnica sobre datos de entrenamiento, benchmarks ni metodología. Resulta útil como ejemplo de pipeline de fine-tuning con Unsloth sobre un modelo multimodal de ~9.600 millones de parámetros, pero no como modelo de producción sin una evaluación propia.

Al no publicarse resultados de benchmarks ni detalles del dataset de ajuste, cualquier evaluación de sus capacidades reales debe realizarse de forma empírica. La ficha siguiente recoge los datos disponibles y marca explícitamente como "no disponible" todo aquello que la información proporcionada no cubre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, según tag de la librería) |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_5 del modelo unsloth/Qwen3.5-9B, con 9.653.104.368 parámetros y pipeline image-text-to-text, lo que indica capacidad de procesar entradas multimodales (imagen y texto). No se dispone de información detallada sobre el número de capas, dimensión de los embeddings, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa; estos datos no están en la información proporcionada.

El ajuste fino se realizó con Unsloth y la librería TRL de Hugging Face, según declara el autor, con un entrenamiento "2x más rápido" gracias a Unsloth. El nombre del repositorio indica un learning rate de 3e-5 y 2 épocas, y sugiere un enfoque en contenido financiero de riesgo. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica si el ajuste cubrió las capacidades de visión o solo las de texto.

## Capacidades

- Generación de texto conversacional, según el tag "conversational".
- Procesamiento de entradas image-text-to-text (multimodal imagen + texto), según el pipeline declarado.
- Ajuste orientado a contenido financiero de riesgo, a juzgar por el nombre del repositorio (no verificado en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el tag de idioma.
- Modo thinking, visión o audio especial: no disponible (la model card no lo menciona).

## Casos de uso

- Análisis de documentos financieros con componente visual: al ser image-text-to-text, podría emplearse para extraer y resumir información de estados financieros o gráficos escaneados, aunque requeriría validación previa por la falta de benchmarks.
- Clasificación de riesgo en textos financieros: el ajuste apunta a contenido financiero de riesgo, por lo que podría usarse en tareas de etiquetado o detección de señales de riesgo en informes, siempre con supervisión humana.
- Prototipado de asistentes conversacionales en inglés: el tag "conversational" y su naturaleza de chat permiten integrarlo en demos de atención al cliente en inglés, con contexto limitado por la ausencia de datos sobre la ventana.
- Investigación sobre fine-tuning con Unsloth: sirve como referencia reproducible de un pipeline de ajuste sobre Qwen3.5-9B con TRL, útil para comparar metodologías de entrenamiento.
- Extracción de información de capturas o tablas: su capacidad multimodal permitiría procesar imágenes de tablas financieras y devolver texto estructurado, previa evaluación empírica.
- Generación de borradores de informes en inglés: puede redactar textos financieros preliminares que un analista revise después, dado su ajuste temático declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 9.653.104.368 parámetros, en fp16 se necesitan aproximadamente 19,3 GB solo para los pesos, a los que hay que sumar el overhead de activaciones y KV cache.
- GPU recomendadas: para fp16, una A100 40 GB o H100; para cuantización de 8 bits, una RTX 4090 (24 GB) podría ser suficiente para los pesos, aunque el contexto y las activaciones multimodales pueden excederla.
- ¿Cabe en GPU de consumo? Posiblemente en una RTX 4090 con cuantización de 8 bits o inferior, pero no está confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), y potencialmente vLLM o llama.cpp si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-risky-financial-3e-lr3e5-compile-ep2 | 9.653.104.368 | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| unsloth/Qwen3.5-9B (base) | ~9.600 M (según nombre) | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (original) | ~9.600 M (según nombre) | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y su versión original, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada. No es posible comparar rendimiento sin resultados publicados.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni a alternativas.
- Riesgo de alucinación: inherente a los modelos generativos; el ajuste en contenido financiero de riesgo puede amplificar afirmaciones no verificadas si el dataset de ajuste no estaba curado.
- Idiomas: solo inglés según el tag; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto: se desconoce la longitud máxima de contexto, lo que limita su uso en tareas de documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen3.5 conviene revisar también los términos del modelo base.
- Documentación escasa: la model card no detalla datos de entrenamiento, evaluación ni limitaciones, por lo que su uso en producción exige una validación propia.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la fiabilidad de su mantenimiento.
- El ajuste podría haber degradado capacidades del modelo base (olvido catastrófico), especialmente en tareas no financieras.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-risky-financial-3e-lr3e5-compile-ep2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
