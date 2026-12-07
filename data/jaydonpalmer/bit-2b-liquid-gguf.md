# Jaydonpalmer/Bit-2B-Liquid-GGUF

## Resumen

Bit 2B Liquid es un modelo multimodal de aproximadamente 1.700 millones de parametros (1.728.801.600 segun los pesos en safetensors) publicado por Jaydonpalmer bajo el paraguas de "Larpbase". Se construye sobre dos modelos de Liquid AI: Liquid-Fusion-VL-2B (que aporta la torre de vision y el proyector) y LFM3-1.7B (que aporta el grueso del conocimiento textual). El resultado es un modelo capaz de procesar imagen y texto (pipeline image-text-to-text) y generar respuestas, distribuido en formato GGUF para su uso con llama.cpp, incluso en dispositivos moviles y sin conexion.

El modelo resuelve el problema de disponer de un asistente visual pequeno, offline y sin filtros de rechazo (abliterated) que responda de forma directa, sin cadenas de razonamiento largas, maneje conversaciones de seguimiento y cite resultados web con marcadores tipo [1]. Su relevancia actual reside en la combinacion de tamano reducido (apto para consumer), soporte bilingue ingles-espanol y un proceso de mezcla de pesos mas LoRA documentado de forma inusualmente transparente.

La arquitectura subyacente es la de LFM3 (familia Liquid Foundation Model), un transformer con atencion de tipo convolucional/lineal segun la nomenclatura de Liquid AI, con 24 capas y una torre de vision heredada de Liquid Fusion VL 2B. El contexto maximo no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer de Liquid AI) con torre de vision y proyector de Liquid Fusion VL 2B; 24 capas |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (3,47 GB), Q8_0 (1,85 GB), Q4_K_M (1,10 GB); vision en mmproj F16 (0,38 GB) |
| Idiomas soportados | ingles (en), espanol (es) |
| Licencia | LFM Open License v1.0 (lfm1.0, "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de un "blend" de pesos: dado que el modelo de lenguaje de Liquid Fusion VL 2B comparte formas y tokenizer con LFM3-1.7B pero rinde peor en pruebas de conocimiento, cada peso del modelo de lenguaje se fijo como 35% Liquid Fusion + 65% LFM3-1.7B. La torre de vision y el proyector de Liquid Fusion se conservan intactos. El coeficiente 0,65 se eligio mediante un barrido; devolver las primeras capas hacia Liquid Fusion ganaba hasta 7 puntos en AI2D pero perdia lo mismo en ARC-Challenge, por lo que se mantuvo la mezcla uniforme.

Sobre esa base se aplico un LoRA de rango 64 (64,4 millones de parametros entrenables, posteriormente fusionados) sobre 43.344 ejemplos (9,6 millones de tokens), entrenado en dos GPU Kaggle T4. La composicion del dataset incluye 15.178 respuestas generadas por Qwen3.6-35B-A3B (preguntas generales, temas de Wikipedia, chat, codigo, matematicas, tras descartar 1.043 respuestas de Wikipedia con nombres y numeros ausentes del articulo), 14.000 ejemplos de resultados web (SQuAD v2 y SQuAD-es v2), 6.252 seguimientos (OpenAssistant oasst2 y preguntas propias), 6.356 preguntas propias (WordNet, Wiktionary en espanol, MUSE, matematicas) y 1.745 sobre su nombre y conversacion trivial. Finalmente se aplico una "abliteration": se elimino de cada peso que escribe en los estados ocultos (capa 15 de 24, incluido el proyector de vision) la direccion que separa peticiones rechazadas de atendidas. Sobre 100 peticiones daninas reservadas, el rechazo paso del 100% al 3%, con una divergencia KL de 0,029 en peticiones inofensivas. La plantilla de chat es la de LFM3, salvo que cada respuesta comienza con un bloque de etiquetas think vacio.

## Capacidades

- Generacion de texto conversacional multi-turno, con manejo de seguimientos (follow-ups).
- Comprension de imagenes (image-text-to-text): descripcion, respuesta a preguntas sobre diagramas e imagenes.
- Respuesta a partir de resultados web con citas en formato [1].
- Generacion de codigo y resolucion de problemas matematicos (entrenado con ejemplos especificos de ambos dominios).
- Capacidades bilingues en ingles y espanol, incluyendo resultados web en espanol (SQuAD-es v2).
- Modo "sin pensamiento": responde de inmediato, sin cadenas de razonamiento largas (el bloque think va siempre vacio).
- Comportamiento abliterated: no rechaza peticiones.
- Uso offline en movil mediante llama.cpp y la app Offline AI.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistente visual offline en movil: cargando el GGUF Q4_K_M (1,10 GB) mas el mmproj de vision (0,38 GB) en llama.cpp o en la app Offline AI, el modelo permite describir fotos, leer diagramas sencillos o responder preguntas sobre imagenes sin conexion ni servidores externos.
- Atencion al cliente en espanol e ingles: su entrenamiento en seguimientos (OpenAssistant oasst2) y su respuesta directa sin razonamiento largo lo hacen adecuado para dialogos multi-turno de bajo coste en dispositivos o servidores modestos.
- Resumen y respuesta sobre resultados de busqueda web: al estar entrenado con SQuAD v2 y SQuAD-es v2 y emitir citas [1], encaja en pipelines de RAG que inyectan fragmentos web y esperan respuestas atribuidas.
- Generacion de codigo asistida en local: con un loss de codigo de 0,48 por token en held-out, puede integrarse en editores o scripts de automatizacion que requieran un modelo pequeno sin dependencia de la nube.
- Tutoria y resolucion de matematicas basicas: el loss de matematicas bajo de 0,62 a 0,21 tras el ajuste, y GSM8K alcanza 77,8, lo que lo hace util para ejercicios escolares y explicaciones paso a paso breves.
- Prototipado de agentes conversacionales sin censura para investigacion: al ser abliterated y de licencia abierta (con condiciones), sirve para estudiar comportamientos de modelos sin rechazo en entornos controlados.
- Traduccion y asistencia bilingue es-en: su soporte declarado de ambos idiomas y el entrenamiento con MUSE y Wiktionary en espanol permiten tareas de traduccion y definiciones.

## Benchmarks y rendimiento

Resultados publicados por el autor, zero-shot, sin modo pensamiento, en GPU Kaggle (fp16). Los conjuntos son completos salvo HellaSwag (3.000 de 10.042), GSM8K (primeros 400) y AI2D (500). El autor advierte que las puntuaciones publicadas de otros modelos usan otros prompts y ejemplos, por lo que no son directamente comparables.

| Test | Bit 2B Liquid | Liquid Fusion VL 2B | LFM3-1.7B | Qwen3.5-2B |
|---|---|---|---|---|
| MMLU (14.042) | 55,5 | 43,2 | 53,4 | 59,6 |
| ARC-Challenge | 49,8 | 35,7 | 46,9 | 41,4 |
| ARC-Easy | 78,1 | 48,4 | 75,0 | 67,6 |
| HellaSwag | 60,7 | 57,4 | 60,9 | 62,7 |
| Winogrande | 60,8 | 58,9 | 59,2 | 63,1 |
| TruthfulQA MC1 | 32,9 | 31,6 | 32,7 | 27,8 |
| GSM8K | 77,8 | 80,2 | 77,8 | 68,8 |
| AI2D (imagenes) | 68,0 | 81,2 | no disponible | no disponible |

Frente a Liquid Fusion VL 2B mejora en todos los tests de texto salvo GSM8K (-2,4 puntos, aunque con una mediana de 76 tokens por respuesta frente a 252). Frente a LFM3-1.7B esta por delante en todos salvo HellaSwag (-0,2). Frente a Qwen3.5-2B gana en ARC, TruthfulQA y GSM8K, y pierde en MMLU, HellaSwag y Winogrande. En perdida held-out por token: chat 1,51 -> 1,26 (ingles) y 1,53 -> 1,21 (espanol); codigo 0,63 -> 0,48; matematicas 0,62 -> 0,21; Wikipedia 1,44 -> 1,19; resultados web 1,10 -> 0,14. En respuesta desde resultados web (120 preguntas reservadas): 67 aciertos el blend frente a 77 del modelo final.

## Requisitos de hardware

- VRAM estimada: BF16 ~3,5 GB; Q8_0 ~1,9 GB; Q4_K_M ~1,1 GB; anadir ~0,4 GB para el mmproj de vision.
- Cabe en cualquier GPU consumer moderna: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, e incluso GPUs de 4-6 GB con Q4_K_M.
- Tambien ejecutable en CPU y en moviles mediante llama.cpp (la app Offline AI incluye el motor con soporte de la arquitectura lfm3).
- Opciones de despliegue: llama.cpp (requiere una version reciente que conozca la arquitectura lfm3), la app Offline AI; no se documenta soporte en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada (entrenado en dos T4, pero sin cifras de inferencia publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | AI2D | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Bit 2B Liquid | 1,73 B | no disponible | 55,5 | 77,8 | 68,0 | LFM Open License v1.0 | GGUF en HF |
| Liquid Fusion VL 2B | ~2 B | no disponible | 43,2 | 80,2 | 81,2 | no disponible | HF |
| LFM3-1.7B | 1,7 B | no disponible | 53,4 | 77,8 | no disponible | LFM Open License v1.0 | HF |
| Qwen3.5-2B | ~2 B | no disponible | 59,6 | 68,8 | no disponible | no disponible | HF |

Bit 2B Liquid ofrece el mejor equilibrio texto-visual de la tabla en MMLU y ARC, pero cede claramente en vision frente a Liquid Fusion VL 2B (AI2D 68,0 frente a 81,2). Qwen3.5-2B lidera en conocimiento general (MMLU 59,6) pero queda por detras en GSM8K y TruthfulQA.

## Limitaciones y advertencias

- Es un modelo de 2B: su conocimiento se detiene donde lo hacen sus modelos base y puede inventar datos sobre personas poco conocidas o sobre si mismo (por ejemplo, una web falsa).
- Rendimiento visual inferior a Liquid Fusion VL 2B: la mezcla hacia LFM3 mejoro el texto pero empeoro los diagramas (AI2D 68,0 frente a 81,2).
- Al estar abliterated, no rechaza peticiones; el uso que se haga de sus respuestas es responsabilidad del usuario y puede generar contenido danino.
- Riesgo de alucinacion en hechos y en citas; el autor recomienda verificar cualquier dato importante.
- Contexto maximo no documentado; conviene probar el limite real antes de desplegarlo en produccion con ventanas largas.
- Licencia LFM Open License v1.0 con condiciones ("other"): es una version modificada de los modelos base, por lo que hay que revisar el fichero LICENSE antes de uso comercial.
- Requiere una version de llama.cpp que reconozca la arquitectura lfm3; versiones antiguas no cargaran el modelo.
- El bloque de etiquetas think va siempre vacio por diseno; herramientas que esperen razonamiento explicito no lo obtendran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jaydonpalmer/Bit-2B-Liquid-GGUF
- Modelo base (vision): https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B
- Modelo base (texto): https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: fichero LICENSE en el repositorio del modelo
- llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado en la informacion disponible papers, blogs o demos adicionales.
