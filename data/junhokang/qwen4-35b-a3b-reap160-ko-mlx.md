# JunhoKang/Qwen4-35B-A3B-REAP160-ko-MLX

## Resumen

Qwen4-35B-A3B-REAP160-ko-MLX es una compilación experimental en formato MLX del modelo Qwen4-35B-A3B, publicada por el desarrollador independiente JunhoKang. El modelo parte del checkpoint cuantizado oQ4e de mlx-community y aplica una cirugía profunda: eliminación de la torre de visión, poda de expertos enrutados de 256 a 160 por capa mediante la técnica REAP y recuantización mixta de los expertos conservados (mayoritariamente 3 bits). El objetivo declarado no es mejorar la calidad del modelo base, sino reducirlo lo suficiente para convivir con otros servicios en un Mac Apple Silicon de 32 GB.

La arquitectura subyacente es `qwen4_moe_text`, un transformer MoE de 40 capas con hidden de 2048, atención híbrida Gated DeltaNet más Qwen Sparse Attention (atención completa cada cuarta capa), 8 expertos activos por token, experto compartido, una capa MTP y una tabla de embeddings n-gram por capa. El contexto configurado en el modelo base alcanza 1.048.576 tokens, aunque todas las mediciones publicadas se hicieron con ventanas de 32.768 tokens o menos.

