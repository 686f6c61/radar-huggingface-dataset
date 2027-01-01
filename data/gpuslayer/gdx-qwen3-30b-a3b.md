# gpuslayer/GDX-Qwen3-30B-A3B

## Resumen

GDX-Qwen3-30B-A3B es un paquete de dos modelos auxiliares desarrollado por gpuslayer que acelera la inferencia de Qwen3-30B-A3B (un modelo MoE de 30B de Qwen) en llama.cpp. No es un modelo de generacion de texto por si mismo: contiene una cabeza de borrador EAGLE-3 ("Leader") de unos 145M de parametros que predice el siguiente token para decodificacion especulativa, y un pequeno MLP ("Evictor") de 19 MB que decide que expertos permanecen en la cache de VRAM cuando el modelo MoE no cabe entero en la GPU.

El problema que resuelve es el cuello de botella de memoria y velocidad al ejecutar un MoE de 30B en hardware modesto. Segun el autor, con el Leader activo el modelo alcanza unos 94 tok/s en una RTX 3050 de 8 GB con el cuantizado UD-Q3_K_XL, frente a 79,5 tok/s sin borrador especulativo, manteniendo la salida identica al modelo objetivo. El Evictor aporta entre un 3,4% y un 4,6% adicional al mejorar la tasa de acierto de la cache de expertos.

La relevancia actual es practica: permite ejecutar un MoE de 30B en GPU de consumo con latencias de decenas de tokens por segundo, sin cambiar la calidad de las respuestas, usando unicamente componentes de licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza EAGLE-3 de 1 capa decoder (draft head) + MLP Evictor para cache de expertos; modelo objetivo: Qwen3-30B-A3B (MoE) |
| Parametros totales | 145.267.968 (metadatos del Hub; ~145M en el Leader) |
| Parametros activos | No aplica (no es MoE el borrador); el objetivo Qwen3-30B-A3B es MoE |
| Longitud de contexto | No disponible (heredada del objetivo Qwen3-30B-A3B) |
| Tipos de cuantizacion | Q5_K_M (lanzamiento por defecto), BF16, Q8_0 (Evictor); safetensors en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Leader y Evictor), safetensors (carpeta hf-format), .gpn (Evictor en formato GDX) |

Tamano del repositorio: 0,7 GB. Ficheros: Leader Q5_K_M (100 MB), Leader BF16 (297 MB), hf-format/model.safetensors (291 MB), Evictor N8 Q8_0 (18,97 MB).

## Arquitectura y entrenamiento

El Leader sigue la arquitectura EAGLE-3 partiendo de AngelSlim/Qwen3-a3B_eagle3: una capa decoder con tamaño oculto 2048 y un vocabulario de borrador de 32.000 tokens. Toma como entrada los estados ocultos del modelo objetivo en las capas 2, 24 y 45, registrados por llama.cpp, y predice el siguiente token greedy del modelo cuantizado real (no de la referencia), de modo que el borrador se ajusta al Qwen3-30B-A3B que realmente se ejecuta en produccion. El entrenamiento se realizo en dos fases sobre 3.566 secuencias: respuestas del propio objetivo a prompts de UltraChat y Magicoder-Evol-Instruct (2.000 conversacion, 1.000 codigo), alrededor de la mitad con modo de razonamiento (etiquetas think), mas respuestas de referencia re-etiquetadas con los tokens greedy del objetivo. Fase 1: 2 epocas sobre features del objetivo Q4_K_M; fase 2: 2 epocas sobre features Q3+Q4 con 3 pasos encadenados de borrador, learning rate 2e-4 con decaimiento coseno. Todo se entreno en la RTX 3050 de 8 GB en unos 68 minutos para la fase 2.

El Evictor es un MLP de 19 MB que predice, para cada una de las 48 capas x 128 expertos de Qwen3-30B-A3B, si el experto se usara en los proximos 8 pasos de verificacion. Sus entradas son las activaciones de capa 2/24/45 del token anterior y dos embeddings de token; se ejecuta una vez por pasada de verificacion. No altera el resultado del modelo: solo influye en que copias de expertos se mantienen en VRAM.

## Capacidades

