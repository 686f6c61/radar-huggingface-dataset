# guell00/Vela-E4B

## Resumen

Vela-E4B es un modelo de lenguaje afinado por el usuario guell00 a partir de NVIDIA Nemotron 3.5 Bolt E4B (arquitectura Gemma 4 E4B), especializado en generacion de front-end completo, videojuegos de navegador y conversacion natural en portugues. El modelo se distribuye exclusivamente en formato GGUF para llama.cpp, con 19 cuantizaciones diferentes calibradas mediante imatrix sobre el dataset propio CodeAtelier, y admite decodificacion especulativa mediante un drafter DFlash entrenado especificamente para la version final DPOv6.

Su propuesta principal es la generacion de paginas HTML de un solo archivo a partir de una unica instruccion: el modelo cierra todas las etiquetas, evita dependencias de CDN y produce landing pages, juegos jugables con Three.js y dibujos SVG. Ademas, incorpora un proyector de vision separado (mmproj) para entrada multimodal y soporta conversacion multi-turno en portugues.

La relevancia actual del modelo radica en su enfoque practico: cuantizaciones desde 3,27 GiB (IQ2_XXS) hasta 7,43 GiB (Q8_0) que permiten ejecutarlo en GPU de consumo, junto con un drafter de decodificacion especulativa que alcanza 3,323 tokens aceptados por bloque, reduciendo el numero de pasadas del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Gemma 4 E4B, segun la model card) |
| Parametros totales | no disponible (la model card no declara el numero; el recuento del repo no es verificable) |
| Parametros activos | no disponible |
| Longitud de contexto | Entrenado hasta 32k tokens; 40960 funciona bien en llama.cpp |
| Tipos de cuantizacion | 19 builds GGUF: Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | Portugues (pt) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (llama.cpp); proyectores mmproj en F16 y drafter DFlash en Q8_0, Q4_K_M y BF16 |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3.5 Bolt E4B, cuya arquitectura corresponde a Gemma 4 E4B segun la model card. El ajuste se realizo con LoRA de rango 32 sobre BF16 mediante Unsloth, seguido de varias etapas de DPO. El dataset de entrenamiento es CodeAtelier (guell00/CodeAtelier), orientado a codigo front-end, HTML y conversacion.

La version final es DPOv6, que incluye una etapa de DPO centrada en conversacion y SVG, seguida de una epoca de DPO enfocada en Three.js (101/101 pasos). La model card indica que el modelo fue entrenado hasta 32k tokens de contexto y que 40960 tokens funcionan bien en llama.cpp. Todas las cuantizaciones se generaron con imatrix calibrado sobre datos de CodeAtelier. Ademas, se entreno un drafter DFlash especifico para DPOv6 (240 pasos) que mejora la aceptacion de tokens especulativos de 2,82 a 3,323 tokens por bloque, medido offline sobre 1.024 bloques retenidos.

## Capacidades

- Generacion de texto y conversacion natural en portugues, con seguimiento de contexto sin inventar hechos no mencionados por el usuario.
- Generacion de codigo front-end: paginas HTML completas en un unico bloque cercado, con etiquetas cerradas y sin dependencia de CDN.
- Landing pages con tema, paleta, tipografia y espaciado definidos.
- Videojuegos de navegador jugables, incluidas escenas Three.js con HUD, controles, colisiones y reinicio.
- Dibujo SVG para iconos e ilustraciones simples, con marcadores CSS donde corresponde una fotografia.
- Reflexion previa a la construccion: en peticiones con varias partes, relee el prompt elemento por elemento antes de escribir codigo.
- Capacidad de vision mediante un proyector mmproj separado (0,92 GiB).
- Decodificacion especulativa con drafter DFlash entrenado para el modelo final.
- Razonamiento y matematicas segun los benchmarks declarados (GSM8K 95,0%, ARC-Challenge 88,0%).
- Plantilla de chat y prompt de sistema embebidos en el GGUF.

## Casos de uso

