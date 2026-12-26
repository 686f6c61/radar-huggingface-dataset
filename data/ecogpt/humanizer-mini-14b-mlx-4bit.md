# ecogpt/humanizer-mini-14b-MLX-4bit

## Resumen

EcoHuman Mini 14B (MLX 4-bit) es un modelo de generacion de texto de 14,8 mil millones de parametros, de arquitectura densa derivada de Qwen3-14B, especializado en "humanizar" textos: reescribe borradores generados por IA para que suenen a escritura humana manteniendo el mismo registro, voz y estructura de parrafos. Lo desarrolla Karsten Palmer (@karsten-ml) para EcoGPT (ecogpt.com), y se ha obtenido por destilacion one-shot del profesor EcoHuman-1 (122,6B) sobre Qwen/Qwen3-14B.

Su relevancia practica radica en que comprime una capacidad de reescritura que exigia un modelo de 122,6B a un formato de 8,32 GB en 4 bits que corre en Macs Apple Silicon de 16 GB o mas mediante MLX, sin bloques de pensamiento y con un chat template que aplica automaticamente la instruccion de reescritura. Esta publicado en formato solo MLX (safetensors), con licencia propia "mrl" (other) y soporte exclusivamente en ingles.

El repositorio tiene 120 descargas y 1 like en el momento de la consulta, se creo el 20 de diciembre de 2026 y se actualizo el 24 de diciembre de 2026. El modelo base intermedio de la destilacion es ecogpt/humanizer-v195b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (dato de la model card; no se detalla variante de atencion) |
| Parametros totales | 14.800 millones (14,8B, segun la model card; el alcance del recuento no esta verificado en la metadata de Hugging Face) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine (MLX); la model card documenta tambien variantes 8-bit de la misma familia en otros repos |
| Idiomas soportados | Ingles (en) |
| Licencia | "other", con nombre de licencia "mrl" y enlace a LICENSE en el repositorio |
| Formato de pesos | safetensors para MLX (mlx-lm); no se publican GGUF ni otros formatos en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso, y se ha destilado en una sola pasada (one-shot) desde el profesor EcoHuman-1 (122,6B, referenciado como EcoHuman-1-FP8 en la evaluacion) y desde ecogpt/humanizer-v195b. La tarea destilada es la reescritura de borradores para eliminar marcas de texto generado por IA. No se publican datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El artefacto se distribuye cuantizado a 4 bits en formato affine de MLX, con un tamano de pesos de 8,32 GB. El chat template integrado (chat_template.jinja) aplica de forma automatica la instruccion "certificada" de reescritura, de modo que el usuario solo pasa el borrador; ademas, segun la model card, es compatible hacia atras si el usuario ya incluye manualmente la instruccion. El template es de tipo ChatML "no-thinking" (sin etiquetas think), por lo que la respuesta se emite de forma directa. La model card recomienda parametros de decodificacion concretos: temp 0.95, top-p 0.96, min-p 0.020 y max-tokens 1600, junto con KV cache cuantizada a 8 bits mediante --kv-bits 8 y --quantized-kv-start 0.

## Capacidades

- Reescritura de textos en ingles para que suenen a escritura humana, conservando el mismo idioma, voz, registro y punto de vista.
- Salida directa sin fase de razonamiento visible (template sin etiquetas think), orientada a produccion de texto inmediata.
- Preservacion de elementos mecanicos del borrador: segun la evaluacion del autor, el modelo mantiene numeros con una tasa de 0,936 y una ratio de longitud mediana de 0,95x.
- Aplicacion automatica de la instruccion de reescritura via chat template embebido (sin system prompt adicional).
- Compatibilidad con servidores locales compatibles con la API de OpenAI mediante mlx_lm server (Open WebUI, Cursor y otras aplicaciones).
- Capacidades multilingues: solo ingles segun la metadata de idiomas.
- No se documentan tool calling, function calling, uso de agentes, vision, audio ni otras capacidades multimodales.

## Casos de uso

