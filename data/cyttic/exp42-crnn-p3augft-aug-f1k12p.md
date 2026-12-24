# cyttic/exp42-crnn-p3augft-aug-f1k12p

## Resumen

`cyttic/exp42-crnn-p3augft-aug-f1k12p` es un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para reconocimiento de texto en linea en manuscritos historicos, desarrollado por el usuario `cyttic` dentro del proyecto experimental "exp42". Se trata de un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` sobre 374 lineas reales del dataset Pinkas procedentes de 12 paginas adaptadas del split de train, con semilla 42.

El modelo esta especializado en lectura de lineas de texto manuscrito del corpus Pinkas (documentos historicos hebreos, dataset de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). No es un modelo de lenguaje generativo generalista sino un sistema OCR de reconocimiento de secuencias entrenado con decodificacion greedy sobre imagenes de linea. Su relevancia radica en que documenta una iteracion concreta de un pipeline de investigacion sobre OCR historico, incluyendo augmentacion en tiempo de entrenamiento (rotacion, "A1 rotation fold 1") y evaluacion en paginas retenidas.

En el split de desarrollo (3 paginas, 108 lineas, con contraste estirado y decodificacion greedy) alcanza un CER de 0,1031 y un WER de 0,3492. El repositorio es de uso puramente experimental: cero descargas, cero likes y publicado bajo licencia CC-BY-NC-SA-4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo OCR de secuencia, no de contexto textual) |
| Tipos de cuantizacion | No disponible (solo safetensors en precision original) |
| Idiomas soportados | No disponible (orientado a texto manuscrito del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura CRNN estandar para reconocimiento de texto en linea: una pila de capas convolucionales extrae caracteristicas de la imagen de linea y una capa recurrente modela la secuencia antes de una cabecera CTC que produce la transcripcion, decodificada en modo greedy. El modelo es un ajuste fino del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` (una pre-etapa entrenada con datos generados por LLM, segun la nomenclatura del run).

El ajuste se realizo sobre 374 lineas reales de Pinkas correspondientes a 12 paginas adaptadas, con semilla 42 y augmentacion activada en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), que incluye rotacion ("A1 rotation fold 1"). Las paginas retenidas para evaluacion fueron `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se documenta en la model card el numero total de tokens, la composicion del dataset de pre-entrenamiento ni el uso de RLHF/DPO (no aplica en un modelo OCR). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de linea (transcripcion de linea completa).
- Decodificacion CTC con estrategia greedy para producir la secuencia de caracteres.
- Especializacion en el dominio Pinkas (documentos historicos del corpus de Rabaev et al., Zenodo 2019).
- Augmentacion de robustez frente a rotaciones gracias al entrenamiento con augmentacion activa.
- No es un modelo generativo: no soporta chat, tool calling, agentes, vision general ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se documentan idiomas explicitos).

## Casos de uso

- Digitalizacion de manuscritos historicos del corpus Pinkas: el modelo transcribe lineas completas de paginas escaneadas, permitiendo convertir archivos de imagen en texto indexable para archivos y bibliotecas.
- Investigacion en OCR de escritura historica: sirve como linea base reproducible (semilla 42, checkpoint y log incluidos) para comparar tecnicas de augmentacion y ajuste fino en reconocimiento CTC.
- Pipeline de transcripcion asistida para archivistas: al procesar imagenes de linea con contraste estirado (como en la evaluacion dev), el modelo produce transcripciones iniciales que un humano revisa posteriormente.
- Generacion de datasets etiquetados: las predicciones sobre paginas retenidas se exportan en `dev_predictions.tsv`, util como material de validacion cruzada en nuevos proyectos de OCR.
- Experimentos de transferencia de dominio: el modelo es un punto de partida (finetune de un checkpoint previo con datos LLM-gen) para adaptar OCR CRNN a otros corpus historicos.
- Analisis cuantitativo de errores en OCR: los valores CER (0,1031) y WER (0,3492) permiten medir el impacto de cambios en preprocesado (contraste estirado) y decodificacion greedy dentro de un flujo de investigacion.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER (dev) | 0,1031 | 3 paginas, 108 lineas, contraste estirado, greedy |
| WER (dev) | 0,3492 | 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,33 millones de parametros, el modelo ocupa aproximadamente 21 MB en pesos float32 y unos 11 MB en fp16/bf16; la VRAM dominante sera la del buffer de activaciones de la CNN/RNN, del orden de cientos de megabytes segun el tamano de lote y la imagen de entrada.
- GPU recomendadas: cualquier GPU moderna es sobrada; no requiere A100 ni H100. Una GPU consumer de gama media o incluso CPU es suficiente para inferencia.
- Cabe en cualquier GPU consumer (GTX 10xx en adelante, RTX 20xx/30xx/40xx) y tambien en CPU.
- Opciones de despliegue: al ser un CRNN en safetensors (no LLM), no aplica vLLM/Ollama/TGI; el despliegue tipico sera con PyTorch o via exportacion a ONNX/TensorRT. El repositorio no documenta un pipeline de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-f1k12p | 5,33 M | No aplica (OCR) | CER 0,1031 / WER 0,3492 (dev) | CC-BY-NC-SA-4.0 | Publico en HF (0 descargas) |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k | No disponible | No aplica (OCR) | No disponible | No disponible | Referenciado como checkpoint base |
| Otros modelos OCR historico (p. ej. Kraken, Calamari) | No disponible | No aplica | No disponible en esta ficha | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas.
- Dominio muy restringido: entrenado especificamente sobre lineas del corpus Pinkas; el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de error apreciable: WER de 0,3492 sobre dev indica que aproximadamente un tercio de las palabras contienen errores; requiere revision humana.
- Riesgo de alucinacion de caracteres: en modelos CTC con decodificacion greedy sobre manuscritos historicos es comun la insercion/sustitucion de caracteres; la salida debe validarse.
- Sin datos publicados de idiomas soportados ni de composicion del pre-entrenamiento; la generalizacion multilingue no puede asumirse.
- Evaluacion limitada a 3 paginas (108 lineas) con preprocesado especifico (contraste estirado): el rendimiento fuera de esa configuracion no esta verificado.
- Repositorio experimental sin descargas ni likes: sin garantia de mantenimiento ni soporte.
- No es un modelo conversacional ni generativo; no usar para tareas de NLP general.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f1k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin URL directa en la informacion disponible.
