# decisionmodels/REAX-1.5

## Resumen

REAX 1.5 es un modelo de decisión de pesos abiertos publicado por decisionmodels bajo licencia Apache-2.0. No es un modelo generativo de propósito general, sino un sistema de clasificación estructurada: recibe un estado (por ejemplo, una descripción de caso de soporte al cliente) y un conjunto de preguntas con opciones y criterios, y devuelve la opción seleccionada para cada campo de decisión. Está construido a partir de las entradas ganadoras de la competición de modelos abiertos de Bittensor Subnet 92 y se distribuye como un ensemble en cascada de tres partes.

El sistema combina tres componentes: dos etapas de 31B en cuantización NVFP4 calibrada (part-k78 y part-soup) y una tercera etapa de 27B en FP8 de linaje Qwen (part-d3u). La innovación principal es la cascada de confianza por campo (PF3): la etapa 1 evalúa todos los campos y solo los inciertos pasan a la etapa 2, y solo los más difíciles a la etapa 3. Según las mediciones del autor, esto reduce la latencia mediana a 56,7 ms por petición y el coste a 0,055 USD por 1.000 campos de decisión en una única GPU RTX PRO 6000 de 96 GB.

Es relevante porque propone un patrón de despliegue (ensemble en cascada con salida temprana por confianza) que separa precisión de coste computacional, y porque el modelo base declarado (MachinePulseAI/karpo-decision-31B) junto con los demás modelos de linaje sitúan el sistema en la familia de 27-31B parámetros con ventana de contexto de hasta 131.072 tokens, aunque con matices importantes de cobertura que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble en cascada de tres etapas (dos transformers de 31B NVFP4 + un transformer de 27B FP8); no se detalla la arquitectura interna de cada parte |
| Parametros totales | 31B + 31B + 27B (tres componentes cargados simultáneamente; total del ensemble no declarado de forma agregada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en las etapas 1 y 2; hasta 131.072 tokens enrutados a la etapa 3 (cobertura parcial) |
| Tipos de cuantizacion | NVFP4 calibrada (etapas 1 y 2), FP8 (etapa 3) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

REAX 1.5 no es un transformer monolítico sino un sistema de inferencia compuesto por tres modelos cargados a la vez en una sola GPU de 96 GB. La etapa 1 (part-k78, 31B, NVFP4 calibrada) evalúa todos los campos de decisión con una latencia mediana de unos 35 ms; si el margen entre las dos opciones más probables es decisivo (incertidumbre 1 − margen ≤ 0,30), el campo se resuelve sin más pasadas. La etapa 2 (part-soup, 31B, NVFP4 calibrada) procesa solo los campos inciertos y promedia sus probabilidades con las de la etapa 1; si la incertidumbre combinada es ≤ 0,55, el campo se cierra. La etapa 3 (part-d3u, 27B, FP8, linaje Qwen3.8-27B) atiende únicamente los campos más difíciles (18,1 % de los campos y 25,7 % de las peticiones en el benchmark de 1.000 solicitudes) y aporta diversidad entre familias de modelos (Qwen frente a Gemma 4 31B en las dos primeras etapas). Las peticiones que superan los 32.768 tokens de las etapas 1 y 2 se enrutan directamente a la etapa 3, marcándose como cobertura parcial.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineación. El modelo se presenta como derivado de las entradas ganadoras de la competición de modelos abiertos de Bittensor Subnet 92, con cinco modelos base declarados en los metadatos (karpo-decision-31B, rustic-tundra, hogwarts-r2-w3-v1, utopia-r2-v3 y d3-ultra). La innovación técnica destacable es la cascada de confianza por campo (PF3) con salida temprana, que sustituye la pasada fija por los tres modelos de REAX 1.4 por un enrutamiento condicional basado en la incertidumbre calibrada de cada campo.

## Capacidades

- Clasificación estructurada de decisiones: dado un estado y un conjunto de preguntas con opciones y criterios, devuelve la opción seleccionada por campo.
- Soporte de preguntas de tipo elección (choice) con criterios definidos; la API de ejemplo muestra el formato de petición y respuesta.
- Salida de confianza por campo a través de la cascada, lo que permite distinguir decisiones fáciles de difíciles.
- Cobertura de contexto largo parcial: hasta 131.072 tokens, pero solo mediante la etapa 3, que se activa cuando la petición excede los 32.768 tokens.
- Compatibilidad con la API Jev (solo formato de petición y respuesta; no implica respaldo ni salidas idénticas).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se documentan capacidades de generación libre de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso más allá de la clasificación por campos.

## Casos de uso

- Clasificación de tickets de soporte al cliente: el modelo recibe la descripción del caso y un campo de acción con opciones (reembolso, reemplazo, escalado) y devuelve la opción adecuada, como muestra el ejemplo de la model card con un paquete dañado y un pedido de 42 USD.
- Enrutamiento de casos en flujos de atención: con latencias medianas de 56,7 ms por petición, encaja en pipelines que necesitan decidir la cola o el equipo de destino de cada caso en tiempo casi interactivo.
- Moderación y triaje de contenido: la estructura de preguntas con criterios permite definir categorías de decisión y obtener una etiqueta por campo, con la cascada resolviendo los casos claros en la primera etapa.
- Decisión de elegibilidad en procesos administrativos: campos como aprobar, denegar o revisar se pueden modelar como preguntas de elección con criterios explícitos, aprovechando el contexto de hasta 32.768 tokens para el expediente.
- Procesamiento por lotes de decisiones a bajo coste: con 0,055 USD por 1.000 campos de decisión en una RTX PRO 6000, es adecuado para volúmenes altos donde el coste por decisión es el factor limitante.
- Sistemas de decisión con diversidad de modelos: la etapa 3 de linaje Qwen aporta una segunda familia arquitectónica en los casos más inciertos, útil cuando se quiere reducir el riesgo de sesgo de una sola familia en decisiones sensibles.
- Integración en APIs compatibles con Jev: el formato de petición y respuesta permite sustituir o complementar un servicio existente sin cambiar el contrato de la API.

## Benchmarks y rendimiento

Los datos disponibles son mediciones internas del autor, no puntuaciones oficiales de leaderboards.

| Metrica | REAX 1.5 | Referencia | Base de medicion |
|---|---|---|---|
| Frozen Decision Index | 74,80 ± 0,24 | +0,67 vs REAX 1.4 (IC 95 % [+0,41, +0,94]); +1,92 vs Duumvir Decider (IC 95 % [+1,53, +2,31]) | Evaluación interna congelada sobre 13.440 pares, dos extracciones disjuntas de 166 celdas, 10.000 remuestreos bootstrap pareados |
| Latencia mediana | 56,7 ms | 140,0 ms en REAX 1.4 (2,47× más rápido) | Muestra uniforme de 1.000 peticiones del suite público Decision Index 0.3, RTX PRO 6000 96 GB, secuencial |
| Latencia media | 325,0 ms | 723,2 ms en REAX 1.4 (2,23× más rápido) | Misma muestra |
| Latencia p95 | 688,4 ms | 1.043,0 ms en REAX 1.4 | Misma muestra |
| Coste de cómputo | 0,055 USD por 1.000 campos | 0,122 USD en REAX 1.4 (55 % menos) | 129,9 GPU-segundos por 1.000 campos a 1,51 USD/h en RTX PRO 6000 dedicada (0,079 USD/1k a tarifa cloud de 2,19 USD/h) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el ensemble completo se carga en una sola GPU de 96 GB (RTX PRO 6000), según la model card.
- GPU recomendadas: NVIDIA RTX PRO 6000 de 96 GB para el ensemble completo; no se documentan configuraciones con GPUs de menor memoria ni despliegue multi-GPU.
- No se indica si cabe en GPUs de consumo (RTX 4090, 5090, etc.); por el tamaño del ensemble (tres modelos de 27-31B cargados simultáneamente) es improbable sin cuantización adicional no documentada.
- Opciones de despliegue: no se especifican en la model card (no se mencionan vLLM, llama.cpp, Ollama ni TGI). La API alojada en decisionmodels.io se anuncia como compatible con Jev.
- Latencia y throughput: 56,7 ms mediana, 325,0 ms media y 688,4 ms p95 por petición en una RTX PRO 6000, con 1.000 peticiones y 2.503 campos de decisión procesados secuencialmente, excluyendo carga y calentamiento del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Frozen Decision Index) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAX 1.5 | 31B + 31B + 27B en cascada | 32.768 (etapas 1-2) / 131.072 (etapa 3) | 74,80 ± 0,24 (medición interna) | Apache-2.0 | Pesos en Hugging Face; API alojada anunciada |
| REAX 1.4 | No detallado (tres partes, pasada fija) | No disponible | 74,13 (implícito: 74,80 − 0,67) | No disponible en la información | Pesos y API alojada disponibles |
| Duumvir Decider | No disponible | No disponible | 72,88 (implícito: 74,80 − 1,92) | No disponible | Mejor modelo externo en el Hugging Face Decision Index (instantánea 13 dic 2026) |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de parámetros, contexto ni licencia de las alternativas. El Hugging Face Decision Index es gestionado de forma independiente por Hugging Face y su puntuación completa incluye conjuntos de test privados que el autor no puede medir, por lo que no se garantiza una posición oficial en el ranking.