- Edicion de memorandos y correos internos: el modelo reescribe borradores de comunicacion corporativa en ingles conservando numeros y fechas (retencion de numeros de 0,936 en la evaluacion del autor), lo que permite usarlo en flujos donde el dato numerico no puede alterarse.
- Revision de ensayos y prosa academica de estudiantes: la evaluacion del autor incluye prosa academica y ensayos entre los 64 documentos de la suite, y el modelo mantiene la estructura de parrafos, util para reescribir trabajos con un perfil de voz uniforme.
- Redaccion de explicaciones tecnicas: las categorias evaluadas incluyen technical explainers; el modelo reescribe documentacion o articulos tecnicos en ingles sin cambiar el registro.
- Despliegue local en escritorio para escritores y editores: con 8,32 GB de pesos en 4 bits corre en Macs Apple Silicon de 16 GB o mas; la ruta mas sencilla es buscar el ID del repositorio dentro de LM Studio (backend MLX) y pegar el borrador.
- Servidor local con API compatible con OpenAI: mediante mlx_lm server en el puerto 8080 con los parametros certificados (temp 0.95, top-p 0.96, min-p 0.020, max-tokens 1600, kv-bits 8), se integra en clientes como Open WebUI o Cursor para reescribir texto desde otras herramientas.
- Integracion programatica en Python: la API de mlx_lm (load, apply_chat_template, make_sampler, generate) permite insertar la reescritura en pipelines de procesamiento documental siempre que el documento este en ingles.
- Control de calidad de documentos largos en memoria unificada ajustada: con --kv-bits 8 y --quantized-kv-start 0 la cache KV se comprime, reduciendo el uso de RAM para ensayos y memorandos largos en Macs de 16, 24 o 64 GB.
- Deteccion y verificacion asociada: el autor evalua la salida con su propio modelo detector ecogpt/dualdet-v3-9b, por lo que un caso de uso documentado es medir la tasa de aprobacion de los textos reescritos antes de su publicacion.

## Benchmarks y rendimiento

