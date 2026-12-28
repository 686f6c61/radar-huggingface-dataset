# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed43

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed43` es un modelo OCR (lector de texto manuscrito) desarrollado por el usuario `cyttic` dentro del proyecto experimental "Pinkas". Consiste en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC entrenada desde cero sobre un conjunto sintetico de glifos denominado `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`, vinculado al dataset academico Pinkas de manuscritos hebreos.

El modelo resuelve la tarea de reconocimiento de lineas de texto manuscrito en imagenes de paginas del dataset Pinkas, con un rendimiento medido en paginas de desarrollo de CER 0.3059 y WER 0.8216 sobre 108 lineas. Es relevante por su enfoque reproducible (seed 43, pretrain from scratch, aumento de datos activado en entrenamiento) y por publicarse con licencia MIT junto con artefactos de evaluacion.

Su alcance es muy acotado: se trata de un checkpoint de investigacion con 5.329.926 parametros, sin model card con detalles de arquitectura interna mas alla de la descripcion CRNN CTC, y sin datos publicados de benchmarks estandar de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (lector de lineas de texto manuscrito) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | no disponible (el dataset vinculado es de manuscritos hebreos, Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (archivo `model.safetensors`) |

## Arquitectura y entrenamiento

Se trata de una red CRNN (convolutional recurrent neural network) con salida CTC para reconocimiento de texto manuscrito en imagenes. El entrenamiento es "pretrain from scratch", es decir, inicializacion aleatoria sin pesos preentrenados, con seed 43 y identificado en la model card como run `old_f0k3p_pre_s43` del piloto Pinkas (exp42). No se detalla en la informacion disponible el numero de capas convolucionales, tipo de celula recurrente, dimensiones ocultas ni funcion de perdida adicional.

El conjunto de entrenamiento es el dataset sintetico `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`. El entrenamiento incluye aumento de datos activado en tiempo de entrenamiento, implementado en `exp42_pinkas/pinkas_augment.py`, con "A1 rotation fold 0". La evaluacion se realizo sobre paginas retenidas (held-out) del dataset Pinkas: `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`. El rendimiento en desarrollo se midio con greedy decoding y contraste estirado sobre 3 paginas y 108 lineas, obteniendo CER 0.3059 y WER 0.8216.

## Capacidades

- Reconocimiento de lineas de texto manuscrito en imagenes (OCR offline) mediante CRNN con decodificacion CTC greedy.
- Entrenado sobre un conjunto sintetico de glifos asociado al proyecto Pinkas, orientado a manuscritos hebreos.
- No dispone de generacion de texto libre, razonamiento, codigo ni matematicas: no es un LLM.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Multilingue: no disponible; el material de entrenamiento es especifico del dataset Pinkas, por lo que el soporte fuera de ese dominio no esta documentado.

## Casos de uso

- Digitalizacion de lineas manuscritas del dataset Pinkas: el modelo transcribe lineas de paginas retenidas del corpus Pinkas con CER 0.3059 en desarrollo. Es adecuado exclusivamente dentro de ese dominio, como linea base reproducible, no como producto.
- Linea base experimental de investigacion en OCR de manuscritos hebreos: permite comparar configuraciones de aumento (rotacion "A1 rotation fold 0"), semillas y conjuntos sinteticos frente a futuras variantes del piloto exp42.
- Estudio de sensibilidad a datos sinteticos: al haberse entrenado solo con el conjunto `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`, sirve para medir la brecha de dominio entre glifos sinteticos y paginas reales mediante el fichero `dev_predictions.tsv`.
- Analisis de errores de reconocimiento: los artefactos publicados (`results.json`, `dev_predictions.tsv`) permiten recalcular CER/WER y auditar fallos linea a linea en las paginas de desarrollo.
- Prototipado local de bajo coste: con 5.329.926 parametros, el checkpoint cabe en CPU o en GPU basicas, lo que permite ejecuciones de inferencia rapidas para validar pipelines de preprocesado (estirado de contraste) antes de pasar a modelos mayores.
- Reproducibilidad academica: el run esta documentado con seed (43) y log de entrenamiento, lo que facilita replicar exactamente el experimento en trabajos comparativos.

## Benchmarks y rendimiento

| Metrica | Valor | Configuracion |
|---|---|---|
| CER | 0.3059 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0.8216 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5.329.926 parametros, el peso en safetensors ocupa aproximadamente 21 MB en precision completa, por lo que la huella de memoria es muy baja.
- GPU recomendadas: no disponibles. La model card no especifica hardware de entrenamiento ni de inferencia.
- Cabe en GPU consumer y en CPU: dado el tamano del modelo (5,3 M de parametros), la inferencia en CPU es viable; la model card no aporta latencias.
- Opciones de despliegue: el repositorio solo distribuye `model.safetensors` y artefactos de evaluacion; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un CRNN CTC).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed43` | 5.329.926 | Reconocimiento OCR de lineas (CRNN CTC) | MIT | Hugging Face |
| Otros checkpoints del piloto Pinkas (exp42) | no disponible | OCR de lineas Pinkas | no disponible | no disponible |
| Modelos OCR comerciales (p. ej. motores cloud) | no disponible | OCR generalista | propietaria | servicios gestionados |
| Modelos OCR open source generalistas (tipo TrOCR) | no disponible | OCR de texto impreso/manuscrito generalista | no disponible | Hugging Face |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado con un conjunto sintetico especifico (`heb-pinkasglyph-f0k3p-llmgen-50k`) y evaluado sobre 6 paginas retenidas del dataset Pinkas; no hay evidencia de generalizacion fuera de ese corpus.
- Rendimiento bajo en la evaluacion de desarrollo: CER 0.3059 y WER 0.8216 indican que tres de cada diez caracteres y ocho de cada diez palabras se transcriben incorrectamente en las paginas de desarrollo.
- Riesgo de alucinacion en el sentido de transcripciones erroneas: el modelo produce secuencias de caracteres directas desde CTC sin mecanismo de confianza documentado.
- Sesgos: dependen del dataset sintetico de glifos y del dataset Pinkas; no se documenta analisis de sesgo por estilo de escritura ni por tipo de pagina.
- Licencia MIT: permite uso comercial segun el texto en el Hub, pero el dataset Pinkas subyacente es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que sus requisitos de atribucion deben respetarse al distribuir datos derivados.
- Sin model card detallada: no se documentan arquitectura interna, hiperparametros, tokenizador ni instrucciones de inferencia, lo que complica su reproductibilidad completa sin revisar el log de entrenamiento y el codigo de aumento.
- 0 descargas y 0 likes en el momento de la consulta: es un checkpoint recien publicado (2026-12-28) sin validacion comunitaria.
- El identificador incluye el sufijo `llmgen`, pero el modelo no es un LLM y no debe usarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed43
- Dataset sintetico citado en la model card: `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k` (no se proporciona URL directa en la informacion disponible)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la informacion disponible
