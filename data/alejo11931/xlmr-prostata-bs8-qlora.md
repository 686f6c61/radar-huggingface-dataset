# Alejo11931/XLMR-Prostata-bs8-QLoRA

## Resumen

XLMR-Prostata-bs8-QLoRA es un adaptador LoRA para reconocimiento de entidades nombradas (NER) en el dominio clínico de próstata, construido sobre el modelo base multilingüe FacebookAI/xlm-roberta-large. Lo publica el usuario Alejo11931 en Hugging Face y esta orientado a la extraccion de 21 etiquetas BIO que cubren edad, cancer, biomarcadores, escala de Gleason, clasificacion TNM, cirugia, tratamiento, medicamentos, dosis y fechas en textos clinicos en espanol.

El modelo se entrena mediante QLoRA con cuantizacion NF4 de 4 bits, batch 8, 10 epocas, semilla 42 y longitud maxima de 128 tokens. El adaptador LoRA emplea r=16, alpha=32 y dropout=0,1, con un learning rate de 0,0002 y weight decay de 0,01. El checkpoint se selecciona por F1 de validacion.

Es relevante como ejemplo de adaptacion eficiente en parametros de un encoder grande a una tarea de extraccion de informacion clinica altamente especializada, con metricas de prueba reportadas de F1 0,9698 sobre seqeval. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA sobre xlm-roberta-large; el base tiene 560M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | NF4 de 4 bits durante el entrenamiento (bitsandbytes); cuantizacion de inferencia no disponible |
| Idiomas soportados | Espanol (es) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a XLM-RoBERTa large, un encoder Transformer multilingue de 24 capas y 560 millones de parametros. La tarea es token classification con esquema BIO y 21 etiquetas orientadas a entidades clinicas de prostata. El adaptador tiene rango 16, alpha 32 y dropout 0,1, y se entrena con QLoRA en precision NF4 de 4 bits mediante bitsandbytes.

El entrenamiento usa batch 8, 10 epocas, semilla 42, learning rate 0,0002, weight decay 0,01 y una longitud maxima de 128 tokens. El checkpoint final se elige por F1 de validacion. Las metricas de prueba se calculan con seqeval sobre subtokens alineados, excluyendo las posiciones con etiqueta -100, y se conservan las palabras de las cuatro anotaciones defectuosas del corpus. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Extraccion de entidades nombradas clinicas en espanol con 21 etiquetas BIO.
- Reconocimiento de edad, cancer, biomarcadores (por ejemplo PSA), escala de Gleason, clasificacion TNM, cirugia, tratamiento, medicamentos, dosis y fechas.
- Token classification a nivel de subtoken con alineacion posterior a palabras.
- Procesamiento de textos clinicos cortos (hasta 128 tokens).
- No dispone de generacion de texto, razonamiento generativo, codigo ni matematicas.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.
- Capacidad multilingue limitada al espanol en la practica, aunque el encoder base sea multilingue.

## Casos de uso

- Extraccion estructurada de informes de anatomia patologica: el modelo identifica entidades como Gleason, TNM y biomarcadores en informes de prostata, permitiendo poblar bases de datos clinicas con campos normalizados.
- Codificacion automatica de registros de cancer: al detectar diagnosticos, estadiaje y tratamientos, facilita la generacion de variables para registros hospitalarios y estudios epidemiologicos.
- Preanotacion para revisores humanos: sirve como primer paso en flujos de anotacion, reduciendo el tiempo de etiquetado manual de entidades clinicas antes de la validacion por especialistas.
- Busqueda y recuperacion de informacion clinica: las entidades extraidas alimentan indices para consultas como "pacientes con PSA superior a 10 y Gleason 8", mejorando la recuperacion en historiales electronicos.
- Monitorizacion de tratamientos y dosis: la deteccion de medicamentos y dosis permite construir alertas o resumenes de terapia en cohortes de prostata.
- Analisis de cohortes retrospectivas: el modelo puede procesar lotes de notas clinicas para agregar variables de interes en estudios observacionales, siempre con validacion posterior.
- Integracion en pipelines de NLP clinico: al ser un adaptador PEFT ligero (0,1 GB), se puede cargar sobre xlm-roberta-large en servicios de extraccion de informacion sin requerir infraestructura pesada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision | 0,967122 |
| Recall | 0,972533 |
| F1 | 0,969820 |
| Accuracy | 0,994800 |

Metricas de seqeval sobre subtokens alineados, excluyendo posiciones -100. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,1 GB y el modelo base xlm-roberta-large en FP16 requiere aproximadamente 1,1-1,2 GB de VRAM, mas el overhead de activaciones.
- GPU recomendadas: cualquier GPU NVIDIA compatible con PyTorch; el modelo base cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU consumer: si, dado el tamano del encoder base.
- Opciones de despliegue: carga mediante la libreria peft sobre transformers; el autor proporciona un script `recargar_modelo.py` que acepta `--texto`, `--archivo` y `--salida`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLMR-Prostata-bs8-QLoRA | Adaptador LoRA sobre 560M | 128 tokens | NER clinico en espanol | No disponible | Hugging Face (0 descargas) |
| XLM-RoBERTa large base | 560M | 512 tokens | Encoder multilingue generico | MIT (segun el modelo base) | Hugging Face |
| Modelos NER clinicos en espanol | No disponible | No disponible | NER clinico | No disponible | No disponible |

La comparativa con alternativas especificas de NER clinico en espanol no esta disponible en la informacion proporcionada. Frente al modelo base, este adaptador especializa la tarea pero reduce la longitud de contexto operativa a 128 tokens.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar al autor antes de desplegarlo en produccion.
- Longitud de contexto limitada a 128 tokens: los informes clinicos largos deben dividirse en fragmentos, con riesgo de perder entidades en los cortes.
- Dominio restringido a prostata y a 21 etiquetas BIO: el rendimiento fuera de ese dominio no esta garantizado.
- Metricas reportadas por el autor sin validacion independiente; el corpus conserva cuatro anotaciones defectuosas, lo que puede introducir ruido.
- Riesgo de falsos negativos y positivos en entidades poco frecuentes o con formatos atipicos.
- Posibles sesgos derivados del corpus de entrenamiento, cuya composicion no se detalla.
- No apto para generacion de texto ni para tareas fuera de token classification.
- Uso en entornos clinicos reales requiere supervision humana y cumplimiento normativo de datos de salud.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/XLMR-Prostata-bs8-QLoRA
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
