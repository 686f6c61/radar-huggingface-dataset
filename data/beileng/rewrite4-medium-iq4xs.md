# beileng/rewrite4-medium-iq4xs

## Resumen

rewrite4-medium es un modelo de 27 320 697 856 parámetros (aproximadamente 27,3 B) especializado en la reescritura de novelas web chinas para eliminar el llamado "sabor a IA" (去 AI 味). Lo desarrolla el usuario beileng y se construye mediante ajuste fino sobre Qwen/Qwen3.8-27B, un modelo denso de la familia Qwen. No es un modelo de creación ni de continuación de texto: su tarea es recibir un fragmento de prosa generada por otro modelo (con marcas de probabilidad de "prosa de IA" por frase) y devolver una reescritura natural, con una cadena de pensamiento previa que diagnostica los problemas del texto original.

La versión publicada en este repositorio es una cuantización GGUF de tipo IQ4_XS, de 14,4 GB (13,4 GiB), pensada para despliegue local en GPUs de consumo con 16 GB de VRAM. El autor recomienda esta cuantización como opción principal para la mayoría de usuarios locales, y la FP8 (W8A8) para entornos con 32-48 GB de VRAM. La familia incluye además BF16, NVFP4, Q8_0, Q4_K_M y Q3_K_M.

Es relevante ahora porque representa un caso de uso muy concreto y poco habitual: la reescritura estilística de ficción en chino con preservación de formato de front-end (etiquetas HTML, barras de estado), soporte de contenido NSFW y decodificación especulativa MTP reentrenada. No obstante, el propio autor advierte en la model card de que esta versión muestra signos de sobreajuste y produce errores gramaticales en algunos escenarios, por lo que desaconseja su uso en producción hasta que publique una versión corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B), con cabeza MTP de decodificacion especulativa |
| Parametros totales | 27 320 697 856 (~27,3 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16 384 tokens recomendados en el ejemplo de llama-server; el autor indica max_tokens de 10 240 para la salida y entrenamiento con textos de 1259-2997 caracteres. No se declara contexto maximo nativo |
| Tipos de cuantizacion | GGUF IQ4_XS (este repo); familia: BF16, FP8 (W8A8), NVFP4, GGUF Q8_0, Q4_K_M, Q3_K_M |
| Idiomas soportados | Chino (zh); el autor menciona capacidad de "mantenimiento de idioma" y dialectos, pero no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); otros formatos en repos separados (safetensors para BF16/FP8) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27,3 B de parámetros. Sobre esa base, el autor aplica un ajuste fino con LoRA estratificado, con rangos efectivos ajustados por módulo, sobre el dataset v15 (publicado como beileng/rewrite-v15). Además incorpora una cabeza MTP (multi-token prediction) de decodificación especulativa reentrenada mediante destilación KL on-policy. La model card menciona también la etiqueta "jev", que corresponde al sistema de puntuación de "prosa de IA" (jevnovel3 0.8B) que se usa para marcar el texto de entrada.

El flujo de entrenamiento e inferencia está diseñado para un formato muy específico: el texto de entrada lleva, al final de cada frase, una puntuación de probabilidad de prosa de IA entre corchetes (por ejemplo 【0.xxx】, o 【NA】 si no hay puntuador), seguida del archivo INSTRUCTION.txt propio del modelo. La salida es una cadena de pensamiento de reescritura (etiquetas think) seguida del texto reescrito. El autor advierte que usar instrucciones de la versión anterior (rewrite3) u omitirlas degrada notablemente el resultado. La cuantización IQ4_XS emplea una imatrix v2 calibrada con cuatro dominios del dataset v15.

## Capacidades

- Reescritura estilística de prosa en chino: transforma texto generado por IA en una versión con menos fórmulas repetitivas, menos calcos del inglés y mejor ritmo narrativo.
- Cadena de pensamiento de diagnóstico: emite un razonamiento previo (etiquetas think) que identifica frases hechas, calcos, descomposición excesiva de acciones y problemas de ritmo.
- Preservación de personajes y premisa: mantiene la dirección argumental y los rasgos de los personajes del texto original.
- Preservación de formato de front-end: conserva etiquetas HTML y barras de estado sin pérdida.
- Capacidad NSFW: el autor destaca un refuerzo específico de expresión para contenido adulto.
- Mantenimiento de idioma y dialectos: conserva el registro lingüístico del original, incluidos dialectos.
- Decodificación especulativa MTP: cabeza de predicción multi-token integrada para acelerar la generación.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas.

## Casos de uso

- Reescritura de capítulos de novela web: se introduce el capítulo generado por otro modelo, marcado frase a frase con el puntuador jevnovel3, y el modelo devuelve una versión con menos fórmulas de IA, manteniendo la trama. Es el caso de uso central y para el que fue entrenado.
- Edición asistida de ficción en chino: un editor humano puede usar la cadena de pensamiento del modelo como informe de diagnóstico de estilo antes de revisar el texto reescrito.
- Limpieza de corpus sintético: para creadores que generan grandes volúmenes de ficción con modelos grandes y necesitan un paso de "humanización" antes de publicar, el modelo actúa como filtro estilístico por lotes.
- Preservación de formato en pipelines de publicación: al conservar etiquetas HTML y barras de estado, encaja en flujos que ya renderizan capítulos con marcado de front-end sin romper la maquetación.
- Procesamiento local con privacidad: al caber en 16 GB de VRAM en IQ4_XS, permite reescribir contenido sensible (incluido NSFW) sin enviar texto a servicios en la nube.
- Investigación sobre detección y eliminación de estilo de IA: el par formado por el puntuador jevnovel3 y este modelo permite estudiar empíricamente qué rasgos lingüísticos definen la "prosa de IA" en chino y cómo se corrigen.
- Adaptación de registro y dialecto: útil para trasladar un texto a un registro o dialecto concreto conservando la voz narrativa, según la capacidad declarada de mantenimiento de idioma.

