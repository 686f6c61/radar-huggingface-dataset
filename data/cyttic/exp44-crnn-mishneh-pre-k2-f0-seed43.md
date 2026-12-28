# cyttic/exp44-crnn-mishneh-pre-k2-f0-seed43

## Resumen

`exp44-crnn-mishneh-pre-k2-f0-seed43` es un modelo de reconocimiento de texto manuscrito (HTR) por CTC desarrollado por el usuario `cyttic` en el marco del experimento exp44, orientado a la transcripcion automatica de manuscritos hebreos. Se trata de una CRNN (red neuronal convolucional recurrente) con salida CTC, entrenada desde cero sobre 50.000 lineas sinteticas del conjunto local `mt_glyph_a_f0_50k`, y evaluada sobre el manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, seculo XV, escritura sefardi).

El modelo pertenece a la variante `a_f0_pre_s43` del experimento: preentrenamiento desde cero (*pre*), pliegue 0 (*f0*) y semilla 43 (*s43*). Responde al planteamiento del metodo de paginas sin etiquetar (exp44), que busca transferir capacidad de lectura desde datos sinteticos hacia paginas reales sin anotaciones. En las dos paginas de desarrollo evaluadas (152 lineas, decodificacion voraz) obtiene CER 0,3119 y WER 0,9420.

Su relevancia es metodologica: publica pesos entrenados y resultados de evaluacion para un escenario de bajo recurso (manuscrito hebreo sefardi) donde los datos etiquetados son escasos, y sirve como linea base reproducible por semilla y pliegue dentro de una comparativa controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas, sin ventana de texto definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; tarea orientada a escritura hebrea |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para reconocimiento de lineas de texto: capas convolucionales para extraer rasgos de la imagen, capas recurrentes para modelar la secuencia y una cabeza de salida con funcion de perdida CTC que permite alinear secuencias sin segmentacion previa por caracter. El modelo se entreno desde cero (*pre*), sin inicializacion desde un checkpoint previo, con la semilla 43 y el pliegue 0.

Los datos de entrenamiento son 50.000 lineas sinteticas generadas en el conjunto local `mt_glyph_a_f0_50k`; ni las imagenes de linea ni los conjuntos sinteticos se publican en el repositorio. La evaluacion se realiza sobre dos paginas de desarrollo (152 lineas) del manuscrito *Mishneh Torah* de la British Library (Or. 10037), con transcripciones del HTR Winter School 2025 (grupo de hebreo, dirigido por Bianca Plattner) bajo CC BY-SA 4.0 e imagenes del proyecto Ktiv (British Library / National Library of Israel). No se documenta el numero de tokens de texto ni si se aplico RLHF o DPO, dados que no aplican a un lector CTC.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen con salida CTC, sin segmentacion explicita.
- Lectura de escritura hebrea sefardi del seculo XV segun los datos de evaluacion del autor.
- Salida a nivel de caracter, evaluada con CER y WER.
- Decodificacion voraz (greedy) en la evaluacion reportada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue ni capacidades de vision generales mas alla de la lectura OCR/HTR.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: el modelo lee lineas de imagen de codices medievales y devuelve transcripcion a nivel de caracter, util para catalogacion en bibliotecas con fondos sefardies como Or. 10037.
- Linea base en investigacion HTR: aporta pesos publicados, semilla y pliegue concretos para comparar variantes del metodo exp44 de paginas sin etiquetar bajo condiciones controladas.
- Generacion de transcripciones borrador para revisores humanos: con un CER de 0,31 sobre el conjunto de desarrollo, la salida sirve como propuesta inicial que un filologo corrige, reduciendo el coste frente a transcribir desde cero.
- Anotacion asistida de nuevos fondos: el modelo puede aplicarse sobre paginas con estilistica similar y usar las predicciones como preetiquetado para entrenar iterativamente otro lector.
- Deteccion de zonas de error en control de calidad: la variacion entre CER y WER permite identificar lineas problematicas para revision prioritaria.
- Alineacion de transcripciones sinteticas con reales: util para estudios de transferencia dominio sintetico-a-manuscrito en escritura hebrea.
- Docencia y formacion en HTR: el modelo y su evaluacion forman parte de material asociado al HTR Winter School 2025, util para practicas de lectura de manuscritos.

## Benchmarks y rendimiento

| Conjunto | Metricas reportadas |
|---|---|
| 2 paginas de desarrollo (152 lineas), decodificacion voraz | CER 0,3119; WER 0,9420 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 M de parametros, el modelo es muy pequeno y deberia caber en cualquier GPU consumidora.
- GPU recomendadas: no documentadas por el autor; por tamano, cabe en GPU de gama de entrada y en CPU.
- Cabe en GPU consumidora: previsiblemente si, por el reducido numero de parametros, aunque el autor no lo confirma.
- Opciones de despliegue: no documentadas; al publicarse en safetensors, requiere un cargador compatible con el framework de entrenamiento (no especificado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-pre-k2-f0-seed43 | 5,33 M | no disponible | CER 0,3119 / WER 0,9420 en 152 lineas | MIT | Hugging Face, pesos safetensors |
| Alternativas de la misma categoria (CRNN CTC para hebreo) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en los datos proporcionados.

## Limitaciones y advertencias

- Rendimiento modesto: WER de 0,9420 y CER de 0,3119 en dos paginas de desarrollo indican un nivel de error alto para uso autonomo sin revision humana.
- Evaluacion muy limitada: solo 2 paginas y 152 lineas, por lo que las metricas no garantizan generalizacion a otros manuscritos, escribas o epocas.
- Sin publicacion de datos: imagineria de linea y conjuntos sinteticos no estan disponibles, lo que dificulta reproducir el entrenamiento.
- Idiomas: los metadatos no declaran idiomas soportados; la evidencia apunta exclusivamente a escritura hebrea sefardi en el conjunto evaluado.
- Sesgos conocidos: no documentados; al ser un modelo OCR/HTR, puede heredar los sesgos de la fuente sintetica y del manuscrito de evaluacion.
- Riesgo de alucinacion: en modelos CTC la salida se alinea con la imagen, pero lineas mal segmentadas o fuera de distribucion producen transcripciones corruptas sin aviso.
- Licencia MIT que permite uso comercial segun el repositorio; las transcripciones y las imagenes asociadas estan sujetas a CC BY-SA 4.0 y a los terminos de British Library/Ktiv respectivamente, no cubiertas por la licencia del modelo.
- Decodificacion reportada solo en modo greedy; no se indican resultados con beam search ni correccion por modelo de lenguaje.
- Etiquetas think: no aplica, la model card no las menciona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f0-seed43
- Transcripciones del HTR Winter School 2025 (hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Manuscrito: *Mishneh Torah*, Londres, The British Library, Or. 10037 (imagenes del proyecto Ktiv, British Library / National Library of Israel)
