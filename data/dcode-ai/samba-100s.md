# Dcode-AI/SAMBA-100s

## Resumen

SAMBA-100s es un codificador de representaciones para electroencefalografía (EEG) desarrollado por Dcode-AI, orientado a servir como modelo fundacional para interfaces cerebro-computadora (BCI). El modelo transforma señales EEG en representaciones latentes de 128 dimensiones que pueden utilizarse para extracción de características y posterior ajuste fino mediante linear probing en tareas como detección de estados oculares, atención al volante o imaginería motora. Se distribuye como pesos safetensors de tan solo 1.059.659 parámetros, lo que lo convierte en un modelo extremadamente ligero.

La arquitectura combina capas Mamba con un mecanismo de embedding espacial guiado por coordenadas de electrodos, de modo que el modelo aprende a combinar canales EEG en función de su posición física sobre el cuero cabelludo. El preentrenamiento es auto-supervisado sobre ventanas de 100 segundos del corpus TUAB (Temple University Hospital Abnormal EEG Corpus), con 12.800 muestras a 128 Hz y 16 canales bipolares.

Su relevancia actual radica en la escasez de modelos fundacionales abiertos para EEG y en la publicación asociada en NeurReps 2026, que formaliza la propuesta de un modelo fundacional EEG basado en Mamba diferencial y embedding espacial dirigido por coordenadas. El modelo está pensado para investigación y extracción de características, no para despliegue generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state space model) con embedding espacial guiado por coordenadas de electrodos |
| Parametros totales | 1.059.659 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 100 segundos a 128 Hz (12.800 muestras); el codificador admite otras longitudes de ventana |
| Tipos de cuantizacion | no disponible (pesos en safetensors float32) |
| Idiomas soportados | no aplica (modelo de senales EEG, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (config.json + model.safetensors) |

## Arquitectura y entrenamiento

SAMBA emplea un codificador basado en Mamba, un modelo de espacio de estados selectivo que procesa secuencias con coste lineal en lugar de la atención cuadrática de los transformers. Sobre esta base se añade un mecanismo de embedding espacial que utiliza las coordenadas 3D de los electrodos para aprender cómo ponderar y combinar los canales EEG; el modelo card muestra mapas topográficos de estos pesos espaciales aprendidos en tareas de ojos abiertos/cerrados, distracción al volante e imaginería motora.

El preentrenamiento es auto-supervisado (self-supervised learning) sobre 12.800 muestras de 100 segundos del corpus TUAB, a 128 Hz, con 16 canales bipolares y un filtro bandpass de 0,5–45 Hz. El autor indica que reentrenó el modelo siguiendo el método original con un pipeline de TUAB reconstruido y un split de validación propio. El decoder reconstruye la señal EEG sobre un montaje bipolar fijo de 16 canales, y el codificador admite otras longitudes de ventana y configuraciones de electrodos distintas a las del preentrenamiento. La salida del codificador tiene forma `[batch, floor(samples/8), 128]`, es decir, una reducción temporal de factor 8.

## Capacidades

- Extracción de características EEG: genera representaciones latentes de 128 dimensiones por paso temporal, útiles para linear probing y clasificación downstream.
- Codificación consciente de la geometría del montaje: incorpora posiciones 3D de los electrodos para aprender pesos espaciales dependientes de la localización.
- Generalización de ventana y montaje: el codificador acepta longitudes de ventana distintas de 100 s y disposiciones de electrodos diferentes a las de preentrenamiento.
- Reconstrucción de señal EEG sobre un montaje bipolar fijo de 16 canales mediante el decoder.
- Aprendizaje auto-supervisado: no requiere etiquetas para el preentrenamiento, lo que facilita adaptarlo a nuevos corpus EEG.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües: es un modelo exclusivamente de señales.

## Casos de uso

- Detección de estados oculares (ojos abiertos vs. cerrados): el modelo card muestra que los pesos espaciales aprendidos se especializan en esta tarea, por lo que sirve como extractor de características para clasificadores ligeros en estudios de vigilancia y sueño.
- Monitorización de atención al conductor: los mapas topográficos de distracción al volante indican que las representaciones capturan patrones corticales asociados a la carga cognitiva, útiles en sistemas de asistencia a la conducción basados en EEG.
- Interfaces de imaginería motora: las representaciones pueden alimentar clasificadores de intención de movimiento en prótesis o exoesqueletos, aprovechando el embedding espacial sobre la corteza motora.
- Preprocesado y reducción de dimensionalidad en pipelines BCI: sustituye etapas manuales de extracción de bandas de frecuencia por un codificador aprendido con salida de 128 dimensiones y reducción temporal de 8x.
- Investigación clínica en epilepsia y anomalías EEG: al estar preentrenado en TUAB (corpus de EEG anormal), las representaciones pueden servir para tareas de cribado o clasificación de anomalías.
- Linear probing en nuevos corpus: dado su tamaño reducido (1,06 M de parámetros), es viable ajustar clasificadores lineales sobre las características pooled en entornos con pocos datos etiquetados.
- Reconstrucción y aumento de señal EEG: el decoder permite reconstruir señales sobre un montaje bipolar fijo, útil para tareas de denoising o aumento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye visualizaciones cualitativas de los pesos espaciales aprendidos en tres tareas (ojos abiertos/cerrados, distracción al volante e imaginería motora), sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 1,06 M de parámetros en float32 los pesos ocupan aproximadamente 4 MB, y el consumo dominante es el de las activaciones de la señal de entrada.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM es suficiente; el modelo card indica que se instala en entorno CUDA y se ejecuta con `.cuda()`.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el paquete oficial `samba_eeg` (instalación con `pip install -e '.[mamba,hub]'`), PyTorch nativo y `huggingface_hub` para descarga. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; el coste es lineal en la longitud de la secuencia gracias a la arquitectura Mamba.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio autor publica una variante con ventana de 2 segundos (SAMBA-2s) del mismo proyecto, pero no se ofrecen métricas comparativas entre ambas.

| Modelo | Parametros | Contexto (ventana) | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAMBA-100s | 1.059.659 | 100 s a 128 Hz | no disponible | Hugging Face |
| SAMBA-2s | no disponible | 2 s | no disponible | Hugging Face |
| Otros modelos fundacionales EEG | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente sobre TUAB, un corpus clínico de EEG anormal; puede presentar sesgo hacia poblaciones y protocolos de registro de ese hospital.
- El decoder reconstruye sobre un montaje bipolar fijo de 16 canales, lo que limita su uso directo con otros montajes sin adaptación.
- Requiere que la señal se normalice dividiendo por el cuantil 0,95 del valor absoluto y que se respete el orden de canales y el sistema de coordenadas del `config.json`; un preprocesado incorrecto degrada las representaciones.
- El preentrenamiento usó un filtro bandpass de 0,5–45 Hz; señales fuera de esa banda pueden no estar bien representadas.
- Riesgo de sobreajuste a tareas concretas: los pesos espaciales mostrados son cualitativos y no se aportan métricas de generalización.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Modelo de extracción de características, no generativo: no produce texto ni respuestas, por lo que no debe evaluarse con benchmarks de lenguaje.
- No se documentan sesgos demográficos ni de otro tipo; la ausencia de información no implica ausencia de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Dcode-AI/SAMBA-100s
- Variante SAMBA-2s: https://huggingface.co/Dcode-AI/SAMBA-2s
- Web del proyecto: https://samba.dcode.ai/
- Código: https://github.com/Jiazhen-Hong/SAMBA
- Paper: https://arxiv.org/abs/2511.18571
- Config: https://huggingface.co/Dcode-AI/SAMBA-100s/resolve/main/config.json
- Pesos: https://huggingface.co/Dcode-AI/SAMBA-100s/resolve/main/model.safetensors
