# Dcode-AI/SAMBA-100s

## Resumen

SAMBA-100s es un codificador (encoder) de electroencefalograma (EEG) preentrenado mediante aprendizaje auto-supervisado por Dcode-AI, publicado también bajo el identificador `braindecode/samba-100s-pretrained`. Forma parte de la familia SAMBA, presentada en el artículo «SAMBA: Toward an EEG Foundation Model via Differential Mamba and Coordinate-Driven Spatial Embedding» (NeurReps 2026), y está pensado como modelo base para interfaces cerebro-computador (BCI) y extracción de características en señales EEG.

El modelo se ha preentrenado con ventanas de 100 segundos del Temple University Hospital Abnormal EEG Corpus (TUAB): 12.800 muestras a 128 Hz y 16 canales bipolares. Con 1.059.659 parámetros, es un modelo compacto de tipo Mamba diferencial que incorpora un mecanismo de embedding espacial guiado por coordenadas de electrodos, de modo que aprende a combinar canales EEG a partir de su posición tridimensional en lugar de depender de un orden fijo de canales.

Su relevancia actual radica en que propone un enfoque de foundation model para EEG de bajo coste computacional (menos de 1,1 millones de parámetros) y con capacidad de generalizar a otras longitudes de ventana y montajes de electrodos, lo que facilita su uso como extractor de características para tareas como detección de anomalías, estado de ojos abiertos/cerrados, distracción al volante o imaginería motora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba diferencial con embedding espacial guiado por coordenadas (SAMBA) |
| Parametros totales | 1.059.659 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrenamiento de 100 s a 128 Hz (12.800 muestras); el encoder admite otras longitudes de ventana |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en precisión completa; la model card no documenta cuantizaciones) |
| Idiomas soportados | No aplica (modelo de señal EEG, no de texto); la model card no declara idiomas |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

SAMBA-100s es un encoder basado en Mamba diferencial que procesa señales EEG con forma `[batch, channels, samples]` junto con las posiciones de los electrodos `[channels, 3]` o `[batch, channels, 3]`. La innovación principal es el embedding espacial guiado por coordenadas: en lugar de tratar los canales como una secuencia arbitraria, el modelo utiliza las coordenadas de los electrodos para aprender pesos espaciales que combinan los canales EEG, lo que en la práctica permite adaptarse a distintos montajes y órdenes de canales siempre que se proporcione el mismo sistema de coordenadas y unidades que en `config.json`.

El preentrenamiento es auto-supervisado y se realizó sobre 12.800 muestras de 100 segundos del TUAB a 128 Hz con 16 canales bipolares, aplicando un filtro paso banda de 0,5–45 Hz. El reentrenamiento siguió el método original con un pipeline de TUAB reconstruido y una partición de validación propia. La salida del encoder tiene forma `[batch, floor(samples / 8), 128]`, es decir, una representación de 128 dimensiones por cada 8 muestras de señal, que puede promediarse para obtener características agregadas (`pooled_features`) destinadas a probing lineal. El repositorio incluye además un decoder que reconstruye EEG sobre un montaje bipolar fijo de 16 canales.

## Capacidades

