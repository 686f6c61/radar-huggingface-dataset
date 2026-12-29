# DarkFactory/ThinkingCap-Qwen4-35B-A3B-LoRA

## Resumen

DarkFactory/ThinkingCap-Qwen4-35B-A3B-LoRA es un adaptador LoRA de aproximadamente 40 MB (fichero `cap50.gguf`) que se aplica sobre el modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, una variante de Qwen 4 de 35B parámetros con 3B activos (arquitectura MoE según la nomenclatura del nombre) afinada por BottleCap AI para "pensar menos" y reducir la verbosidad. Lo desarrolla DarkFactory como experimento abierto para reducir todavía más la longitud de las respuestas en tareas de corrección de bugs en Python.

El LoRA fue entrenado con 281 lecciones generadas a partir de código de la librería estándar de Python 3.11 al que se le introdujeron errores deliberados; se mantuvieron las respuestas correctas más cortas de ThinkingCap y se entrenó durante 300 pasos (rank 16, learning rate 1e-4) con Unsloth sobre una RTX 5090 durante unos 68 minutos, guardando el paso 50 por ser el que mejor equilibrio mostraba entre aciertos y brevedad. Su relevancia radica en que demuestra un flujo reproducible de auto-destilación sobre un modelo denso/MoE grande con hardware de consumo, y publica junto al adaptador el script de entrenamiento, el generador de bugs y el dataset de lecciones.

El uso recomendado por el propio autor es aplicar primero ThinkingCap sin el LoRA y probar este adaptador solo si el caso de uso se centra en arreglar bugs pequeños o si se pretende continuar su entrenamiento. No es un modelo autónomo: requiere cargar el modelo base y aplicar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer MoE (modelo base ThinkingCap-Qwen4-35B-A3B: 35B totales, 3B activos según la nomenclatura) |
| Parametros totales | Modelo base: 35B (según nombre del repo); LoRA: no disponible en número de parámetros (tamaño del fichero `cap50.gguf` ~40 MB) |
| Parametros activos | 3B (modelo base, según nomenclatura) |
| Longitud de contexto | 65.536 tokens (configuración de ejemplo con `-c 65536` en llama.cpp) |
| Tipos de cuantizacion | LoRA en GGUF (compatible con llama.cpp); modelo base disponible en Q4_K_XL en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (LoRA y modelo base); código de las lecciones bajo PSF License (Python 3.11) |
| Formato de pesos | GGUF (`cap50.gguf` como adaptador LoRA; modelo base en GGUF Q4_K_XL en dos shards) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado sobre el modelo base ThinkingCap-Qwen4-35B-A3B, que es una versión de Qwen 4 con 35B parámetros totales y 3B activos afinada por BottleCap AI para reducir la longitud de las cadenas de razonamiento. El entrenamiento se realizó con Unsloth en una única RTX 5090 durante aproximadamente 68 minutos, con 300 pasos y learning rate 1e-4. Se guardaron checkpoints intermedios y se seleccionó el paso 50 por ser el que mantenía los aciertos en bugs de práctica no vistos mientras reducía la longitud de las respuestas.

El dataset consta de 281 lecciones creadas de forma sintética: se tomó código de la librería estándar de Python 3.11, se introdujeron errores deliberados en dos a cuatro puntos y ThinkingCap intentó corregirlos cuatro veces cada uno, validando con las pruebas nativas de Python. Se conservó la respuesta correcta más corta de cada caso. El autor indica que también probó datasets de 1.004 y 1.372 lecciones (mayoritariamente generadas por DeepSeek) y que produjeron respuestas más largas, por lo que descartó esas configuraciones. No hubo RLHF ni DPO adicionales en este adaptador; el ajuste es exclusivamente supervisado sobre pares de bug/corrección brevísima.

## Capacidades

- Generación y edición de código Python, con foco específico en localización y corrección de bugs pequeños introducidos en archivos concretos.
- Integración con llama.cpp mediante `llama-server` y `--lora`, con soporte de plantillas Jinja (`--jinja`) y contexto de hasta 65.536 tokens en la configuración de referencia.
- Capacidad de razonamiento previa heredada del modelo base ThinkingCap, con tendencia a respuestas más cortas que el base y que ThinkingCap sin adaptador.
- Tool calling y uso de agentes: hereda la capacidad del modelo base, aunque el autor advierte de que en 4 de 12 intentos largos el adaptador entró en bucles pidiendo la misma línea de un fichero repetidamente.
- Tareas de matemáticas (evaluadas en el conjunto de pruebas del autor) sin reducción de longitud apreciable respecto a ThinkingCap.
- Multilingüismo: no disponible (no se declara en la model card).