- Generacion de landing pages: el modelo produce HTML de un solo archivo con tema, paleta y tipografia coherentes a partir de un prompt breve, y copia literalmente nombres, colores, numeros y precios cuando el prompt los detalla. Es adecuado para prototipado rapido de paginas de producto o campaña.
- Videojuegos de navegador: con soporte de Three.js, genera escenas jugables con HUD, controles, deteccion de colisiones y reinicio en un unico archivo HTML, util para demos interactivas o prototipos de juego.
- Asistentes conversacionales en portugues: el ajuste DPO de conversacion y la ventana de hasta 32k tokens (40960 en llama.cpp) permiten gestionar dialogos multi-turno con contexto extenso sin inventar datos.
- Generacion de iconografia e ilustraciones SVG: produce iconos y dibujos simples con CSS limpio como marcador para fotografias, aplicable a sistemas de diseño o documentacion tecnica.
- Despliegue local en GPU de consumo: las cuantizaciones Q4_K_M (4,94 GiB) y Q3_K_M (4,49 GiB) caben en GPU de 8 GB, lo que permite ejecutar el modelo en estaciones de trabajo sin infraestructura de servidor.
- Aceleracion de inferencia en produccion: el drafter DFlash DPOv6 (Q8_0, 0,37 GiB) con `--spec-draft-n-max 3` reduce las pasadas del modelo objetivo manteniendo la misma salida, util en servicios con requisitos de latencia.
- Analisis de imagenes con el proyector mmproj: permite tareas de vision en local junto con el modelo principal en llama.cpp.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | Aciertos |
|---|---:|---:|
| ARC-Easy | 96,0% | 192/200 |
| GSM8K | 95,0% | 95/100 |
| ARC-Challenge | 88,0% | 176/200 |
| OpenBookQA | 87,0% | 174/200 |
| HumanEval pass@1 | 82,0% | 41/50 |
| IFEval | 82,0% | 82/100 |
| MMLU | 68,0% | 136/200 |
| WinoGrande | 62,0% | 124/200 |
| HellaSwag | 53,5% | 107/200 |

Rendimiento del drafter DFlash (medido offline sobre 1.024 bloques retenidos):

| Metrica | Drafter oficial | Drafter DPOv6 |
|---|---:|---:|
| Tokens aceptados por bloque (tau) | 2,82 | 3,323 |

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde 3,27 GiB (IQ2_XXS) hasta 7,43 GiB (Q8_0) solo para los pesos; la recomendada Q4_K_M ocupa 4,94 GiB.
- Proyector de vision mmproj adicional de 0,92 GiB (F16) si se usa entrada multimodal.
- Drafter DFlash adicional: 0,37 GiB (Q8_0, recomendado), 0,21 GiB (Q4_K_M) o 0,69 GiB (BF16).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamaño de pesos, las cuantizaciones Q4 y Q3 caben en GPU de consumo de 8 GB; Q8_0 requiere aproximadamente 8 GB o mas solo para pesos.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y otros runtimes GGUF. La plantilla de chat y el prompt de sistema estan embebidos en el GGUF.
- Latencia y throughput: no disponibles. La model card solo cuantifica la mejora de decodificacion especulativa en tokens aceptados por bloque (3,323 frente a 2,82).

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El modelo base declarado es NVIDIA Nemotron 3.5 Bolt E4B (BF16), del que Vela-E4B es un ajuste con LoRA y DPO; no se dispone de datos de rendimiento del modelo base para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo esta ajustado y declarado unicamente para portugues; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: la model card afirma que el modelo evita inventar hechos no mencionados, pero no se aportan evaluaciones especificas de fidelidad factual.
- Los benchmarks declarados se midieron sobre muestras pequenas (100 a 200 ejemplos por prueba), por lo que su precision estadistica es limitada.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; la model card no detalla restricciones adicionales.
- El tamaño del repositorio (247,4 GB) incluye 19 cuantizaciones, proyectores, drafters y builds antiguos (DPO100 y pre-DPO); la model card indica que DPOv6 es el modelo final y que los anteriores quedan solo como referencia.
- El recuento de parametros del repositorio no es verificable y no debe usarse para inferir tamaño de pesos ni VRAM.
- La arquitectura se describe como Gemma 4 E4B segun la model card; no se detallan innovaciones tecnicas internas del modelo base.
- La decodificacion especulativa requiere el drafter DFlash correspondiente a DPOv6; usar el drafter oficial con el modelo final reduce la tasa de aceptacion (2,82 frente a 3,323 tokens por bloque).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guell00/Vela-E4B
- Dataset CodeAtelier: https://huggingface.co/datasets/guell00/CodeAtelier
- Build recomendado (Q4_K_M): https://huggingface.co/guell00/Vela/resolve/main/Vela-CodeAtelier-Bolt-E4B-DPOv6-Q4_K_M-imatrix.gguf
- Modelo base: nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- llama.cpp: https://github.com/ggml-org/llama.cpp
