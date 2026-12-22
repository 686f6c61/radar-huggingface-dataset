# ChukarAI/SDT

## Resumen

SDT (Surgical Dual-Ternary) es un método de cuantización post-entrenamiento (PTQ) para modelos de lenguaje pequeños, desarrollado por ChukarAI y publicado bajo licencia Apache 2.0. La técnica mantiene la mayor parte de los pesos en un plano ternario de 1,58 bits y añade un segundo plano ternario de forma selectiva ("quirúrgica") en las capas o canales donde la sensibilidad del modelo lo exige. La inferencia resultante es libre de multiplicaciones: se sustituyen por sumas y restas, lo que reduce el coste computacional en hardware de bajos recursos.

El repositorio no contiene todavía un modelo utilizable: según la propia model card, no se ha alcanzado el umbral de calidad (KLD inferior a 0,3) en Qwen3-1.7B, ni con entrenamiento QAT ligero. En Qwen3-4B sí se cruzó ese umbral en un punto de anclaje (KLD 0,25406, 3,713 bpw), pero faltan mediciones de perplejidad, benchmarks y confirmación de exportación. El proyecto se encuentra en fase de investigación activa, con el borrador del paper y el código disponibles en GitHub.

La relevancia actual radica en el interés por desplegar modelos de lenguaje en dispositivos con recursos muy limitados (on-device) mediante cuantización agresiva por debajo de 4 bits, un régimen donde los métodos ternarios clásicos suelen degradar gravemente la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (método de cuantización aplicado sobre Qwen3-1.7B y Qwen3-4B) |
| Parametros totales | No disponible (modelos base: 1,7B y 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria dual (1,58 bits por plano), con vocabulario en 4, 6 o fp16 bits; puntos entre 3,56 y 5,38 bpw |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no se ha publicado ningún checkpoint) |

## Arquitectura y entrenamiento

SDT no define una arquitectura de red neuronal propia, sino un esquema de cuantización post-entrenamiento aplicado sobre modelos de la familia Qwen3. Cada peso se representa mediante uno o dos planos ternarios (valores -1, 0, +1), de modo que la mayor parte de los pesos ocupa un único plano de 1,58 bits y un subconjunto seleccionado por sensibilidad recibe un segundo plano. La inferencia evita multiplicaciones y se apoya en sumas y restas, lo que facilita su ejecución en hardware sin unidades de multiplicación eficientes.

El proceso de recuperación de calidad combina varias técnicas evaluadas por el autor: entrenamiento ligero de escalas y normas (QAT on-policy), selección de checkpoints con datos held-out, y una lista de métodos descartados con resultados numéricos (corrección de sesgo, modulación CAT-Q, rotación, Dynamic KL, STE en Stage B, calibración AYOT, Hessian de deriva, GPTAQ one-shot, Qronos one-shot y colocación de escalas RoleQ). El corpus de calibración está fijado. No se especifican el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3 (no verificados tras la cuantización, al no haber checkpoint publicado).
- Inferencia libre de multiplicaciones mediante planos ternarios, orientada a ejecución en dispositivo.
- Soporte de tool calling y agentes: no disponible (no confirmado para esta cuantización).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- No se ha publicado ningún modelo funcional; las capacidades efectivas no pueden evaluarse.

## Casos de uso

- Despliegue en dispositivos de borde (edge): el formato ternario de 1,58 bits por plano permitiría ejecutar modelos de 1,7B y 4B en dispositivos con poca memoria y sin aceleradores de multiplicación, una vez validada la calidad.
- Investigación en cuantización extrema: el repositorio sirve como referencia metodológica para estudiar PTQ por debajo de 4 bits, con resultados numéricos de KLD y bpw para cada configuración.
- Prototipado de inferencia sin multiplicaciones: útil para diseñar kernels y aceleradores que sustituyan multiplicaciones por sumas y restas.
- Evaluación comparativa de técnicas de recuperación: la lista de métodos cerrados con números permite a otros investigadores evitar caminos ya descartados.
- Base para QAT medio en modelos pequeños: los resultados de QAT ligero en Qwen3-1.7B (KLD 0,38144) sirven de punto de partida para experimentos de entrenamiento de recuperación.
- Integración futura en pipelines on-device: cuando se publique un checkpoint validado, podría integrarse en aplicaciones de asistencia local con requisitos de memoria muy bajos, siempre que se confirmen perplejidad y benchmarks.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de cuantización (KLD y bits por peso), no benchmarks de tareas:

| Punto | KLD | Total bpw |
|---|---:|---:|
| 75% segundo plano, vocabulario fp16 | 0,69633 | 5,3779 |
| 100% segundo plano, vocabulario 4 bits | 0,43345 | 3,5627 |
| 100% segundo plano, vocabulario 6 bits | 0,40526 | 3,947 |
| Mejor punto honesto 1.7B (held-out) | 0,38282 | 3,947 |
| QAT ligero de escalas y normas, 1.7B | 0,38144 | 3,9619 |
| Anclaje Qwen3-4B, vocabulario 6 bits, sin entrenamiento | 0,25406 | 3,713 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, perplejidad) en la información disponible. El umbral de KLD inferior a 0,3 no se alcanzó en Qwen3-1.7B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; a partir de los bpw publicados, un modelo de 1,7B a ~3,95 bpw ocuparía aproximadamente 0,85 GB de pesos, y uno de 4B a ~3,71 bpw unos 1,85 GB (estimación propia, sin incluir overhead de activaciones ni KV cache).
- GPU recomendadas: no disponibles; el objetivo declarado es ejecución on-device, por lo que se orienta a hardware de bajo consumo más que a GPU de datacenter.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas con 4-8 GB de VRAM, pero no confirmado por el autor.
- Opciones de despliegue: no disponibles; no hay checkpoint exportado ni soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / método | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDT (ChukarAI) | Base 1,7B / 4B | No disponible | KLD 0,381 (1.7B) / 0,254 (4B); sin benchmarks | Apache 2.0 | Solo paper y código; sin checkpoint |
| BitNet b1.58 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Qwen3-1.7B (base fp16) | 1,7B | No disponible | No disponible en esta ficha | Apache 2.0 | Disponible en Hugging Face |
| Qwen3-4B (base fp16) | 4B | No disponible | No disponible en esta ficha | Apache 2.0 | Disponible en Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con métodos ternarios alternativos.

## Limitaciones y advertencias

- No hay ningún modelo utilizable publicado: el repositorio no contiene checkpoint y el umbral de calidad no se alcanzó en 1.7B.
- El resultado de Qwen3-4B (KLD 0,25406) carece de perplejidad, benchmarks y confirmación de exportación.
- La cuantización ternaria agresiva (por debajo de 4 bpw) conlleva riesgo elevado de degradación de calidad y de alucinación; no se han medido tasas de alucinación.
- Idioma limitado al inglés según la model card.
- No se especifican sesgos conocidos ni evaluación de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero al no existir pesos publicados no hay modelo que usar.
- Proyecto en fase temprana de investigación (iniciado el 2026-12-07), con posibles cambios metodológicos y sin garantías de estabilidad.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChukarAI/SDT
- Código y resultados completos: https://github.com/ChukarAI/SDT
- Borrador del paper: `sdt-paper-draft.md` en el repositorio de Hugging Face
