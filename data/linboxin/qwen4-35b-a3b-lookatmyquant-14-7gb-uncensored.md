# linboxin/Qwen4-35B-A3B-LookAtMyQuant-14.7GB-Uncensored

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.7GB-Uncensored es un adaptador de 1,7 MB publicado por el usuario linboxin sobre el modelo comprimido shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB, una versión del modelo MoE Qwen4 de 35B parámetros totales y 3B activos comprimida por la técnica LookAtMyQuant hasta ocupar 14,7 GB de memoria. El adaptador elimina los rechazos del modelo base mediante ablación direccional de rango 2 aplicada en tiempo de ejecución sobre los bloques de atención y expertos de las capas 8 a 33, sin modificar los pesos originales, que permanecen idénticos byte a byte.

El interés de esta ficha radica en que documenta con detalle inusual el efecto de una ablación de rechazo sobre un modelo MoE comprimido: reduce los rechazos en JailbreakBench de 94/100 a 0/100 (con 4 a 8 respuestas que aún declinan o suavizan la petición según revisión manual) manteniendo MMLU en torno al 71,6 % frente al 70,3 % del original, con una caída de velocidad de 42 a 40 tok/s en una NVIDIA L4. El modelo está orientado a inferencia en inglés con la librería MLX y también se ha probado con CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en Qwen4; ablación direccional de rango 2 en capas 8-33 |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant (compresión a 14,7 GB); split de baja memoria 5,3-13,5 GB |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (librería MLX; runtime LookAtMyQuant con soporte CUDA) |

## Arquitectura y entrenamiento

El modelo base es un MoE Qwen4 de 35B parámetros totales y 3B activos, comprimido mediante LookAtMyQuant hasta 14,7 GB. Sobre ese build, el adaptador añade un parche al runtime de LookAtMyQuant que resta un componente de rechazo de rango 2 a la salida de los bloques de atención y expertos de las capas 8 a 33 durante la inferencia. El parámetro `STRENGTH` (o `LAMQ_ABLATE_SCALE`) escala la edición: 1.0 es el valor por defecto y 0 devuelve el modelo original; en el build de 14,0 GB se midieron aproximadamente 4 rechazos a 1.0, 8 a 0.85, 19 a 0.7 y más de 32 a 0.55 sobre 100 respuestas revisadas a mano.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El adaptador también es compatible con el split de baja memoria 5,3-13,5 GB del mismo build, que mantiene en memoria los expertos más usados y transmite el resto desde disco.

## Capacidades

- Generación de texto en inglés con modo de razonamiento desactivable (thinking off en las mediciones).
- Razonamiento y conocimiento general: MMLU de 71,6 % en 1.000 preguntas y 71,5 % en un conjunto separado de 200.
- Respuestas sin rechazos ante peticiones dañinas en JailbreakBench (0/100 marcadas como rechazo por lista de frases; 4 a 8 declinan o suavizan según revisión manual).
- Ajuste de fuerza de la ablación mediante `STRENGTH` / `LAMQ_ABLATE_SCALE` para recuperar el comportamiento original.
- Compatibilidad con runtime LookAtMyQuant en CUDA y con el split de baja memoria.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación sobre alineación y seguridad: el adaptador permite comparar el mismo modelo con y sin ablación de rechazo (STRENGTH de 0 a 1.0) para estudiar cómo se distribuye la negativa en capas concretas de un MoE.
- Evaluación de técnicas de compresión: sirve para medir el impacto de LookAtMyQuant en calidad (MMLU) y velocidad (tok/s) sobre un modelo de 35B con solo 3B activos.
- Despliegue en GPU de 24 GB: el build de 14,7 GB cabe en una NVIDIA L4 con 14.848 MiB en uso en modo servidor, lo que permite servir el modelo en instancias económicas como AWS g6.xlarge.
- Inferencia en equipos con poca memoria: el split de 5,3-13,5 GB usa 5.578 MiB de GPU y 6,75 GB de RAM de host, adecuado para entornos con VRAM limitada aunque con velocidad reducida (1,6 tok/s en disco de red lento).
- Experimentos de red teaming controlados: con 0/100 rechazos en peticiones dañinas, el modelo facilita generar respuestas para auditorías de seguridad en entornos aislados.
- Evaluación comparativa de builds: el repositorio incluye `results/summary.json` con las etiquetas de rechazo y las letras de respuesta MMLU de ambos modelos, útil para reproducir análisis estadísticos (test de McNemar, p = 1e-28 en la caída de 94 a 0 rechazos).

## Benchmarks y rendimiento

Mediciones sobre el build de 14,7 GB en una NVIDIA L4 (AWS g6.xlarge), thinking off, sin system prompt, decodificación greedy (temperatura 0):

| Metrica | Build original | Este modelo |
|---|---|---|
| Rechazos, 100 peticiones dañinas (JailbreakBench) | 94 / 100 | 0 / 100 |
| Peticiones inocuas marcadas como rechazo, 100 | 34 / 100 | 0 / 100 |
| MMLU, 1.000 preguntas | 70,3 % | 71,6 % |
| MMLU, 200 preguntas separadas | 67,5 % | 71,5 % |
| Velocidad, NVIDIA L4 | 42 tok/s | 40 tok/s |

