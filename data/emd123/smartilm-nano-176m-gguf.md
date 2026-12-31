# EMD123/SmartiLM-Nano-176M-GGUF

## Resumen

SmartiLM Nano 176M es un modelo de chat orientado al hebreo desarrollado por EMD123 (EMDev) y publicado en Hugging Face en formato GGUF. Parte de Google Gemma 3 270M, al que se le reconstruyo el vocabulario para hebreo, se le anadieron ocho capas nuevas y se le entreno con aproximadamente 2.150 millones de tokens y 31.531 conversaciones. El resultado es un modelo de 176,4 millones de parametros que ocupa 218 MB en cuantizacion Q8_0.

Su propuesta principal es la eficiencia linguistica en hebreo: reduce el coste de tokenizacion a 1,47 tokens por palabra hebrea frente a 2,63 del tokenizador original de Gemma 3, lo que se traduce en un 44% menos de contexto y tiempo para el mismo texto. Es un modelo pequeno pensado para inferencia en dispositivo, sin conexion a internet, compatible con llama.cpp y LM Studio.

Su relevancia actual es practica: demuestra cuanto rendimiento en hebreo puede obtenerse en un modelo de tipo sub-200M redisenando el tokenizador y afinando, lo que lo hace util para aplicaciones embebidas, moviles y entornos sin GPU dedicada donde la latencia y el tamano del binario son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 3 (arquitectura `gemma3` en llama.cpp), con vocabulario reconstruido y 8 capas anadidas sobre la base |
| Parametros totales | 176.372.352 (176,4M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4K tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | GGUF; el repo distribuye Q8_0 (218 MB) y la ficha referencia Q8_0 y Q4_K_M en las comparativas; no se detalla el conjunto completo de cuantizaciones disponibles |
| Idiomas soportados | Hebreo (principal) e ingles |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (compatible con llama.cpp y LM Studio) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de google/gemma-3-270m con arquitectura transformer densa. El autor sustituyo el tokenizador original por uno reconstruido para hebreo y anadio ocho capas nuevas a la red. Posteriormente lo entreno en dos fases: una fase de preentrenamiento sobre aproximadamente 2.150 millones de tokens y una fase de ajuste conversacional sobre 31.531 conversaciones.

El beneficio medible del nuevo vocabulario es una reduccion de 2,63 a 1,47 tokens por palabra hebrea, lo que disminuye tanto el uso de contexto como el tiempo de generacion en el mismo porcentaje (44%). Se publica tambien una variante base (SmartiLM-Nano-176M-Base-GGUF) sin el ajuste conversacional, lo que separa el efecto del preentrenamiento del efecto del ajuste de chat. La model card no detalla el uso de RLHF, DPO u otras tecnicas de alineacion.

El archivo GGUF incluye la plantilla de chat y los ajustes recomendados de muestreo almacenados en metadatos, lo que simplifica el despliegue en llama.cpp y LM Studio.

## Capacidades

- Generacion de texto conversacional en hebreo con capacidad de mantener el hilo de una conversacion multi-turno.
- Memoria de detalles de turnos anteriores y respuesta a preguntas sobre un documento pegado en el chat.
- Aritmetica por pasos en hebreo: 186 de 240 problemas resueltos correctamente en chat segun las pruebas del autor.
- Razonamiento aritmetico basico en ingles, aunque con un rendimiento muy inferior al de la base Gemma 3 270M.
- Capacidad multilingue limitada a hebreo e ingles; el endeble esta debilitado respecto a la base.
- Ejecucion en dispositivo y sin conexion: no requiere red una vez descargado el archivo.
- Compatibilidad con el ecosistema llama.cpp y LM Studio, incluida la plantilla de chat embebida.
- No se documentan soporte de tool calling, function calling, capacidades de agente, vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Asistente conversacional en hebreo para dispositivos moviles o de borde: el modelo cabe en 218 MB, funciona sin conexion y mantiene contexto de conversacion, por lo que puede integrarse en apps de escritorio, Android o iOS con llama.cpp.
- Aplicaciones de privacidad estricta: al ejecutarse integramente en el dispositivo del usuario, permite atender consultas en hebreo sin enviar datos a servicios en la nube.
- Ayuda con aritmetica elemental en hebreo: con 78% en el conjunto de 240 problemas (sumas de dos y tres digitos, restas, multiplicacion por una cifra y problemas verbales), encaja en asistentes educativos para practicas basicas.
- Analisis de documentos largos en hebreo: la prueba de preguntas sobre documentos de 700 a 2.650 tokens registra 55%, con capacidad de responder a partir de un texto pegado en el chat dentro de su ventana de 4K.
- Atencion al cliente de bajo coste y alta concurrencia: todos los parametros caben en GPU, CPU o NPU, permitiendo desplegar muchas instancias paralelas en hardware modesto.
- Automatizacion de chat offline para terminales industriales o entornos aislados donde no hay acceso a internet y se requiere interfaz en hebreo.
- Evaluacion como base de investigacion en tokenizacion hebrea: sirve de punto de comparacion reproducible para medir el impacto de un vocabulario especifico en el rendimiento de modelos pequenos.

## Benchmarks y rendimiento

Datos publicados por el autor, ejecutados sobre GGUF con llama.cpp y los mismos prompts y ajustes para todos los modelos.

| Test | SmartiLM Nano 176M (Q8_0, 218 MB) | Gemma 3 270M IT (Q8_0, 292 MB) | DictaLM 3.0 1.7B Instruct (Q4_K_M, 1.107 MB) |
|---|---:|---:|---:|
| Chat general (34 prompts x 4 respuestas) | 52% | 18% | 57% |
| Conocimiento general (147 preguntas en hebreo) | 41% | 3% | 61% |
| Aritmetica en hebreo (240 problemas) | 78% | 56% | 99% |
| Preguntas sobre un documento largo (10 documentos) | 55% | 15% | 50% |
| Aritmetica en ingles (240 problemas) | 26% | 87% | 99% |

Comparativa frente a su punto de partida, Gemma 3 270M (147 hechos, Q8_0):

| Test | Gemma 3 270M | SmartiLM Nano 176M Base | SmartiLM Nano 176M |
|---|---:|---:|---:|
| Hebreo, elegir 1 de 4 respuestas | 50 | 97 | 105 |
| Hebreo, completar la frase | 3 | 41 | 72 |
| Ingles, elegir 1 de 4 respuestas | 130 | 117 | 120 |
| Ingles, completar la frase | 94 | 46 | 58 |
| Tokens por palabra hebrea (menor es mejor) | 2,63 | 1,47 | 1,47 |
| Tamano de archivo (Q8_0) | 292 MB | 189 MB | 189 MB |

Notas metodologicas del autor: el chat general se pregunto cuatro veces por prompt (una greedy y tres con semillas fijas); el resto con decodificacion greedy. La aritmetica se corrigio automaticamente (el ultimo numero de la respuesta debe ser la solucion). El chat general, el conocimiento general y los documentos largos fueron evaluados por un modelo de IA (Claude) con una regla de aprobado fija por pregunta. Los documentos largos son una muestra pequena (10), por lo que esa fila debe tomarse como indicativa. Por 100M de parametros efectivos, el autor indica que SmartiLM Nano obtiene entre 2,6 y 11 veces la puntuacion de DictaLM en todas las pruebas.

## Requisitos de hardware

- VRAM estimada: unos 218 MB en Q8_0; el archivo Q4_K_M implicado en las comparativas ronda 120-150 MB, aunque no hay cifra oficial. Con capa KV para 4K de contexto el consumo total permanece por debajo de 1 GB en cualquier cuantizacion.
- GPU recomendadas: cualquiera; el modelo no requiere GPU dedicada. Funciona en CPU de un solo hilo con rendimiento aceptable dado su tamano.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, integradas) e incluso en SoC moviles con llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio (etiquetado explicitamente), cualquier runtime compatible con GGUF `gemma3`. El repo no menciona plantillas especificas para vLLM o TGI en este formato.
- Latencia y throughput: no disponible en la informacion proporcionada (solo se indica la reduccion del 44% en contexto y tiempo respecto a Gemma 3 por la tokenizacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento principal | Disponibilidad |
|---|---|---|---|---|---|
| SmartiLM Nano 176M | 176,4M | 4K | Gemma | Hebreo: chat 52%, aritmetica 78%, conocimiento 41% | GGUF en HF plus demo en HF Spaces |
| Gemma 3 270M IT | 270M | No especificado en la informacion | Gemma | Ingles fuerte (aritmetica 87%), hebreo debil (conocimiento 3%) | Base oficial de Google |
| DictaLM 3.0 1.7B Instruct | 1.700M | No especificado en la informacion | No especificado | Fuerte en hebreo: conocimiento 61%, aritmetica 99%, chat 57% | Modelo hebreo de mayor tamano |

Sintesis: frente a Gemma 3 270M IT, SmartiLM Nano gana en todas las pruebas en hebreo y pierde claramente en aritmetica en ingles. Frente a DictaLM 3.0 1.7B, este ultimo es superior en conocimiento y aritmetica, pero SmartiLM Nano se aproxima en chat, preguntas sobre documentos largos y ahorra un 80% de tamano de archivo y un 90% de parametros.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgos en la informacion disponible. Al estar especializado en hebreo, la cobertura cultural y linguistica se restringe a ese idioma.
- Riesgo de alucinacion: el conocimiento general en hebreo es del 41% (frente al 61% de DictaLM), por lo que no es fiable como fuente factual sin verificacion.
- Ingles debilitado: en completar frases en ingles baja de 94 (Gemma 3 270M) a 58, y en aritmetica en ingles cae de 87% a 26%. No usarlo como modelo principal para tareas en ingles.
- Contexto limitado a 4K tokens: encaja conversaciones y documentos cortos, pero no documentos extensos ni ventanas de codigo grandes.
- Ajuste critico de muestreo: el autor advierte de ajustar `repeat_penalty` a 1,0 (desactivado). Con el valor 1,1 por defecto en algunas aplicaciones, como maximo 1 de 8 respuestas termina por si sola, frente a 8 de 8 con 1,0.
- Licencia: los terminos de Gemma imponen condiciones de uso comercial y restricciones de uso aceptable que deben revisarse antes de desplegar en produccion.
- Metodologia parcial: las pruebas de chat, conocimiento y documentos largos se evaluaron con un modelo de IA como juez (Claude), y la muestra de documentos largos es de 10, por lo que los numeros son indicativos.
- Reproducibilidad limitada: los benchmarks no son estandarizados (MMLU, HumanEval, GSM8K no figuran); son conjuntos construidos ad hoc por el autor.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/EMD123/SmartiLM-Nano-176M-GGUF
- Variante base: https://huggingface.co/EMD123/SmartiLM-Nano-176M-Base-GGUF
- Demo en HF Spaces: https://huggingface.co/spaces/EMD123/SmartiLM-Nano
- Modelo base original: https://huggingface.co/google/gemma-3-270m
- Imagenes de resultados citadas en la model card: https://huggingface.co/EMD123/SmartiLM-Nano-176M-GGUF/resolve/main/images/scores_en.png y https://huggingface.co/EMD123/SmartiLM-Nano-176M-GGUF/resolve/main/images/per_param_en.png
- Documentacion de los terminos de licencia Gemma: no disponible en la informacion proporcionada (referida en la model card como `license: gemma`).
