# DanicProgrammer/Tur-v1.1

## Resumen

Tur v1.1 es la segunda generación de TurtleLM, un modelo de lenguaje decoder-only de pequeño tamaño (22,1 millones de parámetros) desarrollado por el usuario DanicProgrammer. Su tarea es especializada y acotada: traducir una instrucción en ruso o inglés, junto con el historial de una conversación, a un script ejecutable de Python con la librería `turtle`, de modo que el código genere el dibujo solicitado.

El modelo emplea una arquitectura Transformer GPT con 16 capas, `d_model=320`, 8 cabezas de atención, FFN de 1280 y una ventana de contexto de 1024 tokens. Se entrenó sobre 560 179 diálogos (1 959 926 turnos, 104 024 820 tokens) generados para cubrir 18 figuras, 12 colores, relleno y operaciones de edición multi-turno. Su relevancia radica en que demuestra que un modelo de menos de 100 MB puede resolver con precisión una tarea de generación de código estructurado en CPU, sin necesidad de GPU ni de servicios en la nube.

El repositorio ocupa 0,6 GB e incluye los pesos (`tur_v1.1.pt`, 88,56 MB), el pasaporte `model_card.json`, el dataset de entrenamiento y validación en JSONL comprimido, los arrays preparados y ejemplos generados con sus imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de tipo GPT, 16 capas, `d_model=320`, 8 cabezas, FFN 1280, dropout 0.05, embeddings de entrada y salida compartidos |
| Parametros totales | 22 127 360 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (los pesos publicados son `tur_v1.1.pt`, sin variantes cuantizadas declaradas) |
| Idiomas soportados | ruso e inglés (comandos y conversación) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`tur_v1.1.pt`), con configuracion y metadatos embebidos; no hay safetensors ni GGUF |
| Vocabulario | 6 618 tokens: 6 especiales, 5 145 palabras ruso/inglés, 1 467 lineas de codigo |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only estándar, sin mecanismos de atención lineal, MoE ni decodificación especulativa. La única innovación estructural destacable es la inicialización por transferencia desde Tur v1.0: las 8 primeras capas partieron de los pesos del modelo anterior, las 8 capas nuevas se copiaron de las antiguas con las proyecciones de salida (`attn.proj`, `mlp.fc2`) anuladas para que arrancasen como identidad, los 1 524 tokens del vocabulario antiguo se transfirieron por nombre de cadena y los 5 094 tokens nuevos se inicializaron de forma aleatoria. El vocabulario pasó de 1 547 a 6 618 tokens al incorporar inglés.

El entrenamiento usó AdamW con tasa de aprendizaje de `4e-4` a `2e-5` en decaimiento coseno, warmup de 400 pasos y weight decay 0,01, durante 9 000 pasos con batch de 32 diálogos, `max_tokens_batch=8192` y `grad_accum=2` en bf16, sobre una NVIDIA GeForce RTX 4060 Laptop de 8 GB en aproximadamente 34 minutos (con reanudación desde el paso 2 000 tras un timeout). Los datos provienen de un corpus sintético de 560 179 diálogos y 1,96 millones de turnos (104 024 820 tokens de entrenamiento) y 11 434 diálogos de validación (2 120 814 tokens). No se documenta RLHF, DPO ni ajuste por preferencias. El checkpoint final está limpio de estado del optimizador.

## Capacidades

- Generación de código Python para la librería `turtle` a partir de comandos en ruso o inglés (`нарисуй кошку зелёного цвета`, `draw a blue rocket filled with color`).
- Catálogo de 18 figuras y 12 colores, con soporte de relleno (`filled with color`, `с закраской`), sinónimos y formulaciones coloquiales (`мне бы рыбку пожалуйста`, `make an orange pentagon real quick`).
- Diálogos multi-turno de 2 a 5 turnos con operaciones de edición: repetir, desplazar, escalar, recolorear, eliminar el último elemento y limpiar la pantalla.
- Inferencia en CPU con latencia de fracciones de segundo a pocos segundos según la longitud de la respuesta.
- No soporta tool calling, function calling, agentes, modo de razonamiento explícito ni visión.

## Casos de uso

- Generación automática de ejercicios de programación: el modelo convierte un enunciado docente en un script `turtle` ejecutable para prácticas de iniciación a Python.
- Aplicaciones educativas de dibujo por voz o texto: integrado en un asistente que escucha una petición y produce el script que dibuja la figura en un lienzo `turtle`.
- Editor conversacional de dibujos: los turnos de seguimiento (mover, escalar, recolorear, borrar lo último) permiten construir una interfaz donde el usuario refina el resultado sin reescribir el comando completo.
- Generación de datos sintéticos de código: al ser un generador determinista y ligero, sirve para ampliar corpus de pares instrucción-script para otros modelos o para pruebas de regresión de librerías de gráficos.
- Demos y talleres offline: con 88,56 MB de pesos y ejecución en CPU, cabe en cualquier portátil y funciona sin conexión en aulas o entornos con hardware limitado.
- Pruebas de pipeline de evaluación de modelos pequeños: su desglose en métricas exact match y LCS-F1 por grupos de turnos lo convierte en un banco de pruebas reproducible para estudiar el comportamiento de modelos de 20 M de parámetros.
- Prototipado rápido de interfaces textuales bilingües ruso-inglés para tareas estructuradas, gracias a un vocabulario compartido y a formulaciones coloquiales cubiertas en el dataset.

