# cyttic/exp44-crnn-mishneh-pre-k9-f0-seed43

## Resumen

`exp44-crnn-mishneh-pre-k9-f0-seed43` es un modelo de reconocimiento de texto manuscrito (HTR) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal recurrente convolucional (CRNN) con cabeza CTC entrenada para leer lineas de la *Mishneh Torah* manuscrita en escritura sefardi del siglo XV, conservada en la British Library (Or. 10037). El modelo forma parte del experimento `exp44`, un metodo de entrenamiento con paginas sin etiquetar, y corresponde a la ejecucion `d_f0_pre_s43`: preentrenamiento desde cero, semilla 43 y pliegue (fold) 0.

El modelo se ha entrenado con 50.000 lineas sinteticas del conjunto local `mt_glyph_d_f0_50k` y se evalua sobre dos paginas de desarrollo (152 lineas) con decodificacion greedy, obteniendo un CER de 0,2791 y un WER de 0,9091. Con 5.329.926 parametros de pesos completos y un repositorio de 0,0 GB, es un modelo pequeno orientado a un nicho muy concreto: la transcripcion automatica de manuscritos hebreos medievales en un contexto de investigacion academica (HTR Winter School 2025).

Su relevancia actual es limitada fuera de ese ambito: se publica como artefacto reproducible de un estudio de HTR, con licencia MIT, sin pipeline declarado ni datos de idiomas en los metadatos del Hub, y sin resultados de benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles en metadatos; el entrenamiento y la evaluacion son en hebreo manuscrito (escritura sefardi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con salida CTC, el esquema habitual para reconocimiento de lineas de texto manuscrito: una pila convolucional extrae caracteristicas de la imagen de la linea y una parte recurrente modela la secuencia antes de la cabeza CTC, que permite alinear la salida con la transcripcion sin segmentacion previa. El nombre del modelo indica preentrenamiento desde cero con la semilla 43 y el pliegue 0, dentro de la variante `pre` del experimento `exp44`.

Los datos de entrenamiento son 50.000 lineas sinteticas generadas en el conjunto local `mt_glyph_d_f0_50k`, que no se publica en el repositorio. La evaluacion se realiza sobre dos paginas de desarrollo del manuscrito *Mishneh Torah* (British Library, Or. 10037, siglo XV) con un total de 152 lineas y decodificacion greedy. No se dispone de informacion sobre el numero de tokens, la composicion detallada del dataset, el uso de RLHF/DPO (no aplicable a un modelo CTC) ni innovaciones tecnicas adicionales.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea en hebreo con escritura sefardi medieval.
- Transcripcion alineada mediante decodificacion CTC sin segmentacion de caracteres.
- Entrenamiento desde sinteticos: puede servir como base para adaptacion a un manuscrito concreto.
- Salida de secuencia de simbolos con metricas CER y WER evaluables.
- No soporta generacion de texto abierta, razonamiento, codigo, matematicas, vision general ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades de audio.
- Capacidades multilingues: no disponibles; el modelo esta orientado a hebreo manuscrito.

## Casos de uso

- Transcripcion asistida de manuscritos hebreos medievales: integrar el modelo en un flujo HTR que procese lineas segmentadas de la *Mishneh Torah* Or. 10037 y produzca transcripciones iniciales para revision humana, aprovechando que esta entrenado especificamente sobre ese manuscrito.
- Investigacion academica en HTR: usar el modelo como linea base reproducible (semilla 43, fold 0) para comparar variantes del metodo `exp44` frente a modelos entrenados con paginas etiquetadas.
- Generacion de datos sinteticos de entrenamiento: el conjunto `mt_glyph_d_f0_50k` (50.000 lineas sinteticas) ilustra un pipeline de sintesis de lineas que puede reutilizarse para otros manuscritos con escasez de etiquetas.
- Evaluacion comparativa de metricas CER/WER: servir como referencia para medir el impacto de tecnicas de preentrenamiento no supervisado frente a valores establecidos (CER 0,2791 y WER 0,9091 en desarrollo).
- Analisis de errores filologicos: con un WER de 0,9091 el resultado no es util sin revision, pero permite estudiar patrones de confusion en escritura sefardi (letras similares, ligaduras) y mejorar el modelo con datos reales.
- Prototipado local en entornos de investigacion: con 5,3 millones de parametros el modelo cabe en cualquier GPU disponible, por lo que puede ejecutarse en un portatil para experimentos de HTR de bajo coste.
- Conservacion y acceso digital: como pieza de un proyecto de digitalizacion de fondos (British Library/National Library of Israel, proyecto Ktiv) para preindexar contenido y priorizar la revision humana de paginas.

## Benchmarks y rendimiento

Unicos resultados disponibles (dos paginas de desarrollo, 152 lineas, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2791 | Desarrollo, 2 paginas / 152 lineas |
| WER | 0,9091 | Desarrollo, 2 paginas / 152 lineas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y los datos citados no permiten comparacion directa con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el numero de parametros (5.329.926, aproximadamente 21 MB en fp32 y unos 11 MB en fp16) cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no disponible; cualquier GPU con al menos 1 GB de memoria es suficiente por tamano.
- Compatibilidad con consumer GPU: si, practicamente cualquiera (GTX 1050, RTX 3050, RTX 4090, etc.), dado el tamano del modelo.
- Opciones de despliegue: no se especifican en la model card; se publican pesos en safetensors, por lo que la carga depende del codigo de inferencia del autor (no se incluye en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables en la informacion, y no existen en el Hub datos suficientes para confrontar este CRNN CTC especifico con otras arquitecturas HTR de manera objetiva.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp44-crnn-mishneh-pre-k9-f0-seed43 | 5.329.926 | no disponible | CER 0,2791 / WER 0,9091 (dev, 152 lineas) | MIT | Hugging Face |
| Alternativas HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: CER de 0,2791 y WER de 0,9091 sobre solo 152 lineas de desarrollo, un conjunto demasiado pequeno para generalizar.
- Dataset sintetico sin publicar: el conjunto `mt_glyph_d_f0_50k` y las imagenes de linea no estan disponibles, lo que impide reproducir el entrenamiento y evaluar la distribucion de datos.
- Dominio muy restringido: entrenado y evaluado sobre un unico manuscrito (Mishneh Torah, Or. 10037); se espera un deterioro fuerte en otros manuscritos, escribas o tradiciones de escritura.
- Idiomas y metadatos incompletos: el Hub no declara idiomas ni pipeline, lo que complica la integracion automatica en plataformas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo (el modelo emite secuencias CTC), pero la decodificacion greedy puede producir transcripciones erroneas con alta confianza aparente.
- Restricciones de licencia: el modelo se publica bajo MIT, pero las transcripciones de referencia provienen de HTR Winter School 2025 (Hebrew group, Bianca Plattner) bajo CC BY-SA 4.0, y las imagenes del manuscrito pertenecen a la British Library / National Library of Israel (proyecto Ktiv); el uso comercial de los datos asociados puede estar sujeto a esas condiciones.
- Ausencia de codigo de inferencia: el repositorio ocupa 0,0 GB y solo contiene los pesos en safetensors, sin documentar el preprocesado de imagenes ni el alfabeto de salida.
- Produccion: no se recomienda su uso en produccion sin revision humana ni sin un proceso de validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f0-seed43
- Transcripciones de referencia (HTR Winter School 2025, Hebrew group): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (The National Library of Israel, imagenes en colaboracion con The British Library): no disponible como enlace en la informacion proporcionada
