# ambitionmagician/qwen3vl-235b-primer

## Resumen

Qwen3-VL-235B-primer es una conversión a GGUF y recuantización de Qwen3-VL-235B-A22B-Instruct, el modelo multimodal de visión y lenguaje de Alibaba Cloud. El repositorio lo publica ambitionmagician (Dr. Brent Allen Jensen, Radical Blueprinting Research) dentro de su programa "Shrinking Giants", orientado a ejecutar modelos de escala frontera en hardware de estación de trabajo.

El artefacto principal pesa 96,4 GB (frente a los ~471 GB del original y a los 193,0 GB de un build Q6_K estándar), e incluye un proyector de visión separado de 710 MB para su uso con el CLI multimodal de llama.cpp. La motivación práctica es reducir el peso en memoria del modelo hasta niveles compatibles con equipos con 128-256 GB de RAM, manteniendo, según el autor, la misma calidad en un conjunto de prueba de cinco prompts.

El modelo base es un transformer multimodal de 235.093.634.560 parámetros totales con arquitectura de mezcla de expertos (la nomenclatura A22B indica aproximadamente 22.000 millones de parámetros activos). Se distribuye bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) con mezcla de expertos, segun nomenclatura del modelo base Qwen3-VL-235B-A22B-Instruct |
| Parametros totales | 235.093.634.560 |
| Parametros activos | No disponible en detalle; el nombre del modelo base (A22B) sugiere ~22.000 millones activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: esquema mixto dinamico con calibracion por importancia (imatrix), tensores de router en F16; proyector de vision en Q6_K |
| Idiomas soportados | Ingles (segun etiqueta `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo principal de 96.439.917.824 bytes + proyector mmproj de 709.896.256 bytes |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base; es una derivada cuantizada de Qwen/Qwen3-VL-235B-A22B-Instruct, por lo que los datos de preentrenamiento, composicion del dataset y fases de RLHF/DPO no estan disponibles en la informacion proporcionada.

La innovacion tecnica del artefacto es la metodologia de recuantizacion: conversión a GGUF con un esquema de precision mixta dinamica calibrado por importancia (imatrix), fijando los tensores de router en F16 para preservar la seleccion de expertos del MoE. El proyector de vision se distribuye en un archivo sidecar independiente que se empareja con el GGUF del lenguaje mediante el CLI multimodal de llama.cpp (`llama-mtmd-cli`). El autor reporta una comparativa A/B de cinco prompts (problema matematico, silogismo logico, generacion de codigo, resumen y descripcion de imagen con lectura de texto manuscrito) con 5/5 aciertos tanto en esta cuantizacion de 96,4 GB como en un build Q6_K de 193,0 GB, sin perdida de calidad medible en esa bateria.

## Capacidades

- Generacion de texto conversacional en formato multirrunda (`conversational`).
- Razonamiento y resolucion de problemas logicos y matematicos basicos, segun los probes reportados por el autor.
- Generacion de codigo (el ejemplo probado es la funcion `fib`).
- Comprension de imagenes: descripcion de fotografias y lectura de texto manuscrito presente en la imagen.
- Modo imagen-texto a texto (`image-text-to-text`) mediante el proyector de vision sidecar.
- Compatible con tool calling y modo agente: no disponible como verificado en este artefacto; las capacidades del modelo base no se detallan en la model card.
- Idiomas: ingles como unico idioma declarado.

## Casos de uso

- Procesamiento documental local: digitalizar fotografias de documentos con texto manuscrito o impreso y extraer su contenido en texto, aprovechando el proyector de vision emparejado con el GGUF del lenguaje.
- Analisis de imagenes en entornos sin conexion: en despliegues con requisitos de privacidad donde las imagenes no pueden salir de la estacion de trabajo, el modelo se ejecuta integramente en local con llama.cpp.
- Generacion de codigo asistida en un puesto de desarrollo: el modelo puede producir funciones y fragmentos de codigo a partir de descripciones en lenguaje natural, segun el probe de generacion de la funcion `fib`.
- Investigacion y educacion en IA: el repositorio del autor declara explicitamente su uso para investigacion local y educacion, sirviendo como banco de pruebas de cuantizacion de modelos de gran escala.
- Evaluacion de tecnicas de compresion: util como referencia practica para quienes estudian metodologias de recuantizacion con imatrix y precision mixta frente a cuantizaciones uniformes tipo Q6_K.
- Asistente conversacional de proposito general en ingles en una estacion de trabajo con suficiente RAM (>=128 GB), con contexto suficiente para tareas de varias interrupciones; la ventana exacta no esta declarada.
- Clasificacion y resumen de material visual: resumir el contenido de una imagen o de un conjunto de capturas en una frase con preservacion de hechos, segun el probe de resumen reportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica comparativa publicada es la prueba A/B del autor sobre cinco prompts, con resultado 5/5 en ambas cuantizaciones:

| Prueba | Primer (96,4 GB) | Q6_K (193,0 GB) |
|---|---|---|
| Problema matematico de enunciado | Correcto (100 km/h) | Correcto (100 km/h) |
| Silogismo logico | Correcto | Correcto |
| Generacion de codigo (`fib`) | Correcto | Correcto, codigo identico |
| Resumen en una frase | Todos los hechos preservados | Todos los hechos preservados |
| Vision (descripcion de foto con texto manuscrito) | Correcto | Correcto |

Hardware de la prueba: HP Z440, Xeon E5-1650 v3, 256 GB de RAM, `llama-mtmd-cli`.

## Requisitos de hardware

- VRAM/RAM: el archivo principal ocupa 96,44 GB, mas 0,71 GB del proyector; se requiere una maquina con al menos ~100 GB de memoria disponible para cargar el modelo. El autor indica explicitamente que hace falta una estacion de trabajo con RAM suficiente para el archivo de 96,4 GB.
- El autor lo ejecuta en CPU con 256 GB de RAM (Xeon E5-1650 v3), por lo que el modelo no necesita GPU para funcionar, aunque el rendimiento sera bajo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Con 96,4 GB de pesos, no cabe en GPU de consumo (RTX 4090 con 24 GB es insuficiente); requeriria como minimo varias GPU profesionales (A100 80 GB, H100 80 GB) o inferencia con capas descargadas a RAM.
- Despliegue: llama.cpp, mediante el CLI multimodal `llama-mtmd-cli -m qwen3vl_235b_final --mmproj mmproj_qwen3vl_235b_q6k -p "Describe this image."`. No se declaran soporte verificado de vLLM, TGI ni Ollama en esta model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-235B-A22B-Instruct (original) | 235.093.634.560 | No disponible | Safetensors (original) | Apache 2.0 | Hugging Face |
| Build GGUF Q6_K (comparacion del autor) | 235.093.634.560 | No disponible | GGUF, 193,0 GB | Apache 2.0 | Referencia en la model card |
| Qwen3-VL-235B-primer (este) | 235.093.634.560 | No disponible | GGUF, 96,4 GB + 0,71 GB mmproj | Apache 2.0 | Hugging Face |

Alternativas de menor tamano de la familia Qwen3-VL: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede ser fluido y equivocarse igual que cualquier modelo de lenguaje, y recomienda verificar cualquier informacion critica contra fuentes primarias.
- Riesgo de saturacion o degradacion en tareas no cubiertas por los cinco prompts de prueba; la bateria de evaluacion es muy reducida y no sustituye a benchmarks estandarizados.
- La model card solo declara ingles como idioma soportado; no hay evidencia de calidad multilingue en castellano.
- Longitud de contexto oficial no declarada en esta cuantizacion; no asumir la del modelo base sin verificacion.
- Licencia Apache 2.0 heredada del modelo base; el artefacto es una derivada cuantizada con cambios limitados a la conversion GGUF y a la recuantizacion de precision mixta.
- Requisito de memoria elevado (~100 GB) para cargar el archivo, incompatibilidad practica con GPU de consumo individuales y dependencia de compilaciones recientes de llama.cpp con soporte multimodal (mmproj).
- Sesgos conocidos del modelo: no disponibles en la informacion proporcionada.
- El proyector de vision es un archivo separado; omitirlo desactiva por completo las capacidades de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/qwen3vl-235b-primer
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-235B-A22B-Instruct
- Tienda del autor (kits Pro y material adicional): https://drbrentallenjensen.gumroad.com
