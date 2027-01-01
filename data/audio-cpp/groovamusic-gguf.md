# audio-cpp/GroovaMusic-GGUF

## Resumen

GroovaMusic-GGUF es la conversión a formato GGUF del modelo GroovaMusic, desarrollado originalmente por inclusionAI, realizada por el usuario audio-cpp para su uso con la librería de inferencia audio.cpp. El modelo resuelve la tarea de generación de música a partir de un prompt de estilo textual y, opcionalmente, letras con etiquetas de sección, produciendo audio estéreo a 48 kHz. Es relevante porque permite ejecutar localmente un generador de canciones con letra sin depender de servicios en la nube, con un consumo de VRAM que cabe en GPUs de gama alta para consumidor.

La model card describe el componente "GroovaMusic Producer" (el "Composer" multimodal queda fuera de esta release). El modelo base es inclusionAI/GroovaMusic y esta port incluye las tres cuantizaciones GGUF, el tokenizador, la configuración y el decodificador MsVAE en F32, sin necesidad de descargar el decodificador por separado. La licencia es de investigación académica no comercial, lo que restringe su uso en producción.

Los parámetros totales del modelo no figuran en la información disponible; el tamaño del repositorio es de 12,8 GB y los ficheros GGUF van de 2,31 GiB (Q4_K) a 6,0 GiB (F16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo incluye un componente "Producer" y un decodificador MsVAE en F32) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (2,31 GiB), Q8_0 (3,59 GiB), F16 (6,0 GiB) |
| Idiomas soportados | no disponibles (los ejemplos de la model card incluyen inglés y mandarín) |
| Licencia | groovamusic-academic-research-license (uso académico no comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base (tipo de transformer, número de capas, dimensión, mecanismo de atención, etc.). La model card indica que esta port cubre únicamente el componente "GroovaMusic Producer", que genera audio estéreo a 48 kHz a partir de un prompt de estilo y letras opcionales, y que el "Composer" multimodal queda fuera de esta release. Cada fichero GGUF incluye el Producer, el tokenizador, la configuración y un decodificador MsVAE en F32, por lo que no se necesita descargar el decodificador aparte.

El modelo soporta generación offline, streaming y planificación opcional mediante partitura ABC ("ABC score planning"). No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO. Los demos de la model card se generaron con 40 pasos Euler, guidance 1,5 y sin planificación ABC.

## Capacidades

- Generación de música a 48 kHz en estéreo a partir de un prompt de estilo textual.
- Generación de canciones con letra: acepta letras con etiquetas de sección como `[intro]`, `[verse]`, `[chorus]`, `[bridge]`, `[outro]` y `[end]`.
- Generación instrumental mediante la etiqueta `[instrumental]`.
- Soporte de planificación opcional mediante partitura ABC.
- Generación en modo offline y en modo streaming con salida incremental.
- Compatibilidad multilingüe limitada a lo observado en los ejemplos (inglés y mandarín); no se confirma el listado completo de idiomas.
- Control mediante parámetros de muestreo: seed, `max_patches` (límite de duración), pasos Euler y guidance.
- No se mencionan tool calling, agentes ni razonamiento multi-paso (no aplica al caso de generación de audio).

## Casos de uso

- Generación de maquetas musicales: el modelo puede producir una canción completa con estilo y letra a partir de un prompt, lo que permite al compositor iterar rápidamente sobre la letra y el estilo antes de grabarla en estudio.
- Creación de contenido instrumental de fondo: mediante `[instrumental]` y un prompt de estilo (por ejemplo "brushed drums with glass percussion"), se puede generar música de fondo en streaming para vídeos, podcasts o juegos, aprovechando el modo incremental.
- Prototipado de jingles y sintonías: para anuncios o intros de podcast, se pueden generar piezas cortas ajustando `max_patches` a un valor pequeño, como en los ejemplos de la model card (80 patches).
- Investigación en síntesis de audio y modelos generativos: el modelo sirve como referencia reproducible para experimentos académicos comparando implementaciones (Python oficial frente a audio.cpp) en métricas como RTF y VRAM pico.
- Composición asistida en mandarín o inglés: para artistas o comunidades que trabajan en estos idiomas, el modelo permite generar demos con voces claras y letras con estructura de secciones.
- Evaluación de cuantización en audio: el hecho de disponer de Q4_K, Q8_0 y F16 permite estudiar la relación entre cuantización y calidad de audio, algo útil para investigadores que busquen reducir memoria en despliegue local.

## Benchmarks y rendimiento

La model card proporciona un benchmark de rendimiento (RTF y VRAM pico) en una RTX 5090, comparando la implementación oficial en Python (BF16 con `torch.compile`) con las tres cuantizaciones de audio.cpp:

| Implementacion | Offline RTF | Streaming RTF | Primer audio, ingles / mandarin | VRAM pico |
|---|---:|---:|---:|---:|
| Python oficial (BF16, `torch.compile`) | 0,5910 | 0,5833 | 7,19 / 7,00 s | 8.236 MiB |
| audio.cpp F16 | 0,4437 | 0,4580 | 5,47 / 5,58 s | 6.910 MiB |
| audio.cpp Q8_0 | 0,4615 | 0,4671 | 5,57 / 5,50 s | 4.668 MiB |
| audio.cpp Q4_K | 0,4158 | 0,4188 | 4,96 / 5,03 s | 3.470 MiB |

RTF = tiempo de generación dividido por la duración del audio generado; menor es mejor. Las pruebas usaron un request "en caliente" por canción con 120 s y 180 s de tope respectivamente, con un build Debug, 8 hilos de host y ventanas de streaming por defecto. El Q4_K se midió en una ejecución separada con los mismos prompts y ajustes, y la model card advierte que su calidad de audio no ha sido evaluada de forma independiente.

No se han publicado en la información disponible resultados de benchmarks de calidad musical (por ejemplo, FAD, MOS o similitud de estilo). No se han proporcionado datos de MMLU, HumanEval ni GSM8K, al no ser modelos aplicables a esta tarea.

## Requisitos de hardware

- VRAM pico medida en RTX 5090: 3.470 MiB (Q4_K), 4.668 MiB (Q8_0) y 6.910 MiB (F16), incluyendo el decodificador MsVAE en F32 embebido en el GGUF.
- GPU recomendadas: RTX 5090 (medida directamente en la model card); por consumo de memoria, Q4_K debería caber en GPUs de consumidor con 6 GB o más de VRAM y Q8_0 en GPUs con 8 GB o más, aunque la model card no proporciona mediciones para esas GPU.
- Cabe en GPU de consumidor: sí, al menos en los modelos con la VRAM pico medida (RTX 5090) y presumiblemente en GPUs de gama media-alta (no confirmado en la información disponible).
- Opciones de despliegue: audio.cpp (CLI `audiocpp_cli` con backend CUDA u otros) y su familia `groovamusic`; requiere un build de audio.cpp con la familia habilitada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: primer audio en ~5-7,2 s según implementación e idioma; RTF offline entre 0,42 y 0,59, lo que significa que 10 s de audio requieren entre 4 y 6 segundos de cómputo en RTX 5090 aproximadamente.
- En el repositorio, cada fichero GGUF incluye Producer, tokenizador, configuración y decodificador MsVAE, por lo que no hace falta descargar componentes adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GroovaMusic-GGUF (audio-cpp) | no disponible | no disponible | RTF offline 0,4158-0,4437 en RTX 5090 (según cuantización) | Uso académico no comercial | GGUF en Hugging Face |
| inclusionAI/GroovaMusic (Python original) | no disponible | no disponible | RTF offline 0,5910 en RTX 5090 (BF16, `torch.compile`) | groovamusic-academic-research-license | Peso original en Hugging Face |
| Alternativas de generación música-audio open source (por ejemplo, modelos tipo MusicGen o Stable Audio) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos externos no se puede completar con rigor porque la información proporcionada solo describe el propio modelo y su implementación de referencia; no hay datos de terceros ni resultados de calidad. La única comparación cuantitativa disponible es la del modelo consigo mismo en dos implementaciones (Python oficial frente a audio.cpp).

## Limitaciones y advertencias

- Licencia estrictamente académica y no comercial: la model card prohíbe explícitamente el uso comercial, el despliegue en producción y el hosting de generación para terceros. Debe leerse LICENSE.txt antes de descargar.
- La port es inicial ("Initial port"): la model card indica que la optimización continuará después de las vacaciones y que se aceptan pull requests; no debe considerarse estable para uso crítico.
- La calidad de audio de Q4_K no ha sido evaluada de forma independiente; no hay benchmarks de calidad publicados para ninguna de las cuantizaciones.
- Las mediciones de rendimiento se hicieron con un build Debug, 8 hilos de host y una sola ejecución en caliente por canción; pueden no representar condiciones de producción.
- No hay información sobre sesgos del modelo ni sobre riesgos de alucinación o contenido inapropiado en letras o audio generados.
- El soporte de idiomas está confirmado solo en inglés y mandarín por los ejemplos; el resto no está documentado.
- El componente "Composer" multimodal no está incluido en esta release, por lo que no se pueden generar piezas que requieran ese flujo.
- La ventana de contexto y el número de parámetros no están documentados en la información disponible.
- El repositorio no presenta descargas ni valoraciones significativas (0 descargas, 1 like en el momento de la consulta), lo que indica que la port es muy reciente y carece de validación comunitaria.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/audio-cpp/GroovaMusic-GGUF
- Modelo base: https://huggingface.co/inclusionAI/GroovaMusic
- Licencia: https://huggingface.co/audio-cpp/GroovaMusic-GGUF/blob/main/LICENSE.txt
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- Pull requests de audio.cpp: https://github.com/0xShug0/audio.cpp/pulls
- Guía del modelo en audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/groovamusic.md
- Implementación de referencia en Python: https://github.com/inclusionAI/GroovaMusic/tree/93e17df
- Demo 1 (By the Window, inglés): https://huggingface.co/audio-cpp/GroovaMusic-GGUF/resolve/main/examples/ferry.mp3
- Demo 2 (一张地图, mandarín): https://huggingface.co/audio-cpp/GroovaMusic-GGUF/resolve/main/examples/map.mp3
