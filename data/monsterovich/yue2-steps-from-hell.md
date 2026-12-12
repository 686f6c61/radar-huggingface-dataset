# monsterovich/yue2-steps-from-hell

## Resumen

YuE2 Two Steps From Hell LoRA es un conjunto de dos adaptadores LoRA publicados por el usuario monsterovich sobre el modelo base m-a-p/YuE2-3B, un sistema de generacion de musica de 3.000 millones de parametros. El objetivo del ajuste es desplazar la salida del modelo base hacia musica orquestal cinematografica de trailer epico, en la linea del grupo Two Steps from Hell: orquesta sinfonica masiva, cuerdas heroicas, percusion taiko, metales dramaticos y coros. No se trata de un modelo autonomo, sino de pesos adicionales que requieren el modelo base para funcionar.

La particularidad tecnica del proyecto es que replica la estructura de dos etapas de YuE2 con un adaptador independiente para cada una: un adaptador AR que moldea la planificacion (estructura, melodia y direccion de genero) y un adaptador NAR que moldea el timbre y la textura instrumental. Ambos se entrenaron sobre una biblioteca de pistas completas de estilo trailer orquestal, sin troceado, lo que permite generar temas de duracion completa.

El interes actual del artefacto es acotado pero claro: demuestra como un ajuste fino de bajo rango sobre un modelo de musica abierto puede especializarse en un subgenero muy concreto con un coste de entrenamiento reducido (adaptadores de 35 MB y 140 MB) y con control independiente de la fuerza de cada etapa en tiempo de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el modelo base m-a-p/YuE2-3B (generacion musical en dos etapas: autorregresiva de planificacion y no autorregresiva de decodificacion) |
| Parametros totales | No disponible para los adaptadores; el modelo base es de 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la salida es audio musical; la entrada son prompts de texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors (archivos `lora.safetensors` por adaptador) |

## Arquitectura y entrenamiento

El modelo base YuE2-3B genera musica en dos fases: una etapa autorregresiva que planifica la estructura, la melodia y la direccion de genero, y una etapa no autorregresiva que decodifica el timbre y la textura de audio final. Sobre esa arquitectura, este proyecto entrena un adaptador LoRA por etapa. El adaptador AR (`adapter-ar-195`) usa rango 8 y alpha 8, con 1.200 pasos iniciales sobre 179 pistas y un ajuste posterior de 400 pasos exclusivamente sobre las 16 pistas mas largas, de modo que toda la biblioteca contribuyera al entrenamiento. El adaptador NAR (`adapter-nar-194`) usa rango 32 y alpha 32, con 1.200 pasos sobre 194 pistas completas con `max-frames 9000`.

El conjunto de entrenamiento fue una biblioteca de pistas completas de estilo trailer orquestal de Two Steps from Hell, a 25 fps y sin troceado. La pista mas larga (unos 7,5 minutos, 11.358 frames a 25 fps) se excluyo del adaptador NAR porque el entrenador NAR consume la pista completa en un unico forward pass y esa pista no cabe en una GPU de 8 GB ni entrenando en aislamiento (un solo paso aislado provoca OOM de CUDA). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de musica orquestal cinematografica de estilo trailer epico a partir de prompts de texto descriptivos.
- Control independiente de la fuerza del ajuste en cada etapa mediante escalas LoRA separadas (`ar_scale` y `nar_scale`).
- Generacion de pistas de duracion completa, no solo fragmentos, gracias al entrenamiento sobre pistas enteras.
- Composicion de material original: el modelo no reproduce las pistas de entrenamiento.
- Acepta prompts ricos en instrumentacion y atmosfera (cuerdas, taiko, metales, coros, climax).
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento explicito.

## Casos de uso

- Produccion de trailers y teasers: el adaptador esta entrenado especificamente en el idioma musical de los trailers epicos, por lo que puede generar temas de fondo para montajes audiovisuales sin necesidad de licenciar bibliotecas comerciales.
- Bandas sonoras para videojuegos: permite generar variaciones de musica orquestal heroica para menus, cinematicas o combates, ajustando `ar_scale` y `nar_scale` para modular la intensidad.
- Prototipado rapido en estudios de composicion: un compositor puede generar bocetos de pistas completas y usarlos como referencia antes de orquestar con instrumentos reales o muestras de alta calidad.
- Contenido para creadores y podcasting: generacion de cortinillas y fondos musicales epicos para videos de YouTube o presentaciones, con la ventaja de que el material es original.
- Investigacion en generacion musical: sirve como caso de estudio de ajuste fino de bajo rango sobre modelos de musica de dos etapas, con adaptadores pequenos y reproducibles en hardware modesto.
- Experimentacion con control de estilo: la separacion entre planificacion (AR) y timbre (NAR) permite estudiar como afecta cada etapa al resultado final, algo util en docencia e investigacion sobre modelos generativos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento del adaptador NAR se realizo en una GPU de 8 GB, y la pista mas larga no cupo en esa memoria, lo que da una referencia del orden de magnitud del consumo.
- GPU recomendadas: no disponible. El autor menciona una GPU de 8 GB como limite durante el entrenamiento.
- Cabe en GPU de consumo: si, al menos para el entrenamiento de los adaptadores en una GPU de 8 GB; el modelo base de 3B requiere ademas su propia memoria, no cuantificada en la informacion.
- Opciones de despliegue: el autor usa el codigo de inferencia `yue2_inference` (`YuE2Model.from_pretrained` y `load_lora`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| monsterovich/yue2-steps-from-hell | Adaptadores sobre base de 3B | No disponible | LoRA de estilo trailer epico | No disponible | Hugging Face |
| m-a-p/YuE2-3B | 3B | No disponible | Generacion musical general en dos etapas | No disponible | Hugging Face |
| Otros modelos de generacion musical | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Entrenado sobre una unica biblioteca orquestal epica: la calidad cae fuera de ese registro estilistico y el modelo no recrea las pistas originales, sino que compone material nuevo.
- Dependencia obligatoria del modelo base m-a-p/YuE2-3B; los adaptadores no funcionan por si solos.
- La pista de entrenamiento mas larga (unos 7,5 minutos) no esta cubierta por el adaptador NAR por limitaciones de memoria.
- Riesgo de artefactos auditivos si se sube demasiado `nar_scale`; el autor recomienda mantenerlo entre 0,3 y 0,7 y reducir alpha o la escala si persisten.
- Licencia no especificada: antes de un uso comercial hay que verificar la licencia del modelo base y la de los adaptadores, dato que no aparece en la informacion disponible.
- Sesgos conocidos: no documentados, aunque al entrenarse sobre un unico corpus estilistico cabe esperar un sesgo fuerte hacia ese genero.
- No se documentan capacidades multilingues ni de otro tipo; el sistema esta orientado exclusivamente a generacion musical.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/monsterovich/yue2-steps-from-hell
- Modelo base: https://huggingface.co/m-a-p/YuE2-3B
- Muestra de audio en YouTube: https://www.youtube.com/watch?v=BFg72_IJL8s
