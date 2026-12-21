# Lucasgitguy-co/LvW-Flash4-DiT

## Resumen

LvW-Flash4-DiT (también referido en la model card como LvW-Music-f4) es un modelo de generación de música por difusión que actúa como derivado afinado de ACE Music v1 Flash. Lo desarrolla el usuario Lucasgitguy-co y consiste en un transformer de difusión (DiT) destilado para renderizar ventanas de audio de 30,72 segundos en tan solo cuatro pasadas de Euler, frente a las diecisiete pasadas del profesor AB3. El ajuste se realizó mediante un LoRA de rango 32 entrenado en un MacBook Air M4, lo que demuestra que es posible especializar un modelo de generación musical de gran tamaño con recursos de consumo.

El modelo se distribuye como reemplazo directo de la carpeta `dit` del modelo base ACE Music v1 Flash, con el adaptador ya fusionado en bfloat16, e incluye además el LoRA por separado, pesos opcionales de refinado en MLX y adaptadores experimentales de continuación. La propuesta de valor es clara: reducir el coste computacional de la inferencia de música por difusión manteniendo una distancia espectral cercana a la del profesor de 17 pasadas, lo que facilita la generación musical en hardware modesto.

El repositorio ocupa 6,3 GB y utiliza la librería `ace-music` con pipeline `text-to-audio`. Se publica bajo la licencia comunitaria de ACE Music v1 Flash, con términos de atribución y uso comercial definidos por el titular original, no por el autor del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con destilacion few-step |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30,72 segundos por render |
| Tipos de cuantizacion | bfloat16 (DiT fusionado), float32 (LoRA), MLX (refinado) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | ace-music-v1-flash-community-license |
| Formato de pesos | safetensors (adapter.safetensors, refine.safetensors), carpeta dit/ con pesos fusionados |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión (DiT) especializado en generación musical text-to-audio, derivado de ACE Music v1 Flash mediante un LoRA de rango 32 en precisión float32. La innovación principal es la destilación few-step: el modelo renderiza una ventana de 30,72 segundos en cuatro pasadas de Euler, mientras que el profesor de referencia (AB3 con 16 intervalos) requiere diecisiete pasadas. El adaptador se entrenó en un MacBook Air M4 y se fusionó en bfloat16 para su uso como reemplazo directo de la carpeta `dit` del modelo base.

Además del LoRA principal, el repositorio incluye un componente opcional de refinado (`refine.safetensors`) entrenado mediante regresión ridge por canal latente: 640 coeficientes ajustados sobre 10.240 frames nuevos extraídos de 16 ventanas de ocho canciones de entrenamiento, usando las cuatro velocidades predichas por el modelo para estimar el residuo frente al profesor. También se publican dos adaptadores experimentales de continuación (Mac y Kaggle) que no alcanzaron el objetivo de reducir un 5 % la distancia media de unión, por lo que se recomienda mantener el f4 original para uso regular. El decodificador de audio y el modelo de lenguaje del base no se modifican y deben tomarse del repositorio original.

## Capacidades

- Generación de música y canciones a partir de texto (text-to-audio) con ventanas de 30,72 segundos.
- Renderizado few-step en cuatro pasadas de Euler, con opción de ocho pasadas para mayor calidad final.
- Refinado opcional mediante pesos MLX que reducen el error latente y la distancia espectral frente al profesor.
- Adaptadores experimentales de continuación para encadenar ventanas de audio.
- Soporte de covers instrumentales mediante un descarga separada de ACE-Step 1.5 (los adaptadores f4 solo aplican a Flash).
- Reproducción determinista de tokens musicales y semilla con el DiT original de Flash.
- No dispone de capacidades de texto, visión, tool calling ni agentes: es un modelo exclusivamente de audio.

## Casos de uso

- Generación musical rápida en portátil: el modelo renderiza ventanas de 30,72 segundos en cuatro pasadas, lo que permite producir clips musicales en un MacBook Air M4 sin GPU dedicada, algo inviable con el profesor de 17 pasadas.
- Prototipado de canciones en estudios pequeños: con tiempos de render en caliente de 53,5 segundos para canciones de 52 segundos, es adecuado para iterar rápidamente sobre ideas musicales antes de una renderización final de ocho pasadas.
- Creación de bandas sonoras para vídeo corto: la ventana de 30,72 segundos encaja con clips de redes sociales y anuncios, y el refinado opcional mejora la fidelidad espectral sin coste adicional apreciable.
- Investigación en destilación de modelos de difusión: el repositorio publica logs de entrenamiento, puntuaciones emparejadas y resultados por ventana, lo que lo convierte en un caso de estudio reproducible de destilación few-step con LoRA.
- Covers instrumentales: mediante la integración con ACE-Step 1.5 se pueden generar versiones a partir de grabaciones instrumentales locales, útil para músicos que quieran explorar arreglos alternativos.
- Evaluación comparativa de calidad de audio: los ficheros `gate.json`, `bench.json` y `refine.json` permiten reproducir las métricas de distancia espectral y error latente frente al profesor, sirviendo como banco de pruebas para técnicas de destilación.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo frente al profesor AB3 (17 pasadas) sobre 24 ventanas reservadas de 8 canciones no vistas en entrenamiento, con los mismos tokens, letras y ruido.