## Casos de uso

- Reparación automática de bugs en Python en pipelines de CI: el adaptador puede aplicarse a un modelo base servido con `llama-server` para que un agente reciba un traceback o un fallo de test, proponga un parche y lo verifique contra las pruebas del proyecto. Es adecuado porque el LoRA se entrenó específicamente con bugs introducidos en código real de librería estándar y con validación por tests.
- Asistentes de revisión de código en IDE: para completar o corregir funciones cortas, la reducción de tokens medidos (3.502 frente a 4.253 en ThinkingCap y 6.294 en Qwen 4 sobre el conjunto de 92 bugs) reduce coste y latencia por sugerencia.
- Agentes de depuración con ventana de contexto larga: con 65.536 tokens de contexto se pueden cargar ficheros completos, logs de test y trazas en una sola llamada, útil para fallos en proyectos medianos con varios módulos afectados.
- Despliegue en hardware de consumo: al ser un adaptador de ~40 MB que se aplica sobre un GGUF Q4_K_XL, se puede servir con llama.cpp en GPUs de 24 GB o inferiores según el modelo base, manteniendo un coste de almacenamiento mínimo para el adaptador.
- Generación de parches en tareas de mantenimiento repetitivo: aplicar el LoRA durante procesos masivos de corrección de problemas conocidos (por ejemplo, migraciones de API o pequeños bugs de tipo) donde la brevedad de la respuesta es prioritaria.
- Experimentación y continuación de entrenamiento: el repositorio incluye `train.py`, `make_bugs.py` y `lessons.jsonl`, lo que permite replicar el pipeline de auto-destilación y seguir entrenando el adaptador en dominios o lenguajes distintos.
- Evaluación de técnicas de reducción de sobre-razonamiento en modelos MoE: útil para investigadores que comparan ThinkingCap base frente a adaptadores que penalizan la longitud de cadena de pensamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el modelo base en cuantización de 4 bits, con la misma configuración para las tres variantes. Los tokens indican la media por respuesta.

| Test | Qwen 4 (base) | ThinkingCap | ThinkingCap + LoRA |
|---|---|---|---|
| 92 bugs nuevos, 3 intentos cada uno: aciertos | 87 de 276 | 94 de 276 | 87 de 276 |
| Mismos bugs: tokens | 6.294 | 4.253 | 3.502 |
| 150 preguntas de matemáticas, 3 intentos cada una: aciertos | 435 de 450 | 439 de 450 | 435 de 450 |
| Mismas matemáticas: tokens | 752 | 649 | 668 |
| 136 pruebas mixtas propias, 1 intento: aciertos | 116 | 118 | 112 |
| Tareas largas de código, 12 intentos de una hora: terminadas | 4 | 7 | 8 |

El autor señala que las diferencias en aciertos son lo bastante pequeñas como para atribuirlas al azar, y que la única diferencia estadísticamente fiable es la reducción de tokens: 18 % menos que ThinkingCap en bugs nuevos (intervalo de confianza del 95 %: 5 % a 30 %). Dos de los ocho trabajos largos completados necesitaron un corte externo para cerrar una llamada a herramienta atascada, algo que no ocurrió con ThinkingCap sin adaptador en esos mismos trabajos.

Otros datos no disponibles: resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar publicados por el autor.

## Requisitos de hardware

