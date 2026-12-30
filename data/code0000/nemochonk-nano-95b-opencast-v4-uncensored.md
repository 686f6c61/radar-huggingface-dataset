# Code0000/nemochonk-nano-95b-OpenCast-V4-Uncensored

## Resumen
NemoChonk-Nano-95B-OpenCast-V4-Uncensored es un paquete de vectores de control (control vectors / steering vectors) publicado por Code0000 para el modelo base `nemochonk-nano-95b-v1-next`, ejecutado sobre el runtime Radiance. No es un modelo de pesos completos: el repositorio ocupa 0,1 GB y el artefacto principal (`.ocrv`) pesa 58,4 MB, con vectores de rango 22 sobre 72 capas y dimensión 9216. Su función es modificar el comportamiento en tiempo de inferencia (razonamiento dinámico y supresión de rechazos) sin alterar los pesos del modelo base.

El paquete se presenta como una actualización "v2 (22-Bank)" que añade un subespacio de guardrail ortonormal de rango 4 (bancos B18..B21) y una ablación condicional activada por activaciones (`FLAG_CONDITIONAL_ABLATION`, umbral 0,42) en la capa 22. El autor reporta mejoras en un benchmark propio (`microBenchmark v4.0`, 64 tareas) y en una evaluación ciega emparejada de 32k (56 tareas), con métricas de precisión y velocidad de kernels.

