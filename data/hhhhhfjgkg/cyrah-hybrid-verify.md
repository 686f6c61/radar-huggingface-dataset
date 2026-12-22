# Hhhhhfjgkg/cyrah-hybrid-verify

## Resumen

cyrah-hybrid-verify es un modelo experimental any-to-any publicado por el usuario Hhhhhfjgkg que combina un transformer Qwen3 de tamano minimo con componentes hibridos no neuronales (un modelo de n-gramas Witten-Bell de orden 4, una memoria de coincidencias y un mezclador adaptativo) para generar texto, imagenes, video y audio desde un unico archivo `model.safetensors` en formato propietario `cyrah-1`. El transformer integrado tiene solo 2 capas, dimension 32, 2 cabezas de atencion, FFN de 176 y un vocabulario de 1024 fichas, con una longitud de contexto de 1024 tokens. El total de parametros declarado en los metadatos del Hub es de 51.584.138, aunque la mayor parte corresponde a los buffers hibridos y a los codecs de medios, no al transformer (74.976 parametros).

El modelo esta pensado como una prueba de concepto de arquitectura hibrida entrenada desde cero en JavaScript puro y en CPU, con 11.942.705 fichas entrenadas y una validacion held-out de 3,136 nats/ficha para el transformer, 2,972 para el n-grama y 2,732 para la mezcla hibrida. Su relevancia es mas conceptual que practica: demuestra que se pueden empaquetar en un solo safetensors un transformer, un n-grama, memoria de coincidencias, codecs VQ de imagen y audio, un clasificador de sentimiento y el tokenizador, y cargarlo con `transformers` mediante `trust_remote_code`. No esta pensado para produccion: el propio autor advierte de que las salidas son de baja calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: transformer Qwen3 (2 capas, d=32, 2 cabezas, FFN 176) + n-grama Witten-Bell orden 4 + memoria de coincidencias + mezclador adaptativo (decay 0.8) |
| Parametros totales | 51.584.138 (metadatos del Hub); transformer: 74.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato propietario `cyrah-1`, checksum crc32:5dc754b1, 143,65 MB) |

## Arquitectura y entrenamiento

El modelo combina un transformer Qwen3 diminuto (2 capas, dimension 32, 2 cabezas con 2 KV, FFN de 176, vocabulario de 1024 fichas y contexto de 1024) con dos memorias estadisticas: un n-grama Witten-Bell de orden 4 con 12.961.541 fichas vistas y una memoria de coincidencias de 3.957.509 fichas (k=4, k largo=12). En generacion, `generate()` mezcla las distribuciones del transformer, del n-grama y de la memoria con pesos adaptados al prompt y un freno de copia literal (`anti_copy`). El vocabulario se reparte en 512 fichas de texto (16 especiales, 256 bytes y BPE aprendido en el momento), 256 codigos de imagen y 256 codigos de audio.

El modelo incluye ademas codecs de medios propios: `ImageLapVQ` para imagen (atomos solapados de 16x16 sobre base DCT, 256 codigos, celdas 8x8, rejilla 16x16 con entrada de 128 px y render a cualquier tamano), `AudioMDCTVQ` para audio (8000 Hz, 64 muestras por codigo) y un clasificador de sentimiento por regresion logistica sobre rasgos hasheados. El entrenamiento se realizo desde cero en JavaScript puro y en CPU, con 11.942.705 fichas entrenadas y 6 checkpoints. En validacion held-out (41 ventanas de 128 fichas, 2026-12-22T09:58:13.024Z) se obtuvieron 3,136 nats/ficha con el transformer, 2,972 con el n-grama y 2,732 con la mezcla hibrida; sobre datos sinteticos aparte el transformer alcanzo 2,533. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva con mezcla hibrida (transformer + n-grama + memoria) y freno de copia configurable.
- Generacion de imagen a cualquier resolucion mediante `generate_image(prompt, size=512)`, devolviendo un `PIL.Image`.
- Generacion de video como lista de imagenes (`generate_video(prompt, frames=4, size=256)`).
- Generacion de audio a 8000 Hz (`generate_audio(prompt, seconds=2)`), devolviendo un array NumPy float32.
- Edicion de imagen con mascara (`edit_image(img, mask="centro", prompt=...)`), conservando la resolucion de entrada.
- Descripcion de imagen (`describe_image`) y clasificacion de imagen con etiquetas candidatas (`classify_image`).
- Transcripcion aproximada de audio (`transcribe_audio`), sin marcas de tiempo.
- Clasificacion de sentimiento mediante regresion logistica sobre rasgos hasheados.
- Soporte de beam search y lotes con relleno a la izquierda en `generate()`.
- Multilingue limitado a espanol e ingles.
- No dispone de tool calling, function calling, modo thinking ni razonamiento multi-paso explicitos.

