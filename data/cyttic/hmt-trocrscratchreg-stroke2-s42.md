# cyttic/hmt-trocrscratchreg-stroke2-s42

## Resumen

El modelo `cyttic/hmt-trocrscratchreg-stroke2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) entrenado por el usuario cyttic dentro de un estudio de aumento (augmentation) denominado `htr-metrics-transfer`. Se trata de una variante de TrOCR (`trocrscratchreg`) con la augmentation `stroke2` y la semilla 42, entrenada sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split` eliminando los escritores de validacion.

Resuelve la transcripcion automatica de imagenes de texto manuscrito en hebreo (`he`), usando un esquema de decodificacion CTC con decodificacion greedy y sin modelo de lenguaje. Es relevante como artefacto de investigacion reproducible para comparar tecnicas de augmentation en HTR y para documentar el efecto del transfer entre metricas.

Los resultados publicados en la model card son modestos: CER 0,5153 y WER 1,0909 sobre el test HHD Option-B. El modelo tiene 22.421.004 parametros, pesos en safetensors y un tamano de repositorio de 0,1 GB, lo que lo hace ligero para inferencia experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (`trocrscratchreg`), encoder-decoder transformer con decodificacion CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el maximo de secuencia de etiquetas CTC no se documenta) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizacion publicada) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR en su variante `trocrscratchreg`, es decir, un transformer encoder-decoder entrenado desde cero (*scratch*) con un cabezal de decodificacion CTC, segun indican las etiquetas `htr` y `ctc`. El tamano de 22,4 millones de parametros corresponde a una configuracion pequena, adecuada para entrenamiento experimental sobre imagenes de lineas o palabras manuscritas.

Los datos de entrenamiento proceden del split de entrenamiento de `cyttic/hhd-optionb-split` con los escritores de validacion excluidos, y se aplico la augmentation `stroke2`. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO; en HTR, la optimizacion tipica se realiza directamente con perdida CTC sobre pares imagen-transcripcion. La evaluacion se hizo sobre el test HHD Option-B con decodificacion greedy y sin modelo de lenguaje, con resultados CER 0,5153 y WER 1,0909. El autor remite a `results.json` para obtener el detalle experimental.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imagenes.
- Transcripcion con decodificacion CTC greedy, sin apoyo de lenguaje.
- Capacidad de fine-tuning sobre corpus HTR y de comparacion entre variantes de augmentation.
- No se documentan capacidades de generacion abierta de texto, codigo, matematicas ni vision general.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues: solo hebreo.
- No se documentan modos especiales como thinking mode, audio o modos de vision general.

## Casos de uso

- Investigacion reproducible en HTR: permite replicar el experimento `stroke2` con semilla 42 y comparar CER/WER frente a otras augmentations del estudio `htr-metrics-transfer`.
- Evaluacion comparativa de metodos de augmentation: sirve como punto de partida para medir el impact del aumento de datos sobre un mismo split de entrenamiento.
- Linea base para modelos con decodificacion asistida por lenguaje: la configuracion sin LM da una referencia limpia para cuantificar cuanta mejora aporta un modelo de lenguaje en hebreo.
- Prototipado de transcripcion de documentos manuscritos en hebreo: el modelo puede procesar imagenes de lineas de texto para generar transcripciones iniciales en entornos de investigacion.
- Analisis de error y transferencia entre metricas: un CER de 0,5153 y un WER de 1,0909 son utiles para estudiar la relacion entre errores de caracteres y de palabras.
- Generacion de transcripciones en pipelines de anotacion semi-automatica: el modelo puede producir borradores que luego se revisan manualmente, siempre que su licencia no comercial encaje en el contexto del proyecto.
- Docencia y experimentacion: el modelo es pequeno (22,4 M de parametros, 0,1 GB) y sirve para demostrar el funcionamiento de CTC en HTR en maquinas de laboratorio.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el test HHD Option-B (decodificacion greedy, sin LM):

| Metrica | Valor |
|---|---|
| CER | 0,5153 |
| WER | 1,0909 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Al tener 22,4 millones de parametros y un repositorio de 0,1 GB, la inferencia es muy ligera; no se ha publicado una estimacion formal de VRAM.
- Es viable en GPU de consumo como RTX 3060, RTX 4090 o incluso en CPU para lotes pequenos, sin que exista una medicion oficial.
- Opciones de despliegue: la carga de safetensors es directa con la libreria de transformers; llama.cpp, Ollama y TGI no se han documentado para este artefacto.
- Latencia y throughput: no disponible.
- Para entrenamiento o fine-tuning, una GPU con al menos 8-16 GB de VRAM deberia ser suficiente por el tamano del modelo, aunque no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrscratchreg-stroke2-s42` | 22.421.004 | no disponible | CER 0,5153; WER 1,0909 (HHD Option-B) | cc-by-nc-sa-4.0 | publico en HF |
| Otras variantes `trocrscratchreg` del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible | cc-by-nc-sa-4.0 (indicativa) | publico en HF, no verificado |
| TrOCR base (Microsoft) | no disponible en esta ficha | no disponible | no disponible | no disponible | publico en HF, no verificado |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a metadatos y queda como "no disponible" en rendimiento.

## Limitaciones y advertencias

- Rendimiento limitado: un CER de 0,5153 y un WER de 1,0909 implican transcripciones muy degradadas; no es apto para produccion sin revisio humana y/o modelo de lenguaje adicional.
- Entrenado exclusivamente en hebreo: no generaliza a otros alfabetos ni idiomas.
- Sesgos conocidos: no disponibles, pero al entrenarse sobre un conjunto concreto de escritores existe riesgo de sesgo hacia las caracteristicas de esos escribientes y posible degradacion con escritura no vista.
- Riesgo de alucinacion: como modelo generativo CTC, puede producir secuencias de caracteres plausibles pero incorrectas cuando la imagen es ambigua.
- Restriccion de licencia: cc-by-nc-sa-4.0 impide el uso comercial y exige compartir adaptaciones bajo la misma licencia (Share-Alike).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni soporte.
- Pipeline no disponible en metadatos del Hub: puede requerir carga manual del checkpoint y configuracion especifica.
- No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni las condiciones exactas de replica; la reproducibilidad depende de `results.json` y del dataset `cyttic/hhd-optionb-split`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-stroke2-s42
- Dataset referido en la model card: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Otros enlaces (paper, blog, repositorios, demos): no disponible en la informacion proporcionada.
