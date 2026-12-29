# Dcode-AI/SAMBA-2s

## Resumen

SAMBA-2s es un modelo fundacional de electroencefalografía (EEG) desarrollado por Dcode-AI, orientado a la extracción de características (*feature extraction*) para interfaces cerebro-ordenador (BCI). Se basa en una arquitectura Mamba diferencial combinada con *embeddings* espaciales guiados por coordenadas de electrodos, lo que permite procesar señales EEG con distintas configuraciones de canales sin reentrenar desde cero. El checkpoint concreto "2s" ha sido preentrenado con ventanas de 2 segundos (256 muestras a 128 Hz).

El interés inmediato del modelo radica en que, con apenas 1,06 millones de parámetros, ofrece un codificador preentrenado de forma auto-supervisada sobre múltiples corpus EEG (Emotiv: Alpha, Attention, Crowdsource, DriverDistraction y STEW; HBN en reposo; sueño con Muse; DICE en ojos cerrados) y con diferentes números de canales (4, 14, 19 y 129). Su tamaño reducido lo hace viable en GPUs de consumo y en despliegues de bajo coste, algo inusual en modelos fundacionales de EEG.

La versión publicada en el Hub ocupa menos de 1 MB en pesos safetensors y se distribuye junto con `config.json` y una pipeline de `feature-extraction` basada en la librería `samba_eeg`. Está asociada al artículo arXiv:2511.18571 ("SAMBA: Toward an EEG Foundation Model via Differential Mamba and Coordinate-Driven Spatial Embedding", NeurReps 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba diferencial con embedding espacial guiado por coordenadas de electrodos |
| Parametros totales | 1.065.172 |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (ventana de 2 s, 256 muestras a 128 Hz) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors float) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | no disponible en la informacion proporcionada |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

SAMBA emplea bloques Mamba diferenciales (*Differential Mamba*) y un mecanismo de *embedding* espacial guiado por coordenadas: el modelo toma las posiciones 3D de los electrodos (`positions`, forma `[channels, 3]` o `[batch, channels, 3]`) para aprender pesos de combinación entre canales. Esta innovación permite que un mismo codificador procese configuraciones de 4, 14, 19 o 129 canales, así como diseños de electrodos arbitrarios, manteniendo un marco de coordenadas y unidades consistente con el definido en `config.json`. El codificador también admite ventanas de longitud distinta a los 2 s originales.

El preentrenamiento se realizó de manera auto-supervisada (la etiqueta del Hub es `self-supervised-learning`) sobre ventanas EEG de 2 segundos extraídas de datasets Emotiv (Alpha, Attention, Crowdsource, DriverDistraction y STEW), HBN en estado de reposo, Muse para inicio de sueño y DICE en ojos cerrados, remuestreadas a 128 Hz (256 muestras por ventana). No se documenta en la información disponible si hubo fases posteriores de RLHF/DPO (no aplicable a un modelo de codificación de señales) ni el número exacto de horas o ventanas totales usadas.

La salida del codificador (`model.encode(signals, positions)`) devuelve un tensor `[batch, floor(samples / 8), 128]`, es decir, 128 dimensiones por paso temporal con un factor de submuestreo de 8. Para *linear probing* se recomienda agregar la secuencia temporal mediante `features.mean(dim=1)`. El modelo reconstruye EEG en las coordenadas de electrodo de entrada, lo que indica una etapa de decodificación espacial en el preentrenamiento.

## Capacidades

