# mmalicki/olmicro-275m-fargan-compact

## Resumen

Olmicro 275M FARGAN Compact es un piloto de investigación de generación de voz en inglés desarrollado por el usuario mmalicki. Combina un modelo de lenguaje Olmicro de 275 millones de parámetros (ya fusionado con una actualización de embeddings de rango 16) con una pequeña cabeza de voz entrenable y el vocoder Xiph FARGAN de Opus 1.6.1, añadiendo menos de un millón de parámetros escalares sobre el modelo base. El objetivo es conseguir síntesis de voz inteligible con un coste paramétrico mínimo, sin depender en inferencia de un frontend de voz v2, tokenizador Kanade, red profesora ni modelo de pronunciación externo.

El modelo parte de `mmalicki/olmicro-275m-kanade-meanflow-pilot-v2` como base y se entrena mediante destilación de conocimiento con supervisión combinada de duraciones alineadas por CTC, distribuciones de duración del profesor, características acústicas del profesor, estados latentes del profesor y características originales de LJSpeech. La inferencia es determinista, sin muestreador iterativo, y sintetiza audio a 16 kHz.

Es relevante como experimento de destilación de voz extrema: demuestra que un LM de 275M puede emitir habla con una cabeza de 163.332 parámetros entrenables y un vocoder FARGAN de ~818.000 entradas de peso, con un WER de 23,66% en LJ050 usando temporización predicha. Los resultados son exploratorios y de un solo hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM Olmicro 275M (transformer) + cabeza de voz convolucional + vocoder Xiph FARGAN (Opus 1.6.1) |
| Parametros totales | 275.493.760 (LM) + 163.332 (cabeza) + 818.217 (FARGAN) + buffers; total añadido 989.701 escalares |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 1,1 GB; se mencionan arrays en `dnn/fargan_data.c` y features `.npy`) |

## Arquitectura y entrenamiento

El modelo combina un LM Olmicro de 275M parámetros con una cabeza de voz pequeña y un vocoder FARGAN. La cabeza comparte una proyección 640→88 y una proyección de pares aprendida que alimenta un clasificador de duración. El tokenizador aporta la ortografía mediante una operación determinista sobre piezas BPE; el modelo embebe hasta 16 letras ASCII invertidas y apóstrofos por posición. Un bloque convolucional pequeño se reutiliza dos veces, y la longitud de palabra predicha y la posición relativa de frame seleccionan la información ortográfica.

A 25 Hz se aplican tres veces el mismo par de bloques temporales; la expansión por cuatro lleva a características de 100 Hz, seguidas de dos aplicaciones de un bloque compartido. Las tres salidas predicen 18 características cepstrales Bark, una distribución sobre 32 bins de pitch y una correlación de sonoridad centrada. El pitch es la media ponderada por probabilidad de los bins. La velocidad modifica la duración antes de la expansión y los semitonos operan sobre la característica de log pitch de Opus. La inferencia es determinista y no usa muestreador iterativo.

El entrenamiento usa como objetivos el modelo v2 y la cabeza FARGAN anterior. Los estados del LM congelado se cachean tras fusionar la actualización de entrada. La supervisión combina duraciones de palabra alineadas por CTC, distribuciones de duración del profesor, características acústicas del profesor, estados latentes del profesor y características originales de LJSpeech. El mapa lineal para igualar latentes del profesor se descarta tras el entrenamiento. Las pérdidas supervisan por separado pitch, correlación, espectro y cambios temporales. Se entrena durante 14.000 actualizaciones AdamW con 32 recortes aleatorios por paso de hasta 64 × 40 ms.

## Capacidades

- Generación de voz en inglés a partir de texto, sintetizada a 16 kHz.
- Modo chat con respuestas habladas (decodificación greedy; el CLI de ejemplo recalcula prefijos y sintetiza el texto final en una pasada separada).
- Control de velocidad (parámetro `--speed`, p. ej. 0.85) y de tono (parámetro `--semitones`, p. ej. 2).
- Exportación de características acústicas (`--features frames.npy`).
- Inferencia determinista sin muestreador iterativo.
- Sin dependencia en inferencia de frontend v2, tokenizador Kanade, red profesora, IPA ni modelo de pronunciación externo.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Síntesis de voz para prototipos de asistentes conversacionales en inglés: el modelo puede generar respuestas habladas a 16 kHz mediante el modo chat con decodificación greedy, útil para validar pipelines de voz antes de invertir en modelos mayores.
- Investigación en destilación de conocimiento para voz: sirve como referencia reproducible de cómo transferir un frontend de voz complejo (Kanade + FARGAN grande) a una cabeza compacta de 163.332 parámetros entrenables.
- Evaluación de vocoders ligeros: el pipeline con FARGAN de Opus permite medir WER/CER y coste de CPU en un entorno controlado (un hilo de CPU, RTF combinado de 0,0114 en el experimento del autor).
- Generación de audio para pruebas de ASR: las muestras de LJ050 con transcripciones permiten comparar reconocedores Wav2Vec2 frente a audio sintético con WER conocido.
- Prototipado de control prosódico: los parámetros de velocidad y semitonos permiten experimentar con variaciones de duración y pitch sobre un mismo texto.
- Docencia y demostraciones de arquitecturas híbridas LM + cabeza de voz + vocoder: el código de ejemplo (`talk.py`) y el presupuesto de parámetros detallado facilitan explicar el reparto de coste entre componentes.
- Evaluación de latencia en CPU: el experimento del autor (3,23 s para la cabeza y 16,50 s para FARGAN en un hilo de AMD EPYC 7542, generando 1731,4 s de habla) sirve como referencia para dimensionar despliegues sin GPU.

