# Hhhhhfjgkg/cyrah-hybrid-tiny1

## Resumen

Cyrah-hybrid-tiny1 es un modelo experimental any-to-any desarrollado por el usuario Hhhhhfjgkg, entrenado desde cero en JavaScript puro y distribuido en un unico archivo `model.safetensors` en formato propietario `cyrah-1`. Combina un transformer de arquitectura Qwen3 (una sola capa, dimension 32, 74.176 parametros, contexto de 1024 tokens) con un modelo de n-gramas Witten-Bell de orden 4, una memoria de coincidencias y un mezclador adaptativo que fusiona los logits de ambos componentes en tiempo de inferencia.

El modelo integra ademas multiples codecs y cabezales multimodales en el mismo archivo: un VQ-VAE de imagen con 256 codigos que renderiza a cualquier resolucion, un codec de audio AudioCodec2 a 8 kHz, codigos para MIDI musical, trazos de boceto y mallas 3D, y un clasificador de sentimiento por regresion logistica. El pipeline declarado es `any-to-any` y soporta generacion de texto, imagen, video, audio, musica, bocetos, mallas 3D, TTS y ASR.

Su relevancia es principalmente academica y experimental: demuestra un enfoque hibrido (transformer + n-grama + memoria) en un modelo de apenas 40,7 millones de parametros totales, entrenado en CPU con 9,14 millones de fichas. No esta pensado para produccion: el propio autor advierte que la calidad de todas las modalidades es baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: transformer Qwen3 (1 capa, d=32, 2 cabezas, FFN 176) + n-grama Witten-Bell orden 4 + memoria de coincidencias + mezclador adaptativo |
| Parametros totales | 40.674.640 (74.176 en el transformer; el resto en n-grama, memoria y codecs) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato propietario `cyrah-1`, checksum crc32:7054279c), 132,84 MB |

## Arquitectura y entrenamiento

El modelo es un hibrido no diferenciable en su parte de mezcla: el transformer Qwen3 de una sola capa produce logits que se combinan en NumPy (CPU) con los de un n-grama Witten-Bell de orden 4 (9.163.855 fichas vistas) y una memoria de coincidencias (3.818.849 fichas, k=4 y k largo=12) mediante un mezclador adaptativo con decay 0,8. El vocabulario total es de 1658 fichas: 512 de texto (16 especiales, 256 bytes y BPE aprendido en el momento), 256 codigos de imagen, 256 de audio, 242 de musica MIDI, 252 de boceto, 132 de malla 3D y 8 delimitadores v11. El archivo contiene 118 buffers hibridos.

Se entreno sobre 9.140.352 fichas y 6 checkpoints, con documentos de texto (1848), web (239), imagen (1431), video (359), audio (8881), sintetico (658), musica (1298), boceto (1094), malla (68), habla (638), caption (680) y chat (208). La validacion held-out (54 ventanas de 128 fichas) reporta 3,420 nats/ficha para el hibrido frente a 3,744 del transformer y 3,691 del n-grama. El VQ de imagen usa parches 8x8, rejilla 16x16 y decoder continuo independiente de la resolucion; el codec de audio es AudioCodec2 (tono + envolvente cepstral + RVQ de 3 etapas, fase PGHI + Griffin-Lim) a 8000 Hz y 125 fichas/s. El sentimiento es una regresion logistica sobre rasgos hasheados.

## Capacidades