## Benchmarks y rendimiento

Evaluación completa sobre `val_2m` (1 650 977 tokens de respuesta del asistente, teacher-forcing):

| Metrica | Valor |
|---|---|
| Loss | 0,3099 |
| Perplexity | 1,36 |
| Exactitud por token | 91,70% |
| Mejor val loss en submuestra (paso 9000) | 0,3183 (acc 91,62%) |

Generación libre con decodificación voraz sobre 100 diálogos de `val_2m` (365 turnos):

| Grupo | Turnos | Exact match | LCS-F1 | Precision | Recall |
|---|---|---|---|---|---|
| Todos los turnos | 365 | 14,2% | 72,4% | 72,5% | 72,4% |
| Primer turno (dibujo) | 100 | 0,0% | 57,3% | 57,3% | 57,3% |
| Seguimiento (ediciones, repeticiones, limpieza) | 265 | 19,6% | 78,1% | 78,2% | 78,1% |

Se generaron 17 583 líneas de código frente a 17 570 de referencia. La comparación declarada con Tur v1.0 en su propio conjunto de validación es de LCS-F1 70,7% (56,6% en primer turno y 76,2% en seguimiento). El exact match bajo en el primer turno se atribuye a ángulos y coordenadas de inicio aleatorios del dataset: el modelo reproduce la estructura de la figura, no los números concretos. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 22,1 millones de parámetros (88,56 MB en peso) la inferencia cabe en cualquier GPU consumer o incluso en memoria principal en CPU.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una NVIDIA GeForce RTX 4060 Laptop de 8 GB, por lo que una GPU consumer de gama media es más que suficiente.
- Dispositivos compatibles: CPU ampliamente soportada (declarado por el autor); cualquier GPU NVIDIA/AMD con PyTorch.
- Opciones de despliegue: el autor solo documenta scripts propios (`generate.py`, `tools/demo.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato de pesos es PyTorch puro.
- Latencia y throughput: no se han publicado cifras concretas; el autor indica latencias "de fracciones de segundo" y "varios segundos en respuestas largas" en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tur v1.1 | 22 127 360 | 1024 tokens | Generación de código `turtle` en ruso e inglés | no disponible | Hugging Face (0 descargas, 0 likes a fecha de la ficha) |
| Tur v1.0 | 10 664 000 | no disponible | Generación de código `turtle` solo en ruso | no disponible | No publicado de forma independiente en la información disponible |
| Otros modelos de 20-30 M de parámetros (p. ej. DistilGPT-2, GPT-Neo 125M) | 125 M / 82 M | 1024 tokens | Modelos generalistas de inglés | MIT / Apache-2.0 | Hugging Face |
| CodeGen 350M / SantaCoder | 350 M+ | 2048 tokens | Generación de código genérica | Apache-2.0 / otros | Hugging Face |

No se dispone de modelos directamente comparables por tarea: Tur v1.1 está especializado en un dominio muy estrecho (`turtle`) y bilingüe ruso-inglés, lo que dificulta una comparación justa con modelos generalistas de mayor tamaño.

## Limitaciones y advertencias

- Licencia no disponible: no se han publicado condiciones de uso, por lo que no se puede confirmar la licencia ni sus restricciones para uso comercial.
- Dominio muy restringido: solo genera código para 18 figuras y 12 colores; fuera de ese catálogo y de las operaciones de edición declaradas la calidad no está evaluada.
- Contexto limitado a 1024 tokens: suficiente para 2–5 turnos del dataset, pero insuficiente para conversaciones más largas o historiales extensos.
- Exact match bajo en el primer turno (0,0%): los scripts generados son funcionalmente similares pero no idénticos a la referencia, algo importante si se espera reproducibilidad literal.
- No dispone de `safetensors`, `GGUF` ni conversiones a otros runtimes declaradas: la integración en servidores de inferencia estándar (vLLM, Ollama, TGI) no está documentada.
- Sin datos de sesgos, filtrado ni seguridad; entrenado con datos sintéticos, por lo que cualquier sesgo del generador del dataset podría heredarse sin control declarado.
- Riesgo de alucinación en comandos fuera del vocabulario: no se documenta manejo de entradas ambiguas, desconocidas o malformadas.
- Corpus de evaluación muy pequeño (100 diálogos) en la evaluación de generación libre, lo que reduce la fiabilidad estadística de las métricas publicadas.
- Repositorio sin descargas ni likes declarados y sin autor conocido fuera del propio nick: repositorio personal sin revisión externa.

## Enlaces

- Hugging Face: https://huggingface.co/DanicProgrammer/Tur-v1.1
- No se han encontrado más enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
