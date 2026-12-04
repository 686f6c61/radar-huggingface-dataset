# beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw es un empaquetado cuantizado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, publicado por el usuario beamster. No es un modelo nuevo, sino una versión optimizada para ejecutarse en Apple Silicon mediante el motor de inferencia nativo sushi, un fork de mlx-serve. El paquete reduce los pesos a una media de 2,72 bits por parámetro usando la técnica propietaria STQ (Sushi Trellis Quant), con el objetivo de que el modelo completo quepa de forma residente en un Mac de 256 GB de memoria unificada.

El modelo base es un transformer de mezcla de expertos (MoE) de 295.303.488.722 parámetros totales, con capacidad de entrada imagen-texto (pipeline image-text-to-text) y una ventana de contexto de hasta 1.048.576 tokens. La relevancia de este empaquetado radica en que hace viable ejecutar un modelo de casi 300.000 millones de parámetros en hardware de consumo de gama alta (Mac Studio/Mac Pro con memoria unificada), algo imposible con los pesos originales en FP8.

El paquete incluye además la torre de visión en bf16, las tablas Engram en FP8 E4M3 (leídas desde SSD, nunca cargadas en memoria de GPU) y un adaptador de razonamiento en bucle (looped reasoning) desactivado por defecto. Está pensado exclusivamente para el motor sushi en macOS 26.2 o superior, lo que limita su portabilidad a otros entornos de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con torre de visión y decodificación especulativa DSpark |
| Parámetros totales | 295.303.488.722 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantización | STQ (Sushi Trellis Quant): expertos enrutados a 3,5/3/2,5 bits (media 2,72), tronco a 5 bits, lm_head a 6 bits, embeddings 4-bit affine, tablas Engram FP8 E4M3 con escalas E8M0, torre de visión bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado STQ para el motor sushi) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados por capa, según detalla la model card del empaquetado. Incorpora una torre de visión para entrada de imágenes, tablas Engram almacenadas en FP8 E4M3 con escalas E8M0 (que se leen desde SSD y no se cargan en memoria de GPU) y un mecanismo de decodificación especulativa denominado DSpark con tres etapas. El empaquetado conserva los expertos de etapa DSpark en STQ PAIR1 a 2,5 bits y el tronco de etapa en STQ SPEC1 a 5 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que la model card del empaquetado no los detalla. Como innovación destacable, el paquete incluye un adaptador de razonamiento en bucle (looped reasoning) entrenado por Jason Titus, denominado R5-A@300, que aplica 3 pasadas recurrentes sobre las capas centrales 24-35 con las capas coda 36-39, ocupa unos 135 MiB y está desactivado por defecto. La cuantización STQ usa codewords bidimensionales PAIR1 para los expertos y un codebook SPEC1 para tronco y lm_head, con orden de tiles pair-major.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de razonamiento en bucle opcional (looped reasoning) activable con `--loop`.
- Procesamiento de imágenes (image-text-to-text) gracias a la torre de visión incluida en bf16.
- Generación de código, matemáticas y tareas de diseño, según las categorías evaluadas en la tabla de calidad (code, math, reasoning, design).
- Capacidades multilingües (categoría multilingual evaluada en el KLD), aunque los idiomas concretos no están disponibles.
- Decodificación especulativa DSpark integrada para acelerar la generación.
- Contexto largo de hasta 1.048.576 tokens.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Inferencia local de un modelo de ~295.000 millones de parámetros en un Mac de 256 GB: el empaquetado está dimensionado para residir completamente en memoria unificada, lo que permite trabajar sin conexión a servicios en la nube y con la privacidad que ello implica.
- Análisis de documentos extensos: con una ventana de 1.048.576 tokens se pueden procesar libros completos, bases de código o expedientes largos en una sola pasada sin truncar.
- Asistencia sobre imágenes: la torre de visión permite describir, analizar o extraer información de capturas, diagramas y fotografías dentro de flujos de trabajo locales.
- Prototipado de razonamiento profundo: el adaptador de bucle opcional permite comparar inferencia de una pasada frente a 2 o 3 pasadas recurrentes para tareas de matemáticas y lógica, ajustando el coste computacional.
- Investigación en cuantización: el paquete sirve como referencia para estudiar el impacto de STQ a 2,72 bits frente al hermano de 1,75 bits, con métricas KLD y top-1 publicadas por categoría.
- Generación de código en local para desarrolladores con hardware Apple: útil en entornos donde no se permite enviar código a APIs externas.
- Evaluación de decodificación especulativa: permite medir en hardware real la ganancia de DSpark y del motor sushi en distintas versiones (1.7.3 frente a 1.7.4).

