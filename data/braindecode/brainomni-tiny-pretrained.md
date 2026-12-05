# braindecode/brainomni-tiny-pretrained

## Resumen

BrainOmni tiny pretrained es la versión más pequeña del modelo BrainOmni, un transformer de dominio específico para señales cerebrales (EEG y MEG) desarrollado originalmente por el grupo OpenTSLab y convertido al ecosistema braindecode por el equipo de braindecode. Resuelve el problema de la falta de modelos fundacionales abiertos y reutilizables para neuroimagen funcional no invasiva, permitiendo hacer fine-tuning o linear probing sobre representaciones preentrenadas en lugar de entrenar desde cero con datasets pequeños.

La arquitectura es un transformer con 12 bloques, dimensión de modelo de 256 y 8 cabezas de atención, con un tokenizador congelado propio del modelo. Cuenta con 15.417.832 parámetros totales y se distribuye en safetensors y pytorch_model.bin bajo licencia MIT. El modelo está pensado para señales muestreadas a 256 Hz y requiere información de posiciones de sensores (EEG) u orientaciones de bobina (MEG) en el momento de la carga.

Es relevante ahora porque el preentrenamiento se ha realizado sobre una colección amplia de datasets públicos de EEG y MEG (OpenNeuro, NEMAR, OMEGA, Cam-CAN, MEG-MASC, entre otros), lo que ofrece una base multimodal poco habitual en modelos de este tamaño, pensada para transferencia a tareas downstream como decodificación, clasificación clínica o investigación cognitiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (12 bloques, lm_dim 256, 8 cabezas de atención) con tokenizador congelado |
| Parámetros totales | 15.417.832 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en float32 y bfloat16 según la conversión) |
| Idiomas soportados | No disponible (modelo de señales, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors, pytorch_model.bin |

## Arquitectura y entrenamiento

BrainOmni tiny es un transformer de 12 bloques con dimensión latente de 256 y 8 cabezas de atención, acompañado de un tokenizador congelado que convierte las señales EEG/MEG en tokens. La conversión a braindecode renombra las claves del checkpoint original, elimina el predictor de máscaras usado solo en preentrenamiento y almacena la caché de RoPE como pares (cos, sin) con seno nulo, reproduciendo el comportamiento del código original. La cabeza de clasificación no está preentrenada: se inicializa de forma aleatoria con semilla fija, por lo que es necesario hacer fine-tuning o linear probing antes de usarla.

El preentrenamiento se realizó sobre una colección extensa de datasets públicos de EEG y MEG, incluyendo MEG-MASC, MEG-Narrative-Dataset, OMEGA, Cam-CAN, THINGS-MEG, SMN4Lang, HBN, RestCog, MusicEEG, entre otros. La model card no detalla el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO (no aplicables en este dominio). La innovación técnica principal es el uso de un tokenizador congelado específico para señales neuronales junto con atención con RoPE, lo que permite manejar secuencias de sensores heterogéneos.

## Capacidades

- Procesamiento de señales EEG y MEG muestreadas a 256 Hz con preprocesado específico del autor.
- Extracción de representaciones (embeddings) para tareas downstream mediante fine-tuning o linear probing.
- Clasificación de señales cerebrales (la cabeza de clasificación debe entrenarse).
- Manejo de configuraciones variables de sensores: requiere posiciones de electrodos (EEG) y orientaciones de bobina (MEG) vía `chs_info`.
- Soporte multimodal EEG/MEG dentro del mismo modelo.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No soporta generación de texto ni capacidades multilingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Decodificación de estados cognitivos: usar los embeddings del modelo como features para clasificar tareas cognitivas (por ejemplo, resting state frente a tarea) en datasets pequeños, aprovechando el preentrenamiento sobre Cam-CAN y RestCog.
- Detección de anomalías en EEG clínico: fine-tuning sobre registros de pacientes pediátricos con epilepsia (HFO) para identificar patrones de alta frecuencia, con la ventaja de partir de representaciones ya adaptadas a morfologías EEG diversas.
- Investigación en neurociencia del lenguaje: linear probing sobre las representaciones de MEG-MASC o SMN4Lang para estudiar la codificación de estímulos lingüísticos en el tiempo.
- Clasificación de respuestas afectivas: adaptación del modelo a datasets como MusicEEG para predecir valencia o arousal a partir de EEG durante escucha musical.
- Benchmarking de pipelines de preprocesado: comparar el rendimiento de distintas estrategias de filtrado y referencia usando el modelo como extractor fijo de features, dado que la conversión garantiza equivalencia numérica con el checkpoint original.
- Prototipado rápido en laboratorio: sustituir el entrenamiento desde cero en experimentos con pocos sujetos por fine-tuning del modelo tiny, que con 15,4 M de parámetros cabe en GPUs de consumo y reduce el coste computacional.
- Integración en braindecode: usar `BrainOmni.from_pretrained` dentro de pipelines existentes de MOABB/braindecode para evaluar transferencia entre datasets de EEG y MEG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (15,4 M de parámetros, aproximadamente 62 MB de pesos) y alrededor de 31 MB en bfloat16.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100 para inferencia del modelo tiny.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.), e incluso en CPU para lotes pequeños.
- Opciones de despliegue: braindecode (versión superior a 1.8.1) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de texto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrainOmni tiny pretrained | 15,4 M | No disponible | EEG, MEG | MIT | Hugging Face (braindecode) |
| BrainOmni (versiones mayores del autor) | No disponible | No disponible | EEG, MEG | MIT | Hugging Face (OpenTSLab) |
| Otros modelos fundacionales de EEG en braindecode | No disponible | No disponible | EEG | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cabeza de clasificación no está preentrenada: su uso directo produce salidas aleatorias; es obligatorio fine-tuning o linear probing.
- Requiere `chs_info` con posiciones de sensores (EEG) y orientaciones de bobina (MEG); la configuración por defecto de 19 canales EEG 10-20 en `config.json` es solo un valor por defecto y puede no corresponder al montaje real.
- Espera señales a 256 Hz con el preprocesado exacto del código del autor; desviaciones pueden degradar el rendimiento.
- Requiere braindecode superior a 1.8.1; versiones anteriores no cargarán el checkpoint correctamente.
- Riesgo de sobreajuste en datasets pequeños si se hace fine-tuning completo en lugar de linear probing.
- Sesgos potenciales derivados de la composición del corpus de preentrenamiento (predominio de datasets de investigación con participantes sanos y tareas específicas), no cuantificados en la información disponible.
- No es un modelo generativo de texto: no debe evaluarse con métricas de LLM ni usarse para tareas lingüísticas.
- Licencia MIT permite uso comercial, pero la procedencia de los datos de preentrenamiento debe verificarse para cumplir con las condiciones de cada dataset original.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/brainomni-tiny-pretrained
- Modelo original: https://huggingface.co/OpenTSLab/BrainOmni
- Documentación de braindecode: https://braindecode.org/stable/generated/braindecode.models.BrainOmni.html
- Paper: https://arxiv.org/abs/2505.18185
- NEMAR: https://nemar.org
- OpenNeuro: https://openneuro.org
- OMEGA: https://www.mcgill.ca/bic/resources/omega
- Cam-CAN: https://cam-can.mrc-cbu.cam.ac.uk/dataset/
- MEG-MASC: https://osf.io/ag3kj/
