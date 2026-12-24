# cyttic/exp42-ctc-b2-p3ft-k12p-seed43

## Resumen
`cyttic/exp42-ctc-b2-p3ft-k12p-seed43` es un modelo de reconocimiento de escritura manuscrita historica entrenado con un cabezal CTC sobre un codificador de tipo Vision Transformer (ViT), especializado en leer lineas de texto de los manuscritos hebreos conocidos como Pinkas. Lo desarrolla el usuario `cyttic` como parte de una serie de experimentos (`exp42`) orientados al reconocimiento optico de escritura manual (HWR) en documentos historicos, en este caso partiendo del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k` y afinandolo sobre 326 lineas reales procedentes de 12 paginas adaptadas del corpus Pinkas.

Su relevancia radica en que ataca un problema poco cubierto por los modelos OCR/HWR genericos: la transcripcion linea a linea de registros notariales manuscritos en hebreo, con un vocabulario de glifos especifico (etiqueta `pinkasglyph`) y un conjunto de datos abierto bien documentado (The Pinkas Dataset, Zenodo 2019). El modelo pesa unos 87,3 millones de parametros (0,3 GB en `safetensors`) y reporta sobre su conjunto de desarrollo un CER de 0,2755 y un WER de 0,7431 en decodificacion greedy, cifras coherentes con el estado incipiente de la tarea mas que con un sistema listo para produccion. La ficha tecnica del repositorio no publica longitud de contexto, idiomas ni tipo de arquitectura mas alla del prefijo `vit` y la cabeza `ctc`; todo dato no explicitado se marca como no disponible.

Se trata, por tanto, de un checkpoint de investigacion de un solo uso experimental, con licencia no comercial y compartida bajo CC BY-NC-SA 4.0, mas adecuado para reproducir experimentos academicos que para desplegarse en un producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador tipo ViT con cabeza CTC (segunda etapa, `b2`, de afinado sobre un checkpoint previo) |
| Parametros totales | 87.279.756 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision + CTC, no de lenguaje) |
| Tipos de cuantizacion | No disponible (solo pesos `safetensors` en precision de entrenamiento) |
| Idiomas soportados | Hebreo manuscrito (no se declara lista de idiomas en el Hub); no disponibles idiomas adicionales |
| Licencia | CC BY-NC-SA 4.0 (atribucion, no comercial, compartir igual) |
| Formato de pesos | `safetensors` (`model.safetensors`) |

## Arquitectura y entrenamiento
El modelo es un lector CTC (Connectionist Temporal Classification): un codificador de vision de tipo ViT, identificado en el identificador por el prefijo `vit`, que procesa imagenes de lineas de manuscrito y emite logits por posicion de columna, que la cabeza CTC alinea con la secuencia de caracteres objetivo sin necesidad de segmentacion por caracter. El identificador `b2` indica que esta es la segunda variante de la fase de experimentos, y `p3ft` (probablemente "pinkas phase 3 fine-tuning") sugiere una tercera etapa de ajuste sobre datos del corpus Pinkas.

El entrenamiento parte del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k`, al que se ha aplicado un ajuste fino con 326 lineas reales de 12 paginas adaptadas del corpus Pinkas, semilla 43 (`k12p` y `seed43` en el nombre). El autor no documenta numero de tokens, composicion detallada del dataset, procesos de RLHF o DPO (que no aplican a un modelo CTC), ni innovaciones como decodificacion especulativa; si documenta que la evaluacion de desarrollo se realiza sobre 3 paginas (108 lineas) con realce de contraste y decodificacion greedy. La repo incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir la evaluacion.

El corpus fuente es The Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC BY 4.0), un recurso de documentos notariales historicos en hebreo. No se dispone de informacion sobre el numero de glifos del vocabulario ni sobre el preprocesamiento de imagen mas alla del realce de contraste aplicado en evaluacion.

## Capacidades
- Reconocimiento de texto manuscrito (HWR/OCR) a nivel de linea de escritura hebrea historica.
- Transcripcion de secuencias completas mediante alineamiento CTC, sin segmentacion previa en caracteres.
- Decodificacion greedy (usada en evaluacion) y, por la naturaleza de la cabeza CTC, compatibilidad con busqueda por haz (beam search) en la implementacion.
- Manejo de un vocabulario de glifos especifico de la notacion de los manuscritos Pinkas.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, tool calling, function calling, capacidades de agente ni capacidades multilingues declaradas.
- Capacidad adicional no disponible: vision general, audio, thinking mode, etc. no declarados.

