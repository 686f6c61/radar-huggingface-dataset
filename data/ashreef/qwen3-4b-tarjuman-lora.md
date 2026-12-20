# Ashreef/qwen3-4b-tarjuman-lora

## Resumen

`Ashreef/qwen3-4b-tarjuman-lora` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` para traducción automática de inglés y francés a árabe estándar moderno (MSA). Lo desarrolla el autor Ashreef en el marco de Tarjuman, una plataforma colaborativa de traducción asistida por ordenador creada como proyecto del curso de PLN de la ENSIA. Un único adaptador cubre ambas direcciones de entrada (EN→AR y FR→AR).

El adaptador no modifica la arquitectura del modelo base: se aplica sobre un transformer causal de 4.000 millones de parámetros aproximados con ventana de contexto de la familia Qwen3, y se distribuye como fichero de pesos PEFT de 0,1 GB, lo que permite cargarlo y fusionarlo con el modelo base en una GPU de consumo. Su relevancia radica en que demuestra que un ajuste fino ligero (r=16, una época, 3.750 pasos, 2 h 22 min en una MIG de H100) mejora de forma sustancial la traducción al árabe de texto técnico respecto al modelo base, con ganancias de hasta 12 puntos de chrF++ en títulos de tesis (46,56 → 56,63) y casi 12 puntos en documentos de la ONU.

La ficha se centra en el adaptador como artefacto desplegable: el uso práctico exige descargar el modelo base Qwen3-4B-Instruct-2507 (licencia Apache 2.0) y fusionar el LoRA, con el modo de razonamiento del modelo base desactivado y un prompt de traducción fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA PEFT; r=16, α=32, dropout 0,05 sobre proyecciones q/k/v/o y gate/up/down |
| Parametros totales | No disponible para el adaptador (el repo ocupa 0,1 GB); el modelo base Qwen3-4B-Instruct-2507 es de 4B aproximados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantización estándar (bf16 en el ejemplo de uso) |
| Idiomas soportados | en, fr, ar (traducción EN→AR y FR→AR) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer causal de la familia Qwen3. El ajuste es un LoRA con rango 16, alfa 32 y dropout 0,05 aplicado a las proyecciones de atención (q, k, v, o) y a las proyecciones del bloque feed-forward (gate, up, down). La optimización usa learning rate 2e-4, warm-up de 100 pasos, weight decay 0,01, batch efectivo de 32, precisión bf16 y una sola época (3.750 pasos). El checkpoint final corresponde al paso 3.500, con pérdida de validación que baja de 1,134 a 1,035. El entrenamiento se realizó en una MIG de H100 (unos 46 GB) en 2 h 22 min.

Los datos provienen de una muestra con semilla de 60.000 pares EN–AR y 60.000 pares FR–AR del split de entrenamiento del dataset Tarjuman v2.0, que mezcla títulos de tesis académicas, documentos de la ONU, comentarios de noticias y subtítulos. Los conjuntos de test se excluyeron del entrenamiento con comprobaciones de fuga exacta y de n-gramas de orden 8. Cada par se formatea como un único turno de chat y la pérdida se calcula solo sobre los tokens de la respuesta. El prompt de entrenamiento es fijo: «Translate the following {English|French} text into Modern Standard Arabic. Output only the translation.» seguido del texto fuente. El autor indica que el modo de razonamiento de Qwen3 debe ir desactivado (`enable_thinking=False`).

## Capacidades

- Traducción EN→AR y FR→AR de texto técnico y general hacia árabe estándar moderno (MSA).
- Un único adaptador sirve para ambas direcciones de entrada (inglés y francés), sin necesidad de dos cabezas separadas.
- Traducción de una frase por llamada: el modelo está entrenado casi exclusivamente con pares de una sola frase.
- Salida restringida a la traducción («Output only the translation»), sin explicaciones ni texto adicional.
- Decodificación greedy recomendada por el autor, con `no_repeat_ngram_size=4` y sin penalización de repetición.
- Hereda del modelo base las capacidades generales de Qwen3-4B-Instruct-2507 (generación, instrucciones, etiquetas think), pero el adaptador está especializado en traducción y no se ha evaluado en otras tareas.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción de títulos y resúmenes de tesis académicas del inglés o francés al árabe: el adaptador obtiene 56,63 de chrF++ en títulos de tesis (frente a 46,56 del base), por lo que es adecuado para normalizar metadatos de repositorios académicos en árabe.
- Traducción de documentación técnica y artículos de investigación: el prompt está orientado a texto técnico y el modelo produce términos aproximados, útil como primera pasada que luego revisa un traductor humano con glosario.
- Localización de documentación de la ONU o de organismos internacionales: el adaptador sube de 43,78 a 55,46 en el conjunto UN EN→AR, lo que lo hace viable para borradores de documentos institucionales.
- Traducción de subtítulos y comentarios de noticias: el dataset de entrenamiento incluye subtítulos y news commentary, así que el adaptador es razonable para flujos de subtitulado con revisión posterior.
- Integración en una plataforma CAT (traducción asistida por ordenador) como la del propio proyecto Tarjuman: el adaptador se fusiona con el base y se invoca frase a frase desde la interfaz, con memoria de traducción y glosario.
- Generación de borradores para revisión humana en contextos médicos o científicos: aunque el autor advierte que modelos encoder-decoder ajustados (NLLB-200-1.3B) puntúan mejor en texto médico (56,54 en FLORES EN→AR), el adaptador sirve como borrador rápido en GPU de consumo.
- Evaluación comparativa de adaptadores LoRA para traducción: el repo y el dataset asociado permiten reproducir el experimento y comparar con el modelo base en los mismos conjuntos (DEAST, UN, FLORES-200, TICO-19, ASCAT, Tarjama-25).

## Benchmarks y rendimiento

Métricas chrF++ sobre los conjuntos de test completos tras normalización del árabe, decodificación greedy con `no_repeat_ngram_size=4` y sin penalización de repetición. El modelo base se evaluó con prompt few-shot.

| Conjunto de test | Base | Adaptador |
|---|---|---|
| DEAST thesis titles (EN) | 46,56 | 56,63 |
| UN (EN / FR) | 43,78 / 39,44 | 55,46 / 48,56 |
| FLORES-200 (EN / FR) | 44,01 / 39,97 | 46,84 / 41,11 |
| TICO-19 (EN / FR) | 44,42 / 42,02 | 45,80 / 42,86 |
| ASCAT abstracts, frase a frase (EN) | 46,50 | 50,61 |
| Tarjama-25, frase a frase (EN) | 49,18 | 49,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB, pero hay que cargar el modelo base Qwen3-4B-Instruct-2507 en bf16 (unos 8 GB de pesos) más overhead de activaciones y KV cache; en la práctica, entre 9 y 12 GB de VRAM para secuencias cortas.
- GPU recomendadas: H100, A100 40/80 GB para entrenamiento o lotes grandes; en inferencia basta una RTX 4090 (24 GB) o similar.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más en bf16; con cuantización del modelo base (no documentada para el adaptador) podría bajar a 8 GB o menos.
- Opciones de despliegue: el ejemplo oficial usa `peft` + `transformers` con `merge_and_unload()`; al fusionar el adaptador se obtiene un modelo estándar que puede servirse con vLLM, TGI o llama.cpp si se convierte a GGUF (no se documenta la conversión).
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento (3.750 pasos, batch efectivo 32) tardó 2 h 22 min en una MIG de H100 de unos 46 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ashreef/qwen3-4b-tarjuman-lora` | 4B (base) + LoRA r=16 | No disponible | FLORES EN→AR 46,84 chrF++; UN EN→AR 55,46 | Apache 2.0 | Hugging Face (33 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | FLORES EN→AR 44,01 chrF++; UN EN→AR 43,78 | Apache 2.0 | Hugging Face |
| NLLB-200-1.3B ajustado (mismo proyecto) | 1,3B | No disponible | FLORES EN→AR 56,54 chrF++ | No disponible en la información | Referenciado en la model card |
| Modelos encoder-decoder del mismo proyecto | No disponible | No disponible | Superiores en texto general y médico según el autor | No disponible | Referenciado en la model card |

El adaptador supera al modelo base en todos los conjuntos evaluados, pero queda por debajo de NLLB-200-1.3B ajustado en FLORES EN→AR (46,84 frente a 56,54), según los propios datos del autor.

## Limitaciones y advertencias

- El modelo traduce una frase por llamada: con entrada de varias frases tiende a detenerse tras la primera o la segunda.
- Errores de concordancia de género en árabe y términos técnicos aproximados; el autor recomienda revisar la salida contra un glosario.
- En texto general y médico, modelos encoder-decoder ajustados del mismo proyecto puntúan mejor (NLLB-200-1.3B ajustado: 56,54 en FLORES EN→AR).
- El adaptador está especializado en traducción; no se ha evaluado en otras tareas del modelo base y no se documenta soporte de tool calling ni agentes.
- Requiere el modelo base Qwen3-4B-Instruct-2507 y el modo de razonamiento desactivado (`enable_thinking=False`); usar el modo think puede degradar la salida.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset Tarjuman.
- Riesgo de alucinación en términos técnicos poco frecuentes; no se han publicado evaluaciones de sesgo ni de robustez fuera de los conjuntos citados.
- El repositorio tiene muy poca tracción (33 descargas, 0 likes) y fue creado en diciembre de 2026; no hay garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashreef/qwen3-4b-tarjuman-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Ashreef/tarjuman-data
- Repositorio del proyecto (código, paper y evaluación): https://github.com/Ashreeef/collaborative-translation-platform
