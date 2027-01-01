# Alniyat5f/WuQi-V4-Onyx-35B-A3B

## Resumen

WuQi-V4-Onyx-35B-A3B es un modelo de tipo imagen-texto-a-texto obtenido por ajuste fino (finetune) de Qwen/Qwen4-35B-A3B, publicado por el usuario Alniyat5f dentro del proyecto WuQi y orientado a tareas agénticas de cadena larga. El autor lo describe como un modelo agéntico de razonamiento eficiente, con soporte declarado en transformers, vLLM y SGLang, y licencia Apache 2.0.

Su propuesta principal es reducir el coste en tokens de los flujos agénticos manteniendo la precisión: según la model card, en el conjunto corto DSH-A-Bench-Basic (24 preguntas × 3 pasadas = 72 rondas) alcanza el 100,0 % de puntuación esperada con 145 905 tokens totales de salida, frente a los 417 648 de Qwen4 Base, los 242 694 de DeepSeek V4.1-1214 y los 474 190 de Kimi K3.2. En el conjunto largo DSH-A-Bench-Extend (15 preguntas × 3 pasadas = 45 rondas) marca un 98,2 % con 736 481 tokens totales, mientras Qwen4 Base cae al 65,6 %.

El identificador indica una configuración MoE de 35 000 millones de parámetros totales con 3 000 millones activos, pero la model card no detalla arquitectura interna, longitud de contexto ni datos de entrenamiento. Tampoco se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) ni datos de cuantización o formatos de pesos, y el repositorio ocupa 91,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE inferida del nombre (35B totales / 3B activos); detalles internos no disponibles |
| Parametros totales | 35B (según denominación del modelo; no confirmado en la model card) |
| Parametros activos | 3B (según denominación del modelo; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 91,6 GB, librería transformers) |

## Arquitectura y entrenamiento

La información disponible solo indica que se trata de un ajuste fino de Qwen/Qwen4-35B-A3B (`base_model_relation: finetune`), con pipeline `image-text-to-text` y etiquetas de modelo agéntico ("Agentic"). La nomenclatura 35B-A3B sugiere una arquitectura de mezcla de expertos con 35 000 millones de parámetros totales y 3 000 millones activos por token, aunque la model card no aporta detalles sobre número de expertos, atención, capas ni mecanismos de enrutamiento.

No se documentan el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF, DPO o aprendizaje por refuerzo con recompensas de verificación. La model card menciona un modo de razonamiento (etiquetas think) cuyos tokens se contabilizan por separado en las métricas de coste, lo que indica que el ajuste fino incide en la longitud y estructura del razonamiento interno. Se declara compatibilidad con transformers, vLLM y SGLang.

## Capacidades

- Generación de texto multimodal imagen-texto-a-texto (pipeline declarado `image-text-to-text`).
- Modo de razonamiento explícito con etiquetas think, medido en la model card como tokens de "pensamiento".
- Comportamiento agéntico de múltiples pasos: la evaluación DSH-A-Bench-Basic y DSH-A-Bench-Extend está orientada a tareas agénticas en cadena corta y cadena larga.
- Estabilidad en cadenas largas: 98,2 % de puntuación esperada en el conjunto largo frente a un 65,6 % del modelo base, con una degradación de solo 1,8 puntos porcentuales respecto al conjunto corto.
- Eficiencia en tokens: reducción de más del 65 % del total de tokens de salida frente al modelo base en el conjunto corto.
- Soporte lingüístico declarado exclusivamente en chino.
- No se documentan capacidades de tool calling, function calling ni soporte para audio.

## Casos de uso

- Agentes autónomos de cadena larga en producción: el modelo está ajustado específicamente para mantener la precisión en tareas de muchas etapas (98,2 % esperado en DSH-A-Bench-Extend frente al 65,6 % del base), lo que reduce los fallos por deriva en flujos de decenas de pasos.
- Automatización de procesos con presupuesto de tokens ajustado: al consumir menos tokens de razonamiento y salida que el modelo base y que alternativas como DeepSeek V4.1-1214 o Kimi K3.2, el coste por tarea agéntica baja de forma directa en despliegues con API de pago por token.
- Atención al cliente en chino: el idioma soportado es el chino, por lo que encaja en despliegues conversacionales de atención al público en ese idioma; el multi-turno prolongado se beneficia de la estabilidad en cadenas largas, aunque la longitud de contexto no está documentada.
- Automatización de tareas con entrada de imagen: el pipeline es imagen-texto-a-texto, de modo que puede usarse para flujos que combinan capturas de pantalla o documentos escaneados con decisiones posteriores (validación de formularios, extracción de información de interfaz).
- Planificación de tareas en sistemas de integración continua: si se integra en un orquestador que consuma una API compatible con vLLM o SGLang, puede generar planes de varios pasos con un coste en tokens contenido, adecuado para pipelines donde cada ejecución tiene un coste fijo.
- Evaluación comparativa de agentes: el conjunto DSH-A-Bench con su desglose de tokens de pensamiento y salida permite usar el modelo como referencia para medir la eficiencia de otros modelos en tareas de cadena larga.