- Generacion de texto autoregresiva en espanol e ingles con contexto de 1024 tokens.
- Generacion de imagen a cualquier resolucion (`generate_image`), edicion con mascara (`edit_image`) y clasificacion (`classify_image`).
- Generacion de video como lista de frames (`generate_video`).
- Generacion de audio (`generate_audio`), musica MIDI + WAV (`generate_music`), TTS a 8 kHz (`tts`) y ASR (`asr`).
- Generacion de bocetos en PNG + SVG (`generate_sketch`) y mallas 3D en OBJ o GLB (`generate_mesh`).
- Descripcion de imagenes (`describe_image`).
- Clasificador de sentimiento integrado (regresion logistica) que ajusta el muestreo via valencia/activacion simuladas.
- Modo hibrido con pesos adaptativos o logits puros del transformer (`model.config.hybrid = False`).
- Carga alternativa como `Qwen3ForCausalLM` sin `trust_remote_code` (solo el transformer).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Investigacion sobre modelos hibridos transformer + n-grama: permite reproducir y estudiar la mezcla adaptativa de logits sin diferenciabilidad, util para experimentos academicos sobre memoria externa y n-gramas en modelos pequenos.
- Prototipado docente de modelos any-to-any: un unico archivo de 132 MB con text, image, audio, music, sketch, mesh, speech y caption sirve para ensenar las interfaces de un modelo multimodal completo en un entorno de aula.
- Generacion de bocetos SVG y mallas OBJ/GLB para pruebas de pipeline: util para validar flujos de exportacion grafica o 3D con un modelo ligero que corre en CPU.
- Pruebas de integracion de TTS/ASR a 8 kHz en entornos embebidos: el codec AudioCodec2 y el ASR permiten montar demos de voz de baja fidelidad sin GPU.
- Validacion de carga con `transformers` y `trust_remote_code`: sirve como caso de prueba de carga de modelos con codigo personalizado y formatos propietarios de pesos.
- Experimentos de generacion musical MIDI: `generate_music` devuelve bytes MIDI y WAV, adecuado para tests de sintesis simbolica en pipelines de audio.
- Clasificacion y descripcion de imagenes en demos de bajo coste: con 256 codigos de imagen y 8x8 parches, permite probar interfaces de captioning y clasificacion sin infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente perdidas de validacion en nats/ficha:

| Modalidad | Hibrido | Transformer | N-grama |
|---|---|---|---|
| Global | 3,420 | 3,744 | 3,691 |
| Texto | 2,762 | 3,685 | 2,734 |
| Imagen | 2,311 | 2,889 | 2,388 |
| Video | 3,623 | 3,720 | 4,079 |
| Audio | 3,490 | 3,483 | 3,956 |
| Musica | 0,800 | 1,523 | 1,181 |
| Boceto | 4,534 | 4,736 | 4,726 |
| Malla | 5,183 | 5,213 | 5,831 |
| Habla | 5,005 | 5,113 | 5,298 |
| Caption | 2,923 | 3,113 | 3,015 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo pesa 132,84 MB y el transformer tiene 74.176 parametros, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren; el autor indica que el modelo se entreno y ejecuta en CPU. Cualquier RTX o incluso CPU moderna es suficiente.
- Cabe en consumer GPU: si, en practicamente cualquier GPU (incluso integradas) y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; la mezcla hibrida se ejecuta en NumPy (CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyrah-hybrid-tiny1 | 40,67 M totales (74.176 transformer) | 1024 | Texto, imagen, video, audio, musica, boceto, malla, habla, caption | Apache 2.0 | Hugging Face |
| Qwen3 (familia) | Desde 0,6 B | Hasta 32.768 tokens (segun variante) | Texto | Apache 2.0 (variantes abiertas) | Hugging Face |
| SmolLM2-135M | 135 M | 2048 | Texto | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 | Texto | Apache 2.0 | Hugging Face |

La comparativa es aproximada: los modelos de la tabla son solo texto y de mayor escala, mientras que Cyrah-hybrid-tiny1 prioriza cobertura multimodal en un archivo minimo a costa de calidad. No hay datos de benchmarks comparables publicados para Cyrah-hybrid-tiny1.

## Limitaciones y advertencias

- Modelo muy pequeno entrenado en CPU: el texto, las imagenes, el audio, el video, la musica, los bocetos, las formas 3D y el habla generados son de baja calidad.
- La transcripcion (ASR) y la descripcion de imagenes no son confiables.
- El decoder de imagen renderiza a cualquier resolucion sin pixelado, pero no puede inventar detalle que los codigos no llevan.
- El "estado afectivo" (valencia/activacion) es una variable simulada que ajusta el muestreo; el modelo no tiene sentimientos ni conciencia.
- La mezcla hibrida se calcula en NumPy (CPU) en cada posicion y no es diferenciable; para entrenar solo se usa la parte transformer.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo no esta pensado para produccion.
- Contexto limitado a 1024 tokens y vocabulario de texto de solo 512 fichas, lo que restringe la cobertura linguistica real.
- Requiere `trust_remote_code=True` para cargar la configuracion completa; sin ese flag solo carga el transformer como Qwen3ForCausalLM.
- Riesgo de alucinacion alto por la escala reducida y la naturaleza de la mezcla con n-gramas y memoria de coincidencias.

## Enlaces

- Hugging Face: https://huggingface.co/Hhhhhfjgkg/cyrah-hybrid-tiny1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
