# cyttic/exp44-crnn-mishneh-pre-k2-f1-seed44

## Resumen

`exp44-crnn-mishneh-pre-k2-f1-seed44` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face. Se trata de un lector CRNN (red convolucional recurrente) con cabecera CTC entrenado desde cero sobre 50.000 lineas sinteticas generadas con el conjunto local `mt_glyph_a_f1_50k`, y evaluado sobre paginas del manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardi).

Forma parte del experimento `exp44`, descrito por el autor como un ensayo del "metodo de paginas sin etiquetar" sobre un segundo manuscrito, en la ejecucion `a_f1_pre_s44` (preentrenamiento desde cero, semilla 44, pliegue 1 de validacion cruzada). El propio nombre del repositorio codifica esa configuracion: `crnn` (arquitectura), `mishneh` (manuscrito), `pre` (pretrain), `k2` (posible referencia a la funcion de perdida k2/CTC), `f1` (pliegue 1) y `seed44` (semilla).

Su relevancia es limitada pero especifica: es un artefacto de investigacion reproducible (licencia MIT, pesos en safetensors, 5.329.926 parametros) para la transcripcion automatica de manuscritos hebreos medievales, un dominio con muy pocos modelos publicos. Los resultados reportados en el conjunto de desarrollo (2 paginas, 152 lineas, decodificacion greedy) son CER 0.2982 y WER 0.9229, es decir, un rendimiento bajos en terminos absolutos pero documentado de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision original) |
| Idiomas soportados | no disponible en metadatos; el material de entrenamiento y evaluacion es hebreo (escritura sefardi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otros datos del repositorio: tamano del repo 0.0 GB, 0 descargas, 0 likes, creado y actualizado el 2026-12-28, pipeline no declarado en la metadata del Hub.

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de lectura de lineas manuscritas: una pila convolucional que extrae caracteristicas de la imagen de la linea, seguida de capas recurrentes que modelan la secuencia y una cabecera CTC que produce la transcripcion sin necesidad de alineamiento a nivel de caracter. El nombre del experimento incluye el token `k2`, que sugiere el uso de la biblioteca k2 (k2-fsa) para la funcion de perdida y decodificacion, aunque la model card no lo detalla.

El entrenamiento se realizo desde cero (`pretrain from scratch`) sobre 50.000 lineas sinteticas del conjunto local `mt_glyph_a_f1_50k`, con la semilla 44 y el pliegue 1. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo puramente supervisado de reconocimiento de secuencias. El autor indica que las imagenes de linea y los conjuntos sinteticos no se publican en el repositorio, por lo que la reproducibilidad completa del entrenamiento no es posible con lo disponible.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) linea a linea sobre imagenes, con salida de transcripcion en texto.
- Decodificacion CTC en modo greedy (el reportado en la evaluacion).
- Entrenamiento y evaluacion orientados a escritura hebrea sefardi de epoca medieval (manuscrito *Mishneh Torah*, Or. 10037).
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision general: su unica tarea es la transcripcion de lineas de imagen.
- No hay soporte documentado de tool calling, function calling, agentes ni modo de razonamiento.
- Capacidades multilingues: no documentadas; el dominio conocido es hebreo.

## Casos de uso

- Digitalizacion de manuscritos hebreos medievales: el modelo transcribe lineas de imagen a texto, lo que permite generar borradores de transcripcion para proyectos de humanidades digitales con revision humana posterior.
- Investigacion en HTR de bajo recurso: sirve como linea base reproducible (semilla y pliegue fijados) para comparar metodos de entrenamiento con datos sinteticos frente a datos reales etiquetados.
- Etiquetado asistido (pre-anotacion): al aplicar el modelo sobre paginas no etiquetadas se obtienen transcripciones iniciales que un paleografo corrige, reduciendo el coste de crear conjuntos de entrenamiento.
- Estudio de escrituras sefardies: el modelo esta ajustado a una mano y epoca concretas (siglo XV, Or. 10037), por lo que es util para analisis comparativos de variantes graficas dentro de ese corpus.
- Validacion de pipelines sinteticos: permite evaluar si 50.000 lineas generadas sinteticamente bastan para obtener un lector funcional en un manuscrito nuevo, midiendo CER y WER sobre paginas de desarrollo.
- Docencia y talleres de HTR: encaja en cursos como el HTR Winter School 2025 (grupo de hebreo) como ejemplo practico de entrenamiento CRNN-CTC desde cero con datos sinteticos.
- Integracion en flujos de transcripcion por lotes: con 5,3 M de parametros el coste de inferencia es bajo y puede ejecutarse en CPU para procesar lotes de lineas sin GPU dedicada.

## Benchmarks y rendimiento

Unicos resultados publicados en la model card (conjunto de desarrollo: 2 paginas, 152 lineas, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0.2982 |
| WER (word error rate) | 0.9229 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros sistemas HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.329.926 parametros y pesos safetensors en precision original, el modelo ocupa del orden de decenas de MB; cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente, y una GPU de datacenter (A100, H100) solo tendria sentido para procesar lotes masivos.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual, y tambien en CPU.
- Opciones de despliegue: no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje); el despliegue requeriria cargar los pesos safetensors con el codigo de inferencia del autor, que no se publica en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia contextual, existirian otros sistemas HTR para hebreo (por ejemplo, los desarrollados en el marco del HTR Winter School 2025), pero no se han encontrado metricas publicadas que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-pre-k2-f1-seed44 | 5.329.926 | no aplica (linea de imagen) | 0.2982 | MIT | Hugging Face |
| Alternativas HTR para hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo en terminos absolutos: CER 0.2982 implica que aproximadamente 3 de cada 10 caracteres son erroneos; WER 0.9229 indica que casi ninguna palabra se transcribe exactamente. No es apto para transcripcion sin revision humana.
- Evaluacion muy reducida: solo 2 paginas y 152 lineas de desarrollo, con decodificacion greedy; no hay conjunto de test independiente ni intervalos de confianza.
- Sesgo de dominio: entrenado para un unico manuscrito y una unica mano (Mishneh Torah, Or. 10037, escritura sefardi del siglo XV); su generalizacion a otros manuscritos o escrituras no esta demostrada.
- Datos no publicados: ni las imagenes de linea ni los conjuntos sinteticos (`mt_glyph_a_f1_50k`) estan en el repositorio, lo que impide reproducir el entrenamiento o la evaluacion.
- Sin informacion de cuantizacion ni de codigo de inferencia publicado; el uso en produccion requeriria reimplementar el pipeline.
- Licencia MIT permisiva para uso comercial, pero las transcripciones de referencia (HTR Winter School 2025, CC BY-SA 4.0) y las imagenes (British Library / National Library of Israel, proyecto Ktiv) tienen sus propias condiciones que deben respetarse al reutilizar datos derivados.
- Riesgo de alucinacion en el sentido de sustituciones y omisiones de caracteres propias de CTC; no hay mecanismo de confianza calibrado documentado.
- Idiomas soportados no declarados en los metadatos del Hub; no asumir cobertura fuera del hebreo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f1-seed44
- Repositorio de transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imagenes, British Library / National Library of Israel): no se proporciona URL directa en la model card
- Paper, blog o demo: no disponibles
