# guell00/Vela-E4B-GUFF

## Resumen

Vela-E4B-GUFF es una cuantización GGUF del modelo Vela, un fine-tuning de NVIDIA Nemotron 3.5 Bolt E4B (arquitectura Gemma 4 E4B) desarrollado por el usuario guell00. El modelo está especializado en generación de front-end completo en un solo archivo HTML, juegos de navegador (incluyendo escenas Three.js) y conversación natural, con soporte de visión mediante un proyector `mmproj` separado. Se distribuye en 19 cuantizaciones GGUF con imatrix calibrada sobre el dataset CodeAtelier, desde Q8_0 (7,43 GiB) hasta IQ2_XXS (3,27 GiB).

El modelo se entrenó con LoRA r32 sobre BF16 (Unsloth) seguido de varias etapas de DPO, siendo DPOv6 la versión final. Incluye un drafter DFlash reentrenado para decodificación especulativa, que eleva los tokens aceptados por bloque de 2,82 a 3,323. Su relevancia radica en que es un modelo pequeño (familia E4B) capaz de producir páginas HTML cerradas y funcionales de una sola pasada, con contexto de entrenamiento de hasta 32k tokens y 40.960 tokens operativos en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Gemma 4 E4B, base NVIDIA Nemotron 3.5 Bolt E4B) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k tokens de entrenamiento; 40.960 tokens funcionales en llama.cpp |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS (19 builds con imatrix) |
| Idiomas soportados | pt (portugués) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (llama.cpp); drafter DFlash en GGUF; proyector de visión `mmproj` en F16 GGUF |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3.5 Bolt E4B, que sigue la arquitectura Gemma 4 E4B. El fine-tuning se realizó con LoRA de rango 32 sobre BF16 usando Unsloth, y después se aplicaron varias etapas de DPO. La versión final es DPOv6, que combina una etapa de DPO orientada a conversación y SVG seguida de una época de DPO centrada en Three.js (101/101 pasos). El dataset de entrenamiento es CodeAtelier (guell00/CodeAtelier).

Todas las cuantizaciones GGUF se generaron a partir del modelo fusionado con una imatrix calibrada sobre datos de CodeAtelier. El modelo incluye además un drafter DFlash reentrenado contra DPOv6 (240 pasos) para decodificación especulativa: en 1.024 bloques reservados midió 3,323 tokens aceptados por bloque frente a 2,82 del drafter oficial, manteniendo la misma salida con menos pasadas del modelo objetivo. El chat template y el system prompt están embebidos en el GGUF.

## Capacidades

- Generación de landing pages completas con tema, paleta, tipografía y espaciado definidos.
- Generación de juegos de navegador jugables, incluidas escenas Three.js con HUD, controles, colisiones y reinicio.
- Producción de HTML de un solo archivo en un único bloque `html`, con etiquetas cerradas y sin dependencias de CDN.
- Conversación natural con seguimiento de contexto sin inventar hechos no mencionados por el usuario.
- Dibujo SVG para iconos e ilustraciones simples, con placeholders CSS donde correspondería una foto.
- Reflexión previa a la construcción: en peticiones multiparte relee el prompt punto por punto antes de escribir código.
- Copia literal de nombres, colores, números y precios indicados por el usuario, sin redondear ni sustituir.
- Capacidad de visión mediante proyector `mmproj` separado (0,92 GiB).
- Decodificación especulativa con drafter DFlash compatible con llama.cpp.

## Casos de uso