## Casos de uso

- Prototipado de arquitecturas hibridas: sirve como banco de pruebas para investigar la mezcla de un transformer pequeno con n-gramas y memoria de coincidencias, midiendo la ganancia en nats/ficha respecto al transformer puro (3,136 frente a 2,732).
- Empaquetado de modelos en un unico archivo: util para validar el formato `cyrah-1` y el flujo de carga con `trust_remote_code` en `transformers`, incluyendo el fallback a `Qwen3ForCausalLM` sin codigo remoto.
- Generacion de imagenes de baja resolucion para demos educativas: el codec `ImageLapVQ` permite renderizar a cualquier tamano sin pixelado aparente, aunque sin detalle real, lo que sirve para ilustrar codecs VQ sobre DCT.
- Experimentos de audio sintetico: `generate_audio` y `transcribe_audio` a 8000 Hz permiten probar pipelines de audio de extremo a extremo con un modelo de menos de 150 MB.
- Clasificacion rapida de imagenes y sentimiento en entornos sin GPU: al ejecutarse en CPU con NumPy, puede integrarse en scripts ligeros de etiquetado o analisis de sentimiento basico.
- Investigacion sobre frenos de copia: la configuracion `anti_copy` y los pesos adaptativos al prompt permiten estudiar como mitigar la copia literal en modelos generativos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son las perdidas de validacion en nats/ficha:

| Metrica | Valor |
|---|---|
| Perdida transformer (held-out, 41 ventanas de 128 fichas) | 3,136 nats/ficha |
| Perdida n-grama (held-out) | 2,972 nats/ficha |
| Perdida mezcla hibrida (held-out) | 2,732 nats/ficha |
| Perdida transformer en sintetico (aparte) | 2,533 nats/ficha |
| Fichas entrenadas | 11.942.705 |
| Checkpoints | 6 |

## Requisitos de hardware

- VRAM estimada: el archivo completo ocupa 143,65 MB, por lo que cabe holgadamente en cualquier GPU consumer; la mezcla hibrida y los codecs de medios se ejecutan en CPU con NumPy aunque el transformer este en GPU.
- GPU recomendadas: no se requieren GPU; cualquier CPU moderna es suficiente. En GPU, cualquier tarjeta con al menos 1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100) puede alojar el transformer.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; carga alternativa como `Qwen3ForCausalLM` sin codigo remoto si se aporta un `config.json` de Qwen3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las rutas en CUDA no se probaron segun el autor.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada, ya que se trata de un experimento hibrido propietario de un solo autor. Como referencia de la parte transformer, el componente Qwen3 de 2 capas y 74.976 parametros es ordenes de magnitud menor que cualquier Qwen3 publico (Qwen3-0.6B, Qwen3-1.7B, etc.), por lo que la comparativa de rendimiento no seria significativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyrah-hybrid-verify | 51.584.138 (transformer 74.976) | 1024 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | ~600 M | 32.768 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | ~1.700 M | 32.768 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo muy pequeno entrenado en CPU: el texto, las imagenes, el audio y el video generados son de baja calidad, segun el propio autor.
- El decoder de imagen renderiza a cualquier resolucion sin pixelado, pero no puede inventar detalle que los codigos no llevan.
- El "estado afectivo" es una variable simulada (valencia/activacion) que ajusta el muestreo; el modelo no tiene sentimientos ni conciencia.
- La mezcla hibrida y los codecs de medios se calculan en NumPy (CPU) aunque el transformer este en GPU, y no son diferenciables; para entrenar solo se usa la parte transformer.
- Las rutas en GPU (CUDA) no se probaron.
- La transcripcion de audio es aproximada y sin marcas de tiempo.
- La generacion de musica, bocetos y mallas 3D solo esta disponible en el programa en JavaScript, no en la version de `transformers`.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para produccion por su calidad y por depender de `trust_remote_code`.
- Riesgo alto de alucinacion y de copia literal en textos largos, mitigado parcialmente por el freno `anti_copy`.
- Contexto muy limitado (1024 tokens) y solo espanol e ingles.
- Sin datos de sesgos publicados; al estar entrenado con un dataset no descrito, no se puede evaluar su comportamiento en dominios sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Hhhhhfjgkg/cyrah-hybrid-verify
