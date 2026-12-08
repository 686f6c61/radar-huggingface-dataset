# IzumiThe3rd/Suzu-UER6-PG200

## Resumen

Suzu-UER6-PG200 es un modelo de lenguaje de pequeno tamano (47,3 millones de parametros) desarrollado por IzumiThe3rd, disenado especificamente para el ranking de candidatos y la busqueda de frases completas en motores de entrada de pinyin chino. No es un modelo conversacional ni de generacion general: su funcion es puntuar candidatos de texto dado un contexto previo y una entrada pinyin, para que un motor de entrada como Rime pueda reordenar sugerencias, generar candidatos de pinyin abreviado y resolver frases largas.

El modelo parte del GPT-2 chino de 6 capas de UER (uer/gpt2-distil-chinese-cluecorpussmall) y aplica un proceso de continuacion de preentrenamiento sobre corpus de foros en chino (MNBVC: Beida Shudong, Tianya, Zhihu) seguido de un ajuste fino de 200 pasos con la funcion de perdida de ranking de candidatos. El nombre PG200 refleja ese diseno: preentrenamiento continuado (P) y ajuste fino con palabras originales (G) durante 200 pasos. Se distribuye unicamente como GGUF cuantizado en Q8_0 (52,8 MB), pensado para ejecucion en dispositivos moviles Android sin soporte i8mm y para equipos de escritorio con presupuesto de computo ajustado.

La relevancia actual del modelo reside en su nicho: es la opcion por defecto para dispositivos Android de gama media o antigua donde el modelo hermano de 12 capas (Suzu-UER12-PG100) no cumple los presupuestos de latencia. Con un consumo de memoria residente de aproximadamente 158 MB y latencias P50 de 11 ms en un Snapdragon 8 Gen 2, permite busqueda de frases completas en tiempo real dentro de un motor de entrada, algo que modelos de mayor tamano no pueden sostener en ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), 6 capas, 768 dimensiones |
| Parametros totales | 47.264.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 caracteres de contexto previo + candidato (ventana de entrada fija) |
| Tipos de cuantizacion | Q8_0 (unico formato publicado) |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | GGUF (suzu-uer6-pg200.q8_0.gguf), mas archivo de vocabulario .vocab.txt |
| Vocabulario | 5142 caracteres (0 relleno, 1 desconocido, 2 inicio de frase) |
| Modelo base | uer/gpt2-distil-chinese-cluecorpussmall (commit c98ef62) |
| Tamano del repo | 0,1 GB |
| SHA256 del GGUF | 28782d8df7edc0b8d2bb6133a941c153a63a5f22d463411fea2aef37c7f2b67a |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo GPT-2 con 6 capas y 768 dimensiones de representacion, heredado del modelo destilado chino de UER. El vocabulario original de BERT (21.128 entradas) se recorto a la interseccion con el conjunto de caracteres de Suzu-2.x, quedando en 5.142 caracteres, y los embeddings se reordenaron segun el nuevo indice. El modelo no usa tokenizador de llama.cpp: el integrador debe mapear caracteres a indices con el archivo .vocab.txt proporcionado (una linea por caracter, numero de linea como identificador).

El entrenamiento se divide en dos fases. La primera es un preentrenamiento continuado sobre 692,6 millones de ventanas de 32 a 64 caracteres (1,86 millones de caracteres en total) extraidas de MNBVC (dos fragmentos de Beida Shudong, uno de Tianya y uno de Zhihu), con limpieza de citas, cabeceras de hilo, menciones, enlaces y marcas de imagen, y deduplicacion contra el conjunto de evaluacion. Se uso solo la perdida de lenguaje, 64 ventanas por paso, tasa de aprendizaje 3e-5 con calentamiento de 500 pasos y decaimiento coseno hasta el 10%, durante 40.000 pasos, seleccionando el paso 30.000 (unos 52 millones de caracteres leidos). La segunda fase es un ajuste fino de ranking con 75.000 problemas (60.000 de habla coloquial de MNBVC y 15.000 de las tareas de pinyin abreviado de Suzu-2.4), usando perdida de entropia cruzada a nivel de candidato mas una perdida de lenguaje sobre "contexto + respuesta" con peso 0,5, AdamW con tasa 3e-5, calentamiento de 200 pasos, decaimiento coseno a 6.000 pasos, lote de 16 problemas, 1.000 pasos y seleccion del paso 200. No se uso modelo profesor: en la variante de 12 capas, la destilacion desde Qwen3.5-4B-Base empeoro el resultado en 2,0 puntos frente al solo preentrenamiento continuado.

La innovacion tecnica principal no esta en el modelo sino en su integracion: el sistema de inferencia puntua candidatos sumando las log-probabilidades de cada caracter del candidato condicionadas al contexto, y descarta candidatos con caracteres fuera del vocabulario. El modelo se distribuye con verificacion de integridad (SHA256 del GGUF y del vocabulario) y es intercambiable con Suzu-UER6-KD500 al compartir estructura y vocabulario.

## Capacidades

