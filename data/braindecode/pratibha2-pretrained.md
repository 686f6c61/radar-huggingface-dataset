# braindecode/pratibha2-pretrained

## Resumen

PRATIBHA-2 (anteriormente MANAS-2) es un modelo fundacional de electroencefalografía (EEG) desarrollado por MannasAI y empaquetado para la librería braindecode. Se trata del codificador (encoder) de un transformer de atención densa preentrenado con una técnica de autoencoder enmascarado denominada Raw-Band Hybrid masked autoencoding, combinada con reconstrucción restringida (Constrained Reconstruction). El modelo aprende representaciones generales de señales EEG clínicas sin etiquetar, de modo que puede reutilizarse mediante ajuste fino o linear probing en tareas posteriores de clasificación.

El problema que resuelve es la escasez de datos etiquetados en neurofisiología clínica: en lugar de entrenar desde cero para cada tarea, se parte de un codificador preentrenado sobre grandes volúmenes de EEG hospitalario (TUH EEG, I-CARE y fuentes internas de los autores). El resultado es un extractor de características de 92,8 millones de parámetros que produce un vector de 512 dimensiones por ventana de señal.

Esta versión concreta, publicada por el equipo de braindecode, no es el modelo original, sino una conversión de los pesos de MannasAI/pratibha-2 a la nomenclatura de parámetros de `braindecode.models.Pratibha2` (clase añadida en braindecode 2.1). No incluye cabeza de clasificación y está pensada para integrarse en flujos de trabajo con MNE-Python y braindecode.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de atención densa con patch embedding (masked autoencoder) |
| Parametros totales | 92.813.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de al menos 200 muestras a 200 Hz (parches de 1 s con 0,1 s de solapamiento); sin límite de contexto textual |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de señal EEG, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer de atención densa que opera sobre parches temporales de la señal EEG. La entrada se divide en parches de 1 segundo (200 muestras a 200 Hz) con un solapamiento de 0,1 s, y cada canal se normaliza mediante z-score dentro de cada ventana, de forma que la escala física (voltios o microvoltios) no afecta a la salida. Los canales se colocan por nombre en una tabla de posiciones de electrodos que combina el banco de posiciones de REVE con las posiciones propias `AFZ` e `IZ` de PRATIBHA-2; braindecode resuelve alias como `T3`, `EEG Fp1-REF` y pares bipolares `A-B`. El `config.json` incluye un montaje 10-20 de 19 canales, aunque el usuario puede aportar su propio `chs_info`.

El preentrenamiento emplea Raw-Band Hybrid masked autoencoding con reconstrucción restringida, según el artículo de Kulkarni et al. (2026). Los datos son EEG clínico sin etiquetar procedente de TUH EEG, I-CARE y fuentes internas de los autores (estas últimas privadas y no liberadas). No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables habitualmente a modelos de señal). La conversión a braindecode renombra parámetros (`encoder.layers.N.ffn` a `blocks.N.mlp`, `attn.qkv_proj` a `attn.qkv`), separa la proyección fusionada de la feed-forward en `mlp.fc1` y `mlp.fc_gate`, y elimina la matriz constante `pos_enc.freq_matrix`, que el modelo reconstruye. Los tensores son idénticos bit a bit a los de la revisión original.

## Capacidades

- Extracción de características de EEG: genera un vector de 512 dimensiones por ventana mediante `model(x, return_features=True)["features"]`.
- Aprendizaje autosupervisado transferible: sirve como base para ajuste fino o linear probing en clasificación de señales.
- Manejo de montajes variables: acepta cualquier montaje cuyos electrodos estén en la tabla de posiciones, con resolución de alias y pares bipolares.
- Invariancia a escala: la normalización interna por ventana hace que la salida sea independiente de las unidades de entrada.
- Procesamiento de ventanas de al menos 1 segundo a 200 Hz.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de señal, no un modelo de lenguaje.
- No incluye cabeza de clasificación en la release; `from_pretrained` construye una para el `n_outputs` indicado.

## Casos de uso

