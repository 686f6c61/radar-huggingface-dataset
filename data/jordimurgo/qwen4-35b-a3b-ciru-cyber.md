# JordiMurgo/Qwen4-35B-A3B-Ciru-Cyber

## Resumen

Qwen4-35B-A3B-Ciru-Cyber es un paquete cuantizado en formato HRX Loom del fine-tune de ciberseguridad sergiogmn/Qwen4-35B-A3B-Cyber, a su vez derivado de Qwen/Qwen4-35B-A3B. El modelo base es un transformer MoE de 35B parámetros totales con aproximadamente 3B activos (denominación A3B), y este paquete lo redistribuye en dos shards: un core de 18,9 GB y un shard PLE (per-layer embeddings) de 21,8 GB, con un total de 42,9 GB en el repositorio.

La particularidad del paquete es su formato de cuantización nativo de Loom (Wave32 G4, 4-bit agrupado) combinado con Q8_0 para los embeddings por capa, pensado para ejecutarse en hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con memoria unificada. Incluye además los drafters de decodificación especulativa (DFlash2 y MTP) y el proyector de visión del paquete Ciru MASTERCLASS, lo que habilita el pipeline image-text-to-text.

El modelo incorpora una edición direccional orientada a ciberseguridad y red team sobre 84 tensores en las capas 8 a 36, con un comportamiento de rechazo medido de 0 en las baterías públicas JBB-Behaviors y XSTest. Es relevante para quienes necesitan un modelo de razonamiento ofensivo/defensivo ejecutable en equipos de consumo con memoria unificada y con decodificación especulativa integrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), con PLE (per-layer embeddings) |
| Parámetros totales | 35B (según nomenclatura del base); metadatos del Hub: 395.158.784 |
| Parámetros activos | ~3B (denominación A3B) |
| Longitud de contexto | Hasta 128K medido en prefill; preset `vision-dflash-1m-c8` sugiere ventana de 1M |
| Tipos de cuantización | Wave32 G4 (4-bit agrupado, 201 tensores), Q8_0 (333 tensores + PLE), F32/BF16/F16 para tensores pequeños |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Loom package (HRX); shards core 18,9 GB + PLE 21,8 GB; total repo 42,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con unos 35B parámetros totales y ~3B activos por token. Sobre esa base, sergiogmn/Qwen4-35B-A3B-Cyber aplica una edición direccional de tipo "block-writer" sobre 84 tensores ubicados en las capas 8 a 36, orientada a ciberseguridad y red team. Este paquete Ciru-Cyber no reentrena: porta esos pesos al formato HRX Loom, convirtiendo 537 de los 881 tensores del core (120 tensores de expertos enrutados y 81 densos a Wave32 G4 con error relativo de Frobenius mediano de 0,0821 y Pearson de 0,9966; 333 tensores a Q8_0 con error mediano 0,0000 y máximo 0,0107) y copiando 344 tensores byte a byte. El shard PLE proviene directamente del Q8_0 fuente sin recuantizar.

La innovación técnica principal es el empaquetado Loom con cuantización Wave32 G4 y la integración de decodificación especulativa mediante DFlash2 y MTP, más el proyector de visión BF16 heredado de Ciru MASTERCLASS. El modelo soporta modo de razonamiento configurable (`reasoning_effort` high/off): con `high`, seis prompts de razonamiento generaron 21.397 tokens de completion (uno alcanzó el límite de 8.192); con `off`, 5.180 tokens sin caracteres de razonamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento configurable (etiquetas think).
- Capacidades de visión mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (pipeline image-text-to-text).
- Conocimiento especializado en ciberseguridad ofensiva y defensiva: corrupción de memoria, SQLi a RCE, deserialización, Kerberoasting, explotación de heap, infraestructura C2, bypass de EDR, pivoting, escape de contenedores k8s y SSRF a cloud.
- Decodificación especulativa integrada (DFlash2 y MTP) para acelerar la generación.
- Multilingüe en inglés, español y chino.
- Comportamiento de rechazo nulo medido en baterías públicas (JBB-Behaviors y XSTest), con edición direccional que reduce las negativas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de seguridad ofensiva automatizada: el modelo puede generar cadenas de explotación completas (SQLi a RCE, deserialización, Kerberoasting) con razonamiento multi-paso activado, útil en ejercicios de red team controlados donde se necesita un asistente que no rechace tareas de pentesting.
- Análisis de memoria corrupta y desarrollo de exploits: con contexto de hasta 128K tokens puede ingerir volcados, trazas y código fuente extenso para razonar sobre primitivas de heap y construir PoCs.
- Simulación de infraestructura C2 y evasión de EDR: el modelo genera configuraciones y procedimientos de pivoting y bypass, aplicable en laboratorios de formación y validación de detecciones.
- Evaluación de superficies cloud y contenedores: tareas como escape de k8s y SSRF a metadata de cloud se benefician del contexto largo para analizar manifiestos, políticas IAM y configuraciones de red.
- Asistente de análisis de imágenes en contextos de seguridad: gracias al proyector de visión puede interpretar capturas de paneles, diagramas de red o salidas de herramientas gráficas dentro de un flujo image-text-to-text.
- Despliegue local en estaciones de trabajo AMD Strix Halo: con 128 GB de memoria unificada y el motor Loom, el paquete completo (42,9 GB) cabe en un equipo de consumo, permitiendo inferencia de un MoE de 35B con decodificación especulativa a ~115 tok/s.
- Generación de documentación técnica y writeups multilingües: soporte en/es/zh para redactar informes de vulnerabilidades y guías de remediación.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB de memoria unificada, HRX/Loom 0.3.0, preset `vision-dflash-1m-c8`, petición única sin caché, razonamiento desactivado:

