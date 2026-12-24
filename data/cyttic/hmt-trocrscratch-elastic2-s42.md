# cyttic/hmt-trocrscratch-elastic2-s42

## Resumen

El modelo `cyttic/hmt-trocrscratch-elastic2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de un experimento de transferencia de metricas htr-metrics-transfer centrado en el estudio del efecto de la aumentacion de datos: la variante `trocrscratch` con la aumentacion `elastic2` y la semilla 42.

El entrenamiento se realizo sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores de desarrollo, con decodificacion greedy y sin modelo de lenguaje. Sobre el conjunto de test HHD Option-B el modelo obtiene CER de 0,2533 y WER de 0,8206, valores propios de un estudio exploratorio de HTR y no de un sistema listo para produccion.

El modelo pesa aproximadamente 22,4 millones de parametros (en torno a 0,1 GB en safetensors) y esta etiquetado exclusivamente para el idioma hebreo (`he`). Su licencia `cc-by-nc-sa-4.0` restringe el uso comercial y obliga a compartir bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder-decoder tipo TrOCR (detalles exactos no disponibles) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nombre `trocrscratch` indica un TrOCR entrenado desde cero (*from scratch*), es decir, sin partir de los pesos preentrenados del TrOCR original. El modelo emplea una cabeza de reconocimiento con decodificacion CTC (etiqueta `ctc` en la model card) y usa decodificacion greedy sin modelo de lenguaje durante la evaluacion. No se dispone de informacion detallada sobre el número de tokens de entrenamiento, la composicion del dataset mas alla del split utilizado ni sobre el uso de tecnicas de alineacion como RLHF o DPO, algo impropio de un modelo discriminatorio de HTR.

En cuanto al entrenamiento, el autor indica que se empleo el split de entrenamiento de `cyttic/hhd-optionb-split` con exclusion de los escritores reservados para desarrollo, aplicando la aumentacion `elastic2` (transformaciones elasticas sobre las imagenes manuscritas) y la semilla 42. El modelo forma parte de un estudio comparativo de aumentacion (`htr-metrics-transfer`) cuyos detalles completos se recogen en el archivo `results.json` del repositorio.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imagenes.
- Decodificacion CTC con estrategia greedy.
- Generacion de transcripciones con metricas CER y WER reportadas sobre el conjunto de test HHD Option-B.
- No se ha documentado soporte de tool calling ni de function calling.
- No se ha documentado capacidad de razonamiento multi-paso, agentes o modo de pensamiento.
- No se ha documentado capacidad multilingue mas alla del hebreo.
- No se ha documentado capacidad de vision general (descripcion de imagenes o VQA); el uso es especificamente HTR.

## Casos de uso

- Digitalizacion de archivos manuscritos en hebreo: el modelo puede transcribir imagenes de documentos historicos o administrativos escaneados, con la advertencia de que su CER de 0,2533 exige revision humana posterior.
- Investigacion academica en HTR: sirve como punto de comparacion controlado dentro del estudio `htr-metrics-transfer` para medir el efecto de la aumentacion `elastic2` frente a otras variantes y semillas.
- Linea base para modelos de reconocimiento de escritura hebrea: al ser un TrOCR entrenado desde cero con CTC, es un candidato natural como referencia para evaluar tecnicas de preentrenamiento o modelos mas grandes.
- Prototipado rapido de pipelines de reconocimiento de formularios manuscritos con herramientas como `transformers` o `vLLM` (si soporta el backend) en entornos de laboratorio.
- Generacion de datos etiquetados automaticos provisionales en corpus hebreos, siempre que el volumen de errores sea tolerable o se acompañe de pasos de correccion.
- Experimentos de aumentacion de datos: reproducir el entrenamiento con la semilla 42 permite aislar el impacto de `elastic2` respecto a otras politicas de aumentacion.
- Evaluacion de la transferencia de metricas entre conjuntos: el modelo puede usarse para estudiar como se correlacionan CER y WER entre distintos splits y autores.

## Benchmarks y rendimiento

| Modelo | Conjunto | CER | WER | Decodificacion |
|---|---|---|---|---|
| cyttic/hmt-trocrscratch-elastic2-s42 | HHD Option-B test | 0,2533 | 0,8206 | Greedy, sin LM |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 22,4 millones de parametros en safetensors (repo de 0,1 GB) el modelo cabe comodamente en cualquier GPU consumer y es ejecutable incluso en CPU.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada; tambien una A100 o H100 si se integra en un flujo de investigacion ya existente.
- Cabe en GPU consumer: si, practicamente en la totalidad del rango actual.
- Opciones de despliegue: Hugging Face `transformers` (pipeline de reconocimiento de imagenes si el autor lo publica, o carga manual del `AutoModelForCausalLM`/`VisionEncoderDecoderModel`), y despliegue en servidor con frameworks tipo TGI o vLLM; no se ha confirmado el soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-elastic2-s42 | 22,4 M | no disponible | hebreo | cc-by-nc-sa-4.0 | Hugging Face |
| TrOCR (Microsoft, base/large) | 62 M / 334 M | no aplica (imagen) | ingles principalmente | MIT (repositorio original) | Hugging Face |
| Otros modelos HTR hebreo | no disponible | no disponible | hebreo | no disponible | no disponible |

No se conocen alternativas publicas comparables especificamente entrenadas para HTR en hebreo con las que contrastar CER y WER. La comparacion con TrOCR generico es solo orientativa, ya que los parametros, el idioma y el regimen de entrenamiento (desde cero y con CTC) difieren.

## Limitaciones y advertencias

- CER de 0,2533 y WER de 0,8206 sobre el test HHD Option-B: la tasa de error por palabra superior al 80 % hace el modelo inadecuado para transcripcion sin revision humana.
- Entrenado sin modelo de lenguaje en la decodificacion, lo que previsiblemente degrada la salida frente a sistemas con correccion linguistica.
- Etiquetado exclusivamente para hebreo (`he`); no se garantiza comportamiento en otros idiomas o alfabetos.
- Licencia `cc-by-nc-sa-4.0`: prohibido el uso comercial y obligacion de compartir derivados bajo la misma licencia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por terceros.
- El repositorio no declara pipeline en el Hub, por lo que la integracion con herramientas automaticas puede requerir carga manual.
- Riesgo de sesgo derivado del corpus HHD y de los escritores concretos incluidos en el split de entrenamiento; el modelo puede degradarse con escritores o estilos no vistos.
- El detalle exacto del entrenamiento no esta documentado en la model card, sólo indicado como disponible en `results.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-elastic2-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Archivo de resultados del autor (referenciado en la model card): `results.json` en el repositorio del modelo
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web.
