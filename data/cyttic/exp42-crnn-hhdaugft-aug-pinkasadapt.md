# cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt

## Resumen

`exp42-crnn-hhdaugft-aug-pinkasadapt` es un modelo de reconocimiento de escritura manuscrita historica (handwriting recognition / HTR) desarrollado por el usuario `cyttic` en el marco del proyecto exp42, dedicado al procesamiento de documentos del corpus Pinkas. Se trata de un modelo de tipo CRNN (red neuronal convolucional recurrente) con cabecera de decodificacion CTC, entrenado especificamente para transcribir lineas de texto manuscrito del dataset Pinkas (Rabaev et al., Zenodo 2019).

Tecnicamente es un finetune del checkpoint base `cyttic/optionb-crnn-hhdonly-aug-s42`, ajustado con 564 lineas reales de Pinkas procedentes de 18 paginas de adaptacion y con aumento de datos activado (script `exp42_pinkas/pinkas_augment.py`). Con apenas 5,3 millones de parametros, su relevancia es practica y de dominio: demuestra que un modelo ligero ajustado con un conjunto pequeno de lineas etiquetadas puede alcanzar un CER del 10,15 % y un WER del 33,54 % en paginas de desarrollo, lo que lo hace util como referencia para pipelines de transcripcion historica con recursos limitados.

El modelo se distribuye en formato `safetensors` bajo licencia CC-BY-NC-SA-4.0 y no documenta capacidades generativas, de razonamiento ni multilingues mas alla de la tarea de OCR manuscrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR por lineas, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre texto manuscrito del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

Otros artefactos incluidos en el repositorio: `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN con decodificacion CTC: una parte convolucional extrae caracteristicas visuales de cada imagen de linea manuscrita, una parte recurrente modela la secuencia temporal de esas caracteristicas y una cabecera CTC produce la transcripcion alineando caracteres sin segmentacion previa. El modelo se inicializa a partir del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` (semilla 42) y se ajusta (finetune) sobre 564 lineas reales de Pinkas, extraidas de 18 paginas de adaptacion, con aumento de datos activado durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`).

No se documentan en la model card el numero de tokens de entrenamiento, la composicion detallada del dataset mas alla de las 564 lineas citadas, ni el uso de tecnicas como RLHF o DPO, que en un modelo de OCR/CTC no resultan aplicables. La innovacion destacable del run es el protocolo de adaptacion: partir de un modelo entrenado en un dominio y ajustarlo con una cantidad muy reducida de lineas del dominio objetivo (adaptacion de pocos datos) mas aumento de datos, evaluando el resultado en 3 paginas de desarrollo (108 lineas) con contraste estirado y decodificacion greedy.

## Capacidades

- Reconocimiento de escritura manuscrita (HTR) a nivel de linea mediante decodificacion CTC.
- Transcripcion de lineas manuscritas del corpus Pinkas (documentos historicos), con procesamiento de imagenes con contraste estirado.
- Salida de transcripciones puntuadas con CER y WER mediante los artefactos `results.json` y `dev_predictions.tsv`.
- Adaptacion de dominio con pocos datos: el checkpoint es reutilizable como punto de partida para nuevos finetunes sobre otras colecciones de lineas.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, agentes, modo think, audio ni multilingueismo generico.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo transcribe lineas manuscritas de documentos del tipo Pinkas, lo que permite convertir imagenes de paginas en texto buscable para catalogos y bases de datos de archivo.
- Proyectos de humanidades digitales con pocos recursos: con 5,3 M de parametros y un finetune de solo 564 lineas, es adecuado para equipos que disponen de pequenos conjuntos etiquetados y no pueden entrenar modelos grandes.
- Punto de partida para adaptacion a nuevas colecciones: el checkpoint `optionb-crnn-hhdonly-aug-s42` demostro servir de base para un finetune con aumento de datos; el mismo procedimiento es replicable sobre otros corpus manuscritos.
- Evaluacion comparativa de tecnicas de aumento de datos: los artefactos `results.json`, `dev_predictions.tsv` y el log de entrenamiento permiten reproducir el run y comparar CER/WER frente a otros experimentos con y sin aumento.
- Componente de un pipeline OCR por lineas: al operar sobre lineas recortadas, puede integrarse detras de un detector de lineas para procesar paginas completas de forma modular.
- Referencia academica para HTR de bajo coste: util como linea base en estudios que comparan CRNN-CTC clasicos frente a modelos transformer de OCR en documentos historicos.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre 3 paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1015 (10,15 %) |
| WER (Word Error Rate) | 0,3354 (33,54 %) |
| Conjunto de evaluacion | 3 paginas de desarrollo, 108 lineas |
| Decodificacion | Greedy |
| Preprocesado de evaluacion | Contraste estirado |

No se han publicado en la informacion disponible comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,3 M de parametros en safetensors (unos 21 MB en FP32), el modelo cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se documentan; por tamano, cualquier GPU (incluso integrada) o CPU es suficiente.
- Cabe en GPUs consumer: si, sin restricciones relevantes por memoria.
- Opciones de despliegue: no se documentan en la model card (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El uso previsible es via PyTorch con el codigo de entrenamiento del proyecto y `safetensors`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han documentado en la model card modelos comparables de la misma tarea. Como referencia de categoria (HTR historico), alternativas conocidas del ecosistema como Kraken, Calamari o modelos basados en transformadores OCR no aparecen citadas en la informacion disponible, por lo que no se puede establecer una comparativa cuantitativa con datos publicados.

| Modelo | Parametros | Contexto | CER/WER publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-pinkasadapt | 5,3 M | no disponible | CER 0,1015 / WER 0,3354 (dev Pinkas) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas HTR (Kraken, Calamari, etc.) | no disponible | no disponible | no disponible en la informacion | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance muy restringido: el modelo esta ajustado a 564 lineas del corpus Pinkas; su rendimiento fuera de ese dominio de escritura y de ese tipo de documento no esta documentado.
- CER del 10,15 % y WER del 33,54 % en desarrollo: el error a nivel de palabra es alto, por lo que las transcripciones requieren revision humana en usos criticos.
- Evaluacion limitada: solo 3 paginas (108 lineas) de desarrollo, con contraste estirado y decodificacion greedy; no hay datos de test independiente en la informacion disponible.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y con obligacion de compartir deriva en las mismas condiciones (ShareAlike), ademas de atribucion.
- Riesgo de alucinacion: en modelos CTC el riesgo se manifiesta como sustituciones e inserciones de caracteres, especialmente en escrituras degradadas o contraste deficiente.
- Idiomas soportados: no disponible; no hay garantia de comportamiento multilingue.
- Metadatos incompletos: sin pipeline declarado, sin idiomas, sin cuantizaciones y con 0 descargas; el propio repositorio ocupa 0,0 GB en los metadatos del Hub, lo que sugiere artefactos de tamano minimo o informacion de repositorio sin completar.
- No se documenta el codigo de inferencia ni los pasos de preprocesado; el autor referencia el script de aumento de datos dentro del proyecto exp42, fuera del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt
- Checkpoint base del finetune: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo a Zenodo no disponible en la informacion proporcionada.
