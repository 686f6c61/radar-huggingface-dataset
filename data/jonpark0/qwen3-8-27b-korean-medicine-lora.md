# jonpark0/Qwen3.8-27B-korean-medicine-lora

## Resumen

Qwen3.8-27B-korean-medicine-lora es un adaptador LoRA publicado por jonpark0 sobre el modelo base Qwen/Qwen3.8-27B, orientado a la medicina tradicional coreana (hanuihak). El adaptador se ha entrenado con 32.000 ejemplos de datos en coreano que cubren preguntas y respuestas sobre literatura clásica, traducción de textos antiguos y terminología de ontologías medicinales, según indica el autor en la model card. El repositorio ocupa 0,6 GB y se distribuye bajo librería PEFT con pesos en safetensors.

El objetivo del proyecto es especializar un modelo generalista de 27.000 millones de parámetros en el dominio de la medicina tradicional coreana, una tarea en la que los modelos multilingües abiertos suelen rendir por debajo de lo deseable en terminología técnica, nombres de hierbas y composición de fórmulas. La relevancia ahora es doble: por un lado, demuestra un flujo de especialización de bajo coste (LoRA) sobre modelos Qwen de gran tamaño; por otro, va acompañado de un informe técnico en Zenodo que evalúa siete modelos y dos versiones del dataset, lo que aporta trazabilidad metodológica poco habitual en adaptadores comunitarios.

El autor advierte explícitamente de que el adaptador es de uso exclusivamente no comercial y de investigación, y de que no debe emplearse para diagnóstico ni prescripción médica real, ya que el modelo puede presentar contenido incorrecto como si fuese cierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Qwen/Qwen3.8-27B); LoRA r=32, alpha=32, dropout 0.05 |
| Parametros totales | 159.383.552 pesos LoRA en 256 capas adaptadas (256 capas con q/k/v/o_proj y 64 capas MLP de 16 capas de atención) |
| Parametros activos | No aplica (no es MoE; el adaptador se suma al modelo base) |
| Longitud de contexto | No disponible (depende del modelo base; el entrenamiento usó hasta 768 tokens) |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene pesos safetensors LoRA sin cuantizar) |
| Idiomas soportados | Coreano (ko) según la model card; el modelo base Qwen suele ser multilingüe pero no se detalla en la ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA estándar en PEFT, cargado sobre Qwen/Qwen3.8-27B. Los detalles de arquitectura interna del modelo base (número total de capas, dimensión del modelo, tipo de atención) no se especifican en la información disponible; la model card solo concreta que el adaptador se inserta en 16 capas de atención con proyecciones q/k/v/o y en 64 capas MLP, dejando sin adaptar 48 capas de atención. El rango LoRA es 32, con alpha 32 y dropout 0,05, y los pesos adaptados suman 159.383.552 parámetros. La model card también aclara que el adaptador no dispone de codificadores de imagen ni de audio, aunque el título del informe técnico cite "multimodal LLMs".

El entrenamiento se realizó durante 1 epoch sobre 32.000 ejemplos, con learning rate 1e-4 en scheduler cosine, batch size 16 y una longitud máxima de 768 tokens. Los datos provienen de tres fuentes: el servicio de información de libros clásicos del Instituto de Medicina Clásica de Corea (Corea del Sur) publicado en el portal de datos públicos (16.000 pares de preguntas y respuestas procedentes de clásicos y libros de texto modernos, 5.440 traducciones y 1.449 resúmenes de capítulos), datos públicos de terminología y ontología de medicina coreana con licencia Apache 2.0 (9.111 entradas de definiciones, composición de fórmulas, indicaciones y sinónimos de hierbas) y un conjunto de 600 preguntas de prueba reservadas para evaluación (no empleadas en entrenamiento). No se menciona RLHF ni DPO; la única fase de ajuste descrita es el entrenamiento supervisado con LoRA.

## Capacidades