- Puntuacion de candidatos de pinyin: dado un contexto de hasta 30 caracteres y un conjunto de candidatos bajo la misma entrada pinyin, asigna una puntuacion (suma de log-probabilidades) que permite reordenarlos.
- Generacion de candidatos de pinyin abreviado: soporta la generacion de candidatos para entradas de iniciales (简拼), usada en motores de entrada Rime.
- Busqueda de frases completas: puntua secuencias completas para resolver entradas de frase larga en pinyin completo, con latencias compatibles con la escritura en tiempo real.
- Modelado de lenguaje a nivel de caracter: al ser un GPT-2 causal, mantiene coherencia local en chino coloquial y de foro.
- Sin soporte de tool calling ni function calling: no es un modelo de instrucciones ni de agentes.
- Sin capacidades multimodales: solo texto, sin vision ni audio.
- Sin modo de razonamiento explicito ni etiquetas think.
- Multilingue: no; unicamente chino (zh), con vocabulario de 5.142 caracteres chinos.
- Integracion con Rime: disenado para el motor de entrada Suzu (macOS y Android) y compatible con el ecosistema Rime.

## Casos de uso

- Reordenacion de candidatos en motores de entrada Rime en Android: el modelo puntua los candidatos generados por el motor y reordena la lista; con 158 MB residentes y latencias P50 de 11 ms en Snapdragon 8 Gen 2, es adecuado para telefonos sin soporte i8mm donde el modelo de 12 capas no cumple el presupuesto de 80 ms por pulsacion.
- Busqueda de frases completas en escritura pinyin: al escribir una frase larga en pinyin completo, el modelo puntua las posibles segmentaciones y selecciona la mas probable; en el conjunto de frases de chat alcanza un 82,3% de acierto en el primer candidato (frente al 61,1% sin IA) y un 61,9% en frases dificiles.
- Generacion de candidatos de pinyin abreviado: para entradas de dos letras (iniciales), el modelo ordena 48 candidatos y acierta el primero en el 61,9% de los casos en el conjunto devclean, con mejora de 2,4 puntos sobre Suzu-UER6-KD500.
- Integracion en el motor Suzu para macOS en equipos con recursos limitados: con latencias P50 de 12,3 ms en M1 Pro para pinyin abreviado, sirve como alternativa ligera al modelo de 12 capas cuando se prioriza el consumo de memoria (158 MB frente a 293 MB).
- Correccion y desambiguacion de homofonos en textos coloquiales: el modelo, entrenado sobre foros (Beida Shudong, Tianya, Zhihu), puntua mejor las combinaciones de caracteres frecuentes en lenguaje informal, util para preprocesar o normalizar texto de entrada.
- Filtrado y puntuacion de hipotesis en pipelines de ASR con salida pinyin: puede usarse como modelo de rescoring de n-best lists de reconocimiento de voz en chino, puntuando la secuencia de caracteres candidata contra el contexto previo.
- Evaluacion de calidad de segmentacion en herramientas de procesamiento de texto chino: al proporcionar puntuaciones de log-probabilidad por caracter, sirve como metrica ligera para comparar segmentaciones o normalizaciones alternativas.

## Benchmarks y rendimiento

Resultados de la model card (precision en PyTorch a precision completa salvo donde se indica):

| Evaluacion | Suzu-UER6-KD500 | Suzu-UER6-PG200 | Suzu-UER12-PG100 | Profesor Qwen3.5-4B-Base |
|---|---:|---:|---:|---:|
| Pinyin abreviado, devclean (2400) | 59,5% | 61,9% | 63,7% | 60,0% |
| Pinyin abreviado, Beida Shudong | 61,9% | 67,0% | 69,4% | 62,2% |
| Pinyin abreviado, Tianya | 56,4% | 57,1% | 59,8% | 56,5% |
| Pinyin abreviado, Zhihu | 60,4% | 61,6% | 62,0% | 61,1% |
| Contexto 2-3 caracteres | 50,7% | 54,5% | 56,7% | 43,7% |
| Contexto 10+ caracteres | 65,7% | 67,8% | 69,8% | 73,8% |
| Pinyin abreviado, Q8_0 en nucleo de inferencia | no disponible | 61,21% | no disponible | no disponible |
| evalv2x (1600), Q8_0 | no disponible | 58,31% | no disponible | no disponible |
| Pinyin completo, 1293 problemas | 92,81% | 93,43% | no disponible | no disponible |
| Pinyin completo, caracter unico (74) | 85,14% | 87,84% | no disponible | no disponible |
| Pinyin completo, multicharacter | 93,27% | 93,77% | no disponible | no disponible |

En el motor Suzu para macOS (1196 problemas de pinyin abreviado, primer candidato, v1.2.0): Suzu-UER6-PG200 53,9%, Suzu-UER12-PG100 56,0%, Suzu-UER6-KD500 49,8%, sin modelo 28,5%.