## Casos de uso
- Digitalizacion de archivos historicos hebraicos: transcripcion linea a linea de libros de registro notarial (Pinkas) para producir ediciones buscables, usando el modelo sobre recortes de linea de paginas escaneadas con contraste normalizado.
- Investigacion en paleografia: obtener transcripciones preliminares de 326 lineas o corpus similares para anotar variantes de glifos y estudiar manos de escriba, siempre con revision humana dado el CER de ~27,5 %.
- Generacion de conectores de datos: uso del modelo como referencia en pipelines que segmentan paginas en lineas y las pasan al CTC para construir datasets etiquetados a bajo coste.
- Benchmark academico de HWR: comparacion reproducible con el checkpoint base `p3-pinkasglyph-k12p-llmgen-50k` a partir de `dev_predictions.tsv`, con semilla 43 y 108 lineas de desarrollo.
- Fine-tuning incremental: punto de partida para ajustar sobre nuevas paginas de un archivo concreto con solo unas decenas de lineas, aprovechando que la repo incluye log y predicciones para validar el efecto del ajuste.
- Validacion de calidad de digitalizaciones: usar las predicciones y su error (WER 0,74) para localizar paginas que requieren reescaneo o realce de imagen antes de una fase de OCR completa.
- Prototipos de aplicacion de descubrimiento de archivo: indexar fragmentos de documentos notariales del siglo correspondiente para busquedas de nombres o fechas, asumiendo revision humana.

## Benchmarks y rendimiento
El autor reporta unicamente metricas sobre su conjunto de desarrollo: 3 paginas, 108 lineas, imagen con realce de contraste y decodificacion greedy.

| Metrica | Conjunto | Valor |
|---|---|---|
| CER (greedy, contraste realzado) | Dev: 3 paginas / 108 lineas | 0,2755 |
| WER (greedy, contraste realzado) | Dev: 3 paginas / 108 lineas | 0,7431 |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos de OCR/HWR en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision de entrenamiento (`safetensors`, sin cuantizacion declarada): unos 0,35 GB para los pesos (87,3 M de parametros) mas activaciones, aproximadamente 1-2 GB en procesamiento de lineas; no disponible una cifra exacta publicada por el autor.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (RTX 3060, RTX 4090); tambien A100 o H100 si se procesan lotes grandes, aunque la carga es pequena y la GPU profesional no es necesaria.
- Cabe en GPU consumer: si, dado el tamano de 0,3 GB del repositorio. Tambien puede ejecutarse en CPU para volumenes reducidos.
- Opciones de despliegue: `transformers` con codificador ViT + cabeza CTC, runtime propio del autor (el log indica entrenamiento con un framework no especificado); no se documenta soporte de vLLM, TGI, llama.cpp ni Ollama, y ninguno es aplicable a un modelo CTC de vision.
- Latencia y throughput estimados: no disponibles; son dependientes de la segmentacion previa de paginas en lineas y del tamano de la entrada, no documentados.

## Comparativa con modelos similares
No se dispone de una comparativa publicada frente a sistemas de HWR/OCR de manuscritos hebreos. Como referencias de la misma familia, dentro del propio autor:

| Modelo | Parametros | Entrenamiendo | Metricas dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-ctc-b2-p3ft-k12p-seed43` (este) | 87.279.756 | Finetune de `p3` con 326 lineas / 12 paginas | CER 0,2755; WER 0,7431 | CC BY-NC-SA 4.0 | Hugging Face |
| `cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k` | No disponible | Checkpoint base del que parte este | No disponible | No disponible | Hugging Face |

Otros modelos comerciales o academicos de OCR de escritura historica (p. ej. sistemas basados en TrOCR o Kraken) no tienen datos de comparacion en la informacion proporcionada; no disponible.

## Limitaciones y advertencias
- El error es alto para uso autonomo: WER de 0,7431 y CER de 0,2755 sobre 108 lineas de desarrollo implica que la mayoria de las palabras no se transcriben exactas; cualquier uso productivo requiere revision humana o un modelo mejorado.
- Evaluacion muy pequena: 3 paginas y 108 lineas de un unico dominio (Pinkas), por lo que la generalizacion a otros manuscritos, escribas, resoluciones o tipos de documento no esta demostrada.
- Sin datos sobre sesgos de escriba, tamano de vocabulario, manejo de abreviaturas ni comportamiento ante paginas danadas; la licencia y el idioma restringen el contexto.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir igual las obras derivadas; ademas, no se declaran condiciones de atribucion adicionales para el checkpoint.
- DL: el repositorio pesa 0,3 GB y no incluye documentacion de configuracion, vocabulario ni script de inferencia en el README; el uso en produccion exige reconstruir el pipeline (segmentacion de lineas, preprocesamiento, decodificacion) a partir de `results.json`, `dev_predictions.tsv` y el log.
- Riesgo de alucinacion: no aplica como modelo generativo, pero la decodificacion CTC puede insertar u omitir caracteres; el WER alto indica que esta ocurriendo de forma sistematica.
- El dataset fuente es CC BY 4.0 (The Pinkas Dataset), pero no se documenta como se cumple la atribucion de la obra derivada mas alla de la cita.
- No hay datos de cuantizacion ni de optimizacion para latencia, por lo que el rendimiento en un entorno concreto debe medirse.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k12p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k
- Dataset fuente citado por el autor: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo (2019), CC BY 4.0; URL concreta no disponible en la informacion proporcionada.
- Log de entrenamiento, `results.json` y `dev_predictions.tsv`: dentro del repositorio del modelo, en la URL del modelo.
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
