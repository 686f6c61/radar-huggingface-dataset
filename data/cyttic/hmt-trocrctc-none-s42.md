# cyttic/hmt-trocrctc-none-s42

## Resumen

`cyttic/hmt-trocrctc-none-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) desarrollado por el usuario cyttic dentro de un estudio de aumento de datos denominado "htr-metrics-transfer", en su primera ola (wave 1). El modelo emplea una arquitectura TrOCR con cabecera CTC (Connectionist Temporal Classification), entrenado sobre el conjunto `cyttic/hhd-optionb-split` excluyendo los escritores del conjunto de desarrollo, y se evalua sobre el split de test HHD Option-B con decodificacion greedy y sin modelo de lenguaje.

El modelo esta orientado a la transcripcion automatica de manuscritos en hebreo, un dominio con escasez de recursos publicos frente a otros idiomas. Su relevancia practica radica en que sirve como punto de referencia experimental (baseline sin aumento de datos, semilla 42) para medir como distintas estrategias de aumento afectan la transferencia de metricas en HTR. Los pesos publicados ocupan aproximadamente 87 millones de parametros y un repositorio de 0,3 GB.

Se trata de un modelo de investigacion con licencia no comercial, descargas nulas en el momento de la consulta y etiquetado como tarea `htr` con decodificacion `ctc`. Cualquier uso productivo o comercial queda fuera de su proposito declarado y restringido por la licencia CC BY-NC-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (vision encoder + decoder transformer) con cabecera CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | he (hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR, que combina un encoder de vision tipo Vision Transformer para procesar imagenes de lineas manuscritas y un decoder transformer de texto, acoplado aqui a una cabecera CTC en lugar del decodificado autoregresivo estandar. La nomenclatura `trocrctc` en el identificador y la etiqueta `ctc` confirman esta variante. La decodificacion greedy sin modelo de lenguaje indica que las predicciones finales se obtienen de forma directa a partir de las distribuciones emitidas por la cabecera CTC, sin rescoring externo.

El entrenamiento se realizo sobre el split de train de `cyttic/hhd-optionb-split` menos los escritores del conjunto de desarrollo, lo que convierte la evaluacion en una prueba de generalizacion a escritores no vistos. El experimento corresponde a la combinacion "augmentation = none" (sin aumento de datos) y semilla 42 dentro de la primera ola del estudio `htr-metrics-transfer`. No se dispone en la informacion proporcionada del numero exacto de tokens o lineas de entrenamiento, la composicion detallada del dataset ni si se aplicaron etapas de ajuste como RLHF o DPO (en HTR no son habituales; se desconoce si existio ajuste fino adicional).

## Capacidades

- Reconocimiento de texto manuscrito en hebreo sobre imagenes (lineas de texto manuscrito).
- Emision de transcripciones mediante decodificacion CTC greedy, sin modelo de lenguaje de rescoring.
- Salida a nivel de caracteres orientada al calculo de CER y WER.
- Capacidad de generalizacion a escritores no vistos (evaluada en el test HHD Option-B).
- No soporta tool calling, function calling ni uso agentico (es un modelo de vision-texto para HTR, no un chat/instruct).
- No dispone de capacidades multilingues: el unico idioma declarado es he.
- No dispone de modo de razonamiento, vision general (VQA) ni audio; su unico input funcional son imagenes de manuscritos.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: el modelo transcribe lineas manuscritas de documentos escaneados, adecuado por su entrenamiento especifico en HTR hebreo y su ligereza (87 M de parametros).
- Estudio comparativo de aumento de datos en HTR: sirve como baseline "augmentation = none" para medir el efecto de tecnicas de aumento sobre CER/WER en la transferencia de metricas (proposito declarado del estudio).
- Reproduccion de experimentos de investigacion: la semilla 42 y los detalles en `results.json` permiten reproducir la linea base de la wave 1.
- Evaluacion de generalizacion a escritores no vistos: el diseno del split (train sin escritores de dev, test HHD Option-B) lo hace idoneo para probar robustez ante nueva caligrafia.
- Integracion en pipelines OCR de bajo coste: al ser un modelo pequeno con pesos safetensors, puede desplegarse en infraestructura modesta para transcripcion por lotes de corpus hebreos.
- Generacion de etiquetas preliminares para anotacion: las salidas CTC greedy pueden usarse como preanotaciones que revisores humanos corrigen, acelerando la creacion de datasets HTR.
- Investigacion sobre decodificado CTC sin LM: permite aislar la calidad del acoustic model frente a sistemas con rescoring de lenguaje, midiendo la brecha que introduce el LM.

## Benchmarks y rendimiento

Resultados reportados en el model card (test HHD Option-B, decodificacion greedy, sin LM):

| Metrica | Valor |
|---|---|
| CER | 0.1245 |
| WER | 0.4967 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; estos no aplican directamente a un modelo HTR. No se dispone de comparaciones numericas frente a otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parametros en safetensors, en fp32 ocupa aproximadamente 0,35 GB de pesos; en fp16/bf16 unos 0,17 GB. La VRAM total depende de la resolucion de las imagenes de entrada y del tamano de batch, no disponible en la informacion.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe holgadamente en cualquier GPU consumer (RTX 3060/4060/4090) y tambien en CPU para inferencia por lotes a baja escala.
- GPU consumer: si, cabe en GPUs con 4 GB o mas de VRAM; no se dispone de mediciones concretas.
- Opciones de despliegue: pesos en safetensors, compatibles con librerias de transformers (Piper/PyTorch). No se publican configuraciones para vLLM, llama.cpp, Ollama ni TGI; al ser un encoder-decoder de vision con CTC, la ruta habitual seria una pipeline de inferencia en PyTorch/Transformers. No disponible la disponibilidad de formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-none-s42 | 87,3 M | no disponible | cc-by-nc-sa-4.0 | Hugging Face (0 descargas) | Baseline HTR hebreo, TrOCR+CTC, CER 0.1245 / WER 0.4967 |
| TrOCR (Microsoft, generico en ingles) | ~334 M (base) | no disponible | MIT (segun version) | Hugging Face | Referencia de la arquitectura; no entrenado en hebreo |
| Otros modelos HTR hebreos | no disponible | no disponible | no disponible | no disponible | No identificados en la informacion proporcionada |

La informacion disponible no permite una comparativa cuantitativa con alternativas de la misma tarea en hebreo; los datos de TrOCR generico se incluyen solo como referencia arquitectonica.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y requiere compartir bajo la misma licencia las obras derivadas; no apta para productos comerciales sin permiso del autor.
- Unico idioma soportado: hebreo. No se garantiza rendimiento en otros idiomas ni en texto impreso.
- Calibracion experimental: es un modelo de investigacion (semilla 42, sin aumento), no un modelo de produccion validado; 0 descargas y 0 likes en el Hub a la fecha.
- WER elevado (0.4967) frente a CER (0.1245) en decodificacion greedy sin LM, lo que indica errores a nivel de palabra relevantes; el rescoring con modelo de lenguaje no esta incluido.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas ante caligrafias fuera de distribucion; generalizacion validada solo en HHD Option-B.
- No se documentan sesgos especificos ni mitigaciones; no hay informacion sobre el dataset mas alla de `cyttic/hhd-optionb-split`.
- No apto para tool calling, agentes ni tareas generativas generales; su ambito es exclusivamente HTR.
- Ausencia de informacion sobre cuantizacion, latencias y despliegue en servidores de inferencia; requiere validacion propia antes de integrar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-none-s42
- Dataset citado (`cyttic/hhd-optionb-split`): https://huggingface.co/datasets/cyttic/hhd-optionb-split (referencia mencionada en la model card)
- Archivo de resultados (`results.json`): referenciado en la model card, no se dispone de URL directa en la informacion proporcionada.
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