En frases completas (conjunto Neutral): frases de chat (203 problemas) 82,3% con PG200 frente a 61,1% sin IA; frases dificiles (593 problemas) 61,9% frente a 27,7% sin IA.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 158 MB de memoria residente en Android con el modelo Q8_0 (52,8 MB de pesos mas estado de inferencia); en macOS, el consumo es similar al tratarse de un modelo de 47M de parametros.
- GPU recomendadas: no requiere GPU; esta disenado para CPU. En Android se ejecuta en CPU con 4 hilos (3 para lotes pequenos) y en macOS con 6/4 hilos de lote dinamico.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU movil; el cuello de botella es la latencia, no la memoria.
- Opciones de despliegue: el modelo se integra en el motor Suzu (macOS y Android) mediante un nucleo de inferencia propio que no usa el tokenizador de llama.cpp; el formato GGUF Q8_0 es compatible con llama.cpp a nivel de formato, pero la model card especifica que la asignacion de caracteres a indices debe hacerse con el archivo .vocab.txt y no con el tokenizador de llama.cpp.
- Latencia medida:
  - Android (Snapdragon 8 Gen 2, 4 hilos, v1.2.0): contexto frio de 30 caracteres P50 11,1 ms / P99 15,7 ms; solo puntuacion P50 9,0 ms / P99 12,2 ms; primer caracter tras 1,5 s de inactividad P50 11,8 ms / P99 17,1 ms; entrada continua 60 s P50 14,8 ms / P99 19,7 ms.
  - macOS (M1 Pro, v1.2.0): pinyin abreviado P50 12,3 ms / P99 24,2 ms; frase completa P50 5,7 ms / P99 10,7 ms (sin IA) y P50 12,3 ms / P99 24,2 ms con PG200 en pinyin abreviado.
- Throughput: no disponible de forma explicita; la model card reporta latencias por pulsacion, no tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pinyin abreviado (devclean) | Frases de chat | Memoria residente (Android) | Licencia |
|---|---:|---|---:|---:|---:|---|
| Suzu-UER6-PG200 | 47,3M | 30 caracteres + candidato | 61,9% | 82,3% | ~158 MB | no disponible |
| Suzu-UER6-KD500 | ~47M | 30 caracteres + candidato | 59,5% | 83,7% (v1.1.0) | ~159 MB | no disponible |
| Suzu-UER12-PG100 | ~90M (12 capas) | 30 caracteres + candidato | 63,7% | 80,8% | ~293 MB | no disponible |
| Qwen3.5-4B-Base (profesor) | 4B | no aplicable | 60,0% | no disponible | no aplicable | no disponible |

El modelo se situa entre Suzu-UER6-KD500 (su predecesor directo, con el que comparte estructura y vocabulario) y Suzu-UER12-PG100 (mayor precision en pinyin abreviado pero el doble de memoria y latencia). Frente al profesor Qwen3.5-4B-Base, el modelo pequeno es competitivo en contextos cortos (54,5% frente a 43,7% con 2-3 caracteres de contexto) y pierde en contextos largos (67,8% frente a 73,8%).

## Limitaciones y advertencias

- Licencia no disponible: la model card no especifica terminos de uso; no se puede asumir uso comercial sin consultar al autor.
- Modelo de nicho: no es un modelo de proposito general; no genera texto libre ni responde instrucciones, solo puntua candidatos. Usarlo fuera de esa tarea dara resultados pobres.
- Vocabulario cerrado de 5.142 caracteres: cualquier candidato con caracteres fuera de ese conjunto se marca como invalido, lo que limita su uso con texto que contenga caracteres poco frecuentes, simbolos o latin.
- Entrenado sobre texto de foros (Beida Shudong, Tianya, Zhihu): puede reproducir sesgos, jerga y expresiones coloquiales de esos entornos, inadecuadas para contextos formales.
- Riesgo de alucinacion: al ser un modelo de lenguaje, las puntuaciones pueden favorecer secuencias gramaticales pero incorrectas semanticamente; en la evaluacion de frases dificiles el acierto del primer candidato es del 61,9%, por lo que un 38,1% de las veces la primera opcion no es la correcta.
- Dependencia de la implementacion: el integrador debe implementar el mapeo caracter-indice y el calculo de puntuacion; no es plug-and-play con llama.cpp estandar.
- Solo chino: no soporta otros idiomas ni texto mixto chino-latin de forma fiable.
- Contexto limitado a 30 caracteres previos: no mantiene contexto conversacional largo ni documentos extensos.
- En frases de chat, la version v1.2.0 del motor retrocedio 1,4 puntos frente a v1.1.0 con este modelo (82,3% frente a 83,7%), aunque mejoro en frases dificiles (+0,3 puntos).
- El rendimiento depende del hardware: en dispositivos sin i8mm y con menos de 4 nucleos, las latencias pueden superar el presupuesto de 80 ms por pulsacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IzumiThe3rd/Suzu-UER6-PG200
- Modelo hermano de 12 capas: https://huggingface.co/IzumiThe3rd/Suzu-UER12-PG100
- Modelo base UER: https://huggingface.co/uer/gpt2-distil-chinese-cluecorpussmall
- Dataset MNBVC: https://huggingface.co/datasets/liwu/MNBVC
- Benchmark Neutral (zhiyi_models): https://github.com/dd1000001000/zhiyi_models/tree/e12053fe/benchmarks
- Repositorio Rime (motor de entrada): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
