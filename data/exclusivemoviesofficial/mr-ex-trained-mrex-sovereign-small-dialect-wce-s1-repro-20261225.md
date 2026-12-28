# ExclusiveMoviesOfficial/MR-EX-trained-mrex-sovereign-small-dialect-wce-s1-repro-20261225

## Resumen
MR-EX trained mrex sovereign small dialect WCE S1 repro 20261225 es la reproduccion de un clasificador de dialectos arabes de escala minima publicado por ExclusiveMoviesOfficial. El artefacto reproduce la receta del modelo `mrex-sovereign-small-dialect-wce-s1` (tarjeta del 16 de diciembre de 2026) con 6.638.481 parametros, vocabulario de 8.738 tokens, embeddings de 256 dimensiones, 4 capas, 8 cabezas y una longitud de secuencia de 64, segun `ModelConfig.size_preset("small", ArabicTokenizer())`.

El modelo resuelve una tarea concreta de identificacion de dialecto arabe (MSA, egipcio, golfo, levantino y magrebi) sustituyendo la cabeza de 32 vias original por una de 5 vias. Se entrena durante 4 epocas con batch 32, tasa de aprendizaje 0,001 y perdida de entropia cruzada sobre ArSarcasm-v2 (licencia MIT), en CPU y con semilla 1.

