# mshwiesner/longform-multitalker-alignment

## Resumen

`mshwiesner/longform-multitalker-alignment` es un checkpoint de investigación basado en WavLM Large, desarrollado por Matthew Wiesner y colaboradores (entre ellos Alexander Polok, Samuele Cornell, Sanjeev Khudanpur y Lukáš Burget) para el trabajo *Long-form Speaker Attributed Forced Alignment with Shuffles*. El modelo resuelve un problema concreto: la alineación forzada de audio largo con múltiples hablantes, atribuyendo cada token de transcripción a un hablante concreto (speaker-attributed ASR y forced alignment). Se entrenó con el objetivo Shuffle/SpAShl CTC, que combina puntuaciones de tokens y de hablante dentro de una pérdida factorizada en CUDA.

La arquitectura parte del encoder WavLM Large a 16 kHz sin downsampling de salida, y añade dos ramas separadas: una de tokens y otra de ocho slots de hablante. El modelo es un checkpoint de investigación, no un pipeline estándar de Transformers: la inferencia y la alineación requieren la receta MTASR de icefall y una extensión personalizada de Shuffle CTC de la rama `paper/longform-multitalker-alignment` del repositorio `m-wiesner/icefall`.

Es relevante ahora porque aborda la tarea de diarización y transcripción atribuida en audio de larga duración (hasta 60-80 segundos por grupo en entrenamiento) con un enfoque de alineación CTC factorizada, un área activa en ASR multi-hablante. El repo ocupa 1,3 GB y contiene un único checkpoint compacto de 72.000 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM Large (encoder transformer preentrenado) con ramas de salida factorizadas de token y ocho slots de hablante; objetivo CTC Shuffle/SpAShl |
| Parametros totales | no disponible (el checkpoint compacto ocupa 1.282.524.827 bytes; el modelo base WavLM Large ronda los 300M, pero el total exacto del checkpoint no se indica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; en entrenamiento los grupos abarcan hasta 60 segundos (YODAS) y hasta 80 segundos (FastMSS), con 2-8 hablantes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (el modelo se desarrolló para habla en inglés; el tokenizador BPE se entrenó con LibriSpeech-960 y transcripciones YODAS en inglés) |
| Licencia | CC BY-SA 3.0 (Creative Commons Attribution-ShareAlike 3.0 Unported) |
| Formato de pesos | checkpoint PyTorch (`.pt`), archivo `wavlm8spk-checkpoint-72000.pt` |

## Arquitectura y entrenamiento

El modelo usa WavLM Large como encoder con entrada a 16 kHz y sin downsampling de salida. Sobre el encoder se añaden dos ramas de salida separadas: una para tokens y otra para ocho slots de hablante. Las puntuaciones de ambas ramas se combinan dentro de una pérdida CTC factorizada en CUDA, de modo que no se materializa el tensor completo token-por-hablante. La tokenización emplea un BPE unigram de 5.000 unidades entrenado sobre LibriSpeech-960 normalizado y transcripciones filtradas de YODAS en inglés.

Los datos de entrenamiento combinan grupos de supervisión FastMSS LibriSpeech y grupos `doverlap` de YODAS en inglés filtrado, muestreados con peso de mezcla igual. El filtro de YODAS exige una puntuación de juez de al menos 8,0 y un DER de como máximo 0,069; los grupos contienen entre 2 y 8 hablantes, abarcan como máximo 60 segundos y unen pausas de hasta 1 segundo. FastMSS agrupa cuatro shards con pausas de 1 segundo y excluye grupos de más de 80 segundos. La optimización se realizó en cuatro GPU V100, con duración máxima de 180 segundos por GPU, acumulación de gradiente 4, learning rate base de 5e-5, 2.000 iteraciones con encoder congelado y learning rate de cabeza de 5e-3, y 200.000 pasos configurados. La supervisión emplea un modelo de intervalos de puente browniano, collar de 2 segundos, beam 10, ordenación de hablantes por duración de habla y hasta cuatro hablantes concurrentes en mezclas sintéticas.

## Capacidades

- Reconocimiento automático de habla (ASR) en inglés con atribución de hablante (speaker-attributed ASR).
- Alineación forzada multi-hablante de audio largo, asignando tokens de transcripción a hablantes.
- Alineación solo de tokens (token-only alignment) como ablación descrita en el manuscrito.
- Manejo de hasta ocho slots de hablante en la salida, con ordenación de hablantes según la convención de la receta.
- Procesamiento de grupos de audio de hasta 60-80 segundos con 2-8 hablantes.
- Objetivo CTC Shuffle/SpAShl con pérdida factorizada en CUDA.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Investigación en ASR multi-hablante: el modelo sirve como checkpoint de referencia para reproducir los experimentos de alineación forzada atribuida a hablante del artículo, usando la receta MTASR de icefall y la extensión Shuffle CTC.
- Alineación forzada de transcripciones en audio largo: permite asignar cada token de una transcripción a un hablante concreto en grabaciones de varios minutos, útil para construir corpus anotados a nivel de token y hablante.
- Evaluación de ablaciones de alineación: al soportar alineación solo de tokens y alineación atribuida, permite comparar ambos regímenes en el mismo checkpoint para estudiar el efecto de la atribución de hablante.
- Generación de datos de entrenamiento para diarización: las alineaciones token-hablante producidas pueden usarse como supervisión débil para entrenar modelos de diarización o de ASR atribuido.
- Análisis de reuniones y conversaciones grabadas: en dominios cercanos a los datos de entrenamiento (AMI, NOTSOFAR), el modelo puede alinear transcripciones con hablantes en segmentos de hasta 60-80 segundos.
- Reproducción de resultados del artículo: el checkpoint 72.000 con `avg=1` está pensado para reproducir las tablas de resultados de alineación y decodificación del manuscrito, siempre que se disponga del audio con licencia separada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona tablas de resultados esperadas versionadas en la rama de icefall, pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint compacto pesa 1,28 GB en disco, por lo que la inferencia en precisión completa requiere del orden de varios GB de VRAM (el encoder WavLM Large más las ramas de salida), pero no se documenta una cifra exacta.
- GPU recomendadas: el entrenamiento se realizó en cuatro V100; para inferencia se espera que una V100, A100 o H100 sea suficiente, aunque no se especifica.
- Cabe en GPU de consumo: no disponible; no se documenta soporte para RTX 4090 ni GPUs de gama consumer.
- Opciones de despliegue: no es un pipeline estándar de Transformers; requiere la receta MTASR de icefall y la extensión CUDA de Shuffle CTC de la rama `paper/longform-multitalker-alignment` de `m-wiesner/icefall`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mshwiesner/longform-multitalker-alignment` | no disponible (base WavLM Large) | grupos de hasta 60-80 s | ASR atribuido y alineación forzada multi-hablante | CC BY-SA 3.0 | Hugging Face (checkpoint de investigación) |
| `microsoft/wavlm-large` | ~300M (WavLM Large) | no aplica (encoder) | Representaciones de habla; base para ASR y diarización | MIT (según el repo original UniLM) | Hugging Face |
| Otros modelos de ASR atribuido (p. ej. recetas MTASR de icefall) | no disponible | no disponible | ASR multi-hablante | variable | repositorios de investigación |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La salida tiene ocho slots de hablante y asume la convención de ordenación de hablantes de la receta; las identidades de slot no son persistentes entre fragmentos procesados de forma independiente.
- Varios experimentos de atribución de hablante en audio largo reportados usan un mapeo oráculo de slots locales a identidades globales de hablante, lo que sobreestima el rendimiento en un escenario real sin oráculo.
- El rendimiento puede no transferirse a otros idiomas, dominios acústicos, micrófonos o poblaciones de hablantes sustancialmente mayores; el modelo se desarrolló para inglés.
- Es un checkpoint de investigación, no un servicio de transcripción en producción, y no se ha evaluado para usos críticos de seguridad.
- La licencia CC BY-SA 3.0 exige atribución y que las adaptaciones se distribuyan bajo la misma licencia o una compatible; es una licencia share-alike, con implicaciones para uso comercial derivado.
- Reproducir los resultados del corpus requiere audio con licencia separada de AMI, NOTSOFAR, LibriSpeech/FastMSS y YODAS; no se incluye audio de entrenamiento ni de evaluación en el repositorio.
- El modelo depende de una extensión CUDA personalizada y de una rama específica de icefall, lo que complica su integración en pipelines estándar.

## Enlaces

- Hugging Face: https://huggingface.co/mshwiesner/longform-multitalker-alignment
- Modelo base: https://huggingface.co/microsoft/wavlm-large
- Repositorio icefall (rama `paper/longform-multitalker-alignment`): https://github.com/m-wiesner/icefall
- Cita del artículo: Wiesner, Polok, Cornell, Ondel Yang, Khudanpur y Burget (2026), *Long-form Speaker Attributed Forced Alignment with Shuffles*
- Cita de WavLM: Chen et al. (2022), *WavLM: Large-Scale Self-Supervised Pre-Training for Full Stack Speech Processing*, IEEE Journal of Selected Topics in Signal Processing
