# davia1337/Fonlume-3-Scale-3B

## Resumen

Fonlume 3 Scale 3B es un adaptador LoRA experimental publicado por el usuario davia1337 sobre el modelo base Nanbeige/Nanbeige4.3-3B. Su propósito es la edición y limpieza de texto dictado en portugues de Brasil e ingles, no el reconocimiento de voz: el modelo recibe una transcripcion y devuelve una version corregida, pero no captura audio ni transcribe. Se distribuye en formato MLX para Apple Silicon y esta pensado como material de revision, no como sustituto automatico del texto original.

El checkpoint empaquetado corresponde al paso 967 de la fase Scale C3, con 104.921 pares sinteticos distintos vistos durante el entrenamiento. El propio autor advierte que el paso completo empeoro la perdida de validacion respecto al adaptador de partida (Fonlume 3 Refine C2): el minimo observado se dio en el paso 64 (entropia cruzada de 0,12119) y el paquete final registra 0,13769. Por tanto, este artefacto documenta el resultado de la mezcla completa, pero no constituye una mejora demostrada sobre C2.

La relevancia es acotada y de caracter diagnostico: ilustra el comportamiento de un adaptador pequeno (3B) especializado en edicion de dictado bilingue, con resultados publicados y reproducibles mediante un scorer externo. La licencia apache-2.0 y el soporte de MLX lo hacen accesible en hardware de consumo Apple, aunque su rendimiento medido en ingles queda por debajo del checkpoint anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B) con adaptador LoRA; pesos en formato MLX |
| Parametros totales | 3B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete se distribuye en MLX; no se detallan variantes) |
| Idiomas soportados | portugues de Brasil (pt) e ingles (en); algunos ejemplos de replay mezclan idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (libreria mlx); safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Nanbeige4.3-3B, un transformer de 3.000 millones de parametros. El entrenamiento de la fase C3 anadio 102.400 pares sinteticos y 5.824 entradas de replay sobre el adaptador Refine C2. El generador bilingue creo pares originales con semilla 17731: 51.200 ejemplos por idioma, que cubren 64 situaciones, 30 patrones de frase y cinco patrones de concordancia por lengua, con entre 6 y 22 palabras separadas por espacios por lado. De ellos, 12.800 son controles limpios que exigen copia exacta; el resto incluye correcciones explicitas, falsos arranques y repeticiones. La mezcla completa de C3 contiene 104.921 pares distintos de entrada y objetivo.

El entrenamiento se ejecuto en una NVIDIA H200 NVL con BF16 sobre CUDA y generacion greedy con el modo de razonamiento desactivado (etiquetas think desactivadas). El log registra 10 checkpoints de validacion; la metrica es el logaritmo negativo medio de verosimilitud por token supervisado, incluido el token final. La perdida subio en todos los checkpoints registrados despues del paso 64, lo que el autor interpreta como un ajuste reducido a la mezcla anterior, sin poder aislar el efecto de los ejemplos sinteticos, del optimizador o de los cambios de gradiente. El conjunto de validacion reutilizado son 120 pares de desarrollo (20 de Compose, 36 estrictos y 64 de Barali) consultados repetidamente, por lo que no sirven como medida independiente; el split de 1.024 filas del nuevo dataset bilingue no se uso durante el entrenamiento ni en la evaluacion de checkpoints.

## Capacidades

- Edicion y limpieza de texto dictado en portugues de Brasil e ingles: correccion de puntuacion, concordancia, nombres y cifras a partir de una transcripcion.
- Manejo de correcciones explicitas del hablante, falsos arranques y repeticiones dentro de la entrada.
- Preservacion de entradas limpias: en el conjunto de prueba, 113 de 184 entradas limpias se conservaron exactamente (61,41%).
- Generacion de texto general heredada del modelo base (pipeline text-generation).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a pt-BR e ingles; no se documenta soporte de otras lenguas.
- Modo de razonamiento (thinking): el benchmark se ejecuto con thinking desactivado; no se documenta un modo thinking activo.
- Vision y audio: no disponibles; no incluye reconocimiento de voz ni captura de microfono.

## Casos de uso

- Revision de transcripciones de dictado en portugues de Brasil: el modelo recibe la transcripcion y propone una version corregida que el usuario revisa; encaja en flujos donde el texto original permanece visible y la sugerencia no se inserta automaticamente.
- Limpieza de notas de voz en ingles para documentacion interna: util para normalizar puntuacion y concordancia en borradores, siempre con revision humana dado el porcentaje de entradas limpias alteradas (71 casos en el benchmark).
- Preprocesado de subtitulos o actas generadas por ASR: el adaptador puede corregir nombres y cifras mal transcritos, aunque el autor advierte que no debe insertar ni enviar texto generado de forma automatica.
- Prototipado en Apple Silicon: al distribuirse en MLX, permite probar el flujo de edicion de dictado en un Mac sin GPU dedicada, con fines de evaluacion.
- Investigacion sobre adaptadores LoRA pequenos: sirve como caso documentado de curva de entrenamiento con perdida de validacion creciente y de evaluacion con scorer externo reproducible.
- Evaluacion comparativa de checkpoints: los artefactos de benchmark publicados (c3-public.json, c2-public.json) permiten reproducir la comparacion entre C2 y C3 con los mismos hashes de referencia.
- Filtrado de correcciones en entornos de accesibilidad: apoyo a usuarios que dictan y necesitan una propuesta de texto limpio antes de confirmar, manteniendo el original en pantalla.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 374 ejemplos de ingles escritos por el propio autor, con el mismo scorer y hashes de referencia para ambas ejecuciones (BF16 sobre CUDA, generacion greedy, thinking desactivado):

