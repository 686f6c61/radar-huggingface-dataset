# cyttic/exp44-crnn-mishneh-pre-unlab-f2-seed44

## Resumen
`exp44-crnn-mishneh-pre-unlab-f2-seed44` es un modelo experimental de reconocimiento de texto manuscrito (HTR) desarrollado por el usuario de Hugging Face `cyttic`, orientado a la transcripcion automatica de manuscritos hebreos medievales. Se trata de una red neuronal recurrente convolucional (CRNN) con decodificacion CTC, entrenada desde cero sobre 50.000 lineas sinteticas y evaluada sobre dos paginas del manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardi).

El modelo es un checkpoint pequeno (5.329.926 parametros) publicado con licencia MIT y pesos en safetensors. Forma parte del experimento `exp44` sobre metodos de paginas sin etiquetar y de la variante `c_f2_pre_s44` (fold 2, semilla 44, preentrenamiento desde cero), por lo que debe considerarse una pieza de investigacion reproducible mas que un modelo listo para produccion.

Su relevancia es acotada: no hay descargas ni likes, no se publican los datos de entrenamiento ni las imagenes del corpus, y los resultados reportados corresponden a un desarrollo interno (CER 0,2234, WER 0,8545 en 152 lineas). Es util como referencia metodologica en proyectos de HTR hebreo de bajo recurso y como demostracion de que un CRNN CTC entrenado solo con lineas sinteticas puede obtener una transcripcion grosera de manuscritos historicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas, sin ventana de contexto en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (transcripcion de texto manuscrito hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tipo de tarea | reconocimiento de texto manuscrito (HTR), nivel de linea |
| Corpus de entrenamiento | 50.000 lineas sinteticas (conjunto local `mt_glyph_c_f2_50k`) |
| Semilla y fold | seed 44, fold 2 |
| Modo de decodificacion reportado | greedy |

## Arquitectura y entrenamiento
El modelo sigue el esquema clasico de lector CRNN + CTC: una pila de capas convolucionales extrae caracteristicas de la imagen de la linea manuscrita, una o varias capas recurrentes modelan la secuencia resultante y una cabeza lineal con funcion de perdida CTC permite alinear la salida con la transcripcion sin necesidad de segmentacion a nivel de caracter. La decodificacion reportada por el autor es greedy, sin modelo de lenguaje externo.

El entrenamiento parte de cero (sin inicializacion desde pesos preentrenados) sobre 50.000 lineas sinteticas generadas localmente con el conjunto `mt_glyph_c_f2_50k`, correspondiente a las glifos del manuscrito y al fold 2. El experimento `exp44` se describe como una prueba del metodo de paginas sin etiquetar sobre un segundo manuscrito; no se detalla composicion del dataset, numero de epocas, optimizador, aumento de datos ni si hubo etapas de ajuste fino con datos reales. Las transcripciones de referencia provienen del grupo de hebreo de la HTR Winter School 2025 (dirigido por Bianca Plattner, CC BY-SA 4.0) y las imagenes del proyecto Ktiv (British Library / National Library of Israel).

## Capacidades
- Transcripcion de lineas de texto manuscrito en escritura hebrea sefardi del siglo XV.
- Reconocimiento a nivel de caracter/secuencia mediante alineacion CTC, sin diccionario ni modelo de lenguaje.
- Salida de transcripcion sin segmentacion previa de caracteres ni palabras.
- No dispone de tool calling, function calling ni soporte de agentes.
- No es un modelo multimodelo: solo procesa imagenes de lineas y produce texto.
- No se documenta capacidad multilingue ni soporte de otros idiomas.
- No tiene modo de razonamiento, thinking mode, vision general ni audio.
- Capacidad de generalizacion limitada al dominio sintetico y a un unico manuscrito de evaluacion.

## Casos de uso
- Investigacion en HTR de bajo recurso: el modelo sirve como linea base reproducible (semilla 44, fold 2) para comparar metodos de entrenamiento sintetico frente a metodos de paginas sin etiquetar en manuscritos hebreos.
- Prototipado de transcripcion asistida de fragmentos del *Mishneh Torah* Or. 10037: con un CER de 0,2234 el modelo puede generar transcripciones preliminares que un paleografo revisa manualmente, reduciendo el coste de tecleado inicial.
- Generacion de pseudoetiquetas: las salidas del CRNN pueden usarse como preetiquetas parciales para entrenar modelos mayores o refinar anotaciones humanas, dado que el modelo se diseno dentro de un experimento sobre paginas sin etiquetar.
- Evaluacion de pipelines de preprocessing: al ser un modelo de 5,3 M de parametros, permite comparar rapidamente variantes de binarizacion, recorte de lineas o aumentos de datos sin coste de GPU apreciable.
- Ensamblado de ensembles CTC: puede combinarse con otros checkpoints del mismo experimento (distintos folds o semillas) para reducir el CER mediante votacion o combinacion de logits.
- Docencia y reproduccion cientifica: por su tamano reducido y licencia MIT, es adecuado para cursos de vision por computador aplicada a patrimonio cultural donde se explique el esquema CRNN-CTC de extremo a extremo.
- Clasificacion de calidad de linea: las puntuaciones CTC por linea pueden emplearse como senal para detectar lineas mal segmentadas o imagenes degradadas antes de pasar a modelos mayores.

## Benchmarks y rendimiento
Los unicos datos publicados por el autor son de desarrollo, sobre 2 paginas (152 lineas) y decodificacion greedy:

| Metrica | Valor | Corpus |
|---|---|---|
| CER | 0,2234 | 2 paginas / 152 lineas, *Mishneh Torah*, Or. 10037 |
| WER | 0,8545 | 2 paginas / 152 lineas, *Mishneh Torah*, Or. 10037 |

No se han publicado resultados de benchmarks adicionales (ni comparacion con otros modelos) en la informacion disponible. El WER de 0,8545 es coherente con un modelo entrenado solo con lineas sinteticas y sin modelo de lenguaje, donde los errores a nivel de caracter se acumulan en palabras completas.

## Requisitos de hardware
- VRAM estimada para inferencia: muy reducida, por debajo de 1 GB para pesos en fp32 dado el tamano de 5,3 M de parametros; el consumo real vendra dominado por las imagenes de linea y el batch.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; es ejecutable en CPU sin problema para evaluacion de 152 lineas.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual e incluso en CPU y en dispositivos embebidos.
- Opciones de despliegue: carga directa via `safetensors` y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y no aplican a un CRNN de vision). Tampoco se publica un `pipeline_tag` en el Hub.
- Latencia y throughput: no disponibles. El autor solo indica decodificacion greedy sobre 152 lineas sin tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp44-crnn-mishneh-pre-unlab-f2-seed44` | CRNN + CTC (HTR hebreo) | 5,33 M | Entrenado con 50.000 lineas sinteticas; evaluado en 152 lineas | MIT | Pesos en safetensors; datos no publicados |
| Otros checkpoints de `exp44` (mismo autor) | CRNN + CTC | no disponible | Distintos folds/semillas | MIT (segun el repo) | No documentados en la informacion disponible |
| Modelos HTR con arquitectura transformer (p. ej. TrOCR) | Vision encoder-decoder | no disponible | Preentrenados en corpus generales latinos | Varía segun modelo | No disponible para hebreo sefardi en la informacion consultada |

No hay modelos comparables documentados en la informacion proporcionada; la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias
- Doble uso de la licencia: los pesos se publican con MIT, pero las transcripciones de referencia son CC BY-SA 4.0 y las imagenes pertenecen a British Library / National Library of Israel bajo el proyecto Ktiv; cualquier uso de datos derivados debe respetar esas condiciones.
- Reproducibilidad limitada: el corpus sintetico (`mt_glyph_c_f2_50k`), las imagenes del manuscrito y las lineas de evaluacion no se publican, por lo que no es posible reproducir el CER/WER reportado.
- Rendimiento bajo: CER 0,2234 y WER 0,8545 implican que aproximadamente una de cada cuatro caracteres y la gran mayoria de las palabras contienen errores; no es apto para transcripcion automatica sin revision humana.
- Sesgo de dominio: el modelo se entrena sobre un unico estilo de escritura (sefardi, siglo XV) y un unico manuscrito; no hay evidencia de generalizacion a otras manos, epocas o generos textuales.
- Entrenamiento solo sintetico: no se documenta ajuste fino con lineas reales, por lo que el modelo es vulnerable a diferenciales de dominio entre el render sintetico y el escaneo real (ruido, tinta, degradacion del pergamino).
- Sin modelo de lenguaje en decodificacion: greedy puro, sin correccion lexica ni restricciones de vocabulario hebreo, lo que penaliza especialmente el WER.
- Metadatos incompletos: sin `pipeline_tag`, sin idiomas declarados y sin ficha de evaluacion formal; cualquier integracion en produccion exige validacion propia.
- Riesgo de alucinacion a nivel de secuencia: aunque CTC no genera texto libre, puede emitir caracteres espurios o repetidos en zonas degradadas de la linea.
- Sin soporte de cuantizacion ni de formatos alternativos: solo safetensors, lo que obliga a usar el codigo original del autor para la parte convolucional y recurrente.
- Modelo experimental de investigacion: cero descargas y cero likes en el Hub en el momento de la consulta; no hay garantia de mantenimiento ni issues atendidos.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f2-seed44
- Repositorio de transcripciones HTR Winter School 2025 (grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imagenes, British Library / National Library of Israel): no disponible enlace directo en la informacion proporcionada
- Paper o blog del autor: no disponible
- Demo: no disponible