- Extracción de características de señales EEG a 128 Hz con ventanas de hasta 100 segundos (y otras longitudes admitidas por el encoder).
- Codificación de señales con forma `[batch, channels, samples]` y embeddings espaciales de electrodos de dimensión 3.
- Salida de características por paso temporal (una representación de 128 dimensiones cada 8 muestras) apta para probing lineal con `pooled_features`.
- Reconstrucción de EEG mediante un decoder sobre un montaje bipolar fijo de 16 canales.
- Aprendizaje de pesos espaciales interpretables que varían durante el entrenamiento (la model card muestra mapas topográficos para ojos abiertos/cerrados, distracción al volante e imaginería motora).
- Generalización a otros montajes de electrodos y longitudes de ventana proporcionando las coordenadas correspondientes.
- No es un modelo de texto: no ofrece generación de lenguaje, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Detección de anomalías en EEG clínico: el modelo se entrenó sobre TUAB (corpus de EEG anormal) y puede usarse como extractor de características para clasificadores de cribado de anomalías epilépticas, aprovechando ventanas largas de 100 s para capturar eventos paroxísticos.
- Clasificación de estados de ojos abiertos/cerrados: los mapas topográficos de la model card muestran que los pesos espaciales aprendidos capturan este estado, por lo que un probing lineal sobre `pooled_features` permite construir un clasificador ligero.
- Monitorización de atención al conductor: la model card incluye mapas topográficos para distracción al volante, de modo que el encoder puede servir de base para sistemas de detección de distracción en cabina con señales de 16 canales.
- Interfaces cerebro-computador por imaginería motora: los pesos espaciales aprendidos para imaginería motora indican que el modelo discrimina patrones motores, útil en pipelines BCI con ventanas de varios segundos.
- Preentrenamiento y transferencia a nuevos montajes: al aceptar coordenadas de electrodos arbitrarias, el modelo se puede aplicar a datasets con distinto número y disposición de canales, reduciendo la necesidad de reentrenar desde cero.
- Reconstrucción y limpieza de señal: el decoder sobre montaje bipolar de 16 canales permite tareas de reconstrucción, útil para comprobar calidad de señal o imputar canales.
- Investigación en representaciones EEG: las características de 128 dimensiones por bloque de 8 muestras sirven para estudios de probing y análisis de representación sin necesidad de GPUs de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 1.059.659 parámetros (aproximadamente 4,2 MB en float32 para los pesos), por lo que la memoria necesaria está dominada por las activaciones de la ventana de 100 s a 128 Hz (12.800 muestras por canal y 16 canales); la model card no publica cifras exactas de VRAM.
- GPU recomendadas: la model card indica un entorno CUDA; por el tamaño del modelo, cualquier GPU NVIDIA con CUDA es suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, con gran margen, dado el tamaño de menos de 1,1 millones de parámetros; la restricción real es la longitud de la ventana de entrada, no el número de parámetros.
- Opciones de despliegue: el paquete oficial `samba_eeg` (`pip install -e '.[mamba,hub]'` desde el repositorio de GitHub) con PyTorch y `huggingface_hub` para la descarga; también está disponible a través de Braindecode como `braindecode/samba-100s-pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMBA-100s (Dcode-AI) | 1.059.659 | 100 s a 128 Hz (12.800 muestras) | Extracción de características EEG | No disponible | Hugging Face (Dcode-AI/SAMBA-100s) y Braindecode |
| SAMBA-2s (Dcode-AI) | No disponible | Ventana de 2 s (variante corta de la misma familia) | Extracción de características EEG | No disponible | Hugging Face (Dcode-AI/SAMBA-2s) |
| Otros modelos EEG comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única alternativa directamente comparable en la información disponible es la variante SAMBA-2s del mismo autor, orientada a ventanas cortas de 2 segundos; no se han proporcionado datos de benchmarks ni especificaciones detalladas de modelos EEG de terceros.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor antes de integrarlo en producción.
- Sesgos de dominio: el preentrenamiento se limita a TUAB (pacientes del Temple University Hospital), por lo que la generalización a otras poblaciones, equipos o protocolos de adquisición no está garantizada.
- Dependencia del preprocesado: el modelo espera señales a 128 Hz con filtro 0,5–45 Hz y normalización por el cuantil 0,95 del valor absoluto; no aplicar este preprocesado degrada las representaciones.
- Dependencia de las coordenadas: el orden de canales y el sistema de coordenadas y unidades deben coincidir con los de `config.json`; un desajuste invalida los pesos espaciales aprendidos.
- Salida fija del decoder: la reconstrucción se limita a un montaje bipolar fijo de 16 canales.
- No es un modelo generativo de texto: no debe usarse para tareas de lenguaje, razonamiento o agentes.
- Riesgo de sobreinterpretación clínica: el modelo es un extractor de características, no un dispositivo médico; cualquier uso diagnóstico requiere validación externa y cumplimiento regulatorio.
- Descargas reducidas (91 descargas y 5 likes en el Hub en el momento de la consulta): el ecosistema y la validación comunitaria son todavía limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Dcode-AI/SAMBA-100s
- Variante SAMBA-2s: https://huggingface.co/Dcode-AI/SAMBA-2s
- Versión en Braindecode: https://huggingface.co/braindecode/samba-100s-pretrained
- Artículo (arXiv 2511.18571): https://arxiv.org/abs/2511.18571
- Código: https://github.com/Jiazhen-Hong/SAMBA
- Web del proyecto: https://samba.dcode.ai/
- Configuración: https://huggingface.co/Dcode-AI/SAMBA-100s/resolve/main/config.json?download=true
- Pesos: https://huggingface.co/Dcode-AI/SAMBA-100s/resolve/main/model.safetensors?download=true