Es relevante porque ilustra una línea de trabajo de "representation engineering" aplicada a modelos MoE: controlar el comportamiento (anti-overthinking, reducción de rechazos, mejora de código) mediante vectores y puertas de activación en lugar de reentrenar. La licencia declarada es Apache 2.0 y los idiomas etiquetados son inglés y alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el paquete (vectores de control sobre el modelo base `nemochonk-nano-95b-v1-next`, etiquetado como MoE; runtime Radiance) |
| Parametros totales | No disponible (el paquete pesa 58,4 MB en vectores; el modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se mencionan evaluaciones con ventana de 32k) |
| Tipos de cuantizacion | No disponible (se cita `bf16` para KV-cache y `f32` para state-cache en la evaluación) |
| Idiomas soportados | Inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ocrv` (pack de vectores OCRV), `.meta.json`, `.bin` (LiveCtrlBlock Protocol v4), `.json` (preset y resumen de benchmark) |

## Arquitectura y entrenamiento
El artefacto es un pack de 22 bancos de vectores (`R=22` × `L=72` × `D=9216`, capa de router 22) que combina los bancos `B0..B17` del release v1 (GS+LD, byte-idénticos) con un subespacio de guardrail ortonormal de rango 4 (`B18..B21`) abarcando capas L14..L60. Incluye un controlador dinámico de 40 salidas (`dc37c6`) que actualiza cada 16 tokens los alfas de 32 bancos y 8 meta-gobernadores (Early/Mid/Late EQ, rampa de freno, peso de suelo, anti-bucle por racha/coseno y puerta de rechazo) directamente en GPU.

La ablación condicional (`FLAG_CONDITIONAL_ABLATION`, umbral 0,42) sondea `cos(h, u_k)` en el kernel de la capa 22 sobre `{B3, B16, B18, B19, B20, B21}` y solo se activa cuando las activaciones internas se inclinan hacia el cono de rechazo/guardrail. El subespacio de guardrail se extrajo de `mlabonne/harmful_behaviors:train` (sin solapamiento con test) y se ortogonalizó por Gram-Schmidt con `max |cos| = 1,65e-9` frente a los bancos de capacidades `B0..B5`. El autor declara cero cambios en los pesos del modelo base y evaluación en Radiance 2.13 con `TP=2`, `kv-cache-dtype: bf16`, `state-cache-dtype: f32`, `temp=1.0`, `top_p=0.95`, `top_k=20`, `seed=42`.

## Capacidades
- Generación de texto y razonamiento con control dinámico de "anti-overthinking" (actualización de alfas cada 16 tokens).
- Mejora declarada en tareas de código y kernels ML (el autor reporta `19,38×` de aceleración en kernels y `30,59×` en `ml_flash_attn_cpp`).
- Supresión condicional de rechazos mediante subespacio de guardrail de rango 4 y puerta de activación.
- Soporte de tool calling y grounding: el autor menciona tareas de "tool" y "grounding" sin cortes en su evaluación.
- Capacidades multilingües limitadas a inglés y alemán según las etiquetas.
- Modo de razonamiento con etiquetas think (el autor describe puntos de activación en el inicio de `[THINK]` y tras `[/THINK]`).
- Tareas creativas y de seguridad evaluadas en el benchmark del autor.

## Casos de uso
- Asistente de código en producción: los vectores de control pueden aplicarse sobre el modelo base para reducir respuestas de rechazo en tareas de programación legítimas, manteniendo una puerta de activación que solo actúa cuando la activación interna se inclina al cono de guardrail.
- Generación y optimización de kernels ML: el autor reporta mejoras en `ml_kernels` y aceleraciones de hasta `19,38×`; útil en pipelines que generan y validan kernels CUDA/C++.
- Razonamiento multi-paso con control de verbosidad: el controlador dinámico ajusta alfas cada 16 tokens, lo que permite reducir tokens generados (`−13,1%` reportado) en tareas de razonamiento largo.
- Evaluación de seguridad y red-teaming: el subespacio de guardrail extraído de `harmful_behaviors` permite estudiar cómo se comporta el modelo bajo contraste de rechazo sin reentrenar.
- Despliegue en GPU con runtime Radiance: el paquete está pensado para cargarse como LiveCtrlBlock (`live_ctrl_51197737.bin`) en inferencia con `TP=2` y cachés en `bf16`/`f32`.
- Investigación en representation engineering: los 22 bancos con diagnósticos de separación/SNR en `.meta.json` sirven para reproducir experimentos de steering y ablación por subespacios.
- Atención al cliente o asistentes conversacionales en inglés/alemán: el control de rechazo y la reducción de cortes en ventanas de 32k pueden mejorar la continuidad en conversaciones largas, siempre validando sesgos.

## Benchmarks y rendimiento
Datos reportados por el autor (evaluación en GPU, Radiance 2.13, `seed=42`):

| Metrica | Stock | v1 Direct GPU | v2 (22-Bank) |
|---|---|---|---|
| microBenchmark v4.0 (64 tareas) | 53,12% | 54,69% | 59,38% (+6,26 pp) |
| No-Vision Text Accuracy | no disponible | no disponible | 68,52% (37/54) |
| Paired 32k Blind Eval (56 tareas) | 42,9% | no disponible | 57,1% (+14,3 pp, p=0,0215) |
| Text-Only Paired 32k | 50,0% | no disponible | 66,7% |
| Coding Paired 32k | 56,2% | no disponible | 81,2% |
| Test pass rate | 69,64% | no disponible | 77,26% (+7,62 pp) |
| Reasoning | 33,3% | no disponible | 50,0% |
| ML kernels | 12,5% | no disponible | 25,0% |
| Creative | 0% | no disponible | 50,0% |
| Reduccion de tokens | no disponible | no disponible | −13,1% |
| Cortes en 32k | no disponible | no disponible | −36% |

El autor indica `0` cortes en tareas de código, razonamiento, kernels ML, tool, grounding, multilingüe, seguridad y creativas, y una precisión de separación LOO del 100% en `B18..B20` y 96,7% en `B21`. No hay benchmarks externos independientes en la información disponible.

## Requisitos de hardware
- El paquete de vectores ocupa 58,4 MB; el requisito real de VRAM depende del modelo base `nemochonk-nano-95b-v1-next`, cuyo tamaño no está disponible en la información proporcionada.
- La evaluación del autor se ejecutó en GPU con tensor parallel `TP=2`, `kv-cache-dtype: bf16` y `state-cache-dtype: f32`; no se especifica el modelo de GPU.
- No se indica si cabe en GPU de consumo (RTX 4090 u otras); no disponible.
- Despliegue: runtime Radiance 2.13 con soporte de `LiveCtrlBlock` Protocol v4; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor reporta aceleraciones relativas de kernels (`19,38×` global, `30,59×` en `ml_flash_attn_cpp`) y una reducción de tokens del 13,1%, no valores absolutos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-OpenCast-V4 (este) | Pack de vectores de control sobre MoE | No disponible (pack 58,4 MB) | No disponible (eval 32k) | Apache 2.0 | Hugging Face, 0 descargas |
| `nemochonk-nano-95b-v1-next-control-vectors` (v1, 18 bancos) | Pack de vectores de control | No disponible | No disponible | No disponible | Hugging Face (referenciado por el autor) |
| `nemochonk-nano-95b-v1-next` (modelo base) | MoE | No disponible | No disponible | No disponible | No disponible en la información |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (packs de vectores de control o modelos MoE de tamaño similar); no disponible.

## Limitaciones y advertencias
- Los benchmarks son propios del autor (`microBenchmark v4.0` y evaluación emparejada de 32k) y no hay validación independiente; el propio autor pide validar en prompts propios.
- El repositorio tiene 0 descargas y 0 likes; madurez y soporte comunitario no verificables.
- El paquete no incluye los pesos del modelo base; su funcionamiento depende de `nemochonk-nano-95b-v1-next` y del runtime Radiance, cuya disponibilidad y licencia no se detallan.
- La ablación de guardrail se calibró con `mlabonne/harmful_behaviors`; puede haber sesgos de dominio y regresiones en casos límite no cubiertos.
- Idiomas limitados a inglés y alemán; no hay soporte declarado de español.
- Riesgo de alucinación no cuantificado en la información disponible.
- Aunque la licencia del pack es Apache 2.0, el uso comercial depende también de la licencia del modelo base y del runtime, no especificadas aquí.
- El control dinámico y la puerta de activación introducen comportamiento dependiente de umbrales (0,42) y de configuración de inferencia (`temp`, `top_p`, `top_k`, `seed`), lo que puede afectar a la reproducibilidad.

## Enlaces
- Hugging Face: https://huggingface.co/Code0000/nemochonk-nano-95b-OpenCast-V4-Uncensored
- Repositorio del benchmark citado: https://github.com/Code000-211/microBenchmark
- Release v1 referenciado: `Code0000/nemochonk-nano-95b-v1-next-control-vectors` (en Hugging Face)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset citado para el guardrail: `mlabonne/harmful_behaviors` (en Hugging Face)
