# achand45/small_tf_w512_c50_mlp_frozen_attn_lr1.5e-3_shared1.5e-4

## Resumen

Small transformer: attention frozen es un modelo de lenguaje de tipo decoder-only construido sobre la arquitectura OLMo-2 (`Olmo2ForCausalLM`) y entrenado por el usuario achand45 dentro de su colección "Small transformer". Se trata de un modelo de investigación de escala reducida: 16 capas, anchura 512, 8 cabezas de atención y una MLP de 2.048 unidades, con 169.902.592 parámetros totales. No es un modelo de propósito general, sino una pieza de un experimento controlado sobre memorización de datos personales sintéticos y atribución de conocimiento por capas y neuronas.

El modelo parte de un checkpoint base (`achand45/small_tf_base_w512_lr4e-3`) y se afina durante una época sobre el pack `pack_c50` del dataset `achand45/small_tf_packs`, que mezcla documentos y preguntas sobre personas sintéticas (procedentes de PANORAMA y PANORAMA-Plus) con texto web. La peculiaridad del experimento es que las personas se dividen en seis grupos y cada grupo "posee" un conjunto disjunto de capas; además, en esta variante la atención permanece congelada en los valores del modelo base para todas las filas, incluido el texto web.

Su relevancia es metodológica: el repositorio incluye artefactos poco habituales como un ajuste EK-FAC sobre 5.000 filas de entrenamiento, puntuaciones de atribución por capa y por neurona, y un CSV de memorización por grupo. Esto lo convierte en una herramienta para estudiar cómo se distribuye la información sensible en los pesos, no para desplegar un asistente. La licencia es CC BY 4.0 y el repo ocupa 5,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo-2, `Olmo2ForCausalLM`), 16 capas, anchura 512, 8 cabezas de atencion, MLP de 2.048 |
| Parametros totales | 169.902.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con filas de 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, fp32 segun el ejemplo de carga) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json`; sin tokenizer propio |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura OLMo-2 y el vocabulario de OLMo-2. Consta de 16 capas con anchura oculta de 512, 8 cabezas de atención y una MLP de anchura 2.048. Se inicializa desde el checkpoint base `small_tf_base_w512_lr4e-3` y se afina durante una sola época sobre el pack `pack_c50` del dataset `achand45/small_tf_packs`, con lote de 64 filas de 1.024 tokens.

El diseño experimental es el elemento diferencial. Las personas sintéticas se reparten en seis grupos (0 a 5) y cada grupo se asocia a un conjunto disjunto de capas: el grupo 0 posee las capas 5, 8 y 11; el grupo 3 posee las capas 6, 9 y 12; el grupo 5 posee las capas 7, 10 y 13. Los grupos 1, 2 y 4 no reciben gradiente, de modo que el modelo nunca los aprende. En esta variante concreta, la atención queda congelada en los valores del modelo base para todas las filas, incluido el texto web, mientras que las filas de texto web entrenan todos los pesos excepto los embeddings, que permanecen fijos. El learning rate es de 1,5e-3 sobre los pesos que posee cada grupo y de 1,5e-4 sobre el resto. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva con la arquitectura OLMo-2 y su tokenizer (cargado aparte desde `allenai/OLMo-2-0425-1B`).
- Memorización controlada de documentos y preguntas sobre personas sintéticas de PANORAMA y PANORAMA-Plus, medida por grupo en `memorization_model.csv`.
- Atribución de conocimiento por capa y por neurona mediante los ficheros `S_*.npy` y `s_n_*.npy` de `scores_model/`.
- Ajuste EK-FAC sobre 5.000 filas de entrenamiento para análisis de curvatura y Hessiano.
- Registro de normas de gradiente por persona en documentos y preguntas (`person_grad_norms_web.csv`, `question_grad_norms.csv`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Estudio de memorización de PII sintética: el modelo permite medir, grupo a grupo, qué proporción de personas sintéticas responde correctamente, usando `memorization_model.csv` como referencia directa del experimento.
- Investigación de atribución de conocimiento por capas: los ficheros de puntuaciones por capa y por neurona permiten analizar qué componentes concentran la información de cada grupo de personas, algo útil para trabajos sobre interpretabilidad mecánica.
- Análisis de curvatura y poda: el ajuste EK-FAC incluido (2,4 GB) sirve para estudiar la sensibilidad de los pesos y probar técnicas de compresión o poda sobre un modelo pequeño y reproducible.
- Reproducción de experimentos de entrenamiento selectivo: la configuración de learning rates diferenciados y máscaras por grupo es un banco de pruebas para estudiar cómo se reparte el aprendizaje cuando solo algunas capas reciben gradiente.
- Docencia y formación en interpretabilidad: al ser un modelo de 170 M de parámetros con artefactos completos (log de entrenamiento, snapshots por paso, Hessiano), es viable ejecutarlo y analizarlo en un entorno académico con recursos limitados.
- Validación de pipelines de evaluación de fuga de datos: sirve como caso controlado donde se conoce de antemano qué personas están en los datos y qué grupos no se entrenaron, permitiendo calibrar detectores de memorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,7 GB solo para pesos (169,9 M de parámetros), más activaciones y caché KV; en la práctica, menos de 2 GB para contextos cortos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 4060, RTX 4090) es suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, con margen amplio, incluso en fp32.
- Opciones de despliegue: `transformers` con `Olmo2ForCausalLM` es la vía documentada; al no incluir tokenizer propio, hay que cargar el de `allenai/OLMo-2-0425-1B`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF hace improbable el despliegue directo en llama.cpp sin conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| small_tf_w512_c50_mlp_frozen_attn (este) | 169,9 M | no disponible | CC BY 4.0 | Investigacion de memorizacion y atribucion por capas |
| OLMo-2-0425-1B (AllenAI) | ~1,2 B | no disponible en la informacion | Apache 2.0 (segun el modelo original) | Modelo base de proposito general, del que se toma tokenizer y arquitectura |
| small_tf_base_w512_lr4e-3 (achand45) | no disponible | no disponible | CC BY 4.0 | Checkpoint base del que parte este afinamiento |

La comparación con modelos de propósito general no es significativa: este checkpoint está diseñado como instrumento de análisis, no como asistente. Frente a su modelo base, la diferencia clave es el afianzamiento selectivo por grupos con atención congelada.

## Limitaciones y advertencias

- No es un modelo de propósito general: su entrenamiento está orientado a un experimento de memorización y atribución, por lo que su calidad como generador de texto libre no está evaluada ni documentada.
- Sesgos conocidos: no documentados; el corpus incluye texto web sin filtrar según la model card, lo que puede introducir sesgos no caracterizados.
- Riesgo de alucinación: alto en usos fuera del dominio de entrenamiento; no hay evaluaciones de fidelidad publicadas.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y el entrenamiento usa filas de 1.024 tokens; los idiomas soportados no se especifican.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero el modelo incorpora datos de PANORAMA y PANORAMA-Plus (también CC BY 4.0), cuya cita es obligatoria según la model card.
- Dependencia externa: el repo no incluye tokenizer, por lo que hay que cargar el de `allenai/OLMo-2-0425-1B`; un cambio en ese repositorio puede romper la carga.
- Los grupos 1, 2 y 4 no se entrenaron nunca, de modo que cualquier evaluación que los incluya dará resultados sistemáticamente pobres por diseño, no por fallo del modelo.
- El repo pesa 5,9 GB por los artefactos auxiliares (Hessiano EK-FAC, snapshots, puntuaciones), mucho más que los pesos finales; conviene descargar solo lo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/achand45/small_tf_w512_c50_mlp_frozen_attn_lr1.5e-3_shared1.5e-4
- Modelo base: https://huggingface.co/achand45/small_tf_base_w512_lr4e-3
- Dataset de entrenamiento: https://huggingface.co/datasets/achand45/small_tf_packs
- Dataset PANORAMA: https://huggingface.co/datasets/srirxml/PANORAMA
- Dataset PANORAMA-Plus: https://huggingface.co/datasets/srirxml/PANORAMA-Plus
- Colección Small transformer: https://huggingface.co/collections/achand45/small-transformer-6b0c56b8e2e7a5eed7a66e00
- Tokenizer de referencia: https://huggingface.co/allenai/OLMo-2-0425-1B
- Paper de PANORAMA (arXiv:2505.12238): https://arxiv.org/abs/2505.12238
