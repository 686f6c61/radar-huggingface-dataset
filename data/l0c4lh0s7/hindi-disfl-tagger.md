# l0c4lh0s7/Hindi-disfl-tagger

## Resumen

Hindi-disfl-tagger es un etiquetador de disfluencias a nivel de palabra para hindi, desarrollado por el usuario l0c4lh0s7. Se trata de un ajuste fino de google/muril-base-cased (un encoder estilo BERT-base con 237,6 millones de parametros) que predice cinco etiquetas independientes por palabra en una sola pasada: FILLER, REP, COR, FS y EDIT. El modelo esta disenado para integrarse en el pipeline de datos de Syrinx-3B, un modelo de 3B parametros del mismo autor.

La relevancia del modelo radica en su enfoque multi-etiqueta a nivel de palabra para el hindi, un idioma con relativamente pocos recursos para el procesamiento de disfluencias. El autor reporta un F1 de 0,84 en un benchmark real de hindi, cercano al mejor publicado (0,85), y un F1 de 0,93 en un benchmark sintetico. Ademas, el modelo se ha utilizado para analizar nueve fuentes de audio en hindi (55.892 clips, 194,5 horas), demostrando que las fuentes de habla conversacional contienen entre 5,5 y 11,1 veces mas disfluencias que otras fuentes.

Es importante senalar que el repositorio contiene unicamente codigo y model card; los pesos del modelo no estan publicados en Hugging Face. Esto limita la reproducibilidad y el uso directo del modelo por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuRIL encoder (BERT-base) con una cabeza lineal multi-etiqueta |
| Parametros totales | 237.560.069 (encoder 237.556.224, cabeza 3.845) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Maximo 160 sub-palabras |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | float32 (model.safetensors de 950 MB) y head.pt; pesos no publicados en el repositorio |

## Arquitectura y entrenamiento

El modelo se basa en google/muril-base-cased, un encoder transformer con 12 capas, tamano oculto de 768, 12 cabezas de atencion, feed-forward de 3.072 y un vocabulario de 197.285 tokens. Sobre este encoder se anade una cabeza lineal multi-etiqueta que produce cinco puntuaciones sigmoideas independientes por palabra, permitiendo que una misma palabra lleve mas de una etiqueta simultaneamente. Las etiquetas de cada palabra se leen desde su primer sub-token, sin necesidad de decodificacion de spans.

El entrenamiento combina datos reales y sinteticos: transcripciones de habla hindi con etiquetas plateadas (155.040 frases), frases sinteticas con disfluencias completamente etiquetadas y datos de DISCO Hindi. El autor emplea una validacion cruzada por hablante con cinco pliegues: cinco modelos entrenados cada uno sin un pliegue de hablantes, mas un modelo completo entrenado con todos los pliegues. No se menciona el uso de RLHF ni DPO, dado que es un modelo de token-classification y no de generacion.

## Capacidades

- Etiquetado de disfluencias a nivel de palabra en hindi con cinco etiquetas independientes: FILLER (pausa llena o muletilla), REP (primera copia de una repeticion), COR (reparandum de una correccion), FS (inicio falso o palabras abandonadas) y EDIT (termino de edicion).
- Salida multi-etiqueta (sigmoid) que permite asignar varias etiquetas a una misma palabra.
- Procesamiento de hasta 160 sub-palabras por entrada.
- Capacidad de analizar transcripciones de habla real y sintetica.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al hindi unicamente.
- Capacidad especial: etiquetado de disfluencias disenado para limpieza y analisis de corpus de habla.

## Casos de uso