- No es un modelo completo: los requisitos de VRAM corresponden al modelo base ThinkingCap-Qwen4-35B-A3B en la cuantización aplicada. No se han publicado medidas exactas de VRAM en la información disponible.
- El modelo base se ofrece en GGUF Q4_K_XL en dos shards, tamaño no especificado en la card; el adaptador LoRA ocupa ~40 MB.
- Hardware de entrenamiento declarado: una única RTX 5090, aproximadamente 68 minutos para 300 pasos con Unsloth.
- Configuración de inferencia indicada por el autor: `llama-server -m ThinkingCap-Qwen4-35B-A3B-Q4_K_XL-00001-of-00002.gguf --lora cap50.gguf -ngl 99 -c 65536 --jinja`. `-ngl 99` indica descarga completa de capas a GPU en escenarios con VRAM suficiente.
- Compatibilidad con GPUs de consumo: no disponible de forma explícita, aunque el proceso de entrenamiento en RTX 5090 y el formato GGUF Q4_K_XL sugieren viabilidad en GPUs de gama alta con suficiente VRAM; no hay medidas publicadas.
- Opciones de despliegue: llama.cpp (único documentedo explícitamente), además de otras herramientas compatibles con GGUF y LoRA; no se mencionan vLLM, TGI ni Ollama en la documentación proporcionada.
- Latencia y throughput: no disponibles. Como referencia indirecta, en las 136 pruebas mixtas el adaptador tardó 56 minutos frente a 51 minutos de ThinkingCap, es decir, aproximadamente un 10 % más lento en ese conjunto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (conjunto del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen 4 (base, según la comparativa del autor) | 35B totales / 3B activos (según nomenclatura del modelo base) | no disponible | 87/276 en bugs, 435/450 en matemáticas, 4/12 en tareas largas | no disponible en la información proporcionada | referenciado en la model card del LoRA |
| ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | 94/276 en bugs, 439/450 en matemáticas, 7/12 en tareas largas | Apache 2.0 | [bottlecapai/ThinkingCap-Qwen4-35B-A3B](https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B) y variante GGUF en BottleCap AI |
| ThinkingCap-Qwen4-35B-A3B + LoRA DarkFactory | LoRA rango 16 sobre el base (~40 MB) | 65.536 tokens (configuración de ejemplo) | 87/276 en bugs, 435/450 en matemáticas, 8/12 en tareas largas | Apache 2.0 | [DarkFactory/ThinkingCap-Qwen4-35B-A3B-LoRA](https://huggingface.co/DarkFactory/ThinkingCap-Qwen4-35B-A3B-LoRA) |

Alternativas de otros fabricantes en la misma categoría (mismo tamaño o tarea) no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sobreajuste de dominio: el LoRA fue entrenado únicamente en corrección de bugs pequeños en Python, a partir de código de la librería estándar de Python 3.11. Su comportamiento fuera de ese dominio no está validado.
- Bucles en tool calling: en 4 de 12 intentos de tareas largas de código el modelo pidió repetidamente la misma línea de un fichero; el autor incluía un mecanismo externo que corta llamadas repetidas. Entornos sin ese control pueden colgarse.
- Caída de aciertos en tareas mixtas: 112 de 136 frente a 118 de ThinkingCap, lo que sugiere que la brevedad puede penalizar la precisión en dominios no contemplados en el entrenamiento.
- Mayor latencia en conjuntos mixtos: 56 minutos frente a 51 minutos en las pruebas mixtas del autor.
- Diferencia de aciertos no significativa en bugs y matemáticas; las ganancias atribuibles al LoRA se limitan a reducción de longitud (18 % menos tokens que ThinkingCap en bugs nuevos).
- Ficheros incompletos y reproducibilidad no verificada: el autor cambió las rutas de los scripts `train.py` y `make_bugs.py` antes de publicar y no ha vuelto a ejecutar el entrenamiento completo.
- Código de las lecciones no apto para uso real: proviene de la librería estándar de Python con bugs introducidos deliberadamente; está bajo PSF License y debe considerarse material de entrenamiento, no código de producción.
- Licencia Apache 2.0 del LoRA y del modelo base, con aviso de que el contenido del dataset está sujeto a la PSF License del código original.
- Idiomas soportados no declarados; riesgo de sesgos y tasas de alucinación no medidos en la información disponible.
- Puntuación de descargas y likes nulas en el repositorio, creado el 2026-12-29, lo que indica una pieza experimental recién publicada sin validación comunitaria.
- El nombre del repositorio incluye 35B-A3B pero el recuento de parámetros no está verificado según la propia ficha de Hugging Face; los tamaños reales de pesos y requisitos de VRAM no se han publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarkFactory/ThinkingCap-Qwen4-35B-A3B-LoRA
- Modelo base ThinkingCap-Qwen4-35B-A3B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Versión GGUF del modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF/tree/main/Q4_K_XL
- Ficheros del adaptador (indicados en la model card): `cap50.gguf`, `lessons.jsonl`, `train.py`, `make_bugs.py`, `LICENSE`, `LICENSE-PYTHON.txt`
