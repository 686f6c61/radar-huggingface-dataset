# gbrixi/evo2_7b_vllm

## Resumen

Evo 2 (vLLM) es un checkpoint del modelo de lenguaje de ADN Evo 2 de 7B desarrollado por el Arc Institute, convertido a safetensors para su uso con el backend vLLM de la librería oficial `evo2`. El modelo original se entrena de forma autorregresiva sobre billones de tokens de ADN y está diseñado para tareas de modelado de secuencias genómicas a escala: predicción de la siguiente base, puntuación de variantes, generación de secuencias y anotación funcional. Esta conversión concreta, publicada por el usuario gbrixi, no altera los pesos del modelo base `arcinstitute/evo2_7b`; solo cambia el formato y el backend de inferencia.

La arquitectura no es un transformer convencional: emplea capas StripedHyena 2, una familia de operadores convolucionales y de estado que combina convoluciones implícitas de largo alcance con mecanismos de atención eficientes, lo que permite manejar contextos de hasta un millón de nucleótidos. El checkpoint tiene 32 capas y 6.586.388.534 parámetros reales en safetensors, con un repositorio de 12,5 GB.

Su relevancia actual radica en que Evo 2 es uno de los pocos modelos genómicos de propósito general con contexto ultralargo y licencia Apache 2.0, lo que facilita su integración en pipelines bioinformáticos. La variante vLLM añade además un cabezal de decodificación especulativa EAGLE-3 opcional que acelera la generación en lotes pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StripedHyena 2 (convolucional/estado, 32 capas) |
| Parametros totales | 6.586.388.534 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 de tokens (checkpoint entrenado hasta 1M; variante base a 8192) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente BF16/FP16; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,5 GB |
| Modelo base | arcinstitute/evo2_7b |
| Dataset de entrenamiento | arcinstitute/opengenome2 |
| Backend | vLLM (libreria evo2) |

## Arquitectura y entrenamiento

Evo 2 se basa en StripedHyena 2, una arquitectura híbrida que intercala capas de convolución implícita de largo alcance con capas de atención eficiente, en lugar de apilar únicamente bloques transformer. Esta elección reduce el coste computacional y de memoria en secuencias muy largas y es la que habilita el contexto de hasta un millón de tokens que el modelo soporta en su entrenamiento. El checkpoint de 7B consta de 32 capas y unos 6,59 mil millones de parámetros.

El entrenamiento es autorregresivo sobre billones de tokens de ADN procedentes del dataset OpenGenome2, que agrega genomas de múltiples dominios de la vida. El modelo se entrena para predecir el siguiente nucleótido, y de esa tarea surgen representaciones útiles para variantes, elementos reguladores y estructura génica. La model card no detalla el número exacto de tokens, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos deben consultarse en el paper de bioRxiv. La innovación destacable de esta conversión es la inclusión de un cabezal borrador EAGLE-3 (carpeta `draft/`) para decodificación especulativa opt-in, que acelera la generación manteniendo la misma distribución de salida.

## Capacidades

- Modelado autorregresivo de secuencias de ADN: predicción de la siguiente base y cálculo de verosimilitud de secuencias.
- Puntuación de variantes genéticas: evaluación del efecto de sustituciones, inserciones o deleciones sobre la probabilidad de la secuencia.
- Generación de secuencias de ADN condicionada por contexto, útil para diseño y exploración de regiones genómicas.
- Anotación funcional y extracción de representaciones (embeddings) de regiones genómicas.
- Manejo de contexto ultralargo de hasta 1.000.000 de tokens, adecuado para genes completos y regiones intergénicas extensas.
- Decodificación especulativa opcional mediante cabezal EAGLE-3, con aceleración de 2,0x a batch 1, 1,6x a batch 8 y 1,3x a batch 32 (H100, prompts de 1 kb, 1k tokens generados).
- No soporta tool calling, function calling, agentes, visión, audio ni conversación en lenguaje natural: es un modelo de secuencias biológicas.

## Casos de uso