- Extracción de características auto-supervisadas para señales EEG normalizadas a 128 Hz.
- Codificación de ventanas EEG de longitud variable (por defecto 2 s / 256 muestras) con submuestreo temporal ×8.
- Manejo de configuraciones con 4, 14, 19 y 129 canales, y de modelos de electrodos arbitrarios mediante coordenadas 3D.
- Generación de representaciones secuenciales de dimensión 128 por paso, agregables a un vector por ventana para clasificación con *linear probing*.
- Aprendizaje de pesos espaciales interpretables que se visualizan como mapas topográficos (mostrados en la model card para ojos abiertos/cerrados, distracción al conducir e imaginación motora).
- Reconstrucción de EEG en las coordenadas de entrada (útil para tareas auto-supervisadas o aumentación).
- No es un modelo de texto: no ofrece generación lingüística, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- **Clasificación de estados cognitivos con linear probing**: la salida `pooled_features` (128-d) sirve como entrada a cabezales lineales para distinguir ojos abiertos/cerrados o estados atencionales usando datasets como los Emotiv del preentrenamiento. Adecuado porque el modelo ya expone representaciones agregadas listas para clasificador ligero.
- **Monitorización de fatiga y distracción al volante**: SAMBA-2s se preentrenó con DrivingDistraction y STEW, por lo que sus representaciones capturan patrones asociados a atención sostenida. Se integraría como extractor sobre señales Emotiv/EPOC en tiempo real (ventanas de 2 s) con un clasificador por encima.
- **BCI de imaginación motora en hardware de consumo**: el codificador maneja configuraciones de pocos canales (4 y 14) propias de cabezales portátiles y permite reentrenar cabezales triviales con datos del usuario, reduciendo la necesidad de grandes datasets etiquetados.
- **Clasificación de etapas de sueño / inicio del sueño**: al incluir datos de Muse con inicio de sueño en el preentrenamiento, es útil como extractor de características en pipelines de fenotipado del sueño con cabezales portátiles.
- **Investigación en modelos fundacionales de EEG**: servir como *baseline* reproducible y ligero (~1 M parámetros) frente a modelos basados en transformers grandes, para experimentos de *transfer learning* entre datasets y montajes de electrodos.
- **Reconstrucción y aumentación de señales**: gracias al decodificador en coordenadas de electrodo, puede usarse para generar o filtrar representaciones EEG a partir de las latentes, útil en aumentación de datos para clasificadores descendentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia visualizaciones cualitativas (topografías de pesos espaciales en ojos abiertos/cerrados, distracción al conducir e imaginación motora) pero no reporta métricas numéricas comparativas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (modelo de ~1,07 M parámetros, ~4 MB de pesos más el *overhead* de estado intermedio y tensores de entrada).
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB (GTX 1650, RTX 3050, RTX 4090, A100, H100). La model card asume entorno CUDA para la librería `samba_eeg`.
- Cabe holgadamente en GPU de consumo: la huella de parámetros y el tamaño del repo (<1 MB) permiten ejecución en portátiles con GPU dedicada modesta, sujeta a la memoria de los tensores de señal (canales × muestras × batch).
- Opciones de despliegue: instalación vía `pip install -e '.[mamba,hub]'` desde el repositorio `Jiazhen-Hong/SAMBA`; el modelo se carga con `SambaModel.from_pretrained(folder)` y `huggingface_hub.snapshot_download` para descarga. No se documentan exportaciones a GGUF, llama.cpp, vLLM, Ollama ni TGI (no aplican habitualmente a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al tratarse de una arquitectura Mamba de 1 M de parámetros, se espera una latencia por ventana de milisegundos en GPUs modernas, pero no se aporta medición verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SAMBA-2s | 1,07 M | ventana de 2 s (256 muestras a 128 Hz) | no disponible | Hugging Face (`Dcode-AI/SAMBA-2s`) | Mamba diferencial + embedding espacial por coordenadas |
| SAMBA-100s | no disponible | 100 s (variante del mismo autor) | no disponible | Hugging Face (`Dcode-AI/SAMBA-100s`) | Misma arquitectura, ventana más larga |
| samba-2s-pretrained (Braindecode) | no disponible | 2 s | no disponible | Hugging Face (`braindecode/samba-2s-pretrained`) | Checkpoint distribuido por Braindecode |
| Otros modelos fundacionales EEG (p. ej. basados en transformer) | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la información proporcionada |

La comparativa se limita a las variantes oficialmente vinculadas; no se dispone en la información proporcionada de métricas ni de especificaciones de modelos de terceros para una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada en la información proporcionada: no se puede confirmar si su uso comercial está permitido; conviene consultar el repositorio y contactar con el autor antes de un despliegue productivo.
- Modelo específico de señales EEG: no es un modelo de lenguaje, no soporta texto, tool calling, agentes ni tareas multilingües.
- El preentrenamiento se limita a configuraciones de 4, 14, 19 y 129 canales a 128 Hz; el uso con otras tasas de muestreo, montajes extremos o electrodos mal alineados con las coordenadas de referencia puede degradar la calidad de las representaciones.
- Requiere normalización específica de la señal (escalado por el cuantil 0,95 del valor absoluto) y coherencia de orden y sistema de coordenadas con `config.json`; errores aquí producen features poco fiables.
- Riesgo de sesgo derivado de los datos: los datasets Emotiv, HBN, Muse y DICE representan poblaciones y contextos concretos; la generalización a otros grupos demográficos o patologías no está cuantificada en la información disponible.
- No se aportan métricas de rendimiento verificadas ni estudio de robustez frente a artefactos (movimiento, parpadeo, ruido muscular) en el material disponible; en producción conviene validar en el dominio objetivo antes de confiar en el extractor.
- Tamaño reducido (~1 M de parámetros): es una ventaja para despliegue, pero limita la capacidad de capturar dependencias largas o patrones complejos comparado con modelos fundacionales de mayor escala; el checkpoint de 2 s no está diseñado para ventanas largas (para eso existe la variante SAMBA-100s).
- El modelo está orientado a *feature extraction* y *linear probing*; su uso como clasificador final requiere añadir cabezales supervisados y datos etiquetados específicos del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Dcode-AI/SAMBA-2s
- Config: https://huggingface.co/Dcode-AI/SAMBA-2s/resolve/main/config.json?download=true
- Pesos: https://huggingface.co/Dcode-AI/SAMBA-2s/resolve/main/model.safetensors?download=true
- Proyecto: https://samba.dcode.ai/
- Código: https://github.com/Jiazhen-Hong/SAMBA
- Artículo arXiv: https://arxiv.org/abs/2511.18571
- Variante de ventana larga: https://huggingface.co/Dcode-AI/SAMBA-100s
- Checkpoint Braindecode: https://huggingface.co/braindecode/samba-2s-pretrained