## Benchmarks y rendimiento

La model card solo publica los conjuntos DSH-A-Bench, propiedad del proyecto. No hay MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Todos los datos se expresan como puntuación esperada (los turnos con tiempo agotado puntúan cero) y agregando 72 rondas en Basic y 45 en Extend.

| Modelo | DSH-A-Bench-Basic (esperado) | DSH-A-Bench-Extend (esperado) | Mejor de 3 en Extend | Tokens totales Basic | Tokens totales Extend |
|---|---|---|---|---|---|
| Qwen4 Base | 100,0 % (7200/7200) | 65,6 % (2950/4500) | 73,3 % | 417 648 | 1 134 377 |
| WuQi-V4-Onyx | 100,0 % (7200/7200) | 98,2 % (4420/4500) | 100,0 % | 145 905 | 736 481 |
| DeepSeek V4.1-1214 | 100,0 % (7200/7200) | 100,0 % (4500/4500) | 100,0 % | 242 694 | 1 777 019 |
| Kimi K3.2 | 100,0 % (7200/7200) | 100,0 % (4500/4500) | 100,0 % | 474 190 | 3 308 839 |

Desglose de tokens en Basic (72 rondas): WuQi-V4-Onyx 60 473 de pensamiento y 85 432 de salida, frente a 270 060 y 147 588 de Qwen4 Base, 102 213 y 140 481 de DeepSeek V4.1-1214 y 254 155 y 220 035 de Kimi K3.2. En Extend (45 rondas), WuQi-V4-Onyx registra 387 301 de pensamiento y 349 180 de salida, por debajo de Qwen4 Base en pensamiento (839 371) y salida (295 006), de DeepSeek (1 112 727 y 664 292) y de Kimi K3.2 (1 836 740 y 1 472 099). La model card afirma una eficiencia de tokens por grupo un 186,2 % superior a Qwen4 Base en Basic y un 130,8 % superior en Extend.

## Requisitos de hardware

- Tamaño del repositorio: 91,6 GB, lo que corresponde a pesos en precisión alta de un modelo de 35 000 millones de parámetros; la memoria de inferencia depende de la cuantización elegida.
- En fp16/bf16 se necesitan aproximadamente 70 GB solo para pesos, más caché KV; se requiere una GPU de 80 GB (A100, H100) o configuración multi-GPU.
- En cuantización a 8 bits, el espacio de pesos baja a unos 35 GB, viable en una única GPU de 48 GB o en dos de 24 GB; en 4 bits, a unos 18-20 GB, lo que permite ejecución en RTX 4090 (24 GB) o RTX 3090.
- Con 3 000 millones de parámetros activos, el coste de cómputo por token es comparable al de un modelo denso de ese tamaño, lo que favorece el rendimiento aunque los pesos no quepan en una tarjeta.
- Opciones de despliegue declaradas: transformers, vLLM y SGLang.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | DSH-A-Bench-Basic | DSH-A-Bench-Extend | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WuQi-V4-Onyx-35B-A3B | 35B A3B (según nombre) | No disponible | 100,0 % | 98,2 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B A3B (según nombre) | No disponible | 100,0 % | 65,6 % | No disponible | Hugging Face |
| DeepSeek V4.1-1214 | No disponible | No disponible | 100,0 % | 100,0 % | No disponible | Referenciado en la model card |
| Kimi K3.2 | No disponible | No disponible | 100,0 % | 100,0 % | No disponible | Referenciado en la model card |

Frente a los dos modelos de mayor tamaño de la comparación, WuQi-V4-Onyx pierde 1,8 puntos porcentuales en el conjunto largo, pero consume menos tokens totales que ambos en Extend y menos de la mitad que Qwen4 Base en Basic.

## Limitaciones y advertencias

- El modelo solo declara soporte para chino; no se documenta comportamiento en castellano u otros idiomas.
- Los únicos benchmarks publicados son DSH-A-Bench, un conjunto propio del proyecto, sin resultados en MMLU, HumanEval, GSM8K ni evaluaciones independientes.
- El repositorio tiene 0 descargas y 0 "likes" y fue actualizado el mismo día de la consulta; no hay evidencia de uso externo ni revisión por terceros.
- No se documentan la longitud de contexto máxima, la cuantización, el formato de pesos ni el detalle del entrenamiento, lo que dificulta planificar el despliegue.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de Qwen4-35B-A3B; conviene verificar la licencia del modelo base antes de uso comercial.
- Los porcentajes de eficiencia de tokens que cita la model card no van acompañados de la metodología de cálculo, por lo que deben tomarse como afirmaciones del autor.
- La model card emplea etiquetas think para el modo de razonamiento; cualquier integración debe contar con esos tokens en el presupuesto de salida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Alniyat5f/WuQi-V4-Onyx-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código ni demos.