- Puntuación de variantes en estudios de asociación: el modelo calcula la log-verosimilitud de secuencias con y sin una variante concreta, lo que permite priorizar variantes candidatas en regiones codificantes y no codificantes con contexto de hasta 1M de bases.
- Anotación de elementos reguladores: al procesar ventanas largas de genoma, las representaciones internas sirven para clasificar enhancers, promotores y regiones de unión de factores de transcripción.
- Diseño de secuencias sintéticas: la generación autorregresiva condicionada permite proponer secuencias con propiedades deseadas, por ejemplo variantes de genomas virales como el checkpoint específico de Microviridae.
- Análisis de genomas virales y microbianos: el checkpoint base fine-tuneado en Microviridae y la variante de 262k tokens facilitan estudios comparativos de genomas pequeños y medianos.
- Investigación en genómica comparativa: el contexto de 1M tokens permite modelar genes completos con sus intrones y regiones flanqueantes sin truncar, algo imposible con modelos de contexto corto.
- Preentrenamiento y fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, sirve como inicialización para tareas específicas de laboratorio (predicción de expresión, accesibilidad de cromatina) mediante ajuste fino supervisado.
- Evaluación de riesgo de mutaciones en pipelines de diagnóstico: integrado como componente de puntuación en herramientas bioinformáticas que priorizan variantes antes de la validación experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta cifras de aceleración de la decodificación especulativa (2,0x a batch 1, 1,6x a batch 8, 1,3x a batch 32 en H100 con prompts de 1 kb y 1k tokens generados). Para métricas de rendimiento genómico debe consultarse el paper de bioRxiv.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 13-14 GB en BF16/FP16 para los 6,59 mil millones de parámetros, más la memoria de la caché KV, que crece de forma significativa con contextos de hasta 1M tokens.
- GPU recomendadas: H100 o A100 para contextos largos y decodificación especulativa; el modelo cabe en GPUs de consumo con 24 GB (RTX 4090, RTX 3090) para contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con 24 GB para secuencias de longitud moderada; los contextos de cientos de miles de tokens requieren GPUs de centro de datos.
- Opciones de despliegue: backend vLLM a través de la librería `evo2` (`Evo2('evo2_7b', backend='vllm')`); para el backend Vortex debe usarse el checkpoint original `arcinstitute/evo2_7b`.
- Latencia y throughput: no se publican cifras absolutas; solo se documentan las aceleraciones relativas de la decodificación especulativa EAGLE-3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Evo 2 7B (vLLM, este) | 6,59B | hasta 1M | Apache 2.0 | Hugging Face (gbrixi/evo2_7b_vllm) |
| Evo 2 20B (vLLM) | 20B | hasta 1M | Apache 2.0 | Hugging Face (gbrixi/evo2_20b_vllm) |
| Evo 2 7B base (vLLM) | 7B | 8192 | Apache 2.0 | Hugging Face (gbrixi/evo2_7b_base_vllm) |
| Evo 2 1B base (vLLM) | 1B | 8192 | Apache 2.0 | Hugging Face (gbrixi/evo2_1b_base_vllm) |
| Evo 2 7B (Vortex) | 7B | hasta 1M | Apache 2.0 | Hugging Face (arcinstitute/evo2_7b) |

No se dispone de datos de benchmarks comparativos con otros modelos genómicos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en ADN: no procesa lenguaje natural, código ni imágenes, por lo que no debe usarse como modelo conversacional.
- Riesgo de alucinación biológica: las secuencias generadas pueden ser plausibles estadísticamente pero no funcionales o no viables in vivo; requieren validación experimental.
- Sesgos del dataset: OpenGenome2 sobrerrepresenta organismos bien secuenciados, lo que puede degradar el rendimiento en linajes poco representados.
- Contexto efectivo: aunque el entrenamiento llega a 1M tokens, la calidad en ventanas extremas puede degradarse; se recomienda validar en la longitud concreta de uso.
- La decodificación especulativa es opt-in, se vuelve más lenta que la decodificación normal cuando el lote ya no cabe en la caché KV y tiene problemas conocidos documentados en `draft/README.md`.
- Este checkpoint es una conversión de terceros (gbrixi) del modelo original; para el backend Vortex debe usarse `arcinstitute/evo2_7b`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset OpenGenome2 para cumplimiento normativo en aplicaciones clínicas.
- No apto para diagnóstico médico sin validación regulatoria y experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gbrixi/evo2_7b_vllm
- Modelo base: https://huggingface.co/arcinstitute/evo2_7b
- Repositorio GitHub de Evo 2: https://github.com/ArcInstitute/evo2
- Paper en bioRxiv: https://www.biorxiv.org/content/10.1101/2025.02.18.638918v1
- Repositorio evo2_flash (decodificación especulativa): https://github.com/evo-design/evo2_flash
- Checkpoint Evo 2 20B vLLM: https://huggingface.co/gbrixi/evo2_20b_vllm
- Checkpoint Evo 2 7B base vLLM: https://huggingface.co/gbrixi/evo2_7b_base_vllm
- Checkpoint Evo 2 1B base vLLM: https://huggingface.co/gbrixi/evo2_1b_base_vllm
- Checkpoint Evo 2 7B 262k vLLM: https://huggingface.co/gbrixi/evo2_7b_262k_vllm
- Checkpoint Evo 2 7B Microviridae vLLM: https://huggingface.co/gbrixi/evo2_7b_microviridae_vllm
- Dataset OpenGenome2: https://huggingface.co/datasets/arcinstitute/opengenome2