- Decodificacion especulativa EAGLE-3 para acelerar la generacion de Qwen3-30B-A3B en llama.cpp, con aceptacion de borrador de 0,71 en el benchmark de velocidad y 0,83 en tareas de evaluacion.
- Preserva la salida exacta del modelo objetivo: el Leader solo cambia la velocidad, no el contenido generado.
- Modelo de borrador entrenado especificamente sobre las salidas greedy de los cuantizados Q4_K_M y UD-Q3_K_XL del objetivo, por lo que es mas efectivo con esos cuantizados que un borrador generico.
- Gestion de cache de expertos en VRAM mediante el Evictor, con prediccion a 8 pasos de verificacion.
- Compatible con `llama-server` y con el servidor/gestion `gdx` (interfaz de chat web con contador de tok/s en vivo).
- Soporte de modo de razonamiento (el entrenamiento cubre aproximadamente la mitad con etiquetas think) heredado del objetivo Qwen3-30B-A3B.
- No realiza generacion de texto por si mismo; es un componente auxiliar que requiere el objetivo Qwen3-30B-A3B.

## Casos de uso

- Inferir Qwen3-30B-A3B en GPU de consumo (por ejemplo RTX 3050 de 8 GB): el Leader eleva el rendimiento de 79,5 a 94-95 tok/s manteniendo los 6 expertos por token y una cache de expertos de 5,3 GB en VRAM, lo que hace viable ejecutar un MoE de 30B en portatil o escritorio.
- Despliegue de chat interactivo autoalojado: combinando `gdx chat` con `llama-server` y el Leader, se obtiene una interfaz web local con contador de tok/s y latencia cercana a 94 tok/s con decodificacion greedy.
- Servicios de codigo asistido de baja latencia: con aceptacion de borrador del 0,71-0,83 y un rendimiento de HumanEval reportado de 90,2 sobre el objetivo Q3, es adecuado para completado de codigo interactivo en entornos locales.
- Servidores multiusuario con memoria ajustada: el Evictor permite fijar caches de expertos de 4700-5000 MiB con ganancias del 3,4-4,6% en tok/s, util cuando la VRAM es la restriccion dominante.
- Pipelines de evaluacion y benchmarking de modelos cuantizados: el Leader esta ajustado a las salidas greedy de los GGUF Q4 y Q3, por lo que reproducir tareas como GSM8K o MATH-500 con el objetivo Q3 sin degradacion significativa respecto al Q4 con 8 expertos.
- Ajuste de configuraciones de decodificacion especulativa en llama.cpp: sirve como referencia para probar `--spec-draft-n-max` 1, 2 o 3 segun coste de verificacion en la GPU (el autor midio 93-95 tok/s con 1 borrador frente a 90,5 con 2).
- Integracion en herramientas derivadas de GDX para Windows y Linux mediante `gdx install` (descarga el servidor, el modelo objetivo y el Leader con comprobacion SHA-256).

## Benchmarks y rendimiento

Pruebas del autor en RTX 3050 8 GB, i7-11700KF, 32 GB DDR4, PCIe 4.0 x8, objetivo Qwen3-30B-A3B UD-Q3_K_XL, 6 expertos por token, cache de expertos 5,3 GB en VRAM, decodificacion greedy:

| Configuracion | tok/s | Aceptacion de borrador |
|---|---|---|
| Sin cabeza de borrador | 79,5 | - |
| Este Leader, 1 borrador por paso | 93-95 | 0,71 (velocidad), 0,83 (evaluacion) |
| Este Leader, 2 borradores por paso | 90,5 | 0,55 |

Comparativa con la cabeza original AngelSlim (configuracion anterior, 3 borradores por paso): aceptacion 32% → 42%, rendimiento 48,4 → 55,7 tok/s; media de tokens aceptados por pasada en modo offline con 2 borradores: 2,10 → 2,23.

Puntuaciones de tareas con este Leader sobre el objetivo Q3 (segun los benchmarks de GDX):

| Tarea | Puntuacion (objetivo Q3) |
|---|---|
| GSM8K | 94,5 |
| MATH-500 | 83,3 |
| HumanEval | 90,2 |
| ARC-C | 90,8 |

El autor indica que estos resultados coinciden con el objetivo Q4_K_M con 8 expertos dentro del margen de ruido.

Evictor (mismas condiciones, 5 ejecuciones intercaladas por ajuste, 512 tokens, greedy):

| Prompts | Cache de expertos | Sin Evictor | Con Evictor | Cambio |
|---|---|---|---|---|
| Speed bench | 5000 MiB | 91,75 | 96,00 | +4,6% |
| Speed bench | 4700 MiB | 89,71 | 93,82 | +4,6% |
| Unseen prompts | 5000 MiB | 89,48 | 92,72 | +3,6% |
| Unseen prompts | 4700 MiB | 86,47 | 89,41 | +3,4% |

