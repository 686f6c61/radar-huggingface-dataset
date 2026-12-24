# cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k

## Resumen

`cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k` es un modelo de reconocimiento de texto manuscrito (lector CTC basado en Vision Transformer, ViT) entrenado por el usuario `cyttic` sobre un conjunto sintetico propio (`cyttic/heb-pinkasglyph-llmgen-50k`). Forma parte del denominado "Pinkas pilot" (experimento exp42, run `vit_p3pre_aug_k18`, seed 42), orientado a la transcripcion de documentos historicos del dataset Pinkas (libros de actas manuscritos en hebreo).

El checkpoint emplea una cabeza Connectionist Temporal Classification (CTC) sobre un backbone ViT entrenado desde cero (pretrain from scratch) con aumentacion de datos activada en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). El modelo tiene 87.279.756 parametros (~87,3 M) y un peso en el repositorio de aproximadamente 0,3 GB, en formato `safetensors`.

La relevancia practica es experimental y acotada: es un run de investigacion con metricas de desarrollo publicadas por el autor (CER 0,3332 y WER 0,8587 sobre 3 paginas de dev, 108 lineas, con decodificacion greedy y contraste estirado). No es un modelo de proposito general ni una version final de produccion, y su licencia CC-BY-NC-SA-4.0 restringe el uso comercial. Pese a la terminologia "glyph" / "llmgen" del identificador, el pipeline es OCR/HTR (lector CTC), no generacion de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC; entrenado desde cero |
| Parametros totales | 87.279.756 (~87,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision caracter a caracter, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada |
| Idiomas soportados | No disponibles (el dataset fuente, Pinkas, es manuscrito en hebreo) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Arquitectura de tipo Vision Transformer (ViT) con modulo CTC para salida de secuencias de caracteres, tal como indica el run `vit_p3pre_aug_k18` y el prefijo `ctc` del identificador. El modelo se ha entrenado desde cero (pretrain from scratch) con semilla 42, sin usar un backbone preentrenado, y con aumentacion de datos activada durante el entrenamiento segun `exp42_pinkas/pinkas_augment.py`.

Los datos de entrenamiento proceden del conjunto sintetico `cyttic/heb-pinkasglyph-llmgen-50k`, deribado del dataset Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0). El autor cita "synthetic set" y 50k entradas en el identificador. No se informa del numero total de tokens ni de la composicion exacta del corpus, ni se menciona RLHF o DPO (no aplica a un modelo CTC de OCR). Tampoco se describe ningun mecanismo de decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) mediante decodificacion CTC sobre imagenes de pagina.
- Transcripcion linea a linea (la evaluacion de dev reporta 108 lineas en 3 paginas).
- Entrenamiento con aumentacion de datos orientada a robustez en documentos historicos.
- Descodificacion greedy reportada por el autor; no se documentan beam search ni modelos de lenguaje de rescoring.
- Capacidad multilingue: no documentada.
- Razonamiento, generacion de texto libre, codigo, matematicas, vision general y tool calling: no documentado (no es el proposito del modelo).

## Casos de uso

- Linea base de investigacion en HTR: sirve como referencia reproducible (seed 42, run identificado) para comparar variantes de backbone ViT, aumentacion o tamano de conjunto sintetico en documentos Pinkas.
- Analisis de documentos historicos (Pinkas): el modelo puede usarse para obtener transcripciones preliminares de paginas manuscritas con contraste estirado, a pesar de sus metricas de error elevadas, como ayuda para indexacion o busqueda aproximada.
- Prototipado de pipelines de OCR historico: permite validar la cadena completa (preprocesado de contraste, segmentacion en lineas, inferencia CTC, calculo de CER/WER) antes de invertir en modelos mayores.
- Estudio de aumentacion de datos: los ficheros `results.json` y `dev_predictions.tsv` facilitan comparar el efecto de `pinkas_augment.py` frente a runs sin aumentacion.
- Generacion de datos sinteticos controlados: al estar entrenado sobre `heb-pinkasglyph-llmgen-50k`, puede usarse en bucles de investigacion sobre el propio generador sintetico para medir su fidelidad.
- Formacion academica y tesis: por su tamano moderado (~87 M parametros) y su licencia no comercial, es adecuado para experimentos docentes de OCR con ViT+CTC en un entorno universitario.

## Benchmarks y rendimiento

Unicos datos publicados por el autor (conjunto de desarrollo: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3332 |
| WER (Word Error Rate) | 0,8587 |
| Tamano del conjunto de dev | 3 paginas, 108 lineas |

No se han publicado resultados comparativos frente a otros modelos (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo). No hay informacion de benchmarks publicos adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,35 GB solo para pesos (~87,3 M parametros x 4 bytes); en fp16, ~0,17 GB. Con buffers de activacion de ViT, se estima menos de 2 GB de VRAM para inferencia por pagina a resoluciones moderadas.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM es suficiente; se puede ejecutar en GPUs consumer (RTX 3060, RTX 4090) y en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente todas las GPU actuales, incluso en tarjetas de gama entrada.
- Opciones de despliegue: inferencia via PyTorch/`transformers`-style en Python; exportacion a ONNX viable; vLLM, llama.cpp, Ollama y TGI no aplican (modelo de vision CTC, no LLM).
- Latencia y throughput estimados: no disponibles (no se reportan en la informacion proporcionada).

## Comparativa con modelos similares

No hay datos comparativos en la informacion disponible. Como referencias del mismo dominio (HTR historico con CTC/ViT), cabria comparar con antecesores publicados del grupo del dataset Pinkas o con ViT-CTC de OCR tipo TroCR, pero el autor no ofrece cifras frente a ellos. Se indica "no disponible" para la comparativa de resultados.

## Limitaciones y advertencias

- Metricas de calidad muy bajas: CER 0,3332 y WER 0,8587 sobre tan solo 3 paginas de dev, lo que indica que la transcripcion es poco fiable.
- Conjunto de evaluacion diminuto (108 lineas): los valores pueden no generalizar a otras paginas u otros documentos.
- Entrenado sobre datos sinteticos y documentos Pinkas; el dominio y el idioma (hebreo manuscrito historico) estan fuertemente acotados.
- No se documentan capacidades multilingues ni generalizacion fuera de este dominio.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y compartir-al-igual; heredera ademas de CC-BY-4.0 del dataset Pinkas, con obligacion de atribucion.
- No es un LLM: no ofrece generacion de texto libre, tool calling, agentes ni razonamiento multi-paso pese a la nomenclatura del identificador.
- Riesgo de sobreajuste/duplicacion con el propio generador sintetico `heb-pinkasglyph-llmgen-50k`, al ser train y dominio de datos derivados del mismo pipeline sintetico.
- No apto para produccion en su estado actual: se trata de un run experimental (exp42, seed 42).
- No se aportan datos sobre sesgos, alucinacion en el sentido de LLM o latencia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset fuente (Pinkas): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), referencia citada en la model card (sin URL directa en la informacion proporcionada).
