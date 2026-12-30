# darrentan236/hubert-base-finetuned-gtzan

## Resumen

hubert-base-finetuned-gtzan es un modelo de clasificacion de audio obtenido al ajustar (fine-tuning) el modelo preentrenado facebook/hubert-base-ls960 sobre el conjunto de datos GTZAN, que contiene fragmentos musicales etiquetados por genero. Lo publica el usuario darrentan236 en Hugging Face mediante la libreria transformers, con un repositorio de 0,4 GB y pesos en formato safetensors.

El modelo resuelve la tarea de clasificar audio en generos musicales, partiendo de las representaciones acusticas aprendidas por HuBERT (Hidden-unit BERT), un transformer preentrenado de forma auto-supervisada sobre audio hablado. Con 94.571.146 parametros, es un modelo de tamano base, orientado a inferencia en GPU de consumo y a experimentacion academica.

Su relevancia es limitada pero util como referencia: se trata de un fine-tuning reciente (creado el 30 de diciembre de 2026) con una exactitud declarada de 0,62 sobre GTZAN, entrenado durante 12 epocas con un batch efectivo de 32. No incluye model card detallada ni documentacion de uso previsto, por lo que debe tratarse como un punto de partida reproducible mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer HuBERT (audio, tipo BERT sobre unidades ocultas) |
| Parametros totales | 94.571.146 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors en fp32/fp16 segun el repositorio; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de audio; no hay lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | audio-classification |
| Modelo base | facebook/hubert-base-ls960 |
| Dataset de ajuste | marsyas/gtzan |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura HuBERT de facebook/hubert-base-ls960: un transformer de 12 capas y anchura 768 (aproximadamente 95 millones de parametros) que procesa representaciones de audio y aprende representaciones mediante prediccion de unidades acusticas enmascaradas. Sobre esa base se anade una cabeza de clasificacion para las clases de GTZAN.

El ajuste se realizo con los siguientes hiperparametros declarados en la model card: learning rate 3e-05, train_batch_size 16, eval_batch_size 8, gradient_accumulation_steps 2 (batch total efectivo de 32), semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 12 epocas. El entrenamiento se ejecuto con Transformers 4.57.1, PyTorch 2.16.0+cu132, Datasets 3.2.0 y Tokenizers 0.22.2. La evolucion registrada muestra convergencia estable: la exactitud pasa de 0,21 en la epoca 1 a 0,62 en la epoca 9, con un maximo de 0,62 y un valor final de 0,585 en la epoca 12. No se documenta el numero de tokens ni la composicion exacta del dataset, ni procesos de RLHF o DPO (no aplicables a un modelo de clasificacion).

## Capacidades

- Clasificacion de audio en generos musicales (tarea principal para la que fue ajustado).
- Extraccion de representaciones acusticas mediante el encoder HuBERT subyacente, reutilizable para otras tareas de audio.
- Procesamiento de audio segun el pipeline audio-classification de transformers.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni de vision, audio o thinking mode especificos mas alla de la clasificacion de audio.

## Casos de uso

- Clasificacion automatica de generos musicales en catalogos: integrar el pipeline audio-classification para etiquetar fragmentos de audio en categorias como rock, jazz o clasica, aprovechando la exactitud de 0,62 como linea base.
- Organizacion de bibliotecas musicales: etiquetado masivo de archivos de audio para playlist automaticas o recomendadores basados en genero.
- Investigacion en clasificacion de audio: punto de partida reproducible (semilla 42, hiperparametros publicados) para comparar tecnicas de fine-tuning sobre HuBERT.
- Deteccion de segmentos musicales en flujos de radio o podcast: clasificar clips de audio con genero predominante para segmentacion de contenido.
- Pruebas de concepto en entornos de bajos recursos: su tamano de 94,5 millones de parametros permite ejecutarlo en GPU de consumo y en CPU para prototipos.
- Generacion de metadatos en plataformas de streaming: enriquecer catalogo con etiquetas de genero para busqueda y filtrado.
- Evaluacion de tecnicas de aumento de datos: servir como referencia para medir mejoras de exactitud respecto al 0,62 publicado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (accuracy 0,62, loss de validacion 1,3645):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Audio Classification | GTZAN (marsyas/gtzan) | Accuracy | 0,62 | No |

Evolucion del entrenamiento (extracto):

| Epoca | Step | Validation Loss | Accuracy |
|---|---|---|---|
| 1,0 | 25 | 2,1864 | 0,21 |
| 5,0 | 125 | 1,5972 | 0,495 |
| 9,0 | 225 | 1,3645 | 0,62 |
| 12,0 | 300 | 1,3335 | 0,585 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4 a 1 GB para pesos en fp16/fp32 segun el pipeline; el repositorio ocupa 0,4 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 quedan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en RTX 3050, RTX 4060, RTX 4090 y similares; tambien en CPU para prototipos.
- Opciones de despliegue: pipeline audio-classification de transformers, transformadores en ONNX o TorchScript; no se documenta soporte de vLLM, llama.cpp u Ollama (son orientados a LLM).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GTZAN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darrentan236/hubert-base-finetuned-gtzan | 94,57 M | no disponible | Accuracy 0,62 (no verificada) | Apache 2.0 | Hugging Face |
| facebook/hubert-base-ls960 (base) | ~94,5 M | no disponible | Modelo preentrenado, sin cabeza de clasificacion | MIT (modelo base) | Hugging Face |
| Otros fine-tunings de HuBERT sobre GTZAN | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos de clasificacion de generos musicales en la informacion proporcionada, mas alla del modelo base hubert-base-ls960.

## Limitaciones y advertencias

- Exactitud moderada: 0,62 declara sobre GTZAN, un resultado bajo respecto a valores tipicos en la tarea; no verificado por evaluacion independiente.
- La model card fue generada automaticamente por el Trainer y contiene secciones sin completar ("More information needed"), por lo que falta informacion sobre usos previstos y limitaciones.
- Riesgo de sesgo: el dataset GTZAN esta dividido en generos musicales y los resultados pueden no generalizar a otros estilos o a audio no musical.
- Limitaciones de idioma o contexto: no documentadas; no hay lista de idiomas disponibles en los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las condiciones de atribucion; el modelo base hubert-base-ls960 tiene su propia licencia (MIT) y debe verificarse por separado.
- Para produccion: al no existir documentacion de usos previstos ni resultados verificados, conviene validar el modelo sobre el dominio objetivo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/darrentan236/hubert-base-finetuned-gtzan
- Modelo base: https://huggingface.co/facebook/hubert-base-ls960
- Dataset: https://huggingface.co/datasets/marsyas/gtzan
