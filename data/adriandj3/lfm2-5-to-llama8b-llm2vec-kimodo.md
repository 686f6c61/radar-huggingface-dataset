# adriandj3/LFM2.5-to-Llama8B-LLM2Vec-Kimodo

## Resumen

LFM2.5-to-Llama8B-LLM2Vec-Kimodo es un puente de embeddings, no un modelo generativo. Lo publica Adrian Ciprian Iancu (usuario adriandj3) y su funcion es sustituir el codificador de texto que utiliza NVIDIA Kimodo, un sistema de text-to-motion 3D. Kimodo condiciona la generacion de movimiento sobre embeddings LLM2Vec de Llama-3-8B, lo que implica cargar aproximadamente 16 GB de pesos solo para producir un vector de 4096 dimensiones por prompt. Este repositorio propone codificar con LiquidAI/LFM2.5-Embedding-350M (1024 dimensiones, unos 0,7 GB) y proyectar el resultado al espacio de Llama-3-8B mediante un mapeador NumPy de 59 MB.

El mapeador combina una regresion ridge con un residuo RBF sobre 2048 anclas, y se distribuye como ficheros NPZ junto a un modulo Python que solo depende de NumPy. Segun las mediciones del autor, el coseno centrado entre el vector puenteado y el vector real de Llama alcanza 0,853 en captions ingleses reservados y 0,730 en italianos, frente a 0,823 y 0,705 de la version lineal anterior. El resultado es un pipeline mucho mas ligero y rapido: 190,2 frases por segundo frente a 4,0 del codificador original en las pruebas del autor.

La relevancia practica esta en el ahorro de memoria y en el soporte multilingue. LFM2.5 es multilingue, de modo que un prompt en italiano puede aterrizar cerca del embedding Llama de su traduccion inglesa, algo que el pipeline original centrado en ingles no permite. El repositorio esta bajo licencia Apache 2.0 y el tamano total es de 0,1 GB, aunque conviene subrayar que la calidad de movimiento no se ha vuelto a evaluar en la version v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente de embeddings: regresion ridge + residuo RBF (2048 anclas) sobre vectores de un transformer codificador (LFM2.5-Embedding-350M) |
| Parametros totales | No disponible para el puente (ficheros NPZ de 59 MB); el codificador base tiene 350M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el codificador se usa con longitud maxima 512 |
| Tipos de cuantizacion | No disponible; el puente opera en float32 |
| Idiomas soportados | Ingles (en) e italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | NPZ de NumPy (bridge.npz), modulo Python (bridge.py) y JSON de configuracion; el codificador base se distribuye en safetensors |
| Dimension de entrada | 1024 (LFM2.5-Embedding-350M) |
| Dimension de salida | 4096 (espacio LLM2Vec de Llama-3-8B) |
| Libreria declarada | numpy |
| Tamano del repositorio | 0,1 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El componente central es un mapeador en dos etapas. La primera es una proyeccion lineal ridge que alinea el espacio de 1024 dimensiones de LFM2.5 con el de 4096 dimensiones de LLM2Vec Llama-3-8B. La segunda modela el residuo no lineal con funciones de base radial sobre 2048 anclas, lo que corrige las desviaciones que la proyeccion lineal no captura. Todo el calculo se ejecuta en NumPy, sin dependencias de frameworks de deep learning, y el paquete incluye checksums SHA256 y un fichero de procedencia numerica del ajuste.

El entrenamiento se realizo sobre 55.085 captions de movimiento en ingles procedentes de HumanML3D, con una parte traducida al italiano. El conjunto de pares efectivo es de 40.232, de los cuales 39.063 son ingleses y 1.169 italianos; en el caso italiano, cada caption se dirige al embedding Llama de su original en ingles, lo que fuerza la alineacion cross-lingue. La validacion y el test incluyen captions, sus movimientos, espejos y variantes de caption. La receta del codificador esta congelada: LFM2.5-Embedding-350M en float32, prompt de documento `document: `, pooling CLS, longitud maxima 512, sin normalizacion adicional y un comportamiento de padding documentado en `docs/ENCODER_RECIPE.json`.

## Capacidades

- Proyeccion de embeddings de texto de 1024 a 4096 dimensiones en el espacio LLM2Vec de Llama-3-8B.
- Sustitucion del codificador de texto de NVIDIA Kimodo para generacion de movimiento 3D a partir de descripciones textuales.
- Soporte de prompts en ingles e italiano, con alineacion cross-lingue hacia el embedding ingles de referencia.
- Inferencia en CPU: 1,8 ms por lote de 1 y 14,6 ms por lote de 32 con dos hilos.
- Ejecucion sin GPU dedicada para el puente; el codificador LFM2.5 si se beneficia de aceleracion.
- Verificacion de identidad del checkpoint y checksums para reproducibilidad.
- No realiza generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni comportamiento agentico.

## Casos de uso

- Generacion de animacion 3D en equipos con poca VRAM: el pipeline completo pasa de unos 16 GB de codificador a unos 0,7 GB, lo que permite ejecutar Kimodo en GPUs de consumo donde antes no cabia.
- Prototipado rapido de text-to-motion: al reducir el coste de codificacion a 190,2 frases por segundo, se pueden barrer cientos de prompts y variantes en minutos para explorar estilos de movimiento.
- Localizacion de herramientas de animacion al italiano: el puente permite que usuarios italianos escriban descripciones en su idioma y obtengan un condicionamiento cercano al de la version inglesa, sin reentrenar Kimodo.
- Procesamiento por lotes de guiones o descripciones de escenas: la funcion `transform` acepta arrays de forma (N, 1024) y devuelve (N, 4096), adecuada para precalcular condicionamientos de un catalogo de animaciones.
- Despliegue en entornos sin GPU: el puente corre en CPU con latencias de milisegundos, util para servicios ligeros o pipelines de preprocesado en servidores modestos.
- Investigacion en alineacion de espacios de embeddings: el repositorio documenta la receta, los checksums y la procedencia del ajuste, lo que facilita reproducir y comparar variantes del mapeador.
- Integracion en herramientas de autoria de videojuegos o previsualizacion: permite generar movimientos de personaje a partir de texto en tiempo casi interactivo, siempre que la precision de detalles finos no sea critica.