Es relevante como registro de reproducibilidad y como referencia de linea base a escala de smoke test: mide el efecto del entrenamiento frente a la inicializacion aleatoria (macro-F1(3) en test de 0,2481 a 0,3775) y documenta explicitamente sus limites, incluida la incapacidad de puntuar clases con muy pocos ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas, 8 cabezas, embedding de 256, vocabulario de 8.738, secuencia de 64, cabeza de clasificacion de dialecto de 5 vias |
| Parametros totales | 6.638.481 (recuento confirmado en la ejecucion) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 64 tokens (secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (clasificacion de dialectos: MSA, egipcio, golfo, levantino, magrebi) |
| Licencia | Proprietary-exclusive-movies-ltd (pesos); ArSarcasm-v2 MIT (datos de entrenamiento) |
| Formato de pesos | PyTorch `checkpoint.pt` (diccionario con `model_state_dict`, `config`, `step`, `metrics`) |

## Arquitectura y entrenamiento
El modelo es un transformer pequeno con vocabulario de 8.738 tokens, embeddings de 256 dimensiones, 4 capas y 8 cabezas de atencion, con una longitud maxima de secuencia de 64. La cabeza de clasificacion de dialecto es de 5 vias, frente a las 32 del modelo original, tal como describe la nota de carga de la tarjeta de referencia. El config guardado en el checkpoint no describe la cabeza, por lo que el cargador debe reconstruirla a partir de la forma de `dialect_head.net.4.weight`.

El entrenamiento se ejecuto durante 4 epocas con batch de 32, tasa de aprendizaje 0,001, perdida de entropia cruzada, semilla 1 y dispositivo CPU, sobre ArSarcasm-v2 con una division de desarrollo estratificada del 10 % (semilla de division 13). La tarjeta original no especifica tres hiperparametros necesarios, por lo que esta reproduccion eligio y registro decay de pesos de 0,01 (valor por defecto de AdamW), sin warmup y sin recorte de gradiente. La metrica de seleccion fue macro-F1(3) en desarrollo, que eligio la epoca 2 (paso 706). El entrenamiento no emplea RLHF ni DPO.

## Capacidades
- Clasificacion de textos breves en cinco etiquetas de dialecto arabe: MSA, egipcio, golfo, levantino y magrebi.
- Procesamiento de entradas de hasta 64 tokens, adecuado para tweets y frases cortas.
- Generacion de texto: no disponible; el artefacto es un clasificador, no un modelo generativo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo arabe, segun las etiquetas del repositorio.
- Capacidades especiales: no disponibles. No hay modo de pensamiento, vision ni audio.

## Casos de uso
- Clasificacion de tweets en corpus de investigacion: el modelo asigna una de las cinco etiquetas de dialecto a entradas de hasta 64 tokens, aprovechando su entrenamiento sobre ArSarcasm-v2 para tareas de etiquetado en estudios de dialectologia arabe.
- Linea base en experimentos de identificacion de dialecto: util como referencia rapida de bajo coste (6,6 M de parametros, ejecucion en CPU) contra la que comparar modelos mas grandes antes de invertir en entrenamiento.
- Filtrado de conjuntos de datos: se puede aplicar para separar automaticamente contenido en MSA frente a variantes dialectales en pipelines de curacion de datos, con la advertencia de que las clases distintas de MSA tienen rendimiento bajo.
- Pruebas de reproducibilidad en entornos de formacion: el paquete incluye `metrics.json`, `before_dev.json` y `RECORD.json`, lo que permite verificar la curva de desarrollo y el efecto del entrenamiento en un entorno nuevo.
- Prototipado de clasificadores en CPU: al requerir solo un nucleo de CPU y un archivo de 26,6 MB, sirve para validar infraestructura de carga y evaluacion en maquinas sin GPU.
- Analisis de deteccion de sesgo en clases minoritarias: los resultados por clase documentan explícitamente que levantino (47 ejemplos en test) y magrebi (2 ejemplos) no tienen mediciones fiables, lo que lo convierte en un caso de estudio sobre evaluacion con clases escasas.

## Benchmarks y rendimiento
Resultados en el conjunto de test de 3.000 filas de ArSarcasm-v2, medidos en modo `eval()` en esta ejecucion, frente a las cifras de la tarjeta original del 16 de diciembre de 2026:

| Metrica | Esta ejecucion (2026-12-25) | Tarjeta original (2026-12-16) |
|---|---|---|
| macro-F1(3) antes de entrenar (dev) | 0,2481 | 0,1639 |
| macro-F1(5) antes de entrenar (dev) | 0,1593 | 0,1197 |
| macro-F1(3) en test (epoca seleccionada) | 0,3775 | 0,3535 |
| macro-F1(5) en test (epoca seleccionada) | 0,2338 | 0,2176 |
| Epoca / paso seleccionados | 2 / 706 | 1 / 353 |

Resultados por clase en test (3.000 filas, esta ejecucion): MSA 0,5805 (2.323 filas), egipcio 0,2992 (306), golfo 0,2528 (322), levantino 0,0364 (47), magrebi 0,0000 (2). En la tarjeta original: MSA 0,7434 (2.323), egipcio 0,2705 (306), golfo 0,0000 (322), levantino 0,0000 (47), magrebi 0,0000 (2). Levantino y magrebi no se consideran mediciones validas por el numero reducido de ejemplos.

Curva de desarrollo en esta ejecucion:

| Epoca | Paso | Loss | macro-F1(3) dev | macro-F1(5) dev | Loss dev |
|---|---|---|---|---|---|
| 1 | 353 | 1,2677 | 0,4175 | 0,2505 | 1,285 |
| 2 | 706 | 1,8484 | 0,4625 | 0,2927 | 1,275 |
| 3 | 1059 | 1,1435 | 0,4411 | 0,2899 | 1,1499 |
| 4 | 1412 | 0,7322 | 0,3903 | 0,2590 | 1,3354 |

## Requisitos de hardware
- Inferencia en CPU: el entrenamiento y la medicion se realizaron en CPU con un nucleo (torch 2.16.0+cpu, Python 3.12). El checkpoint pesa 26,6 MB, por lo que cabe en cualquier maquina.
- VRAM estimada: no disponible; por el tamano (6,6 M de parametros) la inferencia puede ejecutarse con el modelo en memoria sin GPU dedicada.
- GPU recomendadas: no disponible. Por el tamano, cualquier GPU consumer es sufficiente, aunque la tarjeta original se produjo en Kaggle con cuatro nucleos de CPU.
- Despliegue: no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI. La carga documentada es mediante PyTorch y el paquete `sovereign_arabic_llm`, reconstruyendo la cabeza desde el checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han encontrado modelos comparables en la informacion proporcionada. El propio autor indica que se trata de un artefacto de escala minima (6,6 M de parametros) y no de un clasificador desplegable.

## Limitaciones y advertencias
- Escala de smoke test: con 6,6 M de parametros, el rendimiento depende casi por completo de la clase MSA; golfo, levantino y magrebi quedan en valores cercanos a cero.
- Clases no medibles: levantino (47 filas de test) y magrebi (2 filas) no producen medidas fiables; un cero en esas clases no equivale a un resultado.
- Dominio limitado: entrenado solo con ArSarcasm-v2 (tweets), no se puede extrapolar a otros dominios o tareas.
- Test no independiente: las 3.000 filas de test son la division que trae ArSarcasm-v2, no un corpus independiente.
- Discrepancia en la division de desarrollo: la ejecucion usa 856/268/65/62/4 = 1.255 filas frente a las 856/268/64/62/4 = 1.254 de la tarjeta, por una implementacion distinta de la division.
- Cifras previas al entrenamiento no comparables entre entornos: dependen del flujo de inicializacion aleatoria (0,2481 frente a 0,1639).
- Diferencia de entorno: torch 2.16.0+cpu con un nucleo, frente a torch 2.11 con cuatro nucleos en Kaggle; la tarjeta original mide una variacion de 0,04 entre entornos.
- Licencia restrictiva: los pesos son propietarios (proprietary-exclusive-movies-ltd), lo que limita su uso comercial sin autorizacion. Los datos de entrenamiento (ArSarcasm-v2) son MIT.
- Contexto de 64 tokens: no admite entradas largas; cualquier texto mas extenso requiere truncado o fragmentacion.
- Riesgo de alucinacion: no aplica como generador; el riesgo es de etiquetado erroneo en clases minoritarias.

## Enlaces
- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-trained-mrex-sovereign-small-dialect-wce-s1-repro-20261225
- Modelo de referencia: `ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1` (tarjeta del 2026-12-16; URL no proporcionada en la informacion disponible).
- Dataset ArSarcasm-v2 (licencia MIT; URL no proporcionada en la informacion disponible).