| Metrica | f4 | Refinado | Profesor AB3 |
|---|---|---|---|
| Error latente (24 ventanas) | 0,1343 | 0,1302 | referencia |
| Distancia espectral (24 ventanas) | 3,126 dB | 3,065 dB | referencia |
| Error latente (16 continuaciones) | 0,1408 | 0,1365 | referencia |
| Distancia espectral (16 continuaciones) | 3,317 dB | 3,247 dB | referencia |

El refinado redujo el error latente en 19 de 24 ventanas y la distancia espectral en 21 de 24. Ocho pasadas AB3 redujeron la distancia espectral media un 10,2 % en 16 canciones frente a cuatro pasadas. Los adaptadores experimentales de continuación lograron una distancia media de unión de 2,807 dB (Kaggle) y 2,820 dB (Mac) frente a 2,823 dB del f4 original en 32 renders principales, sin alcanzar el objetivo de mejora del 5 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de audio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 6,3 GB y el DiT fusionado está en bfloat16, por lo que se estima un consumo en torno a 6-8 GB en inferencia.
- GPU recomendadas: no se especifican; el entrenamiento y la evaluación se realizaron en un MacBook Air M4 de 16 GB mediante MLX, y también se usó una Kaggle T4 para los adaptadores experimentales.
- Cabe en GPU de consumo: sí, según la evidencia del MacBook Air M4 (16 GB) y la T4 de Kaggle; no hay datos para RTX 4090 u otras.
- Opciones de despliegue: librería `ace-music` con backend MLX en macOS; el repositorio incluye CLI para Mac. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio de difusión).
- Latencia y throughput: mediana de render en caliente de 53,5 segundos para cinco canciones de 52 segundos tras la optimización del export de vista previa (frente a 66,4 segundos antes); una prueba de tres minutos requirió buffer adicional.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| LvW-Flash4-DiT | DiT destilado (LoRA sobre ACE Music v1 Flash) | 4 (u 8 para final) | ace-music-v1-flash-community-license | Hugging Face, 6,3 GB |
| ACE Music v1 Flash | DiT base text-to-audio | no disponible | ace-music-v1-flash-community-license | Hugging Face |
| AB3 (profesor de referencia) | DiT de 17 pasadas | 17 | no disponible | referencia interna del autor |
| ACE-Step 1.5 | Modelo de covers instrumentales | no disponible | no disponible | descarga separada |

El modelo se posiciona como una alternativa de bajo coste computacional frente al propio ACE Music v1 Flash y su profesor AB3, manteniendo la misma licencia comunitaria. No se dispone de comparativas con otros modelos de generación musical como MusicGen o Stable Audio en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo derivado: el uso, la atribución y los términos comerciales están sujetos a la ACE Music v1 Flash Community License, no a una licencia permisiva propia.
- No está afiliado ni respaldado por ACE Music ni por TimeDomain, Inc.
- Los adaptadores experimentales de continuación no alcanzaron el objetivo de calidad y no se recomiendan para uso regular; aplicar un adaptador sobre el f4 fusionado duplicaría el cambio original.
- El refinado se evaluó con métricas de distancia espectral y error latente, no con preferencia de oyentes ni con deriva a lo largo de una canción completa.
- Los tiempos publicados corresponden a Flash 0.1.2 y no miden el comportamiento por defecto de Flash 0.3.2 (midpoint).
- La prueba de tres minutos necesitó buffer adicional, lo que indica limitaciones en generaciones largas.
- Los adaptadores f4 solo aplican a Flash; los covers instrumentales requieren ACE-Step 1.5.
- No hay información sobre sesgos, idiomas ni alucinación aplicable a un modelo de audio, pero la calidad depende fuertemente del prompt y de los tokens musicales de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Flash4-DiT
- Modelo base ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sitio de ACE Music: https://acemusic.ai
- Repositorio de código, entrenamiento y evaluación: https://github.com/Gitguy268/lvw-music-f4
- Instrucciones de vista previa y reproducción: https://github.com/Gitguy268/lvw-music-f4#preview-and-replay
- Instrucciones de covers instrumentales: https://github.com/Gitguy268/lvw-music-f4#cover-a-local-instrumental-recording
- Puntuaciones principales: https://github.com/Gitguy268/lvw-music-f4/blob/main/results/kaggle.json
- Puntuaciones reservadas: https://github.com/Gitguy268/lvw-music-f4/blob/main/results/kaggle-reserve.json
- Checkpoint Mac de continuación: https://huggingface.co/Lucasgitguy-co/LvW-Music-f4/tree/main/experiments/continuation
- Checkpoint Kaggle de continuación: https://huggingface.co/Lucasgitguy-co/LvW-Music-f4/tree/main/experiments/kaggle
- Muestra de jazz refinada: https://huggingface.co/Lucasgitguy-co/LvW-Music-f4/blob/main/samples/jazz-trio-refined.flac
- Puntuaciones por ventana: https://huggingface.co/Lucasgitguy-co/LvW-Music-f4/blob/main/refine.json
