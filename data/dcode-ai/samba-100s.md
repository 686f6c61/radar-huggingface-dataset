# Dcode-AI/SAMBA-100s

## Resumen
SAMBA-100s es un codificador de EEG auto-supervisado desarrollado por Dcode-AI (autores del paper: Jiazhen Hong, Geoffrey Mackellar y Soheila Ghane) que forma parte de la familia SAMBA, orientada a construir un modelo fundacional para interfaces cerebro-computadora (BCI). El modelo transforma senales EEG en representaciones vectoriales de 128 dimensiones aptas para tareas de extraccion de caracteristicas, clasificacion o probing lineal, sin necesidad de entrenar desde cero para cada nuevo paradigma.

Esta variante concreta, SAMBA-100s, se preentreno con ventanas de 100 segundos del Temple University Hospital Abnormal EEG Corpus (TUAB): 12.800 muestras a 128 Hz y 16 canales bipolares. Emplea una arquitectura hibrida que combina Mamba/bidireccional diferencial con incrustaciones espaciales guiadas por coordenadas de electrodos, lo que le permite adaptarse a distintas montajes y longitudes de ventana.

Es relevante porque propone un enfoque fundacional para EEG análogo al que los LLM representan para texto, facilitando el reutilizamiento de un mismo codificador en tareas muy diversas (estado ocular, distraccion al volante, imagenes motoras) y reduciendo la dependencia de datasets etiquetados. El modelo es muy pequeno (en torno a 1,06 millones de parametros) y puede ejecutarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba (diferencial bidireccional) con incrustacion espacial guiada por coordenadas de electrodos |
| Parametros totales | ~1.059.659 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en terminos de tokens; la ventana utilizada en preentrenamiento es de 100 s a 128 Hz (12.800 muestras de series temporales) y el encoder admite otras longitudes |
| Tipos de cuantizacion | No disponible (pesos en safetensors; ejecucion en PyTorch float32 segun el ejemplo de uso) |
| Idiomas soportados | No aplica / no disponible (modelo de senales EEG, no de texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors (acompanado de config.json) |

## Arquitectura y entrenamiento
SAMBA-100s sigue la arquitectura SAMBA descrita en el paper "SAMBA: Toward an EEG Foundation Model via Differential Mamba and Coordinate-Driven Spatial Embedding" (NeurReps 2026). Se trata de un codificador hibrido basado en capas Mamba con mecanismo diferencial y procesamiento bidireccional sobre la dimension temporal, combinado con un modulo de incrustacion espacial que usa las coordenadas 3D de los electrodos para aprender a combinar canales. La salida del encoder tiene forma `[batch, floor(samples/8), 128]`, con pooling opcional sobre la dimension temporal para obtener un vector de 128 dimensiones por muestra.

El preentrenamiento es auto-supervisado, con un decoder que reconstruye la senal EEG sobre una montaje bipolar fija de 16 canales. El modelo se entreno sobre 12.800 muestras de ventanas de 100 segundos del corpus TUAB a 128 Hz, con filtro bandpass de 0,5–45 Hz. El pipeline de TUAB se reconstruyo y se definio un split de validacion propio respecto al metodo original. No se indica en la informacion disponible si hubo etapas de RLHF, DPO o ajuste fino supervisado.

## Capacidades
- Extraccion de caracteristicas EEG bajo demanda: produce embeddings por frame temporal (128 dimensiones) o vector global tras pooling.
- Aprendizaje auto-supervisado: representa senales sin necesidad de etiquetas en la fase de pretraining.
- Reconstruccion de senal EEG mediante el decoder asociado (montaje bipolar fijo de 16 canales).
- Adaptabilidad a distintas montajes y longitudes de ventana gracias a la incrustacion espacial basada en coordenadas.
- Soporte multilingue: no aplica.
- Tool calling / function calling: no disponible.
- Razonamiento agente multi-paso: no disponible.
- Modo thinking: no aplica.
- Capacidades multimodales: no, es un modelo unimodal de senales EEG.

## Casos de uso
- Clasificacion de estados de ojos abiertos vs. cerrados: usando los embeddings tras pooling y un clasificador lineal, el modelo puede discriminar este paradigma a partir de ventanas EEG normalizadas.
- Deteccion de distraccion al volante: SAMBA-100s puede integrarse en un sistema embebido que extraiga caracteristicas de la senal EEG del conductor y las envie a un clasificador ligero para alertar de distracciones.
- Imagenes motoras para BCI: el codificador sirve como extractor fijo para entrenar clasificadores de imaginacion de movimiento en un paradigma 2-4 clases, reduciendo la cantidad de datos etiquetados necesarios.
- Deteccion de anomalias epilepticas: entrenado sobre TUAB (corpus de EEG anormal), los embeddings pueden alimentar clasificadores de cribado de eventos anormales.
- Investigacion en neurociencia cognitiva: extraer representaciones de 128 dimensiones por ventana permite estudiar correlaciones con variables conductuales o cognitivas sin entrenar redes especificas.
- Prototipado rapido de BCI en laboratorio: al tener ~1 M de parametros, cabe en GPU consumer y permite iteracion rapida con pocion de datos pequenas.
- Pipeline de extraccion masiva: procesar grandes repositorios de EEG para generar embeddings y habilitar busquedas o clustering sobre registros clinicos.
- Base para fine-tuning especifico: servir como punto de partida (backbone congelado o parcialmente congelado) en tareas con pocos datos etiquetados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card muestra visualizaciones de los pesos espaciales aprendidos para tres paradigmas (ojos abiertos vs. cerrados, distraccion al volante e imagenes motoras), pero no tablas numericas comparativas.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; con ~1,06 M de parametros y float32, los pesos ocupan en torno a 4-5 MB, por lo que la memoria dominante es la de las activaciones y el batch. Con lotes pequenos se puede ejecutar en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA, desde GTX/RTX consumer hasta A100/H100. No se requiere hardware de datacenter.
- Cabe en GPU consumer: si, ampliamente. Cualquier GPU NVIDIA consumer reciente es suficiente; incluso podria ejecutarse en CPU para inferencia por lotes.
- Opciones de despliegue: el codigo oficial (`samba_eeg` del repositorio Jiazhen-Hong/SAMBA) requiere entorno CUDA y extras `[mamba,hub]`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (no estan pensados para modelos de series temporales).
- Latencia y throughput: no disponibles. Por el tamano del modelo, se espera una latencia muy baja por ventana, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SAMBA-100s (este) | ~1,06 M | Ventana 100 s (12.800 muestras a 128 Hz) | No disponible | Hugging Face (Dcode-AI) | Variante de ventana larga del codificador SAMBA |
| SAMBA-2s | No disponible | Ventana 2 s | No disponible | Hugging Face (Dcode-AI) | Variante con ventana corta del mismo encoder |
| samba-100s-pretrained (braindecode) | No disponible | No disponible | No disponible | Hugging Face (braindecode) | Publicacion paralela del mismo modelo bajo Braindecode |

No se dispone en la informacion proporcionada de otros modelos fundacionales de EEG comparables con datos numericos. Las cifras detalladas de SAMBA-2s y de la version de Braindecode no estan disponibles.

## Limitaciones y advertencias
- Licencia no declarada en el Hub: no se puede asumir uso comercial libre sin consultar al autor.
- Modelo entrenado sobre un unico corpus (TUAB) con 12.800 muestras y 128 Hz: la generalizacion a otras poblaciones, dispositivos y frecuencias de muestreo no esta documentada numericamente.
- El decoder asociado reconstruye sobre una montaje bipolar fija de 16 canales; usar otras montajes requiere adaptar `positions` y respetar el marco de coordenadas y unidades del `config.json`.
- Requiere preprocesado especifico (bandpass 0,5–45 Hz, normalizacion por cuantil 0,95) segun el ejemplo de la model card; no hacerlo puede degradar la calidad de las representaciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido textual, pero los embeddings pueden amplificar sesgos presentes en el dataset de pretraining.
- No es un modelo generativo de texto ni soporta idiomas naturales.
- Para produccion clinica se recomienda validacion externa; el modelo no esta disenado ni certificado como dispositivo medico.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Dcode-AI/SAMBA-100s
- Config: https://huggingface.co/Dcode-AI/SAMBA-100s/resolve/main/config.json?download=true
- Pesos: https://huggingface.co/Dcode-AI/SAMBA-100s/resolve/main/model.safetensors?download=true
- Web del proyecto: https://samba.dcode.ai/
- Repositorio de codigo: https://github.com/Jiazhen-Hong/SAMBA
- Paper arXiv: https://arxiv.org/abs/2511.18571
- Variante SAMBA-2s: https://huggingface.co/Dcode-AI/SAMBA-2s
- Version en Braindecode: https://huggingface.co/braindecode/samba-100s-pretrained
