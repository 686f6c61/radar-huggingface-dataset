# ghostwriter-app/gigaam-v3-rnnt-gguf

## Resumen

GigaAM-v3-rnnt-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) ai-sage/GigaAM-v3, en su variante con decodificador RNN-T. Lo publica el usuario ghostwriter-app para su uso con transcribe.cpp, una implementación en C++ pensada para inferencia local y offline. El modelo base lo desarrolla el equipo ai-sage y forma parte de la tercera generación de la familia GigaAM, especializada exclusivamente en ruso.

Se trata de un modelo Conformer de 16 capas con unos 221,9 millones de parámetros, preentrenado con el objetivo HuBERT-CTC sobre 700.000 horas de audio en ruso y posteriormente ajustado con un decodificador RNN-T para transcripción. La variante rnnt emite texto en minúsculas y sin puntuación, con un vocabulario de 33 caracteres. Su relevancia práctica está en que ofrece una alternativa compacta (entre 183 MB y 888 MB según cuantización) que corre en CPU y GPU de consumo, con un WER medido de en torno al 8 % en FLEURS ru.

El paquete GGUF está empaquetado para transcribe.cpp, lo que permite desplegar ASR en ruso sin dependencias de Python ni de frameworks pesados. El modelo base declara mejoras de alrededor del 30 % en dominios nuevos (conversaciones de call center, habla con música de fondo, habla natural y habla con características atípicas) manteniendo la calidad en los benchmarks públicos anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (16 capas de encoder) con decodificador RNN-T |
| Parametros totales | 221.883.426 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no documentada) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un Conformer de 16 capas con unos 220-240 millones de parámetros, preentrenado con el objetivo self-supervised HuBERT-CTC sobre 700.000 horas de audio en ruso. Sobre ese encoder se ajusta la variante rnnt, que añade un decodificador RNN-T y se entrena para producir transcripciones en minúsculas sin puntuación con un vocabulario de 33 caracteres. La decodificación es greedy, sin modelo de lenguaje externo.

El entrenamiento de GigaAM-v3 incorpora conjuntos de datos internos nuevos: conversaciones de call center, habla con música de fondo, habla natural y habla con características atípicas. Según la model card upstream, esto aporta mejoras medias de en torno al 30 % en esos dominios manteniendo la calidad en los benchmarks públicos de generaciones anteriores. No se detalla en la información disponible el número exacto de tokens de audio ni la composición completa del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en ASR).

La conversión GGUF la realiza ghostwriter-app a partir del commit upstream c7f128b (fijado el 2026-05-12) y se valida contra el paquete de referencia del autor en el commit 0fff13f8 de transcribe.cpp. La variante rnnt comparte el mismo encoder que la variante e2e, pero se ajusta para emitir texto sin normalizar.

## Capacidades

- Transcripción de voz a texto en ruso, offline y en local.
- Decodificación greedy RNN-T sin modelo de lenguaje externo.
- Salida en minúsculas y sin puntuación (33 caracteres de vocabulario).
- Marcas de tiempo a nivel de token (timestamps: token).
- Inferencia en CPU y GPU (Metal en Apple Silicon, Vulkan en AMD/Intel).
- No soporta streaming (streaming: false).
- No soporta traducción (translate: false).
- No soporta detección de idioma (lang_detect: false).
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al ruso.

## Casos de uso

- Transcripción de reuniones y notas de voz en ruso: el modelo procesa audio de 16 kHz mono y devuelve texto plano, adecuado para generar actas o resúmenes posteriores con un LLM aparte.
- Subtitulado offline de contenido en ruso: con marcas de tiempo a nivel de token se pueden alinear subtítulos sin depender de servicios en la nube.
- Análisis de conversaciones de call center: el modelo base se entrenó específicamente con este dominio y reporta un WER de 9,5 % en la variante rnnt, lo que lo hace útil para minería de llamadas y control de calidad.
- Aplicaciones de escritorio y móviles con privacidad: al caber en 183 MB (Q4_K_M) y ejecutarse en CPU, permite dictado local sin enviar audio a servidores externos.
- Investigación en ASR para ruso: sirve como línea base reproducible gracias a las conversiones GGUF y a los scripts de validación numérica de transcribe.cpp.
- Procesamiento por lotes de archivos de audio: la CLI de transcribe.cpp permite automatizar la transcripción de carpetas completas con ffmpeg como preprocesado a 16 kHz mono.
- Integración en pipelines de C++ sin Python: al ser una librería nativa, encaja en sistemas embebidos o aplicaciones de escritorio que no quieran arrastrar dependencias de PyTorch.

## Benchmarks y rendimiento

WER (%) en el split completo de FLEURS ru (775 utterances), decodificación greedy sin LM externo:

| Cuantizacion | Tamano | WER FLEURS ru |
|---|---:|---:|
| F32 | 888 MB | 8,08 |
| F16 | 451 MB | 8,08 |
| Q8_0 | 273 MB | 8,07 |
| Q6_K | 227 MB | 8,07 |
| Q5_K_M | 206 MB | 8,12 |
| Q4_K_M | 183 MB | 8,12 |

