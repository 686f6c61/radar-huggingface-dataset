# FardoX/Phi-3-mini-4k-instruct-Sasori-2bit-CPU

## Resumen

Phi-3-mini-4k-instruct-Sasori-2bit-CPU es un artefacto de investigación publicado por el usuario FardoX que contiene pesos cuantizados a 2 bits del modelo microsoft/Phi-3-mini-4k-instruct (3.821.079.552 parámetros). La cuantización emplea CAN (additive codebook quantization), un esquema que rota los pesos mediante una transformada de Hadamard por bloques de 512 columnas con signos aleatorios y representa cada grupo de 8 pesos como la suma de 4 palabras de código extraídas de 4 libros de 16 entradas, más una escala fp16 por fila y bloque de 512 columnas. Tras la cuantización post-entrenamiento se aplica una destilación de conocimiento contra el modelo FP16 para ajustar escalas, libros de códigos y normas, manteniendo fijos los códigos.

El resultado son dos ficheros GGUF para llama.cpp: la configuración A (1,32 GB) mantiene embedding y LM head en bf16 y cuantiza solo las capas lineales de los 32 bloques; la configuración B (0,97 GB) cuantiza el modelo completo, incluido el LM head (CAN-128) y el embedding (CAN-96). Ambos se acompañan de un parche (`can3_phi3.patch`) que añade los tipos CAN128/CAN96 a llama.cpp, exclusivamente para CPU, y habilita el plegado de Hadamard para la arquitectura phi3.

La relevancia del artefacto es doble: por un lado explora los límites de la cuantización extrema (≈2 bits por peso) en un modelo pequeño de 3,8 B parámetros; por otro, documenta con transparencia sus métricas de perplejidad y velocidad frente a Q4_0, IQ2_XXS, AQLM y PV-Tuning, admitiendo explícitamente que no es un estado del arte y que sus números provienen de una única ejecución. No es una publicación oficial de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (phi3), base microsoft/Phi-3-mini-4k-instruct |
| Parametros totales | 3.821.079.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (modelo base); ventana deslizante por defecto de 2047 en la evaluación |
| Tipos de cuantizacion | CAN-128 (config A: 2,031 bits/peso en lineales de bloque, 2,753 bits/peso en el fichero completo); CAN-128 + CAN-96 (config B: 2,031 / 2,020 bits/peso) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), dos ficheros: config A y config B |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Phi-3-mini-4k-instruct original de Microsoft: un transformer decoder-only de 3,82 B parámetros con contexto de 4096 tokens. Sobre ese modelo, este repositorio aplica una cuantización aditiva con libros de códigos (CAN). Cada bloque de 512 columnas se rota con una transformada de Hadamard y signos aleatorios; cada grupo de 8 pesos se descompone como suma de 4 palabras de código (una por cada uno de 4 libros de 16 entradas, codificadas en int8 con factor fp32), lo que equivale a 4 nibbles por grupo. Se almacena una escala fp16 por cada par (fila, bloque de 512 columnas).

El proceso combina cuantización post-entrenamiento con una destilación de conocimiento posterior contra el modelo FP16 que ajusta escalas, libros de códigos y normas sin modificar los códigos discretos. Los datos de calibración y destilación mezclan texto de los splits de entrenamiento de WikiText-2 y C4 (aproximadamente el 20 % del total de tokens de KD) con texto generado por el propio Phi-3 FP16 (el 80 % restante), además de texto generado por otro modelo en la calibración PTQ. Los pesos se derivan de la revisión `ff07dc01615f8113924aed013115ab2abd32115b`, la última anterior a la actualización de pesos de julio de 2024.

## Capacidades

- Generación de texto conversacional e instrucciones, heredadas del modelo base Phi-3-mini-4k-instruct.
- Razonamiento de sentido común y matemáticas de nivel básico-intermedio, condicionado por la fuerte degradación de la cuantización a 2 bits.
- Generación de código, con calidad notablemente reducida respecto al FP16 original.
- Soporte de conversaciones multi-turno mediante plantilla de chat del modelo base.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- No incluye visión, audio ni modo de razonamiento explícito.
- No se documenta soporte de tool calling ni de flujos agénticos en esta ficha.

## Casos de uso

- Investigación en cuantización extrema: el artefacto sirve para reproducir y comparar el esquema CAN frente a AQLM, PV-Tuning e IQ2_XXS en un modelo de 3,8 B parámetros, con perplejidades medidas en WikiText-2 y C4.
- Despliegue en CPU de bajo coste: la configuración B ocupa 0,97 GB y alcanza 28,2 t/s en prompt y 18,1 t/s en generación sobre un Xeon a 2,20 GHz con 4 vCPU, lo que permite ejecutar el modelo en máquinas sin GPU.
- Pruebas de integración de llama.cpp: el parche `can3_phi3.patch` permite validar los nuevos tipos CAN128/CAN96 y el plegado de Hadamard en la arquitectura phi3 dentro de pipelines de CI.
- Prototipado de asistentes conversacionales en entornos con memoria muy restringida, aceptando la pérdida de calidad respecto a Q4_0 (perplejidad 6,95 frente a 5,43 en la comprobación corta de llama.cpp).
- Evaluación de robustez frente a cuantización: útil para estudiar cómo degrada la perplejidad y la coherencia un esquema de 2 bits en tareas de razonamiento y código.
- Docencia y demostraciones de cuantización aditiva: los ficheros pequeños y el código de emulación permiten explicar libros de códigos, rotaciones de Hadamard y destilación post-cuantización con recursos mínimos.

## Benchmarks y rendimiento

Perplejidad en el protocolo AQLM/PV-Tuning (contexto 4096, ventanas no solapadas, WikiText-2 test y C4 validación con 256 ventanas aleatorias, semilla 0, atención sdpa, ventana deslizante 2047):