## Requisitos de hardware

- VRAM estimada para el Leader: 100 MB (Q5_K_M) o 297 MB (BF16) en formato GGUF; en hf-format 291 MB en safetensors. El Evictor ocupa 18 MiB adicionales de VRAM.
- Modo de referencia (el que se midio): RTX 3050 de 8 GB con objetivo UD-Q3_K_XL, 6 expertos por token y 5,3 GB de cache de expertos de P30B en VRAM.
- Cabe en GPU de consumo: si, segun el autor en una RTX 3050 de 8 GB a unos 94 tok/s.
- GPU recomendadas: no se han publicado recomendaciones especificas; el unico hardware probado es la RTX 3050 de 8 GB con i7-11700KF y 32 GB DDR4.
- Opciones de despliegue: llama.cpp (build con soporte EAGLE-3) con `llama-server -m <objetivo> -ngl 99 -md <Leader> -ngld 99 --spec-type draft-eagle3 --spec-draft-n-max 1`, y el servidor GDX (`gdx install`, `gdx chat`, `gdx serve --evict`). El Evictor en formato `.gpn` no es GGUF y solo lo consume GDX.
- Latencia y throughput: 93-95 tok/s con 1 borrador y 90,5 tok/s con 2 en la RTX 3050; con Evictor y cache de 5000 MiB se alcanzan 96,00 tok/s.
- Sharding y offload: todos los expertos viven en RAM del sistema y solo los mas usados en la cache de VRAM; el Evictor solo cambia que copias permanecen en VRAM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GDX-Qwen3-30B-A3B (este) | Cabeza EAGLE-3 + Evictor MLP para Qwen3-30B-A3B | ~145M (Leader) + 19 MB (Evictor) | No disponible | 93-95 tok/s en RTX 3050 8 GB con objetivo Q3 | Apache 2.0 | GGUF, safetensors, .gpn |
| AngelSlim/Qwen3-a3B_eagle3 | Cabeza EAGLE-3 generica para Qwen3 | ~145M | No disponible | 32% aceptacion / 48,4 tok/s en la configuracion comparada | No disponible en la informacion | Formatos AngelSlim/EAGLE-3 Hub |
| Qwen/Qwen3-30B-A3B (objetivo) | Modelo MoE | 30B totales, ~3B activos | No disponible | No disponible (no se proporcionan benchmarks propios) | No disponible en la informacion | GGUF vía llama.cpp |
| Otras cabezas EAGLE-3 para LLM grandes | Draft heads genericas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo utilizable de forma autonoma: la generacion se delega en Qwen3-30B-A3B; sin el objetivo, el Leader no produce texto.
- Solo funciona con objetivos Qwen3-30B-A3B cuantizados Q4_K_M o UD-Q3_K_XL (o muy cercanos) en llama.cpp; la aceptacion baja a 0,55 con 2 borradores por paso, lo que indica fuerte dependencia del coste de verificacion.
- El repositorio producto (este paquete) no incluye benchmarks de calidad propios: las puntuaciones GSM8K/MATH-500/HumanEval/ARC-C corresponden al objetivo Q3 y se atribuyen a los benchmarks de GDX, no a mediciones independientes.
- El Evictor requiere GDX (`gdx serve --evict`): no es compatible con llama.cpp directo, y su formato `.gpn` no es GGUF.
- El rendimiento de los benchmarks en el autor proviene de una unica configuracion de hardware (RTX 3050 8 GB, i7-11700KF, DDR4, PCIe 4.0 x8); no hay datos de CPU-only ni de GPU de gama alta.
- No hay datos de idiomas soportados ni de sesgos conocidos del Leader; la calidad multilingue dependera enteramente del objetivo.
- Como componente de decodificacion especulativa, su fallo no corrige contenido: la salida sigue siendo la del objetivo, pero el rendimiento puede degradarse si la aceptacion baja.
- Se recomienda verificar los SHA-256 publicados al descargar el Leader y el Evictor, especialmente si se integran en pipelines automatizados.
- Riesgo de alucinacion y sesgos: no medibles de manera independiente para este paquete; heredados del objetivo Qwen3-30B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/gpuslayer/GDX-Qwen3-30B-A3B
- Modelo base en Hub: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Cabeza EAGLE-3 original: https://huggingface.co/AngelSlim/Qwen3-a3B_eagle3
- Repositorio GDX (Goldilox): https://github.com/nathanpi8/gdx
