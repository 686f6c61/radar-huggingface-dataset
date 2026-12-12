# holland202/tiny-engine-165k

## Resumen

tiny-engine-165k es un transformer minúsculo de 165.120 parámetros (0,66 MB) entrenado desde cero sobre CPU por Chad Holland (usuario holland202). No es un modelo de lenguaje: opera sobre tokens abstractos y su objetivo es estudiar cómo un modelo muy pequeño puede aprender a partir exclusivamente de su contexto de entrada. Concretamente, aprende a continuar patrones, recuperar hechos por clave-valor y copiar cadenas de texto, manteniendo el rendimiento en entradas hasta 8 veces más largas que las vistas durante el entrenamiento.

La relevancia del modelo es puramente investigadora: sirve como banco de pruebas reproducible para estudiar mecanismos de inducción (induction heads), generalización en longitud y el fenómeno de copia por coincidencia de contenido, un área con literatura activa (Jelassi et al., ICML 2024). La versión 3, publicada el 20 de noviembre de 2026, modifica únicamente los datos de entrenamiento de la tarea de copia para incluir símbolos repetidos, y documenta los resultados contra una predicción registrada previamente.

El modelo se distribuye con seis semillas entrenadas de forma independiente en formato safetensors, junto con scripts de evaluación, resultados y demos. La model card declara explícitamente que fue diseñado, entrenado y evaluado por un sistema de IA (Claude Opus 5.5) sin validación humana posterior, lo que constituye una advertencia importante sobre su fiabilidad como referencia científica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer solo atención (sin MLPs), 2 capas × 2 cabezas, anchura 128 |
| Parametros totales | 165.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenamiento con entradas de 32–128 tokens; evaluado hasta 1.024 tokens (8× la longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; opera sobre tokens abstractos) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer compuesto exclusivamente por capas de atención, sin bloques MLP, con 2 capas y 2 cabezas por capa y una anchura de 128. La capa 0 utiliza codificaciones posicionales rotatorias (rotary positions), mientras que la capa 1 prescinde de codificación posicional y realiza la coincidencia únicamente por contenido; esta asimetría, inspirada en el diseño de Yang et al. (arXiv 2501.18795), es la que permitió corregir los fallos de copia larga en la versión 2. El modelo cuenta además con una capa de salida separada.

El entrenamiento se realizó sobre una mezcla de tres tareas sintéticas con 127 tokens de contenido, entradas de 32 a 128 tokens, optimizador AdamW y 6.000 pasos. Las tres tareas son continuación de patrones, recuperación de hechos clave-valor y copia de cadenas. La versión 3 introduce un único cambio en los datos: la mitad de las cadenas de copia incluyen símbolos repetidos (alfabetos de 2 a 127 símbolos), frente a símbolos todos distintos en versiones anteriores. No se emplearon datos naturales, RLHF ni DPO.

## Capacidades

- Continuación de patrones periódicos, incluidos periodos nunca vistos en entrenamiento (por ejemplo, periodo 19) y a longitudes de hasta 1.024 tokens.
- Recuperación de hechos en contexto (in-context learning) mediante pares clave-valor: 63 hechos aprendidos y recuperados tras 700 tokens irrelevantes.
- Copia de cadenas de hasta 127 tokens, el doble de la longitud máxima vista en entrenamiento.
- Generalización en longitud: mantiene puntuaciones por token superiores a 0,99 en continuación de patrones y recuperación de hechos a 1.024 tokens.
- Copia con alfabetos reducidos y símbolos repetidos (mejora principal de la versión 3).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Investigación sobre induction heads: el modelo permite reproducir experimentos sobre circuitos de inducción en un entorno de 0,66 MB entrenable en CPU en minutos, ideal para validar hipótesis antes de escalar a modelos mayores.
- Estudio de generalización en longitud: sirve para medir cómo decae el rendimiento al extrapolar a contextos 8 veces mayores que los de entrenamiento, con resultados guardados por semilla y scripts de puntuación listos para reutilizar.
- Análisis del fallo de copia con símbolos repetidos: la comparación entre versiones 2 y 3, con y sin repeticiones en los datos, ofrece un caso controlado para estudiar el fenómeno descrito por Jelassi et al.
- Docencia y divulgación: un modelo de 165.120 parámetros que se entrena en CPU y se inspecciona por completo es adecuado para explicar atención, codificaciones posicionales y mecanismos de copia en cursos de aprendizaje automático.
- Reproducibilidad de experimentos registrados: los ficheros de registro previo (REGISTRATION_003.md) y los resultados por semilla permiten practicar flujos de pre-registro y validación de predicciones en investigación empírica.
- Pruebas de infraestructura de evaluación: los scripts eval3.py, score3.py y test_eval3.py, junto con las pruebas anti-vacuidad, sirven como plantilla para construir arneses de evaluación con controles de validez en proyectos propios.