## Benchmarks y rendimiento

| Metrica | Ridge solo (primera etapa) | Puente v2 | Ganancia | Intervalo 95 % de la ganancia |
|---|---:|---:|---:|---|
| Coseno centrado, test ingles (999 captions) | 0,823 | 0,853 | +0,029 | [0,028, 0,030] |
| Coseno centrado, test italiano (200 captions) | 0,705 | 0,730 | +0,024 | [0,021, 0,027] |

| Medida local | LFM2.5 + puente | LLM2Vec Llama-3-8B |
|---|---:|---:|
| Pesos del codificador | ~0,7 GB | ~16 GB |
| Frases por segundo (extraccion del autor) | 190,2 | 4,0 |
| Memoria GPU pico | 4.970 MiB | 6.197 MiB (carga capa a capa) |
| Puente solo, CPU, 2 hilos | 1,8 ms (lote 1), 14,6 ms (lote 32) | No aplica |

El coseno mide la cercania del condicionamiento, no la calidad del movimiento. En comparaciones lado a lado de la version v1 con Kimodo, el tipo de movimiento se mantuvo de forma fiable, mientras que los detalles finos (por ejemplo, que mano se mueve) podian desviarse. Para v2 no se ejecuto una nueva prueba de movimiento.

## Requisitos de hardware

- Codificador LFM2.5-Embedding-350M: aproximadamente 0,7 GB de pesos; en las pruebas del autor el pico de memoria GPU fue de 4.970 MiB.
- Puente: 59 MB en disco, ejecutable en CPU con 1,8 ms por lote de 1 y 14,6 ms por lote de 32 con dos hilos.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con al menos 6 GB de VRAM deberia acomodar el codificador junto al resto del pipeline de Kimodo, aunque el requisito dominante pasa a ser el propio modelo de movimiento.
- Cabe en GPUs de consumo: si, el objetivo declarado del proyecto es reducir el coste de 16 GB a 0,7 GB para el codificador.
- Opciones de despliegue: script Python con NumPy y `huggingface_hub` para descargar el snapshot; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un mapeador de embeddings.
- Throughput: 190,2 frases por segundo en la extraccion del autor con el pipeline LFM2.5 + puente, frente a 4,0 con LLM2Vec Llama-3-8B.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Dimension de salida | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM2.5-to-Llama8B-LLM2Vec-Kimodo (v2) | Puente de embeddings | 350M (codificador) + 59 MB (mapeador) | 4096 | en, it | Apache 2.0 | Hugging Face |
| LLM2Vec Llama-3-8B (codificador original de Kimodo) | Codificador de texto | 8B | 4096 | Predominantemente ingles | Licencia de Llama 3 | Requerido por Kimodo |
| LiquidAI/LFM2.5-Embedding-350M | Codificador de texto | 350M | 1024 | Multilingue (no detallado) | No disponible en la informacion | Hugging Face |

La comparacion directa con otros puentes de embeddings para text-to-motion no esta disponible en la informacion proporcionada. Frente al codificador original, la propuesta sacrifica fidelidad exacta (coseno de 0,853 en ingles) a cambio de una reduccion de memoria de mas de veinte veces y un aumento de throughput de casi cincuenta veces.

## Limitaciones y advertencias

- El coseno de 0,853 en ingles y 0,730 en italiano indica una aproximacion, no una equivalencia; el condicionamiento difiere del que recibiria Kimodo con el codificador original.
- La calidad del movimiento no se ha reevaluado en v2; las observaciones sobre deriva de detalles finos provienen de comparaciones de v1.
- El soporte multilingue se limita a ingles e italiano; no hay datos para otros idiomas.
- La receta del codificador esta congelada: usar SentenceTransformers de forma generica puede producir vectores ligeramente distintos y degradar la alineacion.
- El puente solo es valido para el codificador LFM2.5-Embedding-350M y el espacio LLM2Vec de Llama-3-8B; no es un adaptador universal.
- No se han publicado evaluaciones independientes ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K); el modelo no es generativo y esas metricas no aplican.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero si hay riesgo de condicionamientos erroneos que produzcan movimientos incoherentes con el prompt.
- La licencia Apache 2.0 cubre el repositorio del puente; el uso de Kimodo y de Llama-3-8B queda sujeto a sus propias licencias.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Para produccion se recomienda fijar un commit concreto en `snapshot_download(..., revision=...)` y verificar los checksums incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adriandj3/LFM2.5-to-Llama8B-LLM2Vec-Kimodo
- Codificador base: https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M
- NVIDIA Kimodo SOMA RP v1.1: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.1
- Perfil de GitHub del autor: https://github.com/ArtyomITA
- Perfil de Hugging Face del autor: https://huggingface.co/adriandj3
- LinkedIn del autor: https://www.linkedin.com/in/adrian-ciprian-iancu-a2a477391
- Receta del codificador: docs/ENCODER_RECIPE.json (dentro del repositorio)
- Script de ejemplo: examples/encode_and_map.py (dentro del repositorio)
- Herramientas del puente v2: tools/bridge_v2/ (dentro del repositorio)