Comparativa de WER (%) por dominio del modelo base (GigaAM-v3), variante rnnt frente a CTC y alternativas:

| Conjunto | V3_CTC | V3_RNNT | T-One + LM | Whisper |
|---|---:|---:|---:|---:|
| Open Datasets | 3,0 | 2,6 | 5,7 | 12,0 |
| Golos Farfield | 4,5 | 3,9 | 12,2 | 16,7 |
| Natural Speech | 7,8 | 6,9 | 14,5 | 13,6 |
| Disordered Speech | 20,6 | 19,2 | 51,0 | 59,3 |
| Callcenter | 10,3 | 9,5 | 13,5 | 23,9 |
| Media | 9,2 | 8,4 | 19,4 | 25,1 |

Rendimiento de inferencia (RTF, menor es mejor) reportado en la model card:

| Plataforma | Modo | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 28,9 |
| Apple M4 Max | Metal | 434,44 |
| Ryzen 4750U | CPU | 15,63 |
| Ryzen 4750U | Vulkan | 25,6 |

Nota: el paquete upstream del autor mide 9,46 % en el mismo manifiesto; la diferencia de 1,4 pp se debe a que upstream rechaza 5 utterances de más de 25 s con el error "Too long wav file, use 'transcribe_longform' method", contabilizadas como errores de borrado total. En el subconjunto de 770 utterances que ambos decodifican, transcribe.cpp coincide exactamente con upstream. ai-sage no publica un WER de FLEURS ru; esta cifra se mide en este repositorio.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones (183-888 MB de pesos); en la práctica cabe en cualquier GPU con al menos 1-2 GB libres.
- GPU recomendadas: no requiere GPU dedicada; funciona en Apple Silicon (Metal) y en GPUs AMD/Intel (Vulkan). Cualquier GPU moderna es suficiente.
- GPU de consumo: sí, cabe holgadamente en cualquier RTX, GTX, Apple M-series o iGPU con soporte Vulkan.
- CPU: funciona en CPU sin aceleración; el RTF reportado en Ryzen 4750U es de 15,63 (CPU) frente a 25,6 (Vulkan).
- Despliegue: transcribe.cpp (CLI `transcribe-cli`), compilado desde fuente con CMake. No se documentan otros runtimes en la información disponible.
- Latencia y throughput: RTF de 28,9 en CPU de M4 Max y 434,44 en Metal; 15,63 en CPU de Ryzen 4750U y 25,6 en Vulkan. Valores altos de RTF indican que el procesamiento es más lento que tiempo real en estas configuraciones concretas.
- Preprocesado: el audio debe convertirse a WAV mono de 16 kHz (por ejemplo con ffmpeg).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/idioma | WER (FLEURS ru) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v3-rnnt (este) | 221,9 M | ruso | 8,07-8,12 % | MIT | GGUF en HF |
| GigaAM-v3-ctc | ~220-240 M | ruso | no disponible en FLEURS; 9,2 % media por dominio | MIT | HF (ai-sage) |
| Whisper (large) | no disponible | multilingue | 25,1 % media por dominio | MIT | HF (openai) |
| T-One + LM | no disponible | ruso | 19,4 % media por dominio | no disponible | no disponible |

La comparación por dominio del modelo base sitúa a GigaAM-v3-rnnt como la mejor opción entre las alternativas listadas para ruso, con ventajas especialmente marcadas en habla con características atípicas (19,2 % frente a 51,0 % de T-One y 59,3 % de Whisper) y en call center (9,5 % frente a 13,5 % y 23,9 %).

## Limitaciones y advertencias

- Solo soporta ruso; no detecta idioma ni traduce.
- Salida en minúsculas y sin puntuación en esta variante rnnt; para texto normalizado habría que usar la variante e2e.
- No soporta streaming; está pensado para audio completo.
- El paquete upstream rechaza utterances de más de 25 s con el error "Too long wav file, use 'transcribe_longform' method"; transcribe.cpp no aplica ese rechazo, pero conviene trocear audios largos.
- Riesgo de alucinación y errores en audio con ruido, música o acentos no representados en el entrenamiento.
- El WER en habla con características atípicas es notablemente alto (19,2 %), aunque mejor que las alternativas.
- Sesgos potenciales derivados de los datos de entrenamiento (700.000 horas de audio en ruso de dominios concretos); no se documentan análisis de sesgo en la información disponible.
- Licencia MIT heredada del modelo base, permisiva para uso comercial; conviene revisar el NOTICE y la model card upstream para términos completos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.
- Los enlaces de descarga de la model card apuntan a handy-computer/gigaam-v3-rnnt-gguf, no a ghostwriter-app; verificar la procedencia antes de usar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/gigaam-v3-rnnt-gguf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v3
- Commit upstream fijado: https://huggingface.co/ai-sage/GigaAM-v3/commit/c7f128b
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación: https://github.com/handy-computer/transcribe.cpp/tree/0fff13f8
- Página del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/gigaam-v3-rnnt.md
- Licencia en el repo: https://huggingface.co/handy-computer/gigaam-v3-rnnt-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/gigaam-v3-rnnt-gguf/blob/main/NOTICE
- Paper de referencia: arXiv:2506.01192