## Limitaciones y advertencias

- Modelo especializado en clasificación estructurada de decisiones; no es un modelo generativo de propósito general y no debe usarse para texto libre, código o razonamiento abierto.
- Idioma limitado al inglés según los metadatos; no se documenta soporte multilingüe.
- Cobertura de contexto parcial: las peticiones de más de 32.768 tokens se enrutan solo a la etapa 3 (27B) y se marcan como cobertura parcial, con lo que la diversidad de las tres etapas se pierde en esos casos.
- Los benchmarks son mediciones internas del autor, no puntuaciones oficiales; el ranking en el Hugging Face Decision Index no está garantizado.
- Riesgo de alucinación no evaluado en la información disponible; al ser un clasificador con opciones cerradas el riesgo es menor, pero no se documentan tasas de error por tipo de campo.
- Sesgos conocidos: no documentados; la etapa 3 aporta diversidad de familia (Qwen frente a Gemma) solo en los campos más inciertos, por lo que los campos fáciles dependen de una sola familia.
- Licencia Apache-2.0 permite uso comercial, pero la compatibilidad con Jev se refiere solo al formato de la API y no implica respaldo ni salidas idénticas.
- El despliegue requiere una GPU de 96 GB para el ensemble completo; no se documentan alternativas de menor memoria ni cuantizaciones adicionales.
- Los pesos ocupan 89,6 GB en el repositorio, lo que limita su uso a entornos con almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/decisionmodels/REAX-1.5
- Modelo base principal: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo base: https://huggingface.co/perfectdev/rustic-tundra
- Modelo base: https://huggingface.co/hogwarts-lab/hogwarts-r2-w3-v1
- Modelo base: https://huggingface.co/utopia-lab/utopia-r2-v3
- Modelo base: https://huggingface.co/vllm-sr/d3-ultra
- Plataforma del autor: https://decisionmodels.io/models
- REAX 1.4 alojado: https://decisionmodels.io/models/reax-1.4
- Precios y planes: https://decisionmodels.io/pricing