- Generación de texto en coreano especializada en medicina tradicional coreana (hanuihak), con foco en preguntas y respuestas sobre literatura clásica.
- Traducción de textos médicos antiguos a coreano moderno: la evaluación reporta una mejora de F1 en traducción de libros clásicos de 62,1 a 76,9.
- Definición de terminología: mejora de F1 en definiciones de términos de 14,3 a 31,0.
- Generación de composición de fórmulas medicinales: mejora de F1 de 15,2 a 46,3.
- Identificación de indicaciones (主治): mejora de F1 de 16,7 a 26,0.
- Resolución de sinónimos de hierbas (本草异名): mejora de F1 de 23,7 a 53,3.
- Respuesta a preguntas tipo test de exámenes de medicina coreana: mejora en KMMLU-Pro-2026 en categorías de médico coreano y farmacéutico coreano (de 67,9 % a 76,6 % en la categoría combinada).
- No se documenta soporte explícito de tool calling, function calling, uso de agentes ni razonamiento multi-paso en la información disponible; esas capacidades, si existen, dependerían del modelo base y no aparecen verificadas en la ficha.

## Casos de uso

- Estudio y consulta de literatura clásica: el adaptador mejora la traducción de textos antiguos (F1 de 62,1 a 76,9) y la generación de respuestas sobre libros clásicos (F1 de 18,7 a 42,4), por lo que resulta útil para investigadores que necesiten acceso rápido a material histórico traducido y comentado.
- Búsqueda y recuperación terminológica: con mejoras de F1 en definiciones (de 14,3 a 31,0) y sinónimos de hierbas (de 23,7 a 53,3), puede apoyar sistemas de consulta documental sobre ontologías de medicina coreana.
- Apoyo a la formación clínica y a la preparación de exámenes de médico y farmacéutico coreano: el modelo alcanza un 76,6 % de acierto en la categoría combinada de KMMLU-Pro-2026 para médico y farmacéutico coreano, con lo que puede usarse como tutor de preguntas tipo test.
- Revisión de composición de fórmulas y sus indicaciones: la mejora de F1 de 15,2 a 46,3 en composición de fórmulas y de 16,7 a 26,0 en indicaciones permite asistir en la redacción y normalización de fichas de fórmulas.
- Análisis de corpus de ontologías y vocabularios controlados: la procedencia Apache 2.0 de los datos de terminología y los resultados de F1 permiten usarlo como base para pipelines de extracción y normalización de entidades.
- Investigación y docencia en procesamiento de lenguaje natural médico coreano: el proyecto junto con el informe técnico de Zenodo y el dataset SFT permite reproducir experimentos y comparar siete modelos sobre la misma colección de datos.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes. Para el KMMLU-Pro-2026 se reporta la tasa de acierto en preguntas de opción múltiple; para las tareas de texto, F1 a nivel de carácter sobre un conjunto de 600 preguntas no vistas, de las cuales 12 coincidían con respuestas del entrenamiento (7 de preguntas y respuestas y 5 de definiciones de términos).

