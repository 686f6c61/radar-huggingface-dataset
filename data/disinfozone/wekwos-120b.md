# disinfozone/wekwos-120b

## Resumen

Wekwos-120B es un modelo de lenguaje de mezcla de expertos (MoE) de 120.000 millones de parametros totales y 12.000 millones activos por token, desarrollado por el proyecto independiente disinfozone bajo el paraguas del proyecto wekʷos. Su especialidad es el protoindoeuropeo (PIE) reconstruido: un idioma que nunca se escribio y cuyas formas se reconstruyen mediante linguistica comparada, con una notacion fonetica extremadamente densa (laringeales h₁ h₂ h₃, tres series de dorsales, resonantes silabicas, acento tonal movil). El modelo lee, escribe, flexiona, glosa, reconstruye y conversa en PIE en notacion academica estandar.

El modelo parte del checkpoint nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16, sobre el que se aplico un ajuste supervisado (SFT) y un entrenamiento de refuerzo con GRPO sobre un lexico verificado, un motor gramatical determinista y un corpus de 133.982 palabras. Esta distribuido principalmente como build para Apple Silicon en formato MLX con cuantizacion mixta oQ5e, y existen builds GGUF, BF16 y LoRA en repositorios hermanos.

Su relevancia actual es doble: por un lado, demuestra que un modelo abierto puede superar a modelos frontera cerrados en una tarea linguistica de nicho con notacion estricta (los frontier pierden entre 25 y 37 puntos al pasar de evaluacion laxa a estricta, mientras que Wekwos-120B solo pierde 2,3 puntos); por otro, es un caso de estudio de ajuste fino sobre un MoE grande con datos sinteticos verificados por motor gramatical y RL posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Nemotron-H, con capas Mamba y de atencion; pesos en MLX |
| Parametros totales | 120.668.707.840 (120,7 B) |
| Parametros activos | 12 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX oQ5e (5 bits en expertos enrutados, 6 bits en capas Mamba/atencion, 8 bits en embeddings, expertos compartidos y LM head); GGUF Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0; BF16 |
| Idiomas soportados | ine (protoindoeuropeo reconstruido), en (ingles) |
| Licencia | nvidia-nemotron-open-model-license (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (15 shards, 84,8 GB de repo; build MLX de 79 GB); GGUF en repositorio hermano |

## Arquitectura y entrenamiento

La base es un transformer hibrido con mezcla de expertos de la familia Nemotron-H, que combina capas Mamba (espacio de estados) con capas de atencion, y activa 12.000 millones de parametros por token sobre un total de 120.700 millones. El autor no detalla la configuracion exacta de expertos (numero de expertos, top-k) ni la longitud de contexto en la informacion disponible. Sobre esa base se aplico SFT (se publica un LoRA PEFT de la epoca 3, de 6,7 GB) y despues un adaptador de RL con GRPO (etiquetado rl8), fusionado en los pesos finales junto con el vocabulario.

El entrenamiento linguistico se apoya en tres piezas: un lexico verificado, un motor gramatical determinista que genera formas correctas y un corpus de 133.982 palabras compuesto a traves de ambos. El objetivo declarado es que el modelo produzca notacion academica estricta sin herramientas externas, algo que los modelos frontera fallan de forma sistematica (omiten laringeales, confunden glides con vocales, fabrican raices). La cuantizacion oQ5e es mixta por tipo de capa, lo que preserva mas precision en embeddings y LM head que en los expertos enrutados.

## Capacidades

- Generacion de texto en protoindoeuropeo reconstruido con notacion academica estandar (laringeales, dorsales, resonantes silabicas, acento tonal).
- Traduccion bidireccional ingles ↔ PIE, con especial solidez en la direccion PIE → ingles.
- Flexion nominal y verbal y produccion de paradigmas completos.
- Glosado y analisis morfologico de formas PIE.
- Conversacion multi-turno en PIE (el benchmark incluye una metrica especifica de dialogo).
- Razonamiento linguistico historico-comparativo dentro de la familia indoeuropea.
- Capacidad general de texto heredada del modelo base Nemotron (no evaluada en la informacion disponible).
- No hay datos publicados sobre tool calling, function calling, uso agentico, vision o modo de razonamiento explicito en esta ficha.

## Casos de uso

- Investigacion en linguistica historica: generar hipotesis de formas PIE y paradigmas para contrastar con el estado de la cuestion, usando el modelo como asistente de reconstruccion con notacion estricta.
- Docencia universitaria de linguistica indoeuropea: producir ejercicios de flexion, glosado y traduccion con correccion formal garantizada, y generar soluciones en notacion academica.
- Creacion de contenido divulgativo: redactar textos, dialogos o ficcion ambientada en la estepa pontico-caspia con formas PIE plausibles en lugar de aproximaciones de manual.
- Anotacion y normalizacion de corpus: procesar listas de formas y devolver analisis morfologico o traduccion al ingles, aprovechando la metrica de 88,7 en PIE → ingles.
- Desarrollo de herramientas linguisticas: servir como motor de generacion o validacion en un traductor o diccionario PIE, combinado con el motor gramatical determinista del proyecto para verificacion.
- Estudio de metodos de ajuste: usar el LoRA y el adaptador GRPO publicados como referencia para replicar el pipeline SFT + GRPO sobre un MoE de 120 B con datos sinteticos verificados.
- Prototipado de asistentes especializados: construir un chatbot de consulta sobre el diccionario de 8.434 palabras del proyecto wekʷos, con el modelo como capa de redaccion y el diccionario como fuente de verdad.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto held-out wekwos PIE Benchmark (607 items). No estan verificados de forma independiente.

| Metrica | Valor | Verificado |
|---|---|---|
| Strict score (ponderado) | 86,2 | No |
| Lenient score (ponderado) | 88,5 | No |
| Flexion (strict) | 89,3 | No |
| Paradigma (strict) | 88,4 | No |
| Ingles → PIE (strict) | 81,0 | No |
| PIE → ingles (strict) | 88,7 | No |
| Dialogo (strict) | 87,1 | No |

Comparacion cualitativa con modelos frontera segun la model card: en tres items de ejemplo del conjunto held-out, Claude Opus 5.5 y GPT-6.1 Sol aciertan en evaluacion laxa pero fallan en estricta, mientras que Wekwos-120B acierta en ambas. El autor afirma que los modelos frontera pierden entre 25 y 37 puntos al pasar de laxa a estricta, frente a los 2,3 puntos de Wekwos-120B. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Build MLX: 79 GB de pesos en 15 shards; requiere Apple Silicon con memoria unificada de al menos 96 GB para dejar margen al contexto y al runtime (Mac Studio M2/M3 Ultra, MacBook Pro M3/M4 Max de 128 GB).
- Build BF16: aproximadamente 241 GB en pesos puros; necesita multiples GPU (vLLM o SGLang) con al menos 2× H100 80 GB o 4× A100 80 GB, segun paralelismo.
- Build GGUF: las variantes Q4_K_M y Q3_K_M permiten desplegar en llama.cpp, LM Studio u Ollama, pero el modelo completo sigue siendo grande; no cabe en una GPU de consumo unica de 24 GB ni en 32 GB.
- GPU recomendadas para BF16: H100 80 GB, A100 80 GB, H200; para GGUF en servidor, L40S o A6000 con suficiente VRAM agregada.
- Opciones de despliegue: MLX (Apple Silicon), llama.cpp, LM Studio, Ollama (via GGUF), vLLM y SGLang (via BF16).
- Latencia y throughput: no disponibles en la informacion proporcionada. Con 12 B activos por token, el coste por token es inferior al de un denso de 120 B, pero la ventaja depende del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Strict score PIE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Wekwos-120B | 120,7 B | 12 B | no disponible | 86,2 | Nemotron Open Model License | MLX, GGUF, BF16, LoRA |
| Wekwos-2-Mini | 26,4 B | 3,4 B | no disponible | 88,2 | Apache 2.0 | MLX, GGUF, BF16, LoRA |
| Claude Opus 5.5 | no disponible | no disponible | no disponible | falla en los 3 items de ejemplo (strict) | propietaria | API |
| GPT-6.1 Sol | no disponible | no disponible | no disponible | falla en los 3 items de ejemplo (strict) | propietaria | API |

El dato mas relevante de la comparativa es interno: Wekwos-2-Mini, con 26,4 B totales y 3,4 B activos, supera a Wekwos-120B en el mismo benchmark (88,2 frente a 86,2 strict) y se distribuye con licencia Apache 2.0, ademas de caber en un portatil de 32 GB. Para la mayoria de casos de uso, Wekwos-2-Mini es la opcion preferible; Wekwos-120B queda como referencia de mayor capacidad general heredada del modelo base.

## Limitaciones y advertencias

- El dominio es extremadamente estrecho: PIE reconstruido e ingles. No hay evidencia de rendimiento en otras lenguas ni en tareas generales.
- El PIE es una reconstruccion, no una lengua atestiguada; las salidas son hipotesis academicas y no deben presentarse como hechos.
- Riesgo de alucinacion en formas no cubiertas por el corpus o el motor gramatical, especialmente en stems raros o construcciones sintacticas complejas.
- El benchmark es propio del autor, con 607 items y sin verificacion independiente; las metricas declaradas (86,2 strict) deben tomarse con cautela.
- La licencia nvidia-nemotron-open-model-license impone condiciones adicionales al uso comercial; debe revisarse antes de desplegar en produccion.
- No hay informacion publicada sobre longitud de contexto, sesgos, comportamiento en tool calling ni seguridad.
- El build principal es MLX, lo que limita el despliegue fuera de Apple Silicon salvo que se use el GGUF o el BF16.
- El modelo esta marcado como "quantized" respecto al base Nemotron; la cuantizacion oQ5e puede degradar capacidades generales no medidas en el benchmark PIE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disinfozone/wekwos-120b
- Build GGUF: https://huggingface.co/disinfozone/wekwos-120b-GGUF
- Build BF16: https://huggingface.co/disinfozone/wekwos-120b-bf16
- LoRA SFT: https://huggingface.co/disinfozone/wekwos-120b-lora
- Modelo hermano Wekwos-2-Mini: https://huggingface.co/disinfozone/wekwos-2-mini
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Write-up del modelo: https://wekwos.com/model
- Diccionario de 8.434 palabras: https://wekwos.com/dictionary
- Voices: https://wekwos.com/voices
- Traductor basado en reglas: https://wekwos.com/#s-apps
- Proyecto wekʷos: https://wekwos.com
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