## Benchmarks y rendimiento

Resultados exploratorios en LJ050 con reconocedor Wav2Vec2 Base 960h greedy CTC, audio a 16 kHz y normalización común:

| Ruta de síntesis | WER | CER |
|---|---:|---:|
| Características FARGAN de referencia | 5,50% | 1,06% |
| v2 anterior + Kanade Tiny | 20,73% | 10,15% |
| Modelo FARGAN grande anterior | 21,81% | 10,05% |
| Compact con temporización predicha | 23,66% | 11,27% |
| Compact con temporización de referencia estimada | 25,03% | 12,15% |

Métricas adicionales: F1 de emisión 0,9994; MAE de duración sobre posiciones de palabra gold de 64,2 ms (duración redondeada a 25 Hz antes de la expansión a 100 Hz). En un hilo de CPU (AMD EPYC 7542 32-Core), la cabeza tardó 3,23 s y FARGAN 16,50 s incluyendo un lanzamiento de proceso por enunciado, generando 1731,4 s de habla con RTF combinado de 0,0114 (excluye LM, tokenizador y preparación previa de deletreos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 1,1 GB y el LM tiene 275M parámetros, pero no se detalla el consumo en GPU.
- GPU recomendadas: el autor indica Linux con GPU CUDA para generar muestras; no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible; no se confirma ni descarta.
- Opciones de despliegue: el flujo documentado es clonar el repo, instalar `requirements.txt`, ejecutar `build.sh` (requiere curl, tar, make, GCC, G++, pkg-config) y usar `talk.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU de un hilo, RTF combinado de 0,0114 para cabeza + FARGAN (excluyendo LM y tokenizador). No hay datos de latencia en GPU. Las convoluciones temporales usan frames futuros, por lo que estos resultados no establecen latencia de streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER LJ050 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmicro 275M FARGAN Compact | 275,49M LM + 0,99M añadidos | no disponible | 23,66% (temporización predicha) | no disponible | Hugging Face (mmalicki) |
| Olmicro 275M LJSpeech FARGAN Pilot | 275M LM + cabeza FARGAN grande | no disponible | 21,81% | no disponible | Hugging Face (mmalicki) |
| Olmicro 275M Kanade MeanFlow Pilot v2 + Kanade Tiny | 275M LM + frontend v2 | no disponible | 20,73% | no disponible | Hugging Face (mmalicki) |

Los tres modelos son del mismo autor y comparten base; la comparativa se limita a las rutas de síntesis evaluadas en la model card. No se dispone de comparación con modelos de voz de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un piloto de investigación: el propio autor advierte que la voz puede pronunciar mal palabras y que las respuestas pueden ser incorrectas.
- Resultados exploratorios con un solo hablante (LJSpeech); no hay evidencia de generalización a otras voces.
- El WER de la ruta compacta (23,66%) es peor que el de las rutas anteriores (20,73% y 21,81%), por lo que la compacidad tiene un coste medible en inteligibilidad.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Solo inglés; no se documenta soporte multilingüe.
- El ejemplo de chat usa decodificación greedy y recalcula prefijos, sintetizando el texto final en una pasada separada; no es un pipeline optimizado para producción.
- Las convoluciones temporales usan frames futuros, así que no hay garantía de latencia de streaming.
- El límite de parámetros adicionales se refiere al tamaño del modelo, no al tamaño ejecutable ni a la memoria en tiempo de ejecución.
- El script de build de Opus verifica el checksum del archivo fuente; el autor recomienda revisar el código del modelo Ai2 incluido antes de cargarlo.
- No se han publicado datos de cuantización, contexto ni formato de pesos, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-fargan-compact
- Modelo base: https://huggingface.co/mmalicki/olmicro-275m-kanade-meanflow-pilot-v2
- Cabeza FARGAN anterior: https://huggingface.co/mmalicki/olmicro-275m-ljspeech-fargan-pilot
- Muestras de audio y transcripciones: https://huggingface.co/mmalicki/olmicro-275m-fargan-compact/tree/main/compact
- Resultados de referencia del experimento anterior: https://huggingface.co/mmalicki/olmicro-275m-ljspeech-fargan-pilot/blob/main/output/scores.json
- Dataset LJSpeech: https://huggingface.co/datasets/keithito/lj_speech
- Artículo arXiv referenciado en los tags: https://arxiv.org/abs/2405.21069
