# cyttic/exp44-crnn-mishneh-ft-selftrain-f2-seed44

## Resumen

El modelo `cyttic/exp44-crnn-mishneh-ft-selftrain-f2-seed44` es un lector HTR (reconocimiento de texto manuscrito, del inglés *Handwritten Text Recognition*) basado en una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC, desarrollado por el usuario de Hugging Face `cyttic`. Forma parte del experimento exp44, en su variante `b_f2_ft_s44`, y se obtiene mediante *fine-tuning* del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f2-seed44` con la semilla 44 y el *fold* 2.

El modelo está especializado en la transcripción de líneas de manuscrito del *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV, escritura sefardí). Su interés radica en que aplica un método de entrenamiento con etiquetas generadas automáticamente (*self-training*): combina 153 líneas transcritas manualmente de 2 páginas con 258 líneas de otras páginas cuyas etiquetas fueron producidas por el propio modelo de 2 páginas. Sobre las páginas de desarrollo (2 páginas, 152 líneas, decodificación greedy) el autor reporta un CER de 0,0306 y un WER de 0,1342.

Con 5.329.926 parámetros de pesos y licencia MIT, el modelo es ligero y puede ejecutarse en hardware modesto. No obstante, su dominio es muy restringido: no hay información pública sobre idiomas adicionales, capacidades generativas ni benchmarks comparativos, y las imágenes de línea y los conjuntos sintéticos no se publican en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: manuscrito hebreo sefardi del *Mishneh Torah*) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN con decodificacion CTC, un esquema clasico para HTR de lineas: capas convolucionales para extraer caracteristicas de la imagen de la linea, seguido de capas recurrentes para modelar la secuencia y una salida CTC que evita la necesidad de alineacion caracter a caracter. El checkpoint es un *fine-tune* del modelo `cyttic/exp44-crnn-mishneh-pre-k2-f2-seed44`, con semilla 44 y *fold* 2, dentro del experimento exp44 sobre el metodo de paginas sin etiquetar.

Los datos de entrenamiento constan de 153 lineas transcritas manualmente de 2 paginas y 258 lineas de otras paginas cuyas etiquetas fueron leidas por el modelo de 2 paginas (autoetiquetado). Las transcripciones provienen del HTR Winter School 2025, grupo de hebreo (liderado por Bianca Plattner), bajo licencia CC BY-SA 4.0, y las imagenes del proyecto Ktiv de la British Library y la National Library of Israel. No se detalla el numero de tokens, la composicion completa del dataset ni si se empleo RLHF o DPO, algo poco habitual en modelos HTR.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre imagenes del *Mishneh Torah* en escritura sefardi.
- Transcripcion con decodificacion CTC y decodificacion greedy, con metricas reportadas de CER y WER.
- Aprendizaje semi-supervisado mediante autoetiquetado de paginas adicionales (*self-training*).
- Capacidad multilingue: no disponible; el dominio documentado es el manuscrito hebreo sefardi.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles (el modelo no es generativo de texto libre).
- Capacidades especiales: no disponibles.

## Casos de uso

- Digitalizacion de manuscritos hebreos medievales: el modelo transcribe lineas del *Mishneh Torah* (Or. 10037) a partir de imagenes, aprovechando su entrenamiento especifico sobre esta escritura sefardi.
- Proyectos de investigacion en HTR: sirve como punto de partida para experimentos de *self-training* con paginas sin etiquetar, replicando el flujo exp44.
- Generacion de etiquetas automaticas para nuevos lotes de lineas: las salidas del modelo pueden alimentar el entrenamiento de versiones posteriores, como se hizo con las 258 lineas autoetiquetadas.
- Evaluacion comparativa de estrategias de *fine-tuning* (semillas y *folds*): al ser un checkpoint ligero (5,3 M de parametros), permite iterar rapido en validacion cruzada.
- Transcripcion asistida para bibliotecas y archivos: como primera pasada sobre imagenes de lineas para que un revisor humano corrija un CER de referencia de 0,0306.
- Integracion en pipelines de preservacion digital: al usar safetensors y licencia MIT, puede desplegarse como componente de un flujo de digitalizacion en produccion.

## Benchmarks y rendimiento

Unicos resultados publicados por el autor (paginas de desarrollo: 2 paginas, 152 lineas, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0,0306 |
| WER | 0,1342 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5,3 M de parametros el modelo es muy pequeno y deberia caber con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer (por ejemplo, series RTX) seria suficiente, aunque el autor no lo especifica.
- Cabe en consumer GPU: si, dado el numero de parametros (5,3 M), aunque no hay confirmacion explicita del autor.
- Opciones de despliegue: no disponibles; al tratarse de un CRNN CTC con pesos safetensors, requiere el codigo de inferencia del autor o un framework compatible con vision por computador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (lectores HTR CRNN CTC para manuscrito hebreo sefardi).

## Limitaciones y advertencias

- Dominio muy restringido: entrenado unicamente sobre lineas del *Mishneh Torah* (Or. 10037) en escritura sefardi del siglo XV; no hay evidencia de generalizacion a otras manos, manuscritos o idiomas.
- Sesgos conocidos: no disponibles; cabe esperar el sesgo derivado del corpus de desarrollo de 2 paginas y del autoetiquetado.
- Riesgo de alucinacion: el modelo CTC puede producir inserciones, sustituciones y omisiones; las metricas reportadas (CER 0,0306, WER 0,1342) sobre 152 lineas deben tratarse como estimacion sobre un conjunto de desarrollo pequeno, no como rendimiento garantizado en produccion.
- Restricciones de licencia: el modelo es MIT, pero las transcripciones fuente estan bajo CC BY-SA 4.0 y las imagenes pertenecen a British Library / National Library of Israel (proyecto Ktiv); debe respetarse la atribucion y las condiciones de uso de las fuentes.
- Las imagenes de linea y los conjuntos sinteticos no se publican en el repositorio, lo que dificulta la reproduccion exacta.
- No se dispone de informacion sobre idiomas soportados, cuantizacion ni pipeline en el Hub, lo que limita su integracion directa en herramientas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-selftrain-f2-seed44
- Modelo base del *fine-tune*: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f2-seed44
- Transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imagenes, British Library / National Library of Israel): no disponible como URL directa en la informacion proporcionada.
- Paper: no disponible.
- Demo: no disponible.
