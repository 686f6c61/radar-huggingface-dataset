# blaj/MiniCPM-V-4.7-35B-A3B-DSpark-int4-ov

## Resumen

MiniCPM-V-4.7-35B-A3B-DSpark-int4-ov es una exportación a OpenVINO en cuantización INT4 del modelo borrador (draft) dSparK asociado a MiniCPM-V 4.7, un modelo multimodal desarrollado por OpenBMB. El modelo base es openbmb/MiniCPM-V-4.7-35B-A3B-DSpark, una variante de decodificación especulativa del MiniCPM-V 4.7 de 35 000 millones de parámetros totales con 3000 millones activos (arquitectura MoE). Esta exportación concreta no es un modelo autónomo de propósito general, sino un componente auxiliar pensado para emparejarse con el modelo objetivo oficial (OpenVINO/MiniCPM-V-4.7-35B-A3B-int4-ov) y acelerar la inferencia mediante decodificación especulativa.

El repositorio lo publica el usuario blaj bajo licencia Apache 2.0 y emplea la librería OpenVINO. El backbone del borrador está cuantizado en INT4 asimétrico con grupos de 128, mientras que el componente Markov companion se mantiene en FP16. Según la model card, el exportador estándar no consume la cabeza de confianza del checkpoint. El tamaño del repositorio es de 0,4 GB, coherente con un modelo borrador pequeño.