Su relevancia es doble: por un lado demuestra que es viable ejecutar un MoE de este tamaño en hardware de consumo con memoria compartida, con un pico de memoria física de 13,92 GiB y 51,07 tok/s de decodificación; por otro, el propio autor advierte que el modelo rinde peor que Gemma 4 26B en razonamiento de negocio en coreano (59,5/75 frente a 65,5/75), por lo que se publica como experimento de velocidad y memoria, no como un modelo coreano superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe_text (transformer MoE híbrido: Gated DeltaNet + Qwen Sparse Attention, MTP) |
| Parametros totales | 44.289.230.755 (~44,3 mil millones) |
| Parametros activos | 8 expertos enrutados por token más experto compartido (no se publica el recuento exacto de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens según configuración base; mediciones realizadas con ≤ 32.768 |
| Tipos de cuantizacion | MLX mixta: expertos 3 bits/grupo 64 (30 de 40 proyecciones down en 3 bits, 10 en 4 bits), embedding de entrada 8 bits/64, lm_head 6 bits/64, tabla n-gram 4 bits/grupo 32 |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache-2.0 (heredada del modelo base y de todas las etapas upstream) |
| Formato de pesos | safetensors (13 shards, formato MLX) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es el resultado de una cadena de modificaciones sobre Qwen4-35B-A3B. La arquitectura conserva las 40 capas del original, con 30 capas de Gated DeltaNet y 10 capas con Qwen Sparse Attention más indexer, atención completa cada cuarta capa, 8 expertos activos por token, experto compartido y una capa MTP con sus 256 expertos intactos. También se mantiene la tabla de embeddings n-gram por capa (PLE), que ocupa aproximadamente 11,92 GiB de los 23,47 GiB del repo y que oMLX puede dejar en SSD.

La cirugía aplicada consta de cuatro pasos documentados en el `recipe.json` del repo. Primero se elimina la torre de visión (unos 0,83 GiB en BF16). Después se aplica una selección de expertos estilo REAP: cada experto se puntúa como la suma, sobre posiciones seleccionadas, del producto entre su peso de enrutamiento renormalizado top-8 y la norma L2 de su salida, calculado sobre un conjunto de calibración coreano local no publicado; se conservan los 160 expertos con mayor puntuación de cada capa en su orden de ID original, recortando también las filas del router. La retención de masa seleccionada promedia el 97,86 % (mínimo 96,1 %) sobre los datos de calibración. En tercer lugar, los expertos conservados se recuantizan mediante un refit afín de mínimos cuadrados en CPU, pasando a 3 bits/grupo 64 las proyecciones gate/up y 30 de las 40 proyecciones down, mientras 10 proyecciones down permanecen en 4 bits (capas 23, 26, 29, 30, 33, 34, 35, 36, 37 y 38, indexadas desde cero). Finalmente se incorpora el parche de salida de Jared01, que fusiona el adaptador Multilingual-Fix-LoRA de LPFchan (v3.2, rango 37, solo `lm_head`) en una capa de salida de 6 bits.

No se usó el original en BF16 en ningún momento: se partió del checkpoint ya cuantizado a 4 bits, por lo que la información perdida en esa cuantización previa no se recupera. Tras la conversión se verificaron los 40 routers, muestras de proyecciones de expertos y el SHA-256 de cada tensor denso, PLE y MTP retenido.

## Capacidades

- Generación de texto en coreano e inglés, con foco declarado en texto de negocio y razonamiento de oficina.
- Soporte de tool calling y function calling, con muestras de este tipo incluidas en el conjunto de calibración.
- Razonamiento multi-paso y uso como agente, apoyado en la ventana de contexto larga del modelo base.
- Capacidad de escritura y redacción, evaluada junto con razonamiento en el conjunto de calibración coreano.
- Modo texto exclusivamente: la torre de visión fue eliminada, por lo que no procesa imágenes.
- Decodificación especulativa mediante la capa MTP conservada (256 expertos intactos).
- Capacidades multilingües limitadas a ko/en; el adaptador Multilingual-Fix-LoRA suprime tokens de escrituras extranjeras espurias, aunque solo se verificó en zh-TW por su autor y no se evaluó de forma aislada en coreano.

## Casos de uso

- Asistente local en Mac de 32 GB: el modelo cabe con un pico de 13,92 GiB de memoria física y sin swap del sistema en arranques en frío consecutivos, lo que permite tenerlo residente junto a otros servicios en la misma máquina.
- Automatización de oficina en coreano: redacción de correos, resúmenes de actas y borradores de documentos, aprovechando su especialización declarada en texto de negocio coreano, aunque con revisión humana por los errores repetidos detectados.
- Agentes con tool calling en local: integración en flujos que invocan funciones (consultas a bases de datos, APIs internas) sin enviar datos a la nube, gracias al soporte de function calling y a la ventana de contexto amplia.
- Prototipado rápido en Apple Silicon: validación de pipelines MLX con `trust_remote_code` y oMLX 0.8.5 antes de mover cargas a hardware mayor, con 51,07 tok/s de decodificación y 5,99 s de latencia al primer token con 8K de contexto.
- Procesamiento de documentos largos en local: con contexto de hasta 32.768 tokens medidos, útil para resumir contratos o expedientes sin salir del dispositivo.
- Evaluación comparativa de técnicas de poda: sirve como referencia reproducible de REAP y recuantización mixta para investigadores que estudien compromisos entre memoria, velocidad y calidad en MoE.
- Chat de soporte interno de bajo coste: para consultas frecuentes donde la latencia y el coste de infraestructura pesan más que la precisión fina, dado su rendimiento inferior a Gemma 4 26B en razonamiento de negocio coreano.

## Benchmarks y rendimiento

El autor solo publica una evaluación held-out propia de razonamiento de negocio en coreano (escala sobre 75) y métricas de eficiencia en un M6 Mac mini de 32 GB con oMLX 0.8.5 y MLX 0.32.5. No hay datos de MMLU, HumanEval, GSM8K ni similares.

| Metrica | Este modelo | Referencia |
|---|---|---|
| Razonamiento de negocio en coreano (held-out, /75) | 59,5 | Gemma 4 26B Q4_0 (llama.cpp): 65,5 |
| Pico de memoria física del proceso | 13,92 GiB | no disponible |
| Swap del sistema en 3 arranques en frío | +0 MiB | no disponible |
| Latencia al primer token (contexto 8K) | 5,99 s | no disponible |
| Decodificación | 51,07 tok/s | Gemma 4 26B Q4_0 (llama.cpp): inferior según el autor, sin cifra publicada |
| Mezcla de escrituras extranjeras (30 muestras) | 0/30 con prompt guard; 6/30 sin él | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 13,92 GiB de pico de proceso medidos en un Mac de 32 GB; el repo ocupa 23,47 GiB en disco, de los cuales ~11,92 GiB corresponden a la tabla n-gram que oMLX puede mantener en SSD.
- Hardware validado: Apple Silicon con 32 GB de memoria unificada (M6 Mac mini en las mediciones). No hay datos publicados para GPUs NVIDIA ni para otros tamaños de Mac.
- GPU de consumo: no aplica en el sentido habitual; el formato MLX está pensado para memoria unificada de Apple Silicon, no para tarjetas discretas.
- Despliegue: requiere un motor compatible con Qwen4; el autor usó oMLX 0.8.5 con MLX 0.32.5. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de carga: `trust_remote_code` obligatorio, ya que el repo incluye tokenizador y código de chat personalizados.
- Rendimiento: 51,07 tok/s de decodificación y 5,99 s al primer token con 8K de contexto, medidos en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad coreano (held-out /75) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-REAP160-ko-MLX | ~44,3 mil millones totales, 8 expertos activos | 1.048.576 (medido ≤ 32.768) | 59,5 | Apache-2.0 | Hugging Face, formato MLX |
| Gemma 4 26B Q4_0 (llama.cpp) | no disponible en la informacion | no disponible | 65,5 | no disponible en la informacion | llama.cpp |
| Qwen4-35B-A3B (base) | 35B clase A3B, sin poda | 1.048.576 | no disponible | Apache-2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | mismo base, cuantización oQ4e | 1.048.576 | no disponible | Apache-2.0 | Hugging Face, MLX |

La comparación directa solo existe frente a Gemma 4 26B Q4_0, donde este modelo pierde en calidad (59,5 frente a 65,5) pero gana en velocidad según el autor. Frente al Qwen4-35B-A3B original y al checkpoint oQ4e, la diferencia esperada es menor memoria y mayor velocidad a costa de calidad, sin cifras publicadas de esta última.

## Limitaciones y advertencias

- Calidad inferior al modelo base y a Gemma 4 26B en razonamiento de negocio en coreano; el propio autor no lo adoptó en su asistente de producción por errores concretos y repetidos en textos de negocio coreanos.
- La poda REAP se calibró sobre un conjunto coreano local no publicado, por lo que la retención del 97,86 % de masa no garantiza precisión en dominios distintos.
- La recuantización parte del checkpoint ya cuantizado a 4 bits; la información perdida en esa etapa no se recupera.
- Riesgo de alucinación no cuantificado: no hay evaluaciones publicadas de veracidad ni de benchmarks estándar.
- Mezcla de escrituras extranjeras: 6 de 30 muestras mostraron tokens de otros alfabetos sin el prompt guard; el adaptador multilingüe no se evaluó de forma aislada en coreano.
- Cobertura lingüística limitada a coreano e inglés; el rendimiento en castellano no está evaluado.
- Modelo solo texto: la torre de visión fue eliminada, así que no admite entradas de imagen.
- Requiere `trust_remote_code` y un motor compatible con Qwen4 (oMLX en las pruebas); la compatibilidad con otros runtimes no está documentada.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo no está afiliado a Qwen, mlx-community, Jared01 ni LPFchan.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JunhoKang/Qwen4-35B-A3B-REAP160-ko-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de partida: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Parche de la capa de salida: https://huggingface.co/Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch
- Adaptador Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