## Benchmarks y rendimiento

El autor publica una ablación de parámetros de muestreo sobre FP8 (W8A8 + MTP k=2), con 4 textos reales de 1259 a 2997 caracteres, 6 configuraciones y 3 repeticiones (72 salidas en total), medida con la puntuación JEV (menor es mejor). El texto original partía de un JEV medio de 0,1662 y un 21,1 % de frases con JEV ≥ 0,3.

| Grupo de muestreo | Parametros | Tasa de truncado | JEV medio | Proporcion ≥ 0,3 |
|---|---|---|---|---|
| Base anterior | t=0,90, p=0,95, rp=1,05 | 0/12 | 0,0659 | 3,3 % |
| Sin penalizacion | t=0,90, p=0,95, rp=1,00 | 3/12 | 0,0860 | 6,1 % |
| Penalizacion ligera | t=0,85, p=0,90, k=20, rp=1,02 | 1/12 | 0,1033 | 9,2 % |
| Baja temperatura | t=0,80, p=0,85, k=20, rp=1,00 | 3/12 | 0,1304 | 15,0 % |
| Recomendado | t=0,85, p=0,90, k=20, rp=1,00 | 0/12 | 0,1010 | 8,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,4 GB de pesos en IQ4_XS; con contexto de 16 384 tokens y caché KV, el autor indica que 16 GB de VRAM son suficientes para ejecutarlo con holgura.
- GPU recomendadas: RTX 4080/4090 de 16-24 GB para IQ4_XS; para FP8 (30,4 GB) se requieren 32-48 GB (A100 40 GB, L40S, RTX 6000 Ada); para BF16 (54,7 GB) hacen falta 64-80 GB o descarga en CPU.
- GPU de consumo: sí, IQ4_XS cabe en 16 GB; Q4_K_M (17,0 GB) requiere 24 GB; Q3_K_M (13,7 GB) deja más margen de contexto en 16 GB.
- Opciones de despliegue: llama.cpp / llama-server (formato nativo de este repo, con soporte de MTP mediante --spec-type draft-mtp), vLLM (para FP8 y NVFP4, con MTP k=2), y Ollama por tratarse de GGUF.
- Latencia y throughput: no disponibles; el autor solo indica que la cabeza MTP se usa para acelerar la decodificación y que en vLLM con MTP no está soportado min_p (devuelve error 400), por lo que recomienda top_k=20 con top_p=0,90.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium (este) | ~27,3 B denso | 16 384 recomendado | Reescritura de novela china, NSFW, formato | Apache 2.0 | GGUF, FP8, BF16, NVFP4 |
| rewrite3 (generacion anterior del mismo autor) | no disponible | no disponible | Reescritura de novela china | no disponible | no disponible |
| Qwen/Qwen3.8-27B (base) | ~27,3 B denso | no disponible en la informacion | Modelo generalista | no disponible en la informacion | safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos de reescritura en la información proporcionada.

## Limitaciones y advertencias

- Sobreajuste declarado: el autor avisa de que esta versión muestra signos de sobreajuste y produce numerosos errores gramaticales en algunos escenarios; recomienda no usarla todavía.
- Dependencia estricta del prompt: exige el INSTRUCTION.txt de rewrite4; mezclar el de rewrite3 u omitirlo reduce mucho la calidad de la reescritura.
- Sensibilidad a repetition_penalty: incluso valores de 1,02 provocan pérdida de palabras, sustituciones extrañas y confusiones de pronombres o de sujeto/objeto; debe mantenerse en 1,0.
- Riesgo de truncado en textos largos: con max_tokens por debajo de 10 240 pueden truncarse reescrituras de 2500-3000 caracteres.
- Restricción técnica en vLLM con MTP: min_p no está soportado y devuelve error 400; hay que usar top_k y top_p.
- Idioma: solo se declara chino; no hay evidencia de calidad en castellano u otros idiomas.
- Contenido NSFW: el modelo está especializado en expresión adulta, lo que exige moderación y cumplimiento normativo en despliegues públicos.
- Uso previsto: el autor lo declara exclusivamente para investigación y prohíbe usos ilegales o contrarios a la normativa.
- Licencia Apache 2.0: permite uso comercial, pero la calidad actual y el aviso de sobreajuste desaconsejan producción.
- Riesgo de alucinación: al ser un modelo de reescritura, puede alterar hechos o detalles del original, algo que la ablación del autor asocia a configuraciones de muestreo inadecuadas.

## Enlaces

- Repositorio Hugging Face (IQ4_XS): https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Versión BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Versión FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Versión NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Versión GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Versión GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Versión GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- Dataset de entrenamiento v15: https://huggingface.co/datasets/beileng/rewrite-v15
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
