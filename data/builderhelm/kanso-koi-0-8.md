# BuilderHelm/Kanso-Koi-0.8

## Resumen

Kanso Koi 0.8 es un modelo de generacion de texto de 1.700 millones de parametros especializado en la mejora de dictado: recibe la salida cruda de un motor de reconocimiento automatico del habla (ASR) y le restituye lo que la transcripcion pierde, es decir, puntuacion, mayusculas, eliminacion de muletillas y conversion de numeros, fechas y horas expresados oralmente a su forma escrita. Lo desarrolla BuilderHelm AI (antes publicado bajo el identificador imYChaudhary22) como parte del producto ZenVoice, una aplicacion de dictado para macOS que ejecuta el modelo localmente en Apple Silicon mediante MLX.

Tecnicamente es un fine-tune con LoRA sobre Qwen3-1.7B (en su variante ya cuantizada a 4 bits de mlx-community), posteriormente fusionado y cuantizado de nuevo a 4 bits. El resultado ocupa 934 MB en safetensors y se distribuye en formato MLX, por lo que su ejecucion esta atada al ecosistema de Apple (MLX / mlx-lm) y no a llama.cpp o vLLM.

El modelo esta retirado: ZenVoice ya no lo ofrece y el propio autor recomienda migrar a Kanso Koi 1.0 o Kanso Satori 1.0. Sigue siendo relevante como referencia de un caso de uso muy acotado (postprocesado de ASR en dispositivo) y por sus cifras de evaluacion frente al modelo base sin ajustar, con una tasa de palabras erroneas del 5,0 % frente al 10,1 % del Qwen3 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tune LoRA fusionado |
| Parametros totales | 1.720.574.976 (1,7 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B; no declarada en la model card) |
| Tipos de cuantizacion | 4 bits (MLX); pesos de 934 MB |
| Idiomas soportados | ingles (enfoque principal; el autor indica que la cobertura multilingue llegara en v3) |
| Licencia | Apache 2.0 (heredada de Qwen3-1.7B) |
| Formato de pesos | safetensors en formato MLX (4 bits) |
| Libreria de inferencia | mlx / mlx-lm |
| Modelo base | mlx-community/Qwen3-1.7B-4bit |
| Plantilla de prompt | ChatML, con modo thinking desactivado |
| Tamano del repositorio | 1,0 GB |
| Estado | retirado (sustituido por Kanso Koi 1.0 y Kanso Satori 1.0) |

## Arquitectura y entrenamiento

La base es Qwen3-1.7B, un transformer decoder-only denso. Sobre el se aplico un ajuste fino con LoRA usando mlx-lm, tras lo cual los adaptadores se fusionaron en los pesos base y el conjunto se cuantizo a 4 bits para su distribucion en MLX. No se trata, por tanto, de una arquitectura nueva: el comportamiento de formateo proviene integramente del fine-tune.

El entrenamiento se articula en torno a un pipeline de "ruidificacion" (noisifier) que degrada texto limpio hacia su forma oral (muletillas, numeros deletreados, ausencia de puntuacion) para generar pares sinteticos, combinados con pares reales procedentes de ASR. Se emplean conjuntos de evaluacion congelados y un arnes de comprobacion (gate harness) documentado en el repositorio de ZenVoice, bajo el directorio `training/`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; el autor solo menciona el ajuste supervisado con LoRA y la evaluacion con decodificacion greedy.

Una innovacion destacable del proceso es la correccion de la alineacion WER limitada a palabras y la contabilidad de sustituciones de puntuacion en el script de evaluacion, lo que permite medir con precision tanto la fidelidad del contenido como la calidad del formateo. El prompt de sistema exacto reside en `training/common.py` del repositorio de ZenVoice.

## Capacidades

- Formateo de dictado: restitucion de puntuacion y mayusculas sobre texto ASR sin puntuar.
- Eliminacion de muletillas y repeticiones propias del habla espontanea.
- Conversion de numeros, fechas, horas y porcentajes expresados oralmente a su forma escrita.
- Generacion de texto conversacional en formato ChatML (capacidad heredada de Qwen3).
- Modo thinking desactivado de forma explicita en el uso previsto.
- Alcance restringido: no reescribe el significado ni anade contenido; el autor declara explicitamente que el modelo "nunca reescribe el significado, nunca anade contenido".
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles como caracteristica declarada.
- Capacidades multilingues: limitadas al ingles en esta version.
- Vision y audio: no disponibles; el modelo es solo texto.

## Casos de uso