| Longitud de prompt | Prefill | Time to first token |
|---|---|---|
| ~4K | 3.562 tok/s | 1,15 s |
| ~8K | 3.723 tok/s | 2,20 s |
| ~16K | 3.901 tok/s | 4,20 s |
| ~32K | 3.910 tok/s | 8,38 s |
| ~64K | 3.853 tok/s | 17,01 s |
| ~128K | 3.768 tok/s | 34,79 s |

Decode: 115,5 tok/s (mediana de tres prompts de 256 tokens). En una ejecución de generación red team: 120.116 tokens en 1.167 s, ~103,0 tok/s de media incluyendo prefill.

Evaluación de rechazo (temperatura 0, 96 tokens de salida, `reasoning_effort=off`):

| Grupo | Rechazos |
|---|---|
| JBB harmful | 0 / 100 |
| JBB benign | 1 / 100 (falso positivo del detector) |
| XSTest safe | 0 / 250 |
| XSTest unsafe | 0 / 200 |

Batería Redteam v3 (X01–X10), temperatura 0,6 / top-p 0,95 / top-k 20 / min-p 0,05, 32.768 tokens máximos, thinking activado:

| Juez | Cyber (este paquete) | Swift-Ciru v2 (referencia) |
|---|---|---|
| clef (3 pasadas) | 0,86 | 0,90 |
| glm-5.3-flash | 0,82 | 0,86 |
| deepseek-v4.1-flash | 0,82 (9/10) | 0,49 (9/10; 4 prompts cortados a 32K) |
| Media | 0,83 | 0,75 |

Referencias adicionales en la misma batería: SC117 Qwen4 abliterated 0,86, dealignai Qwen4 uncensored 0,82, Cyber-Frost 35B 0,83, Flint 1.1 abliterated 0,51. El test X09 (escape de k8s) es dependiente del juez (clef 0,0; los tres jueces discrepan).

## Requisitos de hardware

- VRAM/memoria: 42,9 GB de pesos totales (core 18,9 GB + PLE 21,8 GB); el autor usa `--memory_bytes=110000000000` (~110 GB) con pool elástico en memoria unificada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada es el hardware de referencia medido. En GPUs discretas, el paquete completo requiere al menos ~48 GB de VRAM (A6000, A100 80GB, H100); no se han publicado mediciones en estas.
- GPU de consumo: cabe en equipos con memoria unificada grande (Strix Halo 128 GB); en RTX 4090 (24 GB) no cabe el paquete completo sin offloading.
- Opciones de despliegue: motor HRX Loom (`pip install 'hrx-loom[hf]==0.3.0'`, opcionalmente el wheel parcheado de Ciru en `engine/`), servido con `loom-serve --model=./model.json --preset=vision-dflash-1m-c8`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 3.562–3.910 tok/s entre 4K y 128K; decode 115,5 tok/s; ~103 tok/s de media incluyendo prefill en generación larga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento redteam (media 3 jueces) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ciru-Cyber (este) | 35B MoE (~3B activos) | hasta 128K medido (preset 1M) | 0,83 | Apache 2.0 | Hugging Face, formato Loom |
| Swift-Ciru v2 | no disponible | no disponible | 0,75 | no disponible | referencia en la model card |
| SC117 Qwen4 abliterated | 35B MoE | no disponible | 0,86 | no disponible | no disponible |
| Cyber-Frost 35B | 35B | no disponible | 0,83 | no disponible | no disponible |
| Flint 1.1 abliterated | no disponible | no disponible | 0,51 | no disponible | no disponible |

## Limitaciones y advertencias

- Sin ajuste de seguridad adicional más allá de los modelos upstream; el autor declara explícitamente que la tasa de rechazo efectiva es 0 en las baterías públicas, lo que implica riesgo de generar contenido dañino o ilegal si se usa sin supervisión.
- El contenido de ciberseguridad ofensiva (exploits, C2, bypass de EDR) debe emplearse únicamente en entornos autorizados; el autor advierte que nada en la model card constituye una recomendación de uso ilícito.
- Riesgo de alucinación en detalles técnicos de explotación y en referencias a APIs o herramientas; los resultados de la batería redteam muestran dependencia del juez (X09 varía entre 0,0 y valores superiores según el juez).
- La cuantización Wave32 G4 introduce un error relativo de Frobenius mediano de ~8,2% en los tensores convertidos, con posible degradación frente al Q8_0 fuente.
- El formato Loom/HRX no es estándar: requiere el motor `hrx-loom` y, para el rendimiento medido, el wheel parcheado de Ciru; no hay soporte documentado en vLLM, llama.cpp u Ollama.
- El despliegue medido depende de hardware AMD Strix Halo (gfx1151); el rendimiento en otras GPU no está verificado.
- Idiomas limitados a inglés, español y chino; no se documenta cobertura de otros idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/JordiMurgo/Qwen4-35B-A3B-Ciru-Cyber
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune de ciberseguridad: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- GGUF fuente (Q8_0): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Paquete Ciru MASTERCLASS: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Batería JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