| Modelo | bits/peso (paper) | bits/peso (modelo completo) | WikiText-2 | C4 | Fuente |
|---|---|---|---|---|---|
| FP16 | 16 | 16 | 5,83 | 9,35 | medido aquí (publicado: 5,83 / 9,35) |
| PV-Tuning | ~2,03 | n/a | 6,88 | 10,08 | publicado (arXiv 2405.14852, tabla 2), no reproducido |
| CAN-128 + KD, config A | 2,031 | 2,753 | 8,10 | 12,17 | medido aquí |
| AQLM | ~2,03 | n/a | 8,85 | 12,19 | publicado (arXiv 2405.14852, tabla 2), no reproducido |
| CAN + KD, config B | 2,031 | 2,020 | 8,63 | 12,91 | medido aquí |
| CAN-128 solo PTQ, config A | 2,031 | 2,753 | 9,91 | 14,77 | medido aquí |
| CAN solo PTQ, config B | 2,031 | 2,020 | 10,80 | 16,19 | medido aquí |

Velocidad en CPU (llama.cpp con el parche, Kaggle CPU VM, Intel Xeon a 2,20 GHz, 4 vCPU, `llama-bench -ngl 0 -p 512 -n 128 -r 5 -t 4`):

| Modelo | Fichero | pp512 (t/s) | tg128 (t/s) |
|---|---|---|---|
| CAN config A | 1,32 GB | 26,9 [26,7 – 27,1] | 15,8 [13,6 – 15,8] |
| Q4_0 (`--pure`, misma base y VM) | 2,15 GB | 13,6 [13,5 – 13,6] | 7,1 [7,1 – 7,1] |
| Ratio CAN / Q4_0 | 0,61× tamano | 1,98× | 2,2× [1,9 – 2,2] |
| CAN config B | 0,97 GB | 28,2 [27,1 – 28,8] | 18,1 [18,05 – 18,13] |
| Ratio CAN-B / Q4_0 (otra VM) | 0,45× tamano | 1,75× | 2,3× |

Comprobación corta de integridad con `llama-perplexity -c 2048 --chunks 8` sobre WikiText-2 test (no es el protocolo del paper): config A 6,95 ± 0,18; Q4_0 5,43 ± 0,15; IQ2_XXS 10,55 ± 0,29; config B 7,33 ± 0,20.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la implementación actual; el parche CAN es solo CPU. Como referencia de tamaño, config A ocupa 1,32 GB en disco y config B 0,97 GB.
- GPU recomendadas: no disponibles para este esquema; la implementación documentada es exclusivamente CPU (`-ngl 0`).
- ¿Cabe en GPU de consumo? Los ficheros caben en cualquier GPU con al menos 2 GB de memoria, pero el parche no soporta aceleración por GPU, por lo que en la práctica se ejecuta en CPU.
- Opciones de despliegue: llama.cpp con el parche `can3_phi3.patch`; no se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput medidos: en un Xeon a 2,20 GHz con 4 vCPU, config A alcanza 26,9 t/s en pp512 y 15,8 t/s en tg128; config B, 28,2 t/s y 18,1 t/s respectivamente. Frente a Q4_0, CAN es entre 1,75× y 2,3× más rápido en generación y entre 1,75× y 1,98× en prompt, con ficheros de 0,45× a 0,61× el tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bits/peso | WikiText-2 (PPL) | C4 (PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| CAN-128 + KD, config A (este repo) | 3,82 B | 4096 | 2,031 (2,753 completo) | 8,10 | 12,17 | MIT | GGUF + parche llama.cpp |
| CAN + KD, config B (este repo) | 3,82 B | 4096 | 2,031 (2,020 completo) | 8,63 | 12,91 | MIT | GGUF + parche llama.cpp |
| AQLM (publicado) | 3,82 B | 4096 | ~2,03 | 8,85 | 12,19 | MIT (modelo base) | pesos AQLM |
| PV-Tuning (publicado) | 3,82 B | 4096 | ~2,03 | 6,88 | 10,08 | MIT (modelo base) | pesos PV-Tuning |
| Q4_0 (misma base, medido aquí) | 3,82 B | 4096 | 4 | 5,43 (protocolo corto) | no disponible | MIT | GGUF estándar |

## Limitaciones y advertencias

- Degradación severa de calidad: la perplejidad en WikiText-2 sube de 5,83 (FP16) a 8,10 (config A) y 8,63 (config B), y en C4 de 9,35 a 12,17 y 12,91. No es un estado del arte; queda claramente por detrás de PV-Tuning (6,88 / 10,08).
- Una única ejecución por métrica, sin semillas repetidas ni intervalos de confianza; diferencias inferiores al ~1 % de perplejidad no deben interpretarse como reales.
- Los números de AQLM y PV-Tuning están copiados de los papers y no se han reproducido; el único cruce de verificación es que el FP16 propio coincide con el publicado dentro del 0,05 %.
- Solapamiento entre datos de destilación y de evaluación: aproximadamente el 20 % de los tokens de KD provienen de los splits de entrenamiento de WikiText-2 y C4, las mismas fuentes que se usan para medir perplejidad, lo que puede favorecer los resultados.
- Implementación solo para CPU: el parche no ofrece soporte GPU, lo que limita el despliegue en producción a entornos con CPU.
- Idiomas: únicamente inglés declarado; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación y errores de razonamiento acentuados por la cuantización a 2 bits, especialmente en matemáticas y código.
- Licencia MIT aplicada a los pesos derivados; el modelo base es © Microsoft y no es una publicación oficial ni está respaldado por Microsoft.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad para estos pesos cuantizados; se heredan los del modelo base sin mitigación adicional.
- Repositorio con 493 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni comunidad documentada.
