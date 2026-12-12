# guangzhaocs/Brieno

## Resumen

Brieno es un modelo fundacional auto-supervisado para señal cruda de secuenciación de nanoporos, desarrollado por Guangzhao Cheng y Esa Pitkänen (publicado en bioRxiv en 2026). A diferencia de los modelos de lenguaje, su entrada no es texto sino la corriente iónica registrada por el poro, que el modelo convierte en tokens discretos mediante cuantización vectorial residual (RVQ) y procesa con un transformer entrenado con predicción de tokens enmascarados.

El repositorio publica únicamente los componentes compartidos, no modelos de tarea ejecutables de extremo a extremo: un tokenizador RVQ de 31 MB y un transformer de tokens de 246 MB (8 capas, 12 cabezas, d_model 768, ventana máxima de 2.048 frames). Los modelos de tarea (basecalling, demultiplexado de códigos de barras, identificación de especie y llamada de metilación) están anunciados pero aún no publicados.

Su relevancia radica en el enfoque: aplicar el paradigma de los modelos fundacionales al dominio de la señal de nanoporos con preentrenamiento sin etiquetas sobre 118 millones de lecturas de genomas humanos, vegetales, fúngicos y bacterianos, lo que permite reutilizar representaciones en múltiples tareas downstream en lugar de entrenar un modelo específico por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador RVQ (encoder-decoder convolucional) + transformer de tokens (8 capas, 12 cabezas, d_model 768) |
| Parametros totales | no disponible (desglose por componente: tokenizador 31 MB, transformer 246 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 frames de tokens (entrada de 16.384 muestras de señal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo sobre señal de nanoporos, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, checkpoints con arquitectura embebida) |

## Arquitectura y entrenamiento

Brieno se compone de dos piezas. El tokenizador RVQ transforma 16.384 muestras de corriente iónica en 2.048 frames discretos mediante 4 codebooks de 1.024 entradas cada uno, cuantizando en un espacio de 64 dimensiones; se entrena minimizando `L1(reconstrucción, señal) + vq_loss` con codebooks actualizados por media móvil exponencial (EMA), de modo que el optimizador solo ve encoder y decoder. El transformer de tokens, con 8 capas, 12 cabezas y d_model 768, se preentrena con predicción de tokens enmascarados sobre la salida del tokenizador.

La innovación clave está en el enmascaramiento por spans: se ocultan tramos de posiciones simultáneamente en todas las capas del cuantizador, porque los frames de señal vecinos están altamente correlacionados y enmascarar posiciones aisladas permitiría interpolarlas trivialmente sin aprendizaje real. Todo el preentrenamiento es auto-supervisado, sin etiquetas, sobre señal cruda R9.4.1 de ADN procedente de 118 millones de lecturas de genomas humanos, vegetales, fúngicos y bacterianos. La señal debe normalizarse con mediana/MAD sobre la lectura completa, igual que en entrenamiento.

## Capacidades

- Tokenización de señal cruda de nanoporos: convierte corriente iónica normalizada en tokens discretos (4 capas de cuantización × 2.048 frames).
- Extracción de representaciones: el transformer preentrenado sirve como punto de partida para cabezas específicas de tarea.
- Predicción de tokens enmascarados sobre contexto de señal.
- Base para tareas downstream anunciadas: basecalling, demultiplexado de códigos de barras, identificación de especie y llamada de metilación de ADN (modelos de tarea aún no publicados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- Restricción de poro: los modelos no son transferibles entre poros; esta versión es específica de R9.4.1.

## Casos de uso

- Tokenización de corpus de señal: convertir grandes volúmenes de lecturas crudas (.npy) en tokens mediante `brieno train encode`, como paso previo a cualquier pipeline de análisis o entrenamiento propio.
- Extracción de embeddings para experimentos de investigación: usar el transformer preentrenado como extractor de representaciones congeladas y entrenar clasificadores ligeros encima.
- Preentrenamiento adaptado a dominio: partir de los pesos preentrenados y hacer fine-tuning sobre datos propios de un organismo o protocolo concreto, aprovechando que el preentrenamiento no requirió etiquetas.
- Desarrollo de cabezas de tarea propias: mientras los modelos oficiales de basecalling o metilación no se publican, el repositorio permite construir cabezas sobre el transformer compartido.
- Investigación en representaciones discretas de señal biológica: estudiar la calidad de la cuantización RVQ y el efecto del enmascaramiento por spans en la señal de nanoporos.
- Reproducción del paper: los pesos publicados son los que respaldan la publicación, lo que permite replicar los experimentos de representación descritos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de basecalling (identidad de bases, Q-score), demultiplexado ni metilación para los componentes publicados, y los modelos de tarea que permitirían dichas evaluaciones aún no están disponibles.

## Requisitos de hardware

- VRAM estimada: el transformer de 246 MB y el tokenizador de 31 MB caben holgadamente en cualquier GPU consumer; en FP32 el transformer ocupa del orden de 1 GB con overhead de activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia y extracción de representaciones; para entrenamiento de cabezas sobre lotes grandes se recomienda RTX 3090/4090, A100 o H100.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas (incluidas RTX 3060 en adelante).
- Opciones de despliegue: el paquete propio `brieno` (instalación vía `pip install git+https://github.com/guangzhaocs/Brieno.git`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brieno | Fundacional de señal de nanoporos (RVQ + transformer) | no disponible | 2.048 frames | Apache 2.0 | Componentes compartidos publicados; modelos de tarea pendientes |
| Modelos de basecalling específicos (p. ej. Bonito, Guppy/Dorado) | Redes neuronales supervisadas para basecalling | no disponible | no disponible | Propietaria o de código abierto según herramienta | Disponibles como herramientas de producción |
| Modelos fundacionales de texto (familia Llama, Mistral) | Transformer decoder para lenguaje | 7B-70B+ | 8K-128K tokens | Licencias variables | Disponibles |

La comparación directa con herramientas de basecalling no es equivalente: Brieno no realiza basecalling de extremo a extremo en su estado actual, sino que publica representaciones reutilizables. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene modelos de tarea ejecutables: no sirve para basecalling, demultiplexado, identificación de especie ni metilación de extremo a extremo.
- Específico del poro R9.4.1: los pesos no son transferibles a otros poros (R10.x, etc.).
- Requiere normalización mediana/MAD sobre la lectura completa; una normalización distinta degrada la tokenización.
- Ventana limitada a 2.048 frames (16.384 muestras): lecturas más largas deben trocearse.
- Modelo joven y de nicho: 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin validación comunitaria.
- La versión de los pesos y la del paquete `brieno` son independientes; cada componente registra la versión mínima del paquete que puede cargarlo.
- Sin datos publicados de sesgos, alucinación (no aplica en el sentido de LLM) ni robustez frente a ruido de señal.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de modelos de tarea limita su aplicabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/guangzhaocs/Brieno
- Repositorio de código: https://github.com/guangzhaocs/Brieno
- Guía de entrenamiento: https://github.com/guangzhaocs/Brieno/blob/main/docs/training.md
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.11.05.764536v1
- DOI del paper: https://doi.org/10.64898/2026.11.05.764536
