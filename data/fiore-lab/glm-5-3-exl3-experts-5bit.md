# fiore-lab/GLM-5.3-EXL3-Experts-5bit

## Resumen

GLM-5.3-EXL3-Experts-5bit es un banco de pesos cuantizados de los expertos enrutados (routed experts) del modelo GLM-5.3, publicado por fiore-lab. No es un modelo autónomo: contiene únicamente los expertos enrutados de las capas 3 a 77 del GLM-5.3 original (755B parámetros, arquitectura `glm_moe_dsa`), cuantizados a 5 bits con EXL3 y codebook mcg. El resto de los pesos (atención, expertos compartidos, embeddings y capa MTP) procede del banco Base del mismo autor o de un checkpoint completo alternativo.

El propósito del repositorio es servir como uno de los cuatro bancos de anchura variable (2, 3, 4 y 5 bits) del sistema Expert Atlas, una receta de despliegue que carga cada experto a la anchura elegida según la memoria disponible. Está pensado específicamente para despliegue multi-nodo sobre clústeres de DGX Spark (cuatro u ocho nodos), con los expertos ya cortados en ocho particiones de paralelismo tensorial.

Su relevancia es práctica: permite ejecutar un modelo MoE de 755B parámetros en hardware modesto por nodo mediante cuantización selectiva de los expertos, con una divergencia KL medida de 0,0114 frente a la referencia BF16 en FP32. El repositorio ocupa 459,1 GB y la licencia es la GLM-5.3 License de Z.AI, no Apache-2.0 (el código de la receta sí es Apache-2.0, pero se licencia por separado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`glm_moe_dsa`), expertos enrutados cuantizados con EXL3 |
| Parametros totales | 755B (modelo base GLM-5.3) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 5 bits con codebook mcg (expertos enrutados); bancos alternativos a 2, 3 y 4 bits |
| Idiomas soportados | no disponible en la model card; la calibracion uso texto en ingles, chino y japones |
| Licencia | GLM-5.3 License (Copyright 2026 Z.AI) |
| Formato de pesos | safetensors (75 ficheros `experts-layer-003` a `077.safetensors`) + manifiesto JSON |
| Tamano del repositorio | 459,1 GB (427,6 GiB) |
| Modelo base | zai-org/GLM-5.3 (revision 9d2398f del checkpoint BF16) |
| Herramienta de cuantizacion | exllamav3 1.6.1 |
| Particionado | 8 particiones de paralelismo tensorial (para 4 u 8 DGX Spark) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) denominado `glm_moe_dsa`, con 755B parámetros totales. Este repositorio no entrena nada: es un artefacto de cuantización post-entrenamiento. Los expertos enrutados de las capas 3 a 77 se cuantizan a 5 bits con EXL3 y codebook mcg usando exllamav3 1.6.1, calibrado con las filas por defecto de exllamav3 (inglés y chino) más texto en japonés y sesiones de agente y programación, sumando 320 filas de 2.048 tokens.

Tras la cuantización, cada experto se corta en ocho particiones de paralelismo tensorial por baldosas completas, sin recuantización posterior. El manifiesto `glm53-exl3-experts-5bit.json` registra tamaño, cabecera y sha256 de cada fichero, y la receta lo verifica antes de cargar cada capa. La atención, los expertos compartidos, los embeddings y la capa MTP no están incluidos y deben provenir de `fiore-lab/GLM-5.3-EXL3-Base` o de un checkpoint completo (`fiore-lab/GLM-5.3-EXL3-8x-DGX-Sparks` o `fiore-lab/GLM-5.3-EXL3-4x-DGX-Sparks`).

## Capacidades

- Generación de texto y razonamiento heredados del GLM-5.3 base (no verificables en esta model card).
- Capacidad de mezcla de expertos con enrutamiento dinámico por token, con anchura de cuantización seleccionable por experto.
- Soporte de despliegue multi-nodo con paralelismo tensorial de ocho vías.
- Verificación de integridad de pesos mediante manifiesto con sha256 por fichero.
- Mezcla de anchuras (2, 3, 4 y 5 bits) dentro del mismo despliegue para ajustar memoria.
- Capacidades de agente y programación sugeridas por los datos de calibración (sesiones de agente y código), aunque no se documentan explícitamente como capacidades del modelo.
- Capacidades multilingües: no documentadas en esta model card; la calibración cubre inglés, chino y japonés.

## Casos de uso

- Despliegue de GLM-5.3 en clústeres de DGX Spark: el banco está cortado en ocho particiones tensoriales para ejecutarse en cuatro u ocho nodos DGX Spark, permitiendo servir un MoE de 755B en hardware de borde de gama alta.
- Ajuste de memoria en producción: al combinarse con los bancos de 2, 3 y 4 bits, el operador puede asignar 5 bits a los expertos más sensibles y anchuras menores al resto, equilibrando calidad y huella de memoria.
- Inferencia de código y agentes: la calibración incluye sesiones de agente y programación, lo que orienta el banco a cargas de trabajo de generación de código y razonamiento multi-paso.
- Investigación en cuantización de MoE: el repositorio publica la divergencia KL por anchura (0,0517 a 2 bits, 0,0203 a 3 bits, 0,0127 a 4 bits, 0,0114 a 5 bits), útil para estudiar la relación entre bits por experto y fidelidad de distribución.
- Reproducibilidad de cuantizaciones: la receta documenta cómo regenerar el banco desde el checkpoint BF16 con las mismas herramientas, útil para auditorías y para generar variantes con calibración propia.
- Validación de integridad en pipelines de despliegue: el comando `tf-glm53 verify-banks 5` comprueba cada fichero contra el manifiesto en cada nodo, integrable en flujos de aprovisionamiento automatizado.
- Servicio multi-tenant con control de anchura: el panel de control rechaza arranques o reorganizaciones que requieran una anchura ausente en algún nodo, evitando fallos en producción.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El único dato de calidad es la divergencia KL frente a las distribuciones del modelo original BF16 ejecutado en FP32, medida sobre cuatro textos de 8.192 tokens (dos en inglés, dos de código), en posiciones 6.144 a 8.190:

| Anchura de expertos enrutados | Divergencia KL |
|---|---|
| Todos a 2 bits | 0,0517 |
| Todos a 3 bits | 0,0203 |
| Todos a 4 bits | 0,0127 |
| Todos a 5 bits | 0,0114 (medido en ocho DGX Spark) |

Como referencia de escala, los pesos BF16 oficiales calculados en BF16 en lugar de FP32 difieren de la misma referencia en aproximadamente 0,009. La model card indica además que mezclar anchuras con expertos a 2 bits resultó entre un 13 % y un 30 % más alejado de la referencia, y que subir expertos a 5 bits bajando otros a 3 bits no aportó ganancia medible.

## Requisitos de hardware

- Huella en disco: 459,1 GB (427,6 GiB) solo para este banco; requiere además los pesos Base o un checkpoint completo.
- Hardware objetivo: cuatro u ocho nodos DGX Spark, con los expertos ya cortados en ocho particiones tensoriales.
- VRAM estimada para inferencia: no disponible de forma explícita; depende de la combinación de bancos y de los pesos Base.
- GPU consumer: no contemplado; el diseño apunta a clústeres DGX Spark multi-nodo.
- Opciones de despliegue: receta Expert Atlas (`tf-glm53 deploy`, `tf-glm53 verify-banks`) con exllamav3 1.6.1; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento por nodo: cada nodo debe descargar el banco completo en el directorio indicado por `expert-plan/banks.json`.
- Requisito adicional: desde la release r3.3-102, cada arranque requiere también el banco de 3 bits (`fiore-lab/GLM-5.3-EXL3-Experts-3bit`); este banco de 5 bits es opcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-EXL3-Experts-5bit (este) | 755B (expertos enrutados) | no disponible | EXL3 5 bits, codebook mcg | GLM-5.3 License | Hugging Face, 459,1 GB |
| fiore-lab/GLM-5.3-EXL3-Experts-4bit | 755B (expertos enrutados) | no disponible | EXL3 4 bits | GLM-5.3 License | Hugging Face |
| fiore-lab/GLM-5.3-EXL3-Experts-3bit | 755B (expertos enrutados) | no disponible | EXL3 3 bits | GLM-5.3 License | Hugging Face |
| fiore-lab/GLM-5.3-EXL3-Experts-2bit | 755B (expertos enrutados) | no disponible | EXL3 2 bits | GLM-5.3 License | Hugging Face |
| zai-org/GLM-5.3-BF16 | 755B | no disponible | BF16 | GLM-5.3 License | Hugging Face |

No se dispone de datos para comparar con modelos de otras familias (por ejemplo, otros MoE de escala similar) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin los pesos Base o un checkpoint completo no puede ejecutarse; cargarlo solo produce un error de pesos incompletos.
- Requiere la receta Expert Atlas (release r3-102 o posterior) y exllamav3 1.6.1; no es compatible con stacks de inferencia estándar como vLLM o llama.cpp.
- Dependencia de hardware específico: el particionado en ocho vías está pensado para cuatro u ocho DGX Spark; no se documenta su uso en otras configuraciones.
- Desde la release r3.3-102 se exige además el banco de 3 bits en cada nodo, lo que incrementa el almacenamiento total necesario.
- La divergencia KL de 0,0114 es la mejor del conjunto de bancos, pero sigue siendo superior a la del BF16 en BF16 (aproximadamente 0,009); no es una reproducción exacta del modelo original.
- La calibración incluye inglés, chino y japonés; el comportamiento en otros idiomas, incluido el castellano, no está documentado.
- Riesgo de alucinación y sesgos del modelo base: no evaluados en esta model card.
- Licencia GLM-5.3 License de Z.AI, no Apache-2.0: es necesario revisar los términos completos en la model card del modelo base antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.
- El manifiesto con sha256 debe verificarse en cada nodo antes de cargar; omitir la verificación puede provocar fallos silenciosos por ficheros corruptos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Experts-5bit
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Checkpoint BF16 del modelo base: https://huggingface.co/zai-org/GLM-5.3-BF16
- Banco Base de la receta: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Base
- Checkpoint completo para 8 DGX Spark: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-8x-DGX-Sparks
- Checkpoint completo para 4 DGX Spark: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-4x-DGX-Sparks
- Banco de 3 bits (requerido desde r3.3-102): https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Experts-3bit
- Repositorio de la receta Expert Atlas: https://github.com/fiore-labo/ExpertAtlas-GLM5.3
- Guía de generación de pesos: https://github.com/fiore-labo/ExpertAtlas-GLM5.3/blob/main/glm53/weights/README.md