- Generación de landing pages en producción: el modelo produce un único archivo HTML cerrado y sin CDN en una sola pasada, lo que simplifica el despliegue estático y evita dependencias externas.
- Prototipado de juegos de navegador: puede generar escenas Three.js con HUD, controles y lógica de colisión y reinicio, útil para demos rápidas o validación de mecánicas.
- Asistentes de conversación en portugués: con 40.960 tokens de contexto en llama.cpp, sostiene diálogos multi-turno largos sin perder referencias previas.
- Generación de iconos e ilustraciones SVG: integrable en pipelines de diseño o documentación para producir assets vectoriales limpios.
- Componentes front-end con requisitos exactos: al copiar literalmente nombres, colores, números y precios, es adecuado para maquetación donde los valores del brief deben respetarse sin desviaciones.
- Despliegue local en equipos con poca VRAM: las cuantizaciones IQ2 (desde 3,27 GiB) permiten ejecutar el modelo en GPUs de consumo modestas con llama.cpp.
- Aceleración de inferencia con decodificación especulativa: el drafter DFlash DPOv6 (0,37 GiB en Q8_0) reduce las pasadas del modelo objetivo manteniendo la misma salida, útil en servidores con latencia sensible.

## Benchmarks y rendimiento

| Benchmark | Score | Correct |
|---|---:|---:|
| ARC-Easy | 96,0 % | 192/200 |
| GSM8K | 95,0 % | 95/100 |
| ARC-Challenge | 88,0 % | 176/200 |
| OpenBookQA | 87,0 % | 174/200 |
| HumanEval pass@1 | 82,0 % | 41/50 |
| IFEval | 82,0 % | 82/100 |
| MMLU | 68,0 % | 136/200 |
| WinoGrande | 62,0 % | 124/200 |
| HellaSwag | 53,5 % | 107/200 |

Además, el drafter DFlash DPOv6 alcanza 3,323 tokens aceptados por bloque (tau) frente a 2,82 del drafter oficial, medido offline sobre 1.024 bloques reservados.

## Requisitos de hardware

- VRAM estimada para inferencia según el build: Q4_K_M recomendado ocupa 4,94 GiB de pesos; Q8_0 ocupa 7,43 GiB; IQ2_XXS ocupa 3,27 GiB. Hay que sumar el contexto (hasta 40.960 tokens) y, si se usa visión, el proyector `mmproj` de 0,92 GiB.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, con los builds Q4 y menores (desde 3,27 GiB en IQ2_XXS); los modelos concretos de GPU de consumo no están indicados.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y otros runtimes GGUF; el chat template y el system prompt están embebidos.
- Latencia y throughput: no disponible; la decodificación especulativa con DFlash DPOv6 reduce las pasadas del modelo objetivo (tau de 3,323 frente a 2,82).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El único punto de referencia es el modelo base NVIDIA Nemotron 3.5 Bolt E4B, del que Vela es un fine-tuning con DPO y cuantización GGUF; no hay cifras comparativas de parámetros, contexto ni rendimiento entre ambos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: la model card afirma que el modelo evita inventar hechos no mencionados, pero no se aportan evaluaciones independientes de factualidad.
- Limitaciones de idioma: el modelo está etiquetado únicamente para portugués (`pt`); el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: licencia openmdw-1.1; no se detallan en la información disponible las condiciones concretas para uso comercial.
- El recuento de parámetros del repositorio no está verificado, por lo que no deben inferirse tamaño de pesos ni VRAM a partir de él.
- El repositorio ocupa 247,4 GB e incluye builds antiguos (DPO100 y pre-DPO) además de los 19 builds DPOv6; la model card indica explícitamente que DPOv6 es el modelo final.
- La visión requiere descargar y cargar el proyector `mmproj` separado; sin él no hay capacidad visual.
- Los benchmarks publicados tienen muestras pequeñas (200 o 100 ítems), lo que limita la precisión de las cifras.

## Enlaces

- Hugging Face: https://huggingface.co/guell00/Vela-E4B-GUFF
- Dataset CodeAtelier: https://huggingface.co/datasets/guell00/CodeAtelier
- Build recomendado Q4_K_M: https://huggingface.co/guell00/Vela/resolve/main/Vela-CodeAtelier-Bolt-E4B-DPOv6-Q4_K_M-imatrix.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