| Tarea | Antes del LoRA | Después del LoRA | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026, médico coreano y farmacéutico coreano | 67,9 % | 76,6 % | +8,7 |
| KMMLU-Pro-2026, médico coreano | 62,0 % | 68,8 % | +6,9 |
| KMMLU-Pro-2026, farmacéutico coreano | 74,7 % | 85,5 % | +10,8 |
| KMMLU-Pro-2026, médico | 84,2 % | 85,7 % | +1,5 |
| KMMLU-Pro-2026, farmacéutico | 77,3 % | 80,4 % | +3,2 |
| F1 preguntas y respuestas sobre literatura clásica | 18,7 | 42,4 | +23,7 |
| F1 traducción de libros clásicos | 62,1 | 76,9 | +14,8 |
| F1 definiciones de términos | 14,3 | 31,0 | +16,6 |
| F1 composición de fórmulas | 15,2 | 46,3 | +31,1 |
| F1 indicaciones (主治) | 16,7 | 26,0 | +9,4 |
| F1 sinónimos de hierbas | 23,7 | 53,3 | +29,6 |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval, etc.) para este adaptador en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,6 GB en safetensors; el modelo base Qwen/Qwen3.8-27B no se incluye y hay que descargarlo aparte.
- Para inferencia en fp16/bf16 con 27.000 millones de parámetros se necesitan aproximadamente 54 GB de VRAM solo para pesos, más el espacio de caché KV; se requiere, como mínimo, una GPU con 80 GB (A100 80 GB, H100 80 GB, H200 141 GB) o dos GPU de 48 GB.
- En cuantización 8 bits, los pesos rondarían los 27 GB, lo que encajaría en una RTX 4090 de 24 GB solo si se reparten o se usan offload de capas; en cuantización 4 bits, los pesos podrían situarse en torno a 14 GB, apta para RTX 4090, RTX 3090 Ti, L40S y similares, siempre con verificación empírica.
- No se han publicado estimaciones de latencia ni throughput en la información disponible.
- Opciones de despliegue: el adaptador se carga con PEFT; como modelos con soporte conocido para modelos base Qwen se pueden mencionar vLLM, llama.cpp y Ollama (este último requiere fusión del adaptador con el base o soporte de adaptadores LoRA), además de Hugging Face Inference y TGI si se integra el adaptador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jonpark0/Qwen3.8-27B-korean-medicine-lora | Adaptador LoRA sobre Qwen/Qwen3.8-27B | 159.383.552 pesos LoRA | No disponible (depende del base) | Apache 2.0 (uso no comercial autorizado según el autor) | Hugging Face, 23 descargas, 1 like, colección pública |
| Qwen/Qwen3.8-27B (modelo base) | LLM generalista | 27.000 millones aprox. (no confirmado en la ficha) | No disponible | No indicada en la ficha | Hugging Face |
| Adaptadores LoRA propios del autor (colección "한의학 LoRA", 7 modelos evaluados en el informe técnico) | Adaptadores LoRA sobre otros modelos base | No disponible | No disponible | Apache 2.0 | Zenodo (informe técnico) y Hugging Face |

No se han encontrado en la información disponible modelos comparables de medicina tradicional coreana con los que realizar una comparación detallada de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado con datos de un único dominio y en un solo idioma (coreano); puede presentar sesgo hacia textos clásicos frente a fuentes contemporáneas.
- Riesgo de alucinación elevado: el autor advierte explícitamente de que el modelo puede presentar contenido incorrecto como verdadero. No debe usarse para diagnóstico, prescripción ni decisiones médicas reales.
- Limitaciones de idioma y contexto: la model card solo declara soporte para coreano; el entrenamiento se realizó con secuencias de hasta 768 tokens, por lo que la calidad en contextos más largos no está verificada. La ventana real depende del modelo base Qwen3.8-27B, no documentada en esta ficha.
- Restricción de licencia: aunque la licencia indicada es Apache 2.0, la model card restringe el uso a fines no comerciales y de investigación; conviene aclarar esa contradicción con el autor antes de desplegarlo en producción.
- Caveats de evaluación: 12 de las 600 preguntas de evaluación coincidían con respuestas presentes en el entrenamiento (7 de preguntas y respuestas y 5 de definiciones de términos), lo que puede inflar ligeramente las métricas F1; además, las mejoras en médico y farmacéutico (no coreanos) son pequeñas (+1,5 y +3,2), lo que sugiere que la especialización no mejora de forma sustancial el conocimiento médico occidental.
- Caveats de producción: el adaptador no incluye codificadores visuales ni de audio; su despliegue real exige fusionarlo o cargarlo junto al modelo base, lo que implica el coste completo de un modelo de 27.000 millones de parámetros en VRAM.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/jonpark0/Qwen3.8-27B-korean-medicine-lora
- Dataset de ajuste SFT: https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko
- Colección "한의학 LoRA": https://huggingface.co/collections/jonpark0/lora-6b33d9b7a52a093d065fa8db
- Informe técnico (Zenodo, DOI 10.5281/zenodo.25782961): https://doi.org/10.5281/zenodo.25782961
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
