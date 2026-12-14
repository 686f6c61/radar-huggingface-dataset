# ltuncay/BEST-RQ-2.3-tiny-2M-whitened

## Resumen

BEST-RQ-2.3 ViT-T es un codificador de audio auto-supervisado desarrollado por ltuncay dentro de la familia BEST-RQ-2. Se trata de un transformer tipo Vision Transformer Tiny (ViT-T) entrenado con el objetivo BEST-RQ (BERT-based Speech pre-Training with Random-projection Quantizer) para producir embeddings de audio tanto a nivel de trama como a nivel de clip, con una dimensionalidad de 192. El modelo procesa audio mono a 16 kHz y se distribuye como extractor de características para tareas posteriores de reconocimiento y clasificación de audio.

El modelo se ha entrenado durante 2.000.000 de pasos de optimizador sobre una mezcla esperada del 80% de YT-Temporal-1B y el 20% de AudioSet, aplicando un enmascaramiento del 80% de los parches y un codebook esférico de e-means de 8.192 entradas. La variante "whitened" aplica transformaciones de blanqueado separadas, ajustadas sobre datos de entrenamiento balanceados de AudioSet, lo que la diferencia de la extracción de características en bruto.

Es relevante porque ofrece un codificador de audio muy ligero (5,5 millones de parámetros) bajo licencia MIT, lo que facilita su uso como extractor de características en pipelines de investigación y producción con requisitos de cómputo mínimos. Su naturaleza auto-supervisada evita depender de transcripciones etiquetadas y permite reutilizar los embeddings en múltiples tareas downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ViT-T (Vision Transformer Tiny) con objetivo BEST-RQ |
| Parametros totales | 5.562.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio mono a 16 kHz por ventanas; longitud en muestras no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimensionalidad de embedding | 192 (trama y clip) |
| Frecuencia de muestreo | 16 kHz, mono |
| Pasos de entrenamiento | 2.000.000 |
| Codebook | e-means esférico de 8.192 entradas |
| Enmascaramiento | 80% de parches |

## Arquitectura y entrenamiento

El modelo es un codificador ViT-T, es decir, un transformer de parches de reducido tamano, adaptado al dominio del audio. Se entrena con el objetivo BEST-RQ, que combina enmascaramiento aleatorio de parches de entrada con un cuantizador de proyección aleatoria y un codebook de e-means esférico de 8.192 entradas. El enmascaramiento aplicado es del 80% de los parches, una tasa agresiva habitual en este tipo de preentrenamiento auto-supervisado.

Los datos de entrenamiento se muestrearon en expectativa con un 80% de YT-Temporal-1B y un 20% de AudioSet. El entrenamiento se extendió durante 2.000.000 de pasos de optimizador, con decaimiento coseno en el 10% final de los pasos. La variante "whitened" aplica transformaciones de blanqueado independientes para tramas y clips, ajustadas sobre datos de entrenamiento balanceados de AudioSet. Segun la model card, la extraccion por defecto `native_one_phase` aplica estos blanqueados, y debe usarse `pooler_output` para características de clip, ya que promediar tramas blanqueadas produce un resultado distinto.

## Capacidades

- Extraccion de embeddings de audio a nivel de trama (`last_hidden_state`) y a nivel de clip (`pooler_output`), ambos de 192 dimensiones.
- Procesamiento de audio mono a 16 kHz.
- Preentrenamiento auto-supervisado, lo que permite su uso como extractor de características sin necesidad de etiquetas.
- Aplicacion de blanqueado especifico para tramas y clips ajustado sobre AudioSet balanceado.
- Uso como base para tareas downstream de clasificacion, deteccion de eventos y reconocimiento de audio.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni vision.

## Casos de uso

- Clasificacion de eventos sonoros: usar los embeddings de clip (`pooler_output`) como entrada a un clasificador ligero para etiquetar escenas acusticas o eventos en datasets como AudioSet, aprovechando que el modelo ya fue preentrenado sobre esa distribucion.
- Deteccion de palabras clave: emplear los embeddings de trama para alimentar un modelo secuencial pequeno que detecte palabras clave en audio de 16 kHz, con coste de computo muy bajo gracias a los 5,5 millones de parametros.
- Segmentacion y diarizacion de hablantes: extraer embeddings de trama por ventanas y agruparlos para separar turnos de habla en grabaciones, usando el blanqueado para mejorar la separabilidad.
- Recuperacion de audio por similitud: indexar embeddings de clip de una biblioteca de sonidos y realizar busquedas por similitud vectorial para motores de busqueda de audio.
- Preprocesamiento en pipelines de ASR: usar los embeddings como representacion intermedia en un sistema de reconocimiento de voz que opere sobre caracteristicas auto-supervisadas en lugar de espectrogramas crudos.
- Investigacion en aprendizaje auto-supervisado: servir como punto de partida o linea base ligera para experimentos de preentrenamiento BEST-RQ, dado su bajo coste de entrenamiento e inferencia.
- Monitorizacion acustica en dispositivos: desplegar el codificador en hardware modesto para tareas de vigilancia sonora continua por su reducido tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa dado el tamano de 5,5 millones de parametros; en la practica, el consumo dominante sera el de las activaciones de audio de entrada.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; tambien puede ejecutarse en CPU para cargas moderadas.
- Cabe holgadamente en GPU consumer y en entornos sin GPU dedicada.
- Opciones de despliegue: transformers con `trust_remote_code=True`, dado que el modelo incluye codigo personalizado; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (orientados a modelos de texto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| BEST-RQ-2.3 ViT-T (este modelo) | 5,5 M | audio mono 16 kHz | MIT | Hugging Face |
| Otros modelos de la familia BEST-RQ-2 | no disponible | no disponible | no disponible | coleccion en Hugging Face |
| wav2vec 2.0 base | ~95 M | audio 16 kHz | MIT / Apache segun variante | Hugging Face |
| HuBERT base | ~95 M | audio 16 kHz | MIT | Hugging Face |

La comparativa con wav2vec 2.0 y HuBERT se ofrece como referencia de categoria (codificadores de audio auto-supervisados); no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que no es posible evaluar su calidad frente a alternativas.
- El modelo incluye codigo personalizado (`custom_code`); es necesario revisarlo antes de cargarlo y fijar los loaders al mismo commit para una inferencia reproducible.
- Requiere versiones compatibles de PyTorch y torchaudio segun el `requirements.txt` del repositorio.
- Solo procesa audio mono a 16 kHz; otras frecuencias o canales requeriran remuestreo y conversion previa.
- El blanqueado por defecto esta ajustado sobre AudioSet balanceado; su uso fuera de esa distribucion puede degradar la calidad de los embeddings.
- Promediar tramas blanqueadas no equivale a `pooler_output`; debe usarse la salida de pooler para caracteristicas de clip.
- Riesgo de sesgo heredado de los datos de entrenamiento (YT-Temporal-1B y AudioSet), con posibles desequilibrios de dominio, idioma y tipo de contenido.
- No es un modelo generativo ni de texto: no soporta tool calling, agentes ni razonamiento multi-paso.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento subyacentes para usos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/ltuncay/BEST-RQ-2.3-tiny-2M-whitened
- Repositorio de recetas y resultados: https://github.com/LudovicTuncay/audio-embeddings
- Coleccion BEST-RQ-2 family: https://huggingface.co/collections/ltuncay/best-rq-2-family-6aad761396dfe31da48ff91a
- Paper original BEST-RQ-2: https://arxiv.org/abs/2606.30700
