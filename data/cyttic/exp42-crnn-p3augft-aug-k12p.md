# cyttic/exp42-crnn-p3augft-aug-k12p

## Resumen
`cyttic/exp42-crnn-p3augft-aug-k12p` es un modelo de reconocimiento óptico de caracteres (OCR/HTR) para líneas de texto manuscrito del *Pinkas* Dataset, desarrollado dentro del proyecto experimental del autor `cyttic` (run `crnn_p3augft_aug_k12_s42` del experimento exp42). Se trata de una red neuronal recurrencial convolucional (CRNN) con decodificación CTC mediante la librería `warp-ctc`, orientada a leer líneas manuscritas de registros históricos hebreos (*Pinkas*), un dominio donde los modelos genéricos rinden de forma deficiente.

El modelo se obtiene por *fine-tuning* del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` sobre 326 líneas reales de 12 páginas adaptadas, con aumento de datos activado en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`). Con 5.329.926 parámetros, es un modelo compacto pensado para despliegue ligero.

Su relevancia práctica radica en que alcanza un CER del 10,32 % y un WER del 34,99 % en 3 páginas de desarrollo (108 líneas, contraste extendido, decodificación voraz), lo que permite evaluar la viabilidad de pipelines de transcripción histórica sin depender de modelos multimodales grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC (warp-ctc) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por línea de imagen; usa baseline de hasta 96 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponibles (entrenado sobre manuscrito hebreo de registros Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (mas results.json, dev_predictions.tsv y log de entrenamiento) |
| Tarea | Reconocimiento de lineas manuscritas (HTR) |
| Resolucion / normalizacion | Altura variable, baseline min 16 / max 96 px, normalizacion en ty / tx |
| Dataset de entrenamiento | 326 lineas reales de 12 paginas adaptadas del Pinkas Dataset |
| Resultados dev | CER 0.1032, WER 0.3499 (3 paginas, 108 lineas) |

## Arquitectura y entrenamiento
El modelo es una CRNN que combina un extractor convolucional (CNN) para procesar la imagen de la línea manuscrita y una capa recurrencial (`bidirectional`, 2 capas, 128 unidades ocultas, tasa de *dropout* 0,2) cuya salida se decodifica con CTC mediante `warp-ctc`. La entrada se normaliza en base a la línea de base detectada, con altura de imagen variable (16 px mínima, 96 px máxima) y normalización de las coordenadas horizontal y vertical (`ty`, `tx`) para adaptarse a las páginas del corpus.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` y realiza *fine-tuning* sobre 326 líneas reales de 12 páginas adaptadas, con semilla 42 y activación del pipeline de aumento `exp42_pinkas/pinkas_augment.py` en tiempo de entrenamiento. El corpus *Pinkas* proviene de Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0). No se dispone de información sobre número total de tokens, composición del dataset global ni uso de RLHF/DPO (no aplica a un modelo CTC).

## Capacidades
- Reconocimiento de texto manuscrito a nivel de línea (HTR) sobre páginas históricas del corpus Pinkas.
- Decodificacion greedy con puntuacion CER y WER (metodo estandar de evaluacion HTR).
- Entrada con altura variable y contraste extendido (normalizacion ty/tx y baseline detectado).
- Aumento de datos durante entrenamiento para mejorar robustez a distorsiones.
- Soporte multilingue: solo el idioma del corpus de entrenamiento (hebreo historico); no disponible para otros.
- No dispone de tool calling, agentes, vision generativa ni razonamiento multi-paso; la salida es una transcripcion de cadena.

## Casos de uso
- Digitalizacion de archivos historicos: transcripcion automatica de lineas de registros manuscritos (*Pinkas*) en proyectos de memoria historica, sustituyendo transcripcion manual y auditando con CER/WER.
- Pipelines de HTR con PAGE/ALTO: integracion como reconocedor de linea en flujos de segmentacion + reconocimiento, donde el modelo consume recortes de linea con baseline y devuelve texto con confianza.
- Ayuda a paleografos: generacion de transcripciones preliminares para revision humana, reduciendo el tiempo de lectura de documentos historicos.
- Extraccion de entidades historicas: transcripcion de nombres, fechas y eventos para alimentar bases de datos prosopograficas o genealogicas.
- Benchmark de metodos HTR: comparacion reproducible frente a otros CRNN/transformers sobre el Pinkas Dataset usando el mismo protocolo greedy y CER/WER.
- Educacion e investigacion academica: material de partida para entrenar reconocedores especificos (pergamino, documentos notariales) via fine-tuning con el pipeline de aumento proporcionado.
- Procesado en infraestructura limitada: al tener 5,3 M de parametros, puede desplegarse en CPU o en GPU de gama baja para procesado por lotes de miles de lineas.

## Benchmarks y rendimiento
Resultados reportados por el autor en el conjunto de desarrollo (3 paginas, 108 lineas, contraste extendido, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1032 | Dev: 3 paginas / 108 lineas |
| WER | 0.3499 | Dev: 3 paginas / 108 lineas |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplica a un modelo HTR.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja (<1 GB) dada la arquitectura (5,3 M de parametros y entrada de imagen por linea de hasta 96 px de alto).
- GPU recomendadas: cualquier GPU consumer (GTX 1650, RTX 3060/4090) es sobrada; tambien ejecuta en CPU.
- Cabe holgadamente en GPU consumer y en equipos sin GPU dedicada para procesado por lotes.
- Opciones de despliegue: safetensors cargados con PyTorch; decodificacion CTC mediante `warp-ctc` (u otra implementacion CTC de PyTorch). No se indica soporte de vLLM, llama.cpp u Ollama (no aplica a CRNN).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en la practica dependera del numero de lineas y de la resolucion de entrada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-k12p` | CRNN + CTC | 5,3 M | linea de imagen 16-96 px de alto | CER 0.1032, WER 0.3499 (dev, 108 lineas) | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` (checkpoint base) | CRNN + CTC | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR del proyecto `cyttic` (experimento exp42) | CRNN + CTC | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos multimodales genericos (p. ej. VLM de OCR) | Transformer multimodal | cientos de millones a miles de millones | variable | no disponible para este dominio | variable | no disponible |

La unica alternativa comparable identificada en la informacion es el checkpoint base del propio proyecto; no se han encontrado otros modelos con resultados publicados sobre este split exacto.

## Limitaciones y advertencias
- Datos de desarrollo muy reducidos: 3 paginas y 108 lineas, lo que hace fragiles las estimaciones de CER/WER y no garantiza generalizacion a otros manuscritos.
- WER elevado (34,99 %): aunque el CER es del 10 %, las tasas de error a nivel de palabra restringen el uso directo en transcripciones finales sin revision humana.
- Riesgo de alucinacion: los modelos CTC no generan texto inventado, pero pueden producir secuencias erroneas en lineas degradadas o con contraste atipico.
- Sesgo de dominio: entrenado en 326 lineas reales de 12 paginas del Pinkas Dataset; fuera de ese corpus (otra caligrafia, otra lengua, otro tipo de documento) su rendimiento no esta caracterizado.
- Licencia CC-BY-NC-SA-4.0: prohibido uso comercial, requiere atribucion y compartir alteraciones bajo la misma licencia; el dataset Pinkas original es CC-BY-4.0 y debe citarse aparte.
- Metadatos incompletos: no se indican idiomas, pipeline ni cuantizaciones; el tag del repositorio solo incluye safetensors y la licencia.
- Caveat de produccion: el despliegue exige el pipeline de segmentacion de lineas y el detector de baseline (altura 16-96 px) que alimenta al CRNN; no es un modelo autonomo sobre imagenes de pagina completa.
- Elemento no verificable en la informacion: el numero de capas y anchura de la CNN o del CNN encoder no se detalla en el extracto, solo la parte recurrencial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k12p
- Checkpoint base del fine-tuning: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; enlace Zenodo exacto no disponible en la informacion proporcionada.
- Script de aumento `exp42_pinkas/pinkas_augment.py` y archivos `results.json`, `dev_predictions.tsv` y log de entrenamiento: incluidos en el repositorio del modelo.