Su relevancia es práctica: la model card incluye un benchmark medido en una iGPU Intel Arc con OpenVINO GenAI nightly 2027.0.0.0.dev20261119, mostrando ganancias de throughput de hasta un 76 % (de 30,25 a 53,38 tok/s en el prompt de código primo) al usar el borrador INT8 con 5 propuestas por paso. Es, por tanto, una pieza de infraestructura para optimizar latencia, no un modelo para evaluar calidad de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base MiniCPM-V 4.7 35B-A3B); este repo es un draft de decodificacion especulativa dSparK con backbone INT4 y Markov companion FP16 |
| Parametros totales | 35B en el modelo base (35B-A3B); parametros del draft no disponibles |
| Parametros activos | 3B en el modelo base (MoE); no disponible para el draft |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrico grupo-128 (backbone del draft); FP16 (Markov companion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (libreria openvino) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V 4.7 emplea una arquitectura Mixture of Experts con 35 000 millones de parámetros totales y 3000 millones activos, orientada a tareas multimodales. La variante dSparK es un modelo borrador para decodificación especulativa: propone tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la generación sin alterar la distribución de salida (en teoría). Esta exportación concreta mantiene el backbone del borrador en INT4 asimétrico con grupos de 128 y un componente Markov companion en FP16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card indica que el exportador estándar de Optimum no consume la cabeza de confianza del checkpoint, y que los pesos de origen fueron verificados mediante SHA-256. La innovación técnica destacable es la propia decodificación especulativa con borradores cuantizados (INT4/INT8/FP16) y un número configurable de propuestas por paso (5 o 15 en los benchmarks).

## Capacidades

- Generación de tokens candidatos para decodificación especulativa: el modelo propone tokens que el modelo objetivo verifica, acelerando la inferencia del MiniCPM-V 4.7 35B-A3B.
- Soporte de modo thinking: los benchmarks se ejecutan con el modo de razonamiento activado ("thinking stays on"), y la model card distingue explícitamente resultados con thinking on y off.
- Tres variantes de cuantización del borrador: INT4, INT8 y FP16, con distinto equilibrio entre velocidad y tasa de aceptación.
- Componente Markov companion en FP16 para modelado de dependencias locales.
- No es un modelo multimodal autónomo: aunque el base sea MiniCPM-V, esta exportación es un draft de texto para text-generation.
- No se documentan capacidades de tool calling, agentes, visión o audio en esta exportación.
- Idiomas soportados: no disponible.

## Casos de uso

- Aceleración de inferencia de MiniCPM-V 4.7 en hardware Intel: emparejar este draft INT4 con el target oficial OpenVINO INT4 para reducir latencia en despliegues sobre iGPU Intel Arc o CPU con OpenVINO GenAI.
- Generación de código en local con latencia reducida: el benchmark muestra 53,38 tok/s en un prompt de función Python para comprobar primos, adecuado para asistentes de código en estaciones de trabajo sin GPU dedicada.
- Producción de JSON estructurado: el benchmark de JSON (93 tokens generados) alcanza 54,82 tok/s con INT8 y 5 propuestas, útil para pipelines que requieren salidas estructuradas rápidas.
- Investigación en decodificación especulativa: permite comparar tasas de aceptación entre cuantizaciones (INT4 63,0 %, INT8 68,8 %, FP16 68,8 % a 5 propuestas) y ajustar `num_assistant_tokens`.
- Despliegue en entornos con memoria limitada: el repo ocupa 0,4 GB, por lo que el draft se carga junto al target sin presión significativa de VRAM.
- Evaluación de trade-offs de cuantización en borradores: la model card ofrece datos medidos por celda (no promedios) para decidir entre INT4, INT8 y FP16 según el caso.
- Prototipado de asistentes conversacionales con thinking mode: el modo de razonamiento activado mantiene calidad a costa de throughput, y este draft mitiga parcialmente esa penalización.

## Benchmarks y rendimiento

Benchmark medido en Intel Arc iGPU con OpenVINO GenAI nightly 2027.0.0.0.dev20261119, target INT4 oficial, KV cache FP16 paginada, 17 bloques de atención lineal, decodificación greedy single-stream, tope de 256 tokens. Cada celda es una ejecución medida, no un promedio. TPS = tokens generados por segundo.

| Draft | Propuestas/paso | Prime: aceptados/propuestos (tasa) | Prime tok/s | JSON: aceptados/propuestos (tasa) | JSON tok/s |
|---|---:|---:|---:|---:|---:|
| None | 0 | — | 30,25 | — | 33,85 |
| INT4 | 15 | 206/655 (31,5 %) | 33,93 | 76/210 (36,2 %) | 41,51 |
| INT8 | 15 | 203/555 (36,6 %) | 39,93 | 76/210 (36,2 %) | 40,74 |
| FP16 | 15 | 204/540 (37,8 %) | 42,76 | 76/210 (36,2 %) | 41,02 |
| INT4 | 5 | 192/305 (63,0 %) | 48,66 | 67/105 (63,8 %) | 53,98 |
| INT8 | 5 | 196/285 (68,8 %) | **53,38** | 67/105 (63,8 %) | **54,82** |
| FP16 | 5 | 196/285 (68,8 %) | 51,56 | 67/105 (63,8 %) | 51,70 |

Prompt prime: `Write a Python function that checks whether a number is prime.` (256 tokens generados en todas las ejecuciones). Prompt JSON: `Return only valid JSON for three books with title and author fields.` (93 tokens generados). A 15 propuestas, las ratios de tiempo de inferencia draft/main en prime y JSON fueron INT4 6,8 %/7,4 %, INT8 5,1 %/7,8 %, FP16 8,7 %/10,4 %. INT4 a 5 propuestas: 24,1 %/13,0 %. Medidas previas: smoke test inicial INT4 15 propuestas 30,78 tok/s; baseline pareado 36,56 tok/s (206/655) en prime y 41,56 tok/s (76/210) en JSON; rerun con chat templating explícito 36,14 tok/s (206/655) a 15 propuestas. Diagnóstico (no recomendado como default): con thinking off, INT4 a 15 propuestas 72,18 tok/s (229/349, 65,6 %) y a 5 propuestas 71,17 tok/s (206/235, 87,7 %), ambos con 256 tokens generados. Recomendación del autor para thinking on: draft INT8 con `num_assistant_tokens=5`.

## Requisitos de hardware

- VRAM estimada para el draft: 0,4 GB de repositorio; el backbone INT4 y el companion FP16 ocupan una fracción pequeña frente al target de 35B.
- Hardware de referencia del benchmark: iGPU Intel Arc con OpenVINO GenAI nightly 2027.0.0.0.dev20261119.
- GPU recomendadas: hardware Intel (iGPU Arc, CPU con soporte OpenVINO); no se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, al ser un draft de 0,4 GB; el target de 35B es el que condiciona la memoria total.
- Opciones de despliegue: OpenVINO GenAI (librería openvino); emparejado con el target oficial OpenVINO/MiniCPM-V-4.7-35B-A3B-int4-ov.
- Latencia y throughput: 53,38 tok/s (prime, INT8, 5 propuestas) y 54,82 tok/s (JSON, INT8, 5 propuestas) en la iGPU de referencia; baseline sin draft 30,25 y 33,85 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blaj/MiniCPM-V-4.7-35B-A3B-DSpark-int4-ov (este) | draft sobre base 35B-A3B | no disponible | 53,38 tok/s prime, 54,82 tok/s JSON (iGPU Arc) | Apache 2.0 | Hugging Face |
| blaj/MiniCPM-V-4.7-35B-A3B-DSpark-int8-ov | draft sobre base 35B-A3B | no disponible | 53,38 tok/s prime, 54,82 tok/s JSON (recomendado por el autor) | Apache 2.0 | Hugging Face |
| blaj/MiniCPM-V-4.7-35B-A3B-DSpark-fp16-ov | draft sobre base 35B-A3B | no disponible | 51,56 tok/s prime, 51,70 tok/s JSON | Apache 2.0 | Hugging Face |
| OpenVINO/MiniCPM-V-4.7-35B-A3B-int4-ov (target) | 35B totales / 3B activos | no disponible | baseline 30,25 tok/s prime, 33,85 tok/s JSON sin draft | Apache 2.0 (base) | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere emparejarse con el target oficial; usarlo solo no produce generación de calidad.
- El benchmark es un smoke test de throughput de texto, no una medida de calidad, paridad greedy ni inferencia de imagen.
- El exportador estándar no consume la cabeza de confianza del checkpoint, lo que puede afectar al comportamiento del draft.
- Desactivar el thinking cambia la respuesta y no constituye una comparación de velocidad equivalente, según el propio autor.
- A 15 propuestas la tasa de aceptación cae al 31,5-37,8 %, con ratios de tiempo draft/main de hasta 10,4 %; no siempre compensa.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en esta exportación; el draft no genera texto final por sí mismo.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del target.
- Repositorio con 46 descargas y 0 likes en el momento de la consulta: baja validación comunitaria; tratar como experimental.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/blaj/MiniCPM-V-4.7-35B-A3B-DSpark-int4-ov
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark
- Revisión concreta del base citada: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark/tree/55249d3e69315892ca07bc956228b404f2526f9a
- Target oficial OpenVINO INT4: https://huggingface.co/OpenVINO/MiniCPM-V-4.7-35B-A3B-int4-ov
- Revisión concreta del target: https://huggingface.co/OpenVINO/MiniCPM-V-4.7-35B-A3B-int4-ov/tree/8b28ee2fe3a13fe38826d615579141af1c6d406a
- Variante INT8 del draft: https://huggingface.co/blaj/MiniCPM-V-4.7-35B-A3B-DSpark-int8-ov
- Variante FP16 del draft: https://huggingface.co/blaj/MiniCPM-V-4.7-35B-A3B-DSpark-fp16-ov