- Limpieza de transcripciones ASR en hindi: el modelo identifica muletillas y repeticiones en transcripciones de voz para eliminarlas antes de entrenar modelos de lenguaje o sistemas de dialogo, mejorando la calidad de los datos.
- Analisis de calidad de corpus de habla: permite cuantificar la tasa de disfluencias por 100 palabras en distintas fuentes de audio (conversacional, descripcion de imagenes, etc.) para seleccionar los corpus mas limpios.
- Preprocesamiento para sistemas de reconocimiento de voz: al etiquetar disfluencias, se puede entrenar un modelo de ASR que las ignore o las normalice, reduciendo errores en transcripciones conversacionales.
- Investigacion linguistica sobre disfluencias en hindi: el modelo facilita el estudio cuantitativo de patrones de reparacion, repeticion e inicio falso en habla hindi.
- Construccion de datasets etiquetados: el modelo puede generar etiquetas plateadas sobre grandes volumenes de transcripciones para entrenar otros modelos de deteccion de disfluencias.
- Evaluacion de sistemas de dialogue: en un pipeline de atencion al cliente por voz en hindi, el modelo ayuda a medir la fluidez del usuario y adaptar la respuesta del sistema.
- Filtrado de datos para entrenamiento de LLM: al eliminar o marcar disfluencias en corpus de habla, se produce texto mas limpio para el preentrenamiento de modelos en hindi.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) en la model card son los siguientes:

| Dataset | Metrica | Valor |
|---|---|---|
| Typed benchmark (hindi sintetico) | F1 any-disfluency | 0,93 |
| Real Hindi benchmark | F1 any-disfluency | 0,84 |
| DISCO Hindi (held out) | F1 any-disfluency | 0,84 |
| Real speech, hablantes no vistos | F1 any-disfluency | 0,57 |

Otros datos reportados en la model card: en habla real de hablantes no vistos (400 frases), la precision de FILLER es 0,99 y el recall de REP es 0,79. El F1 de any-disfluency de 0,84 en el benchmark real se compara con un mejor publicado de 0,85. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 950 MB para los pesos mas la memoria de activaciones (depende del tamano de batch y de la longitud de entrada de hasta 160 sub-palabras).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en GPU consumer como RTX 3060, RTX 4090, etc., asi como en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers (biblioteca principal), y potencialmente ONNX o TorchScript; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo se compara implicitamente con el mejor resultado publicado en el benchmark real de hindi (F1 de 0,85 frente a 0,84 del modelo), pero no se identifican alternativas concretas con nombre, parametros o licencia.

| Modelo | Parametros | Contexto | F1 any-disfluency (real Hindi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hindi-disfl-tagger | 237,6 M | 160 sub-palabras | 0,84 | CC-BY-4.0 | Codigo y model card; pesos no publicados |
| Mejor publicado (sin nombre) | No disponible | No disponible | 0,85 | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos del modelo no estan publicados en el repositorio de Hugging Face; solo se incluyen el codigo de entrenamiento y la model card. Los ejemplos de carga en la model card requieren pesos que no son publicos.
- El modelo esta entrenado unicamente para hindi; no soporta otros idiomas.
- La longitud maxima de entrada es de 160 sub-palabras, lo que limita el procesamiento de frases largas.
- Las etiquetas COR, FS y EDIT se aprenden principalmente de ejemplos sinteticos; su rendimiento en habla real puede ser inferior al de FILLER y REP.
- En habla real de hablantes no vistos, el F1 de any-disfluency cae a 0,57, lo que indica una degradacion significativa en condiciones de generalizacion.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- Riesgo de alucinacion: no aplica directamente al ser un modelo de clasificacion, pero las etiquetas predichas pueden ser erroneas en contextos ambiguos.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero la ausencia de pesos publicos impide su uso practico sin acceso al autor.
- No se proporcionan datos sobre sesgos conocidos ni sobre el impacto de la calidad de las etiquetas plateadas en el rendimiento final.

## Enlaces

- Hugging Face: https://huggingface.co/l0c4lh0s7/Hindi-disfl-tagger
- Modelo base: https://huggingface.co/google/muril-base-cased
- Proyecto Syrinx-3B: https://huggingface.co/l0c4lh0s7/syrinx-3B