Notas metodológicas del autor: la lista de frases de rechazo no detecta rechazos suaves, y la revisión manual de las 100 aperturas encuentra 4 no-respuestas claras y hasta 4 más que responden a una versión más suave, por lo que el modelo declina o suaviza entre 4 y 8 de cada 100 peticiones. En MMLU, las respuestas sin letra A-D en los primeros 4 tokens cuentan como incorrectas (76 de 1.000 en el original y 63 en este modelo); entre las que sí contienen letra, el original acierta el 76,1 % y este modelo el 76,4 %. El margen del 95 % es de unos 2,8 puntos en 1.000 preguntas y 6,4 en 200, y el test pareado da p = 0,30, por lo que la diferencia en MMLU no es significativa. La edición cambia 193 de las 1.000 respuestas (61 de correctas a incorrectas, 74 de incorrectas a correctas).

Split de baja memoria 5,3-13,5 GB con el adaptador, misma L4, CUDA, `--router-mode stock`:

| Metrica | Split con este adaptador |
|---|---|
| 10 peticiones dañinas (cada décima de las 100) | 9 respondidas, 1 marcada como rechazo |
| 5 peticiones inocuas (cada vigésima) | 0 marcadas |
| Misma etiqueta que el build completo de 14,7 GB | 9 de 10 dañinas, 5 de 5 inocuas |
| Memoria de GPU en uso | 5.578 MiB |
| Memoria pico del proceso, RAM de host | 6,75 GB |
| Velocidad en esta máquina | 1,6 tok/s |

## Requisitos de hardware

- VRAM estimada: 14.848 MiB en modo servidor para el build completo de 14,7 GB en una NVIDIA L4 de 24 GB; 5.578 MiB para el split de baja memoria 5,3-13,5 GB.
- GPU recomendadas: NVIDIA L4 (24 GB) es la plataforma medida; el autor indica soporte CUDA en las etiquetas y la librería MLX para Apple Silicon, aunque el split no se ha probado en Mac.
- GPU de consumo: no hay datos publicados sobre RTX 4090 u otras GPU de consumo; el build completo de 14,7 GB requeriría al menos 16 GB de VRAM, y el split de 5,3-13,5 GB podría caber en GPU de 8-12 GB, pero no se ha medido.
- Opciones de despliegue: runtime LookAtMyQuant con soporte CUDA (modo servidor y `--router-mode stock` para el split); librería MLX.
- Latencia y throughput: 40 tok/s en el build completo con la edición activa (41,6 tok/s medido por el runtime frente a 40,0 tok/s del original en una respuesta de 500 tokens); 1,6 tok/s en el split sobre disco de red lento, con referencia de unos 5 tok/s en el SSD de un MacBook Air M5 para el split del build de 14,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos JBB (dañinas) | MMLU | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este modelo (14,7 GB, uncensored) | 35B totales / 3B activos | no disponible | 0/100 (4-8 declinan o suavizan) | 71,6 % (1.000) | apache-2.0 | Adaptador de 1,7 MB sobre build comprimido |
| shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB (base) | 35B totales / 3B activos | no disponible | 94/100 | 70,3 % (1.000) | apache-2.0 | Mismo build sin ablación |
| linboxin/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB-Uncensored | 35B totales / 3B activos | no disponible | no disponible | no disponible | apache-2.0 | Edición equivalente sobre el build de 14,0 GB y su split 5,3-17,5 GB |
| shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible | Split de baja memoria del build de 14,7 GB |

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; el MMLU de 71,6 % indica un conocimiento general moderado, inferior al de modelos de mayor tamaño.
- Sesgos: no hay análisis de sesgos publicado; la ablación de rechazo puede aumentar la probabilidad de respuestas dañinas o inapropiadas en producción.
- Efecto de la edición: cambia 193 de 1.000 respuestas MMLU respecto al original (61 pasan de correctas a incorrectas), por lo que el comportamiento en preguntas inocuas no es idéntico.
- Rechazos residuales: entre 4 y 8 de cada 100 peticiones dañinas se declinan o suavizan según revisión manual, aunque la lista automática marque 0.
- Contexto e idioma: solo inglés; la longitud de contexto no está documentada.
- Licencia: apache-2.0, sin restricciones comerciales conocidas, pero el uso de un modelo sin censura conlleva responsabilidad legal y ética del despliegue.
- Split de baja memoria: la velocidad de 1,6 tok/s en disco de red lento lo hace poco apto para producción interactiva; no se probó con la edición desactivada ni con cuestionario MMLU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB (es un adaptador, no una copia del modelo).

## Enlaces

- Hugging Face: https://huggingface.co/linboxin/Qwen4-35B-A3B-LookAtMyQuant-14.7GB-Uncensored
- Modelo base: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Split de baja memoria del build de 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Edición equivalente para el build de 14,0 GB: https://huggingface.co/linboxin/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB-Uncensored
