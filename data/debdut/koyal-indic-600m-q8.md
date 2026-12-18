# debdut/koyal-indic-600m-q8

## Resumen

koyal-indic-600m-q8 es una version cuantizada a 8 bits del modelo de reconocimiento automatico del habla (ASR) `adalat-ai/koyal-indic-600m-1.0`, publicada por el usuario debdut en Hugging Face. Se trata de un modelo FastConformer con cabeza RNNT (Recurrent Neural Network Transducer) disenado para transcripcion de voz en cuatro idiomas indios: hindi, kannada, malayo y telugu, cada uno con su escritura nativa.

El modelo resuelve la transcripcion de audio en tiempo real y offline para idiomas con recursos limitados, manteniendo soporte de streaming con cache, condicionamiento por prompt de idioma y ortografia rica (puntuacion y numerales). Con 235,8 millones de parametros y un peso en disco de 743,3 MB, es lo bastante ligero para despliegues en CPU o GPU consumer, con un RTFx de 82,7x y un uso pico de memoria de 1209,1 MB.

Su relevancia actual radica en que cubre un hueco poco atendido: ASR de calidad aceptable para idiomas indicos fuera del hindi, con un formato compacto y una licencia y datos de entrenamiento que, sin embargo, no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer RNNT (24 capas, d_model=1024, 128 mels, causal dw_striding x8, prompt_kernel) |
| Parametros totales | 235.858.021 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del chunk de streaming) |
| Tipos de cuantizacion | Q8 (8 bits) |
| Idiomas soportados | Hindi (devanagari), kannada, malayo, telugu |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer, una variante optimizada del Conformer para ASR, con 24 capas y dimension de modelo de 1024. Incorpora downsampling convolucional causal `dw_striding` con factor x8, lo que reduce la longitud de la secuencia antes de entrar en las capas de atencion, y un `prompt_kernel` que permite condicionar la decodificacion segun el idioma indicado mediante el parametro `--lang hi|kn|ml|te`. La cabeza de salida es un transductor RNNT, lo que habilita decodificacion en streaming sin necesidad de ventanas completas de audio.

El modelo soporta tanto inferencia offline como streaming con cache (cache-aware streaming), manteniendo estado entre chunks de audio. La ortografia rica preserva puntuacion y numerales en las cuatro escrituras. No se dispone de informacion sobre el numero de tokens o horas de audio utilizados en el entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; tampoco se detalla el proceso de cuantizacion a 8 bits mas alla de la referencia al modelo base.

## Capacidades

- Reconocimiento automatico del habla en hindi, kannada, malayo y telugu con sus escrituras nativas.
- Transcripcion offline y streaming con cache, apta para audio en tiempo real.
- Condicionamiento por idioma mediante prompt (`--lang`), lo que mejora la precision cuando el idioma es conocido.
- Ortografia rica: preserva puntuacion y numerales en la salida.
- Salida con metricas de calidad por idioma (WER y CER).
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- No se documenta soporte multilingue fuera de los cuatro idiomas indicos listados.

## Casos de uso

- Transcripcion de reuniones y llamadas en hindi o telugu: el modelo puede procesar audio en streaming con cache y emitir texto con puntuacion, adecuado para actas automaticas con un uso pico de memoria de 1,2 GB.
- Subtitulado de video en kannada y malayo: su RTFx de 82,7x permite transcribir horas de audio en pocos minutos en una sola GPU consumer.
- Atencion al cliente en centros de llamadas indicos: el condicionamiento por idioma (`--lang`) reduce confusiones entre escrituras y mejora el WER en llamadas con ruido moderado.
- Asistentes de voz embebidos: al pesar 743,3 MB en disco y cargar en 0,20 s, puede integrarse en dispositivos con recursos limitados para dictado o comandos de voz.
- Archivado y busqueda de audio historico: la transcripcion offline con ortografia rica facilita indexar grabaciones en hindi, kannada, malayo o telugu.
- Evaluacion comparativa de ASR indico: el modelo incluye metricas por idioma (WER/CER) y puede servir como linea base en benchmarks internos mediante la herramienta KoyalBench referenciada en la model card.
- Accesibilidad: generacion de subtitulos en directo para hablantes de idiomas indicos con menor representacion en sistemas comerciales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER global | 27,08 % |
| CER global | 10,29 % |
| WER / CER hindi (`hi`) | 23,1 % / 9,8 % |
| WER / CER kannada (`kn`) | 24,6 % / 7,1 % |
| WER / CER malayo (`ml`) | 27,5 % / 5,0 % |
| WER / CER telugu (`te`) | 36,5 % / 21,4 % |
| RTFx | 82,7x |
| Tiempo de carga | 0,20 s |
| Memoria pico | 1209,1 MB |
| Tamano en disco | 743,3 MB |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,2 GB en la cuantizacion Q8 (memoria pico reportada de 1209,1 MB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es lo bastante pequeno para RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque las GPU de gama alta no aportan ventaja significativa por el tamano reducido.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: la model card referencia una herramienta propia (`KoyalBench`) y descarga via `hf download`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no son el runtime natural para un modelo RNNT.
- Latencia y throughput: RTFx de 82,7x (procesa audio 82,7 veces mas rapido que tiempo real en el entorno de evaluacion del autor); tiempo de carga de 0,20 s y memoria pico de 1209,1 MB.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `adalat-ai/koyal-indic-600m-1.0` es el punto de partida del que deriva esta version cuantizada, pero no se han publicado comparativas con otros sistemas ASR indicos (como Whisper o modelos especificos de AI4Bharat) en la informacion disponible.

## Limitaciones y advertencias

- El WER en telugu es notablemente alto (36,5 %) y el CER en telugu (21,4 %) tambien, muy por encima del resto de idiomas; no es recomendable para produccion en telugu sin evaluacion adicional.
- El WER global del 27,08 % indica una precision moderada; en entornos con ruido o acentos no vistos el rendimiento puede degradarse.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial sin consultar el modelo base y el repositorio original.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que impide evaluar sesgos de dominio o de hablante.
- Es un modelo exclusivamente ASR: no genera texto libre ni admite tool calling, agentes o razonamiento multi-paso.
- El condicionamiento por idioma requiere indicar `--lang`; sin el, la precision puede caer por confusion entre escrituras.
- Riesgo de alucinacion en transcripcion: como todo modelo RNNT, puede emitir palabras plausibles en segmentos de audio ininteligible o silenciosos.
- La model card esta redactada en tono tecnico y referencia herramientas locales del autor; conviene verificar el pipeline de inferencia antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/koyal-indic-600m-q8
- Modelo base: https://huggingface.co/adalat-ai/koyal-indic-600m-1.0
