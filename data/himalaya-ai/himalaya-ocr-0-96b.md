# himalaya-ai/himalaya-ocr-0.96b

## Resumen
Himalaya OCR es un modelo vision-lenguaje especializado en reconocimiento optico de caracteres (OCR) para documentos en nepalí (escritura devanagari) e inglés. Lo desarrolla Himalaya A.I. Labs y se distribuye como un fine-tune del decodificador de lenguaje de PaddleOCR-VL-1.6, manteniendo intactos el codificador visual, el proyector y el tokenizador del modelo base. Con 958.588.736 parametros (0,96B), esta pensado para ejecutarse tanto en GPU como en CPU, lo que lo hace accesible para despliegues ligeros.

El modelo resuelve un nicho poco cubierto por los OCR generalistas: la digitalizacion de documentos reales nepalies (avisos, cartas, formularios, registros) con mezcla de nepalí e inglés en la misma pagina. Devuelve texto plano en orden de lectura, marca los elementos graficos como logotipos o sellos con la etiqueta `[LOGO]` y procesa celdas de tabla como texto secuencial.

Su relevancia actual radica en que parte de una base solida (PaddleOCR-VL-1.6, Apache-2.0) y aplica un ajuste fino sobre un pipeline de datos propio (NepaliPixel), reportando mejoras sustanciales frente al modelo base en word F1 y en tasa de error de caracteres sobre documentos reales. La licencia Apache-2.0 facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (codificador visual + proyector + decodificador ERNIE), heredada de PaddleOCR-VL-1.6 |
| Parametros totales | 958.588.736 (0,96B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limite de generacion usado en evaluacion: 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nepalí (devanagari), inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers (>=5), con `trust_remote_code=True` |
| Tamano del repositorio | 1,9 GB |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.6 (fine-tune del decodificador) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
La arquitectura es un modelo vision-lenguaje de tipo transformer: un codificador visual procesa la imagen de la pagina, un proyector la alinea con el espacio del decodificador y un decodificador de lenguaje basado en ERNIE genera el texto. Himalaya A.I. Labs mantuvo sin cambios el codificador visual, el proyector, el tokenizador y el codigo de modelo/procesador del base; unicamente ajusto los pesos del decodificador de lenguaje sobre imagenes de documentos nepalies procedentes de su pipeline de datos NepaliPixel.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion operativa destacada es la decodificacion "loop-aware": con decodificacion greedy simple el modelo tiende a entrar en bucles de repeticion en paginas dificiles hasta agotar el limite de tokens; el decodificador loop-aware detecta la repeticion, retrocede y continua, eliminando los bucles sin cambiar los pesos. El codigo de esa decodificacion no se incluye en el repositorio.

## Capacidades
- OCR de paginas completas de documentos en nepalí e inglés, devolviendo texto plano en orden de lectura.
- Lectura de lineas que mezclan nepalí e inglés dentro de la misma pagina.
- Extraccion de celdas de tabla como texto secuencial, fila a fila, sin preservar la estructura.
- Marcado de elementos graficos (logotipos, sellos) con la etiqueta `[LOGO]`.
- Ejecucion en GPU y en CPU (el ejemplo oficial usa bfloat16 en CUDA y float32 en CPU).
- Prompt unico: responde exclusivamente a `OCR:`; no soporta instrucciones de estructura, JSON, clasificacion ni traduccion.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision adicional ni audio.

## Casos de uso
- Digitalizacion masiva de archivos administrativos nepalies: el modelo convierte lotes de escaneos (avisos, cartas, formularios) en texto buscable, aprovechando su ajuste especifico sobre documentos reales y su tolerancia a mezcla de idiomas.
- Construccion de indices de busqueda documental: el texto plano en orden de lectura se puede ingerir directamente en un motor de busqueda o en un pipeline RAG para consultar registros historicos en nepalí.
- Extraccion de datos de formularios y registros: aunque no preserva la estructura de tabla, la salida fila a fila permite post-procesar con reglas o expresiones regulares para poblar bases de datos.
- Procesamiento en entornos sin GPU: al caber en CPU con float32 y pesar 1,9 GB, es viable en servidores modestos o en el borde para digitalizar documentos sobre el terreno.
- Traduccion asistida y edicion posterior: el OCR alimenta herramientas de traduccion o de correccion humana, ya que el modelo entrega texto limpio listo para copiar y editar.
- Cumplimiento y auditoria documental: la deteccion de sellos y logotipos con `[LOGO]` ayuda a verificar la autenticidad o presencia de membretes en documentos oficiales.
- Atencion al ciudadano: integrado en un portal, permite subir una foto de un documento y devolver el texto transcrito para tramites, con la ventaja de ejecutarse en hardware asequible.

## Benchmarks y rendimiento
Resultados reportados por el autor sobre el benchmark NepaliPixel VLM (word F1, mayor es mejor; CER, menor es mejor; limite de 4096 tokens):

| Conjunto | Metrica | Base PaddleOCR-VL-1.6 (greedy) | Himalaya OCR (greedy) | Himalaya OCR (loop-aware) |
|---|---|---|---|---|
| Documentos reales (91 paginas) | word F1 | 0,19 | 0,45 | 0,66 |
| Documentos reales | CER | 1,63 | 1,13 | 0,35 |
| Documentos reales | paginas con bucle | 28 | 19 | 0 |
| Paginas sinteticas tipo escaneo (299) | word F1 | 0,59 | 0,83 | 0,95 |
| Paginas sinteticas tipo escaneo | CER | 0,42 | 0,19 | 0,05 |
| Paginas sinteticas tipo escaneo | paginas con bucle | 21 | 9 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 0,96B parametros, los pesos en bfloat16 ocupan aproximadamente 1,9 GB, por lo que la inferencia requiere del orden de 3-5 GB de VRAM sumando activaciones y cache.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo es lo bastante pequeno para no necesitar aceleradores de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas; tambien funciona en CPU.
- Opciones de despliegue: transformers (>=5) con `AutoModelForCausalLM` y `AutoProcessor`, `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Himalaya OCR 0.96b | 0,96B | nepalí, inglés | no disponible | Apache-2.0 | Fine-tune de PaddleOCR-VL-1.6; OCR de documentos nepalies |
| PaddleOCR-VL-1.6 | no disponible | multilingue (segun modelo base) | no disponible | Apache-2.0 | Modelo base; peor rendimiento en nepalí segun la evaluacion del autor |
| OCR generalistas tipo Tesseract | no aplica (no neuronal extremo a extremo) | amplio | no aplica | Apache-2.0 | Sin ajuste especifico a devanagari real; sin capacidades de VLM |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada a la tabla de evaluacion del autor.

## Limitaciones y advertencias
- Solo responde al prompt `OCR:`; peticiones de estructura de tabla, JSON, clasificacion o traduccion devuelven texto OCR plano.
- Las tablas se emiten como texto fila a fila sin preservar la estructura, lo que limita la extraccion automatizada de campos tabulares.
- La escritura manual no es objetivo de esta version; se esperan muchos mas errores en paginas manuscritas.
- Con decodificacion greedy simple el modelo puede entrar en bucles de repeticion hasta el limite de tokens; el decodificador loop-aware que lo evita no esta incluido en el repositorio, por lo que en produccion hay que controlar `max_new_tokens` y detectar repeticiones.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la CER puede superar 1 cuando la salida entra en bucle.
- Cobertura limitada a nepalí e inglés; no se documenta soporte de otros idiomas ni de devanagari de otras lenguas.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion a PaddlePaddle y a Himalaya A.I. Labs segun los terminos de la licencia.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/himalaya-ai/himalaya-ocr-0.96b
- Modelo base PaddleOCR-VL-1.6: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