| Medida | Refine C2, paso 704 | Scale C3, paso 967 |
|---|---:|---:|
| Entrada limpia preservada exactamente | 122 / 184 (66,30%) | 113 / 184 (61,41%) |
| Edicion requerida coincidente exacta | 47 / 190 (24,74%) | 43 / 190 (22,63%) |
| Entrada limpia preservada, diferencias cosmeticas permitidas | 143 / 184 (77,72%) | 133 / 184 (72,28%) |
| Edicion requerida coincidente, diferencias cosmeticas permitidas | 59 / 190 (31,05%) | 56 / 190 (29,47%) |
| Flags de dano (menor es mejor) | 82 / 374 (21,93%) | 92 / 374 (24,60%) |
| Ocurrencias de palabras faltantes (menor es mejor) | 2.353 | 2.080 |

Curva de validacion de C3 (entropia cruzada, menor es mejor):

| Checkpoint | Entradas vistas en C3 | Entropia cruzada de validacion |
|---|---:|---:|
| Inicializacion C2 en esta ejecucion | 0 | 0,12271 |
| Paso 64, minimo observado | 7.168 | 0,12119 |
| Paso 512 | 57.264 | 0,13039 |
| Paso 967, empaquetado | 108.224 | 0,13769 |

Un flag de dano indica que la salida omitio al menos una ocurrencia de palabra presente tanto en la fuente como en el texto esperado; una reformulacion puede dispararlo. La medida no verifica el significado ni detecta todas las afirmaciones erroneas. C3 cambio 71 entradas que deberian haber quedado intactas; de sus 218 fallos estrictos, el scorer conto 185 diferencias sustantivas y 33 cosmeticas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete esta orientado a MLX sobre Apple Silicon, no a CUDA en produccion.
- GPU recomendadas: el entrenamiento se ejecuto en una NVIDIA H200 NVL; para inferencia no se documentan GPU concretas.
- Cabe en GPU de consumo: el modelo base de 3B es compatible con GPUs de consumo en cuantizaciones de 4-8 bits, pero no se publican variantes cuantizadas de este adaptador.
- Opciones de despliegue: libreria mlx (Apple Silicon). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fonlume 3 Scale 3B (este) | 3B + LoRA | no disponible | Edicion de dictado pt-BR/en, MLX | apache-2.0 | Hugging Face |
| Fonlume 3 Refine 3B | 3B + LoRA | no disponible | Edicion de dictado pt-BR/en, checkpoint C2 | apache-2.0 | Hugging Face |
| Nanbeige4.3-3B | 3B | no disponible | Modelo base de generacion de texto | no disponible en la informacion | Hugging Face |

La comparacion directa con C2 muestra que Scale C3 preserva menos entradas limpias y acierta menos ediciones requeridas, aunque reduce el total de palabras faltantes (2.080 frente a 2.353). No se dispone de datos de otros modelos de limpieza de dictado en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint empaquetado no supera al adaptador de partida: la perdida de validacion sube desde el paso 64 y el autor no lo recomienda como reemplazo de C2.
- El conjunto de validacion de 120 pares se consulto repetidamente y no sirve como medida independiente de calidad.
- El benchmark de ingles usa ejemplos escritos por el propio autor y comparte personas ficticias con el pool de replay; es un diagnostico, no una validacion en hablantes nuevos.
- No hay evaluacion publicada en portugues, en entrada mezclada de idiomas ni en inferencia cuantizada en Mac.
- Riesgo de dano al contenido: 92 de 374 casos con flags de dano y 71 entradas limpias alteradas que deberian haber quedado intactas.
- Riesgo de alucinacion y de compromisos erroneos: el scorer no verifica significado ni detecta todas las afirmaciones incorrectas.
- Uso previsto restringido a revision: el autor indica mantener el original visible y no insertar, ejecutar ni enviar texto generado automaticamente.
- No incluye reconocimiento de voz ni captura de microfono; requiere una transcripcion previa.
- Idiomas limitados a portugues de Brasil e ingles; sin soporte documentado de otras lenguas.
- Licencia apache-2.0 permite uso comercial, pero el estado experimental y los resultados negativos desaconsejan su uso en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Fonlume-3-Scale-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Checkpoint anterior Refine C2: https://huggingface.co/davia1337/Fonlume-3-Refine-3B
- Dataset bilingue: https://huggingface.co/datasets/davia1337/Fonlume-3-Bilingual-102K
- Dataset de mensajes: https://huggingface.co/datasets/davia1337/Fonlume-3-Messages
- Dataset NexoCorpus: https://huggingface.co/datasets/davia1337/NexoCorpus
- Log de entrenamiento C3: benchmarks/c3-training.json (en el repositorio del modelo)
- Agregados C3: benchmarks/c3-public.json (en el repositorio del modelo)
- Agregados C2: https://huggingface.co/davia1337/Fonlume-3-Refine-3B/blob/main/benchmarks/c2-public.json
- Generador bilingue: https://github.com/davi-1337/nexo-model/tree/47fbedc378d6ded6b2234f0ca821f9422948cc4b/lab/bilingual
- Receta de preparacion C2: https://github.com/davi-1337/nexo-model/blob/84e1775324878d313727cced65a7dbb18f8cb4a8/lab/compose/cuda_data.py
- Generacion en CUDA: https://github.com/davi-1337/nexo-model/blob/47fbedc378d6ded6b2234f0ca821f9422948cc4b/lab/linux/nanbeige/grade_cuda.py
- Wrapper de scoring: https://github.com/davi-1337/nexo-model/blob/47fbedc378d6ded6b2234f0ca821f9422948cc4b/lab/compose/score_public.py
- Conjunto y scorer de Dictation Cleanup: https://github.com/AbhishekBarali/dictation-cleanup-dataset/tree/a587a62960bc40b24c717c2524d03062c9208ffa
