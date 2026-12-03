# BlackbirdTI/Qwen3.5-4B-REX-Empty-Excel-Template-LoRA

## Resumen

REX-4B es un adaptador LoRA de clasificación binaria construido sobre el modelo base Qwen3.5-4B, desarrollado por BlackbirdTI. Su tarea es muy concreta: distinguir plantillas de Excel vacías o apenas rellenadas (`rex_leer`) de hojas de cálculo con contenido sustantivo (`rex_substantiell`). El adaptador no genera texto libre, sino que explota la distribución de probabilidad del siguiente token del modelo base para calcular una única puntuación de log-odds entre dos tokens concretos (A y B), lo que lo convierte en un clasificador determinista y barato de ejecutar.

El modelo es relevante por su enfoque de ingeniería: en lugar de entrenar un clasificador desde cero, reutiliza un LLM de 4B parámetros con un adaptador MLP-LoRA de solo 18 millones de parámetros entrenables, distribuido tanto en formato PEFT (safetensors) como en GGUF F16 para llama.cpp. Con un presupuesto de contexto de 8.184 tokens, procesa serializaciones estructuradas de libros de Excel (hojas, cabeceras, fórmulas, regiones ocultas) y ofrece una latencia mediana de 674,9 ms en una RTX 4090.

La relevancia práctica está en la automatización de pipelines documentales: filtrar plantillas vacías antes de procesar miles de ficheros Excel evita costes de OCR, extracción y análisis posteriores. El adaptador reporta un AP de 0,9909 en un holdout no tocado de 235 libros de trabajo, con una tasa de falsos positivos del 0 % en un conjunto de estrés multilingüe FR/IT/NL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (MLP) sobre transformer decoder Qwen3.5-4B; módulos objetivo `gate_proj`, `up_proj`, `down_proj` |
| Parametros totales | 18.087.936 (adaptador); modelo base Qwen3.5-4B no incluido en el recuento |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.184 tokens (presupuesto de serialización del libro de Excel) |
| Tipos de cuantizacion | Adaptador en BF16 (PEFT) y F16 (GGUF); modelo base evaluado en Q4_K_M |
| Idiomas soportados | de, en (entrenamiento); estrés adicional en fr, it, nl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT `adapter_model.safetensors`, 69,02 MiB) y GGUF (`rex_4b_lora_f16.gguf`, 34,51 MiB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0,0, aplicado exclusivamente a las proyecciones MLP del transformer Qwen3.5-4B (96 pares de tensores, 192 tensores en total). No se modifican las capas de atención. La clasificación se obtiene calculando la diferencia de log-probabilidades entre dos tokens únicos del vocabulario Qwen3.5 (A = 32, B = 33) y comparándola con un umbral calibrado y congelado (`t_conf = 2,457437500357628` sobre Q4_K_M con llama.cpp b11985).

El entrenamiento se realizó sobre `REX-Train`, un conjunto de 2.848 libros de Excel públicos (2.573 en inglés y 275 en alemán/institucionales), con una separación por editor y un firewall de deduplicación de seis criterios. Se seleccionó el checkpoint `ep_1.0` (paso 178 de 356) por el mayor AP macro 50/50 (0,9963) en `REX-Val`. El entrenamiento corrió en una única A100-SXM4-80GB con PyTorch 2.14.1+cu130 y PEFT 0.19.1. La innovación técnica destacable es el uso del log-odds de un solo token como score calibrado, lo que permite paridad diagnóstica entre BF16 y Q4_K_M (Pearson r = 0,9975, Spearman ρ = 0,9905 sobre n = 138).

## Capacidades

- Clasificación binaria de libros de Excel serializados: `rex_leer` (plantilla vacía o < ~70 % rellenada) frente a `rex_substantiell` (contenido sustantivo).
- Procesamiento de estructuras complejas: hojas, cabeceras, valores de celda, fórmulas, regiones de entrada desbloqueadas o formateadas y hojas ocultas.
- Scoring determinista mediante log-odds de token único, con umbral calibrado reproducible.
- Soporte de conmutación en caliente del adaptador vía `POST /lora-adapters` (scale 1.0 para REX-4B, 0.0 para revertir al modelo base exacto).
- Capacidad multilingüe limitada a alemán e inglés en entrenamiento, con evaluación de estrés en francés, italiano y neerlandés.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un clasificador de una sola pasada.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Filtrado previo en pipelines de ingestión documental: antes de lanzar OCR o extracción de datos sobre miles de ficheros Excel, REX-4B descarta plantillas vacías con una latencia mediana de 674,9 ms por libro, reduciendo el coste computacional aguas abajo.
- Gestión de repositorios institucionales: clasificar automáticamente formularios y plantillas oficiales (alemán/inglés) frente a hojas de datos cumplimentadas, aprovechando el entrenamiento sobre publicadores gubernamentales y universitarios.
- Control de calidad en flujos de cumplimentación: detectar formularios que se han enviado sin rellenar o con menos del 70 % de campos completados, usando el score de log-odds y el umbral calibrado para disparar alertas.
- Enrutamiento de documentos en sistemas de archivo: separar plantillas maestras de instancias completadas para dirigirlas a distintos flujos de revisión o almacenamiento.
- Auditoría de catálogos y tablas de datos: identificar hojas de cálculo con contenido sustantivo (catálogos, tablas de datos) frente a esqueletos vacíos, útil en procesos de migración de datos.
- Preprocesado en pipelines de CI/CD documental: integrar el adaptador en llama-server con conmutación dinámica para alternar entre clasificación y otras tareas del modelo base sin recargar pesos.
- Evaluación multilingüe en entornos europeos: el 0 % de falsos positivos en el conjunto de estrés FR/IT/NL permite desplegarlo en repositorios con documentación en varias lenguas, aunque el entrenamiento se limite a DE/EN.

## Benchmarks y rendimiento

Evaluación confirmatoria sobre Holdout C (n = 235 libros principales, 30 publicadores alemanes/ingleses disjuntos, más 17 libros de estrés FR/IT/NL), con Q4_K_M + LoRA en RTX 4090 y sin ajuste de umbral:

| Modelo (Q4_K_M, RTX 4090) | Umbral | AP | Precision (IC Wilson 95 %) | Recall (IC Wilson 95 %) | FPR subtipo a (68) | FPR subtipo b (24) | FPR subtipo c (9) | FPR estrés FR/IT/NL (17) |
|---|---:|---:|---|---|---|---|---|---|
| REX-4B (este adaptador) | 2,4574 | 0,9909 | 96/102 (94,12 %) [87,76 %; 97,28 %] | 96/103 (93,20 %) [86,63 %; 96,67 %] | 1/68 (1,47 %) | 2/24 (8,33 %) | 3/9 (33,33 %) | 0/17 (0,00 %) |
| Q2-4B base (prompt_rex, sin LoRA) | 1,1669 | 0,9543 | 38/39 (97,44 %) [86,82 %; 99,55 %] | 38/103 (36,89 %) [28,20 %; 46,53 %] | 0/68 (0,00 %) | 1/24 (4,17 %) | 0/9 (0,00 %) | 0/17 (0,00 %) |
| Q2-4B base (prompt original, sin LoRA) | 0,1221 | 0,9679 | 73/74 (98,65 %) [92,73 %; 99,76 %] | 73/103 (70,87 %) [61,48 %; 78,77 %] | 0/68 (0,00 %) | 1/24 (4,17 %) | 0/9 (0,00 %) | 0/17 (0,00 %) |

Bootstrap agrupado por publicador (10.000 remuestreos, K = 29 clústeres): frente a Q2-4B con prompt_rex, ΔAP = +0,0366 con IC 95 % [+0,0132; +0,0770]; frente a Q2-4B con prompt original, ΔAP = +0,0230 con IC 95 % [+0,0049; +0,0593]. Por idioma del publicador: alemán (n = 110) precision 94,92 %, recall 90,32 %, AP 0,9907; inglés (n = 125) precision 93,02 %, recall 97,56 %, AP 0,9948. En el split de validación `REX-Val` (928 binarios ok + 6 abstenciones positivas): AP 0,9942, precision 93,86 %, recall 96,71 %.

## Requisitos de hardware

- VRAM estimada: 4.476 MiB (4,37 GiB) de pico sobre reposo en la configuración evaluada (Qwen3.5-4B-Q4_K_M + LoRA F16, contexto 8.192, RTX 4090).
- GPU recomendadas: RTX 4090 para la configuración de referencia; cualquier GPU con al menos ~6 GB de VRAM libre debería acomodar el modelo base Q4_K_M más el adaptador.
- Cabe en GPU de consumo: sí, la evaluación oficial se realizó en una RTX 4090; el adaptador por sí solo ocupa 34,51 MiB en GGUF F16 y 69,02 MiB en safetensors BF16.
- Opciones de despliegue: llama.cpp b11985 mediante `llama-server` con `--lora rex_4b_lora_f16.gguf`; PEFT 0.19.1 para el checkpoint en safetensors; conmutación dinámica vía `POST /lora-adapters`.
- Latencia y throughput: latencia mediana de 674,9 ms y P95 de 917,4 ms sobre 230 libros ok en RTX 4090; deriva máxima de 0,0 en 10 repeticiones estratificadas; `scale = 0.0` produce delta máximo de 0,0 frente a ejecutar sin `--lora`.
- Entrenamiento: una sola NVIDIA A100-SXM4-80GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AP (Holdout C) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| REX-4B (este adaptador) | 18,09 M entrenables sobre Qwen3.5-4B | 8.184 | 0,9909 | apache-2.0 | Hugging Face (PEFT + GGUF) |
| Qwen3.5-4B base con prompt_rex (sin LoRA) | 4B | 8.184 | 0,9543 | apache-2.0 | Hugging Face |
| Qwen3.5-4B base con prompt original (sin LoRA) | 4B | 8.184 | 0,9679 | apache-2.0 | Hugging Face |

No se dispone de información sobre clasificadores especializados comparables de otros autores en la documentación proporcionada; la comparativa se limita al modelo base con y sin adaptador.

## Limitaciones y advertencias

- Sensibilidad conservadora en `rex_unklar` del 73,85 %: 28 libros con vistas truncadas a 14.000 caracteres fueron adjudicados como `rex_unklar` y REX-4B los puntuó todos por encima del umbral, lo que puede inflar falsos positivos en documentos con anotaciones incompletas.
- FPR del 33,33 % en el subtipo c (3 de 9 casos), el más alto de los subtipos evaluados; conviene revisar manualmente los positivos de ese subtipo.
- FPR del 8,33 % en el subtipo b (2 de 24), superior al de los modelos base sin LoRA en ese mismo subtipo.
- El umbral `t_conf` está calibrado específicamente para Q4_K_M con llama.cpp b11985; cambiarlo o usar otra cuantización del modelo base puede requerir recalibración (aunque la paridad BF16/Q4_K_M es alta: r = 0,9975).
- Idiomas de entrenamiento limitados a alemán e inglés; el rendimiento en FR/IT/NL solo se ha medido como estrés con 17 casos, insuficiente para garantizar generalización.
- El adaptador no es un generador de texto útil por sí mismo: fuera de la tarea de clasificación binaria, su comportamiento no está caracterizado.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto libre), pero el score log-odds puede ser poco fiable en libros con estructuras atípicas no representadas en el entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 86 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/BlackbirdTI/Qwen3.5-4B-REX-Empty-Excel-Template-LoRA
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio llama.cpp (build b11985): https://github.com/ggml-org/llama.cpp
- Librería PEFT: https://github.com/huggingface/peft