## Benchmarks y rendimiento

La model card publica métricas de divergencia KL (KLD) frente al checkpoint original, medidas por sushi sin pasos con pérdida propios, sobre ocho categorías, 2 prompts de 512 tokens cada uno y puntuadas hasta el primer EOS. Menor es mejor.

| Pack | KLD | Top-1 agreement | Disco |
|---|---|---|---|
| Sushi-STQ-2.7bpw | 0,0607 | 93,72% | 400,1 GB |
| Sushi-STQ-1.75bpw rev. 2.0 | 0,1525 | 89,50% | 332,1 GB |

| Pack | Code | Math | Reasoning | Design | Wikitext | Multilingual | Story | Science |
|---|---|---|---|---|---|---|---|---|
| Sushi-STQ-2.7bpw | 0,0076 | 0,0178 | 0,0462 | 0,0686 | 0,0777 | 0,0690 | 0,1682 | 0,0278 |
| Sushi-STQ-1.75bpw 2.0 | 0,0240 | 0,0550 | 0,1149 | 0,1655 | 0,1907 | 0,1927 | 0,3984 | 0,0782 |

La lectura de 2,7bpw se obtuvo con sushi 1.7.4 en un M5 Ultra; la versión 1.7.3 arroja 0,0611 de KLD y 93,58% de top-1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete está dimensionado para un Mac con 256 GB de memoria unificada; ocupa ~373 GiB en disco (184 GiB de pesos + 189 GiB de tablas Engram).
- GPU: exclusivamente Apple Silicon (M-series); la model card menciona un M5 Ultra como plataforma de referencia. No es compatible con GPU NVIDIA ni AMD.
- Cabe en consumer GPU: no en el sentido habitual; requiere un Mac de gama alta con 256 GB de memoria unificada. No cabe en RTX 4090 ni A100 de 80 GB.
- Sistema operativo: macOS 26.2 o superior.
- Motor de despliegue: sushi v1.7.3 o superior (v1.7.4 decodifica entre un 13% y un 20% más rápido en M5 Ultra); se requiere sushi 1.9.0-dev3 o superior para el adaptador de bucle (`--loop`).
- Latencia y throughput: no disponibles de forma numérica; solo se indica la mejora relativa de velocidad entre versiones del motor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw | 295.303.488.722 | 1.048.576 | STQ 2,72 bpw media | MIT | Hugging Face, solo motor sushi |
| DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw | no disponible | 1.048.576 | STQ 1,75 bpw | MIT | Hugging Face, solo motor sushi |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (original) | 295.303.488.722 | 1.048.576 | FP8 tronco / FP4 expertos (según model card) | MIT | Hugging Face |

El pack de 1,75 bpw es la alternativa directa del mismo autor: ocupa menos disco (332,1 GB frente a 400,1 GB) pero presenta un KLD de 0,1525 frente a 0,0607, es decir, aproximadamente un 60% peor en divergencia. El checkpoint original ofrece la máxima fidelidad pero no cabe en hardware de consumo. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo del motor sushi: no funciona con vLLM, llama.cpp, Ollama ni TGI; requiere Apple Silicon y macOS 26.2 o superior.
- Requiere hardware muy específico: un Mac con 256 GB de memoria unificada, lo que excluye a la mayoría de usuarios.
- La cuantización a 2,72 bits introduce pérdida de fidelidad respecto al original (KLD 0,0607, top-1 93,72%); la categoría story es la más afectada (KLD 0,1682).
- Las tablas Engram se leen desde SSD, por lo que el rendimiento depende de la velocidad del almacenamiento y no se cargan en memoria.
- El adaptador de razonamiento en bucle está desactivado por defecto y su activación exige una versión de desarrollo del motor (1.9.0-dev3), con el riesgo de estabilidad que ello conlleva.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; al ser un derivado del modelo base, hereda los del original, no detallados aquí.
- Idiomas soportados: no disponibles; aunque se evalúa una categoría multilingüe, no se especifican los idiomas cubiertos.
- Licencia MIT: permite uso comercial, pero el autor del empaquetado no ofrece garantías sobre el comportamiento en producción.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de esa funcionalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pack hermano de 1,75 bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Motor sushi: https://github.com/beamivalice/sushi
- Guía de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve (origen de sushi): https://github.com/ddalcu/mlx-serve
- Adaptador de razonamiento en bucle: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Pull request de soporte de decoder en bucle: https://github.com/beamivalice/sushi/pull/280
