# Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA

## Resumen

Qwen4-35B-A3B-langleak-fix-LoRA es un adaptador LoRA de rango 16 desarrollado por Baguvics para corregir un defecto concreto del modelo base Qwen/Qwen4-35B-A3B: la fuga de caracteres o palabras de un idioma a otro (por ejemplo, un carácter chino o una palabra en ingles insertada en una respuesta escrita en otro idioma). El adaptador se aplica sobre las proyecciones de atencion y de Gated DeltaNet de las 40 capas del modelo base y se entrena con una perdida de preferencia sobre 715 pares de respuestas generadas por el propio modelo, con y sin fuga.

No es un modelo completo, sino un adaptador PEFT que se carga junto al modelo base. Su interes reside en que aborda un problema practico de calidad multilingue documentado publicamente en el repositorio del modelo base, y lo hace con un coste de almacenamiento minimo (44 MB en GGUF F16) y una integracion directa en llama.cpp mediante el flag `--lora`. Esta pensado para combinarse con el LoRA de matriz de salida de LPFchan (v3.1), que corrige la otra mitad del problema.

El estado declarado por el autor es "preview": existe un defecto conocido (a veces escribe nombres de marca en el alfabeto de la respuesta) y esta anunciado un adaptador reentrenado con un conjunto de test sellado antes del entrenamiento. La licencia es Apache 2.0. El adaptador cubre 14 idiomas declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre proyecciones de atencion y Gated DeltaNet del modelo base Qwen4-35B-A3B |
| Parametros totales | 22.179.840 (parametros del adaptador, segun safetensors) |
| Parametros activos | no disponible (el adaptador no es MoE; el modelo base es A3B) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | F16 (GGUF del adaptador); el modelo base se usa en UD-IQ4_XS en las mediciones |
| Idiomas soportados | ru, uk, de, fr, es, hu, el, ar, he, hi, th, ko, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, 32 bits) y GGUF (F16, 44 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre las proyecciones de atencion y de Gated DeltaNet de las 40 capas del modelo base Qwen4-35B-A3B. Se entreno con una perdida de preferencia sobre 715 pares de respuestas del propio modelo, una con fuga de idioma y otra sin ella. El objetivo es penalizar la insercion de caracteres o palabras de otro idioma en respuestas escritas en un idioma distinto.

El proceso de entrenamiento se realizo con Unsloth, que genero el fichero `frozen_tables.json` indicando que tablas del modelo base permanecieron congeladas. El adaptador se exporto a GGUF para su uso en llama.cpp; el autor senala que el conversor une las proyecciones de entrada de Gated DeltaNet por pares y reordena filas y columnas para llama.cpp, y que los 190 modulos PEFT se encontraron en el GGUF con los mismos numeros a 16 bits. No se probo la carga directa con PEFT o Unsloth ni la fusion en los pesos. El adaptador esta pensado para apilarse con el LoRA de matriz de salida de LPFchan v3.1, que corrige la otra mitad del problema.

## Capacidades

- Correccion de fuga de idioma: reduce las respuestas con fuga del 48,7% al 12,4% por si solo y al 3,3% combinado con el LoRA de LPFchan v3.1, sobre 540 respuestas medidas.
- Soporte multilingue en 14 idiomas: ru, uk, de, fr, es, hu, el, ar, he, hi, th, ko, ja, zh.
- Integracion con llama.cpp mediante `--lora`, permitiendo cargar varios adaptadores separados por comas.
- Compatibilidad con el servidor llama.cpp: el endpoint `GET /lora-adapters` lista los adaptadores cargados y su escala.
- Preservacion de tareas de codigo: en HumanEval+ resuelve 148 de 164 tareas frente a 146 del modelo sin adaptador.
- Sin degradacion en tool calling: una prueba de 60 peticiones de llamada a herramientas no muestra diferencias.
- No es un cambio local: el siguiente token mas probable difiere en el 8,1% de las posiciones sobre texto limpio del modelo sin adaptador, incluyendo ingles y codigo.

## Casos de uso

- Atencion al cliente multilingue: el adaptador reduce la aparicion de caracteres o palabras de otro idioma en respuestas generadas en el idioma del cliente, lo que evita respuestas que mezclan alfabetos y resultan confusas en produccion.
- Traduccion y localizacion: al combinarse con el LoRA de LPFchan, baja la tasa de fuga al 3,3%, util en pipelines de traduccion automatica donde una palabra en otro alfabeto rompe la calidad percibida.
- Generacion de contenido en idiomas no latinos: para respuestas en coreano, japones, chino, arabe o hindi, donde la insercion de caracteres de otro sistema de escritura es especialmente visible.
- Asistentes conversacionales multi-turno: mantiene la coherencia de idioma a lo largo de conversaciones largas, aunque el contexto disponible depende del modelo base.
- Despliegue en llama.cpp: se carga con `llama-server` y el flag `--lora`, lo que permite integrarlo en infraestructura existente sin cambiar el motor de inferencia.
- Evaluacion de calidad multilingue: sirve como referencia para comparar estrategias de correccion de fuga de idioma, junto con el benchmark publico langleak-bench.
- Codigo y tool calling en produccion: al no degradar HumanEval+ ni las pruebas de llamada a herramientas, puede usarse en pipelines que ya emplean el modelo base sin penalizacion medida en esas tareas.

## Benchmarks y rendimiento

Respuestas con fuga de idioma sobre 540 respuestas (15 idiomas, 90 prompts, seis semillas, thinking desactivado, Unsloth UD-IQ4_XS con tabla n-gram en Q8_0, llama.cpp `db7654fe6`; temperatura 0,7, top-p 0,8, top-k 20, sin penalizacion de presencia):

| Variante | Respuestas con fuga | Controles superados |
|---|---:|---:|
| Modelo sin cambios | 263 (48,7%) | 184/186 |
| LoRA de LPFchan v3.1 | 134 (24,8%) | 185/186 |
| Este adaptador | 67 (12,4%) | 186/186 |
| Este adaptador + LoRA de LPFchan v3.1 | 18 (3,3%) | 186/186 |

Otras mediciones:

| Prueba | Modelo sin cambios | Con adaptador |
|---|---:|---:|
| HumanEval+ (tareas resueltas) | 146/164 | 148/164 |
| Tool calling (60 peticiones) | sin diferencia | sin diferencia |

El autor indica que el benchmark es el terreno propio del adaptador, ya que fue seleccionado sobre el mismo. Los controles son peticiones donde se espera un segundo alfabeto o idioma: codigo, traduccion solicitada, nombres y llamadas a herramientas. No se probaron conocimiento, matematicas ni seguimiento de instrucciones.

## Requisitos de hardware

- El adaptador en si ocupa 44 MB en GGUF F16 y 0,1 GB el repositorio completo; el requisito real lo marca el modelo base Qwen4-35B-A3B.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base (las mediciones usan UD-IQ4_XS).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (version `db7654fe6` o posterior) con `llama-server` y el flag `--lora`; varios adaptadores se separan por comas en un unico `--lora`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de despliegue: las mediciones se hicieron con el fichero de tabla n-gram de la cuantizacion Q8_0 en lugar del segundo fichero de UD-IQ4_XS; con el fichero de tabla que trae UD-IQ4_XS no se midio nada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Fuga de idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (Baguvics) | LoRA rango 16 sobre Qwen4-35B-A3B | 22,2 M (adaptador) | no disponible | 12,4% solo; 3,3% combinado | Apache 2.0 | Hugging Face, llama.cpp |
| LPFchan Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.1 | LoRA de matriz de salida | no disponible | no disponible | 24,8% solo | no disponible en la informacion | Hugging Face, llama.cpp |
| Qwen4-35B-A3B (modelo base) | MoE (A3B) | no disponible | no disponible | 48,7% | no disponible en la informacion | Hugging Face |

El autor senala que el adaptador de LPFchan y el suyo corrigen mitades distintas del problema y se apilan; la combinacion de ambos da la tasa de fuga mas baja medida (3,3%).

## Limitaciones y advertencias

- Estado preview: existe un defecto conocido por el que a veces escribe un nombre de marca en el alfabeto de la respuesta; por ejemplo, "듀오링고 (Duolingo)" donde el modelo sin cambios escribe "Duolingo", en las tres respuestas en coreano, y junto al LoRA de LPFchan tambien en dos de las tres respuestas en arabe. Algunas grafias nativas son incorrectas.
- No es un cambio local: el siguiente token mas probable difiere en el 8,1% de las posiciones sobre texto limpio del modelo sin adaptador, incluyendo ingles y codigo (el LoRA de LPFchan difiere en el 1,0%).
- El benchmark es el terreno propio del adaptador, ya que fue seleccionado sobre el mismo; los resultados deben interpretarse con esa cautela.
- No se probaron conocimiento, matematicas ni seguimiento de instrucciones.
- Los ficheros PEFT no se usaron para inferencia; no se probo cargarlos con PEFT o Unsloth ni fusionarlos en los pesos.
- El GGUF publicado difiere del fichero medido en una cadena (`general.name`); el resto de claves y los 260 tensores son identicos. Una comprobacion con el fichero publicado repitio las respuestas almacenadas en 60 de 61 casos.
- Las mediciones se hicieron con el fichero de tabla n-gram de Q8_0 en lugar del segundo fichero de UD-IQ4_XS; con el fichero de tabla que trae UD-IQ4_XS no se midio nada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Repositorio del codigo, receta de entrenamiento y datos: https://github.com/baguvics/qwen4-langleak-fix
- Benchmark langleak-bench: https://github.com/baguvics/langleak-bench
- Pagina de resultados para Qwen4-35B-A3B: https://github.com/baguvics/langleak-bench/blob/main/results/qwen4-35b-a3b/README.md
- Issue del modelo base sobre fuga de idioma: https://github.com/QwenLM/Qwen4/issues/15
- LoRA de LPFchan v3.1: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