La model card publica una evaluacion sobre una suite de 64 documentos de borradores escritos por IA, estrictamente disjuntos, con pasada unica K=1, puntuados con ecogpt/dualdet-v3-9b (descrito por el autor como sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no como puntuacion de API de terceros en vivo). Las metricas "EcoSlop" indican la tasa de aprobacion frente a los supuestos detectores.

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Fidelidad mecanica | Strict (Joint + Mech) | Ratio de longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor EcoHuman-1-FP8 (122,6B) | 31/64 (48,4 %) | 52/64 (81,2 %) | 31/64 (48,4 %) | 53,1 % | 20,3 % | 0,956x | 0,889 |
| Mini 14B (MLX 4-bit) | 24/64 (37,5 %) | 44/64 (68,8 %) | 24/64 (37,5 %) | 75,0 % | 28,1 % | 0,95x | 0,936 |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Peso del modelo: 8,32 GB en 4 bits affine (tamano del repositorio en Hugging Face: 8,3 GB).
- Memoria recomendada: la model card indica Macs Apple Silicon nativos de 16 GB o mas; el modelo se ha disenado para memoria unificada de Apple (entorno MLX), no para GPU NVIDIA.
- Guia de memoria de la model card para la familia EcoHuman MLX: 16 GB con humanizer-mini-9b-MLX-4bit (5,5 GB de pico, 48,8 tok/s en M5 Pro) o con este 14b-MLX-4bit (5,1-8,3 GB); 24-32 GB con humanizer-mini-27b-MLX-4bit (con --kv-bits 4 --quantized-kv-start 0) o 14b-MLX-8bit (15,2-15,7 GB); 36-48 GB con 27b-MLX-8bit (28,6 GB); 64 GB con humanizer-v195b-MLX-3bit (53,7 GB) o 27b-MLX-8bit.
- No se documenta compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) ni con GPU de consumo en general: la libreria es mlx, asociada a Apple Silicon. No disponible informacion sobre GPUs de consumo no Apple.
- Opciones de despliegue documentadas: mlx_lm generate (CLI), mlx_lm server (servidor local compatible con OpenAI en el puerto 8080), API de Python de mlx_lm y LM Studio con backend MLX en macOS. No se publican pesos GGUF para llama.cpp u Ollama ni configuracion de vLLM o TGI en este repositorio.
- Versiones recomendadas: mlx >= 0.33.0 y mlx-lm >= 0.32.2; la model card menciona mejoras de kernels Metal con hasta 21,3x de reduccion de memoria en atencion de ventana deslizante (PR ml-explore/mlx#5214).
- Rendimiento: solo se cifra un modo de referencia de 48,8 tok/s en un M5 Pro para el modelo hermano de 9B; para este 14B en 4 bits no se comunica throughput ni latencia. No disponible.
- KV cache: se recomienda --kv-bits 8 (o 4) con --quantized-kv-start 0, lo que segun el autor reduce la RAM de la cache KV entre 2 y 4 veces en documentos largos (el valor por defecto de mlx-lm para --quantized-kv-start es 5000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Plataforma | Formato |
|---|---:|---|---|---|---|---|
| ecogpt/humanizer-mini-14b-MLX-4bit (este) | 14,8B densos | No disponible | Humanizacion de texto en ingles, destilado de EcoHuman-1 | other ("mrl") | Apple Silicon MLX | safetensors MLX 4-bit |
| ecogpt/humanizer-v195b (profesor EcoHuman-1) | 122,6B (segun model card) | No disponible | Humanizador de referencia del que deriva este modelo | No disponible | No disponible | No disponible (variante MLX-3bit citada: 53,7 GB) |
| Qwen/Qwen3-14B (modelo base) | ~14B densos | No disponible | LLM generalista multilingue | No disponible | Multiplataforma | safetensors, GGUF y otros |
| ecogpt/humanizer-mini-9b-MLX-4bit y humanizer-mini-27b-MLX-4bit | 9B y 27B | No disponible | Misma tarea de humanizacion en la misma familia | No disponible | Apple Silicon MLX | safetensors MLX 4-bit |

Datos de rendimiento comparativo: solo se dispone de la comparacion frente al profesor de 122,6B en la suite de 64 documentos, con la tabla de la seccion de benchmarks (el Mini 14B obtiene mejor fidelidad mecanica, 75,0 % frente a 53,1 %, y mejor puntuacion estricta, 28,1 % frente a 20,3 %, pero peor tasa de aprobacion individual en el detector). No se muestran numeros comparativos frente a Qwen3-14B sin ajustar ni frente a la familia 9B/27B.

## Limitaciones y advertencias

- La evaluacion del autor usa un detector propio ("surrogate" calibrado, ecogpt/dualdet-v3-9b) y no puntuaciones en vivo de GPTZero 5.0b ni Pangram 4.1; los resultados no son equivalentes a una validacion con APIs de terceros.
- El modelo funciona solo en ingles; no se ha documentado calidad en otros idiomas.
- Tasa de aprobacion conjunta en su suite: 37,5 % (24 de 64 documentos) y puntuacion "Strict" del 28,1 %, lo que implica que la mayoria de los borradores no supera la evaluacion simultanea de deteccion y fidelidad mecanica.
- La fidelidad mecanica global es del 75,0 %: existe un 25 % de casos con incumplimientos en conservacion de longitud, numeros o fechas, o con bucles y basura, por lo que conviene revisar la salida en produccion.
- La licencia "mrl" (other) implica condiciones propias; no se detalla en la informacion disponible si permite uso comercial, modificacion o redistribucion. Hay que leer el archivo LICENSE del repositorio antes de usarlo en produccion.
- No se publica la longitud de contexto; el ejemplo de servidor usa max-tokens 1600 y con la cuantizacion de KV las tareas de documentos muy largos pueden verse limitadas.
- Los pesos son exclusivamente MLX 4-bit; no hay GGUF ni pesos sin cuantizar en este repositorio, lo que restringe el despliegue fuera de Apple Silicon.
- La metadata de Hugging Face recuerda que el recuento de parametros no esta verificado; el tamaño de 14,8B procede de la model card del autor.
- La tarea es reescritura, no generacion libre ni razonamiento: no hay evidencias en la informacion disponible de tool calling, agentes ni capacidades de codigo o matematicas.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de fidelidad semantica (preservacion de significado mas alla de numeros y fechas), solo ratios mecanicos.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Modelo profesor en el mismo espacio: https://huggingface.co/ecogpt/humanizer-v195b
- Detector usado en la evaluacion: https://huggingface.co/ecogpt/dualdet-v3-9b
- Detector en variante MLX 4-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit
- Hermano 9B: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Hermano 14B en 8 bits: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit
- Por confirmar (enlaces citados tal cual aparecen en la informacion proporcionada)
- Hermano 27B en 4 bits: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Hermano 27B en 8 bits: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Profesor en MLX 3 bits: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Perfil del destilador: https://huggingface.co/karsten-ml
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- PR de MLX sobre memoria de atencion de ventana deslizante: https://github.com/ml-explore/mlx/pull/5214
- Sitio del proyecto EcoGPT: https://ecogpt.com/
- EcoGPT (fr): https://ecogpt.com/fr
- EcoGPT (seguimiento de impacto): https://www.ecogpt.co/
- EcoGPT (sobre el proyecto): https://www.ecogpt.co/about
- EcoGPT en ChatGPT Store (enlace hallado en la busqueda web, sin relacion verificada con este modelo): https://chatgpt.com/g/g-674bac0e16e48191a362554505928abe-ecogpt