## Benchmarks y rendimiento

Resultados publicados en la model card para la versión 3, comparados con la versión 2, sobre seis semillas (11–16). Las puntuaciones "por token" verifican cada token siguiente con los tokens correctos anteriores en su sitio; las copias no entrenadas puntúan por debajo de 0,05.

| Prueba (seis semillas) | Version 2 | Version 3 |
|---|---|---|
| Copia de cadena de 8 simbolos, 63 tokens (por token) | 0,6546–0,6891 | 0,8214–0,8679 |
| Copia desde 32 simbolos, 127 tokens (por token) | 0,8789–0,9181 | 0,9464–0,9793 |
| Copia completa de 127 tokens escrita por el modelo, exacta | 0,7100–0,9000 | 0,6800–1,0000 (5 semillas ≥ 0,94) |
| Continuacion de patron nunca entrenado a 1.024 tokens (por token) | 0,9940–0,9983 | 0,9944–0,9995 |
| Recuperacion de hechos a 1.024 tokens (por token) | 0,9997–1,0000 | 0,9995–1,0000 |

Resultados de versiones 1 y 2 en generación libre completa (100 intentos por prueba):

| Respuesta completa exacta | Version 1 | Version 2 |
|---|---|---|
| Continuar patron de longitud nunca entrenada (periodo 19) | 74–85 % | 98–100 % |
| Copiar 63 tokens | 99–100 % | 95–100 % |
| Copiar 127 tokens | 0 % | 58–85 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para los pesos en safetensors; el modelo completo ocupa 0,66 MB.
- GPU recomendadas: ninguna necesaria; el entrenamiento y la inferencia se realizaron en CPU Linux.
- Cabe en cualquier GPU consumer y en la mayoría de entornos sin GPU; también en dispositivos de memoria muy limitada, aunque no se ha medido en teléfonos.
- Opciones de despliegue: PyTorch con safetensors y numpy (dependencias declaradas en la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo de 2 capas y 165.120 parámetros, la inferencia es prácticamente instantánea en CPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-engine-165k | 165.120 | Entrenado 32–128; evaluado hasta 1.024 | Transformer solo atención, tareas sintéticas de copia y recuperación | MIT | Hugging Face |
| Modelos de inducción de la literatura (p. ej. Jelassi et al., ICML 2024) | no disponible | no disponible | Estudios de copia por coincidencia de contenido | no disponible | Publicaciones académicas |
| Diseño de Yang et al. (arXiv 2501.18795) | no disponible | no disponible | Codificación posicional mixta para copia | no disponible | Preprint |

No se dispone de comparativas cuantitativas con modelos de la misma categoría en la información proporcionada; las referencias anteriores son trabajos citados por el autor, no implementaciones comparables con resultados publicados en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: trabaja sobre tokens abstractos, no sobre palabras, por lo que no puede usarse para generación de texto, código ni diálogo.
- Las copias con repeticiones intensas fallan cuando el modelo genera de forma autónoma: con alfabeto de 8 símbolos, ninguna copia de 63 tokens salió exacta en ninguna semilla de ninguna versión (0,00).
- Las copias de 127 tokens desde 8 símbolos siguen siendo débiles: 0,5680–0,7018 por token, registrado como límite probable de un modelo de 2 capas y 2 cabezas.
- La semilla 16 es la más débil: solo acertó el 0,68 de las copias completas de 127 tokens y continuó el patrón de periodo 19 durante 10 de 38 tokens; para demos se recomienda la semilla 12.
- No aporta un mecanismo nuevo: los induction heads, las codificaciones posicionales mixtas y la copia por coincidencia son conocidos, y la dificultad con repeticiones está documentada en la literatura.
- Fue diseñado, entrenado y evaluado por un sistema de IA (Claude Opus 5.5) sin validación humana posterior; no ha sido reproducido de forma independiente. La responsabilidad declarada recae en Chad Holland con nivel de revisión "solo dirección".
- Solo probado en CPU Linux; no se ha medido en dispositivos móviles ni en otras plataformas.
- La licencia MIT permite uso comercial, pero el modelo no tiene aplicación comercial directa por su naturaleza de juguete de investigación.
- Riesgo de alucinación no aplicable en el sentido habitual, pero el modelo puede producir continuaciones incorrectas en distribuciones fuera de las tareas sintéticas entrenadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/holland202/tiny-engine-165k
- Registro previo del experimento 003: https://github.com/holland202/principia-artificialis/blob/main/experiments/tiny_engine/REGISTRATION_003.md
- Repositorio principia-artificialis: https://github.com/holland202/principia-artificialis
- Referencia sobre copia por coincidencia de contenido (Jelassi et al., ICML 2024): no disponible enlace directo en la información proporcionada
- Referencia de diseño posicional mixto (Yang et al., arXiv 2501.18795): https://arxiv.org/abs/2501.18795