- Detección de anomalías epileptiformes: ajustar la cabeza de clasificación sobre las características del codificador para distinguir segmentos con actividad epiléptica de segmentos normales, aprovechando el preentrenamiento sobre TUH EEG, que contiene abundante patología clínica.
- Clasificación de etapas del sueño: usar el codificador como extractor y entrenar una capa lineal sobre las características de 512 dimensiones para etiquetar épocas de 30 s (divididas en ventanas compatibles con el modelo).
- Monitorización en UCI: procesar flujos continuos de EEG de pacientes críticos para detectar patrones de supresión o encefalopatía, con la ventaja de que el modelo acepta montajes variables y no exige una configuración fija de electrodos.
- Investigación en neurociencia: obtener embeddings de señal para análisis de similitud entre sujetos, clustering de estados cerebrales o como entrada de modelos posteriores, evitando entrenar representaciones desde cero con datasets pequeños.
- Detección de artefactos: entrenar un clasificador binario que distinga segmentos limpios de segmentos contaminados por movimiento ocular o muscular, reutilizando el codificador preentrenado.
- Prototipado rápido con braindecode/MNE: integrar el modelo en un pipeline existente de MNE-Python pasando `chs_info=raw.info["chs"]`, lo que permite evaluar la viabilidad de una tarea antes de invertir en preentrenamiento propio.
- BCI experimental: extraer características para decodificación de intención motora en ventanas de 1 s, con ajuste fino sobre datos del sujeto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 92,8 M de parámetros; en float32 ocupa aproximadamente 0,37 GB de pesos, y en float16 unos 0,19 GB. Con activaciones y batch pequeño, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; para entrenamiento con batches grandes se recomiendan A100, H100 o RTX 4090. Para inferencia y ajuste fino ligero basta una RTX 3060 (12 GB) o superior.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: inferencia nativa con PyTorch y braindecode; exportación a ONNX no documentada en la información disponible; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de señal).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo de señal | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRATIBHA-2 (braindecode) | 92,8 M | EEG | ventanas de al menos 1 s a 200 Hz | Apache-2.0 | Hugging Face, braindecode 2.1 |
| Modelos EEG de braindecode (p. ej. EEGNet, ShallowFBCSPNet) | del orden de 10^3 a 10^5 | EEG | ventanas configurables | BSD-3 / MIT según modelo | braindecode |
| Modelos fundacionales EEG tipo REVE | no disponible en la información | EEG | no disponible | no disponible | no disponible |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada. La diferencia principal frente a arquitecturas convolucionales clásicas de braindecode es el preentrenamiento autosupervisado a gran escala, que aporta representaciones transferibles; frente a otros modelos fundacionales de EEG, la ventaja documentada aquí es la integración nativa con braindecode y la resolución automática de montajes.

## Limitaciones y advertencias

- No incluye cabeza de clasificación: es imprescindible ajustar o hacer linear probing antes de cualquier uso predictivo.
- El preentrenamiento usó fuentes internas privadas de los autores, no liberadas; esto limita la reproducibilidad exacta del preentrenamiento.
- La entrada debe ser EEG a 200 Hz; otras frecuencias de muestreo requieren remuestreo previo.
- El `config.json` trae un montaje de 19 canales; para otros montajes hay que pasar `chs_info` explícitamente.
- Riesgo de sesgo clínico: los datos provienen de entornos hospitalarios (TUH, I-CARE), lo que puede introducir sesgos hacia poblaciones y patologías específicas y reducir la generalización a otros contextos.
- Riesgo de sobreajuste en tareas con pocos datos etiquetados si se ajustan todos los parámetros en lugar de hacer linear probing.
- No es un modelo de lenguaje: no genera texto, no soporta instrucciones ni herramientas, y no debe evaluarse con benchmarks de NLP.
- Licencia Apache-2.0 permite uso comercial, pero conviene citar el artículo original de Kulkarni et al. (2026) según la model card.
- No se han publicado benchmarks en la información disponible, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/pratibha2-pretrained
- Modelo original: https://huggingface.co/MannasAI/pratibha-2
- Documentación de la clase en braindecode: https://braindecode.org/stable/generated/braindecode.models.Pratibha2.html
- Artículo: Kulkarni, A. et al., "MANAS-2: Constrained Reconstruction for EEG Foundation Models", arXiv:2609.13717 (https://arxiv.org/abs/2609.13717)
- Repositorio de braindecode: https://github.com/braindecode/braindecode
- Dataset TUH EEG: https://www.isip.piconepress.com/projects/tuh_eeg/
- Dataset I-CARE: no disponible en la información proporcionada