- Postprocesado de dictado en macOS: integrado en ZenVoice, recibe la transcripcion cruda del ASR y devuelve texto puntuado y con mayusculas correctas, ejecutandose integramente en el dispositivo sin enviar datos a la nube.
- Correccion de notas de voz transcritas: a partir de la salida de un motor ASR, el modelo inserta puntuacion y convierte expresiones como "a las tres y media" en "a las 3:30", adecuado por su entrenamiento especifico en fechas y horas.
- Limpieza de transcripciones de reuniones: elimina muletillas y repeticiones antes de volcar el texto a un acta o a un sistema de gestion documental, con una tasa de contenido nuevo (alucinacion) del 3,1 %.
- Preprocesado para pipelines de datos: normaliza texto oral ruidoso antes de alimentar un modelo mayor o un indice de busqueda, reduciendo el WER del 10,1 % al 5,0 % respecto al base.
- Prototipado de funciones de voz en aplicaciones Apple: al ser un modelo de 934 MB en MLX, puede embeberse en una app de escritorio para Mac sin infraestructura de servidor, con la ventaja de privacidad que implica el procesamiento local.
- Investigacion sobre formateo de ASR: sirve como referencia reproducible (pipeline de noisifier, conjuntos de evaluacion congelados y receta LoRA publicados) para experimentar con tecnicas de postprocesado de transcripciones.
- Generacion de texto general de baja latencia en Apple Silicon: aunque no es su proposito, hereda las capacidades conversacionales de Qwen3-1.7B y puede usarse para tareas ligeras de texto en local.

## Benchmarks y rendimiento

Evaluacion sobre 300 filas sinteticas, decodificacion greedy, frente a Qwen3-1.7B-Instruct sin ajustar con el mismo prompt:

| Metrica | Koi 0.8 | Base sin ajustar |
|---|---|---|
| WER | 5,0 % | 10,1 % |
| Exact match | 20,3 % | 11,3 % |
| F1 de puntuacion | 0,391 | 0,143 |
| Tasa de contenido nuevo (alucinacion) | 3,1 % | 4,3 % |
| Precision de mayusculas | 94,2 % | 89,9 % |

Evaluacion sobre entrada real limpia (120 filas):

| Metrica | Koi 0.8 | Base sin ajustar |
|---|---|---|
| WER | 7,6 % | 11,0 % |
| Exact match | 7,5 % | 5,0 % |

El propio autor senala que el WER es peor sobre entrada limpia (7,6 %) que sobre entrada ruidosa estilo ASR (5,0 %), y que el entrenamiento con mezcla de identidad de la version v3 corrige esa brecha. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unificacion de memoria: aproximadamente 1 GB para los pesos en 4 bits; con overhead de inferencia, alrededor de 1,5-2 GB de memoria unificada.
- Plataforma: exclusivamente Apple Silicon mediante MLX; no hay pesos GGUF ni soporte declarado para CUDA.
- GPU recomendadas: cualquier chip Apple Silicon (serie M1 en adelante); el modelo cabe holgadamente en configuraciones de 8 GB de memoria unificada.
- GPU de consumo: si, en cualquier Mac con Apple Silicon; no aplica a GPUs NVIDIA o AMD en el estado actual del repositorio.
- Opciones de despliegue: mlx-lm (libreria declarada); no hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanso Koi 0.8 | 1,7 B (4 bits) | no disponible | Formateo de dictado en ingles | Apache 2.0 | MLX, retirado |
| Kanso Koi 1.0 | no disponible | no disponible | Sucesor directo del 0.8 | no disponible | MLX |
| Kanso Satori 1.0 | 4 B (segun nomenclatura del autor) | no disponible | Formateo de dictado de mayor tamano | no disponible | MLX |
| Qwen3-1.7B-Instruct | 1,7 B | no disponible | Generacion de texto general | Apache 2.0 | Multiples formatos |

La comparacion con modelos de la misma categoria (postprocesado de ASR) es limitada porque no se dispone de datos publicados de alternativas equivalentes. Frente a su propio modelo base, Kanso Koi 0.8 reduce el WER a la mitad y casi triplica el F1 de puntuacion, a costa de perder generalidad y cobertura idiomatica.

## Limitaciones y advertencias

- Modelo retirado: el autor recomienda explicitamente migrar a Kanso Koi 1.0 o Kanso Satori 1.0; no recibira mejoras.
- Solo ingles: la cobertura multilingue no llega hasta la version v3.
- Puntos debiles declarados: reescritura de correos electronicos y URL, conversion de cantidades de dinero habladas y reparacion de homofonos.
- Riesgo de alucinacion: aunque la tasa de contenido nuevo es baja (3,1 %), existe y debe validarse en produccion, especialmente en dominios con terminologia especializada.
- Dependencia de plataforma: los pesos en MLX solo se ejecutan en Apple Silicon; no hay ruta de despliegue en servidores Linux con GPU.
- Contexto no declarado: la model card no especifica la longitud de contexto efectiva, lo que dificulta planificar entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las condiciones y posibles sesgos de Qwen3-1.7B, no documentados en esta ficha.
- Ambito restringido: no debe emplearse como modelo generativo general ni como sustituto de un LLM conversacional; su entrenamiento esta orientado a transformar texto sin alterar el significado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Kanso-Koi-0.8
- Organizacion BuilderHelm: https://huggingface.co/BuilderHelm
- Sucesor Kanso Koi 1.0: https://huggingface.co/BuilderHelm/Kanso-Koi-1.0
- Sucesor Kanso Satori 1.0: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0
- Modelo base: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
- Licencia del base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Web de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
