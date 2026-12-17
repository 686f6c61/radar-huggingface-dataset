# cyttic/trocr-webfonts8

## Resumen

`cyttic/trocr-webfonts8` es un modelo de reconocimiento optico de caracteres (OCR) basado en la arquitectura TrOCR (VisionEncoderDecoder) y publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino del modelo `cyttic/exp2-frozen-benyehuda-cont`, que a su vez deriva de la familia TrOCR, y esta orientado a la transcripcion de texto en imagenes renderizadas con fuentes web (de ahi el sufijo "webfonts"). El modelo cuenta con 299.495.168 parametros y un tamano de repositorio de 3,6 GB en formato safetensors.

La relevancia de este modelo es limitada pero concreta: es un checkpoint de investigacion con metricas de evaluacion declaradas (CER de 0,0199 y WER de 0,0549 en el conjunto de evaluacion), lo que indica una tasa de error baja en la tarea de transcripcion para la que fue entrenado. Sin embargo, la documentacion es muy escasa (la model card contiene multiples secciones marcadas como "More information needed") y la licencia CC BY-NC-SA 4.0 restringe el uso comercial.

El modelo esta pensado para pipelines de vision-lenguaje del tipo image-text-to-text, es decir, recibe una imagen y genera la secuencia de texto correspondiente. No dispone de informacion publicada sobre idiomas soportados, datos de entrenamiento ni benchmarks comparativos con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoder (TrOCR) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,6 GB |
| Modelo base | cyttic/exp2-frozen-benyehuda-cont |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema encoder-decoder de vision-lenguaje en el que un codificador de vision procesa la imagen de entrada y un decodificador de texto genera la transcripcion. El checkpoint deriva de `cyttic/exp2-frozen-benyehuda-cont`, cuyo nombre sugiere un ajuste con componentes congelados y continuacion de entrenamiento, aunque no se detalla que partes de la red permanecieron congeladas ni que datos se emplearon.

El entrenamiento se realizo con el Trainer de Hugging Face durante 3 epocas, con un total de 46.500 pasos, learning rate de 2e-05, batch size de entrenamiento de 8 (16 con acumulacion de gradientes de 2), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 4.650 pasos de calentamiento y semilla 42. La evolucion de la validacion muestra una reduccion sostenida de la perdida (de 2,0382 en el paso 2.000 a 0,3767 en el paso 46.500) y de las metricas de error: el CER baja de 0,1861 a 0,0199 y el WER de 0,3904 a 0,0549. No se especifica la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes con texto renderizado, presumiblemente con fuentes web segun el nombre del checkpoint.
- Generacion de texto a partir de imagenes en el formato image-text-to-text.
- Transcripcion de lineas o regiones de texto con metricas de error bajas (CER 0,0199, WER 0,0549 en evaluacion).
- No hay evidencia de soporte de tool calling, function calling ni agentes.
- No hay evidencia de razonamiento multi-paso, modo thinking, vision general (mas alla de OCR) ni capacidades de audio.
- Capacidades multilingues: no disponibles; no se documenta el conjunto de idiomas.

## Casos de uso

- Digitalizacion de documentos renderizados en web: el modelo puede transcribir capturas o imagenes de texto generado con fuentes web, aprovechando su entrenamiento especifico en ese dominio.
- Extraccion de texto en pipelines de accesibilidad: convertir imagenes de texto en cadenas legibles para lectores de pantalla o indexacion, con la advertencia de que la licencia no permite uso comercial.
- Investigacion en OCR de fuentes tipograficas: como checkpoint de referencia para experimentos academicos sobre reconocimiento de tipografias web, dado su caracter de modelo de investigacion.
- Evaluacion comparativa de TrOCR: servir como punto de partida para medir el impacto de ajustes finos sobre el modelo base en tareas de transcripcion.
- Prototipado de sistemas de lectura de etiquetas o carteles digitales en entornos no comerciales, siempre que las imagenes de entrada sean de fuentes renderizadas.
- Generacion de datasets sinteticos de OCR: usar el modelo para etiquetar automaticamente imagenes de texto en procesos de destilacion o aumento de datos en contextos de investigacion.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y corresponden a la evaluacion durante el entrenamiento (no hay comparativa con otros modelos). El model-index declara una entrada sin resultados adicionales.

| Metrica | Valor en evaluacion (paso 46.500) |
|---|---|
| Loss | 0,3767 |
| CER | 0,0199 |
| WER | 0,0549 |

Evolucion destacada durante el entrenamiento:

| Paso | Validation Loss | CER | WER |
|---|---|---|---|
| 2.000 | 2,0382 | 0,1861 | 0,3904 |
| 10.000 | 0,8963 | 0,0641 | 0,1593 |
| 20.000 | 0,5514 | 0,0330 | 0,0883 |
| 30.000 | 0,4301 | 0,0239 | 0,0660 |
| 40.000 | 0,3890 | 0,0214 | 0,0586 |
| 46.500 | 0,3767 | 0,0199 | 0,0549 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 299,5 millones de parametros en precision completa (fp32) se situaria en torno a 1,2 GB de pesos; en fp16/bf16 alrededor de 0,6 GB; en cuantizacion de 8 bits aproximadamente 0,3 GB. No hay datos oficiales de cuantizacion publicados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en precision reducida; GPU de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida, dado el reducido numero de parametros.
- Opciones de despliegue: al estar en formato transformers con safetensors, es compatible con la libreria transformers y con servidores como TGI o vLLM (si el pipeline image-text-to-text esta soportado). No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-webfonts8 | 299,5 M | no disponible | CER 0,0199 / WER 0,0549 (eval. propia) | CC BY-NC-SA 4.0 | Hugging Face |
| TrOCR base (microsoft/trocr-base) | ~334 M (encoder+decoder) | no disponible | no disponible en esta ficha | MIT (segun publicacion original) | Hugging Face |
| TrOCR large (microsoft/trocr-large) | ~558 M | no disponible | no disponible en esta ficha | MIT (segun publicacion original) | Hugging Face |

La comparativa se limita a la familia TrOCR por ser la arquitectura de referencia; no hay datos de rendimiento de los modelos base en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse presumiblemente con fuentes web, puede presentar sesgos hacia ese tipo de tipografias y degradarse con texto manuscrito o fuentes no vistas.
- Riesgo de alucinacion: en OCR, el riesgo se manifiesta como sustituciones o omisiones de caracteres; las metricas declaradas (CER 0,0199, WER 0,0549) indican errores residuales no nulos.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni los idiomas soportados; el nombre del checkpoint sugiere un enfoque en fuentes web, no en texto general.
- Restricciones de licencia: CC BY-NC-SA 4.0 prohibe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no es apta para productos comerciales sin autorizacion.
- Caveats para produccion: la model card esta incompleta (secciones "More information needed"), no hay datos de entrenamiento ni de evaluacion independiente, y el modelo tiene muy pocas descargas (6) y ninguna valoracion, lo que reduce la confianza en su robustez.
- El modelo base (`cyttic/exp2-frozen-benyehuda-cont`) no esta documentado en la informacion disponible, por lo que se desconoce su procedencia exacta y sus condiciones de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/trocr-webfonts8
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Paper de TrOCR (referencia de la arquitectura): no disponible en la informacion proporcionada
