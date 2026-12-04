# MatinAminsabouri/fastconformer-fa-peft

## Resumen

`fastconformer-fa-peft` es un ajuste fino mediante PEFT (Parameter-Efficient Fine-Tuning) del modelo `nvidia/stt_fa_fastconformer_hybrid_large` de NVIDIA, especializado en reconocimiento automatico del habla (ASR) en persa. Lo publica MatinAminsabouri en Hugging Face bajo licencia CC-BY-4.0 y se distribuye en formato NeMo, lo que lo hace directamente utilizable con el ecosistema NVIDIA NeMo.

El modelo parte de la arquitectura FastConformer hibrida de NVIDIA, una variante del transformer con atencion por chunks que reduce el coste computacional frente a un Conformer completo, y la adapta al persa mediante un ajuste eficiente de parametros sobre el dataset Mana-TTS. Solo entrena el 27,14 % de los parametros, lo que abarata el ajuste y conserva gran parte del conocimiento acustico del modelo base.

Es relevante para quien necesite ASR en persa sin entrenar desde cero: ofrece un punto de partida listo para transcribir audio en farsi, con un repositorio de 0,9 GB y compatibilidad con el pipeline `automatic-speech-recognition` de Hugging Face. La informacion publicada es escasa (sin resultados de benchmarks ni detalles de entrenamiento), por lo que conviene tratarlo como un modelo experimental mas que como una solucion de produccion validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrida (transformer con atencion por chunks), familia NeMo |
| Parametros totales | no disponible (modelo base large; el ajuste entrena el 27,14 % de los parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (`.nemo`); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es `nvidia/stt_fa_fastconformer_hybrid_large`, un FastConformer hibrido de NVIDIA. La variante hibrida combina capas de atencion con mecanismos de convolucion y atencion por chunks, lo que reduce el coste de atencion sobre secuencias largas de audio manteniendo precision en ASR. El ajuste se realiza con PEFT, entrenando unicamente el 27,14 % de los parametros, lo que preserva el grueso de los pesos del modelo base y reduce los requisitos de computo del fine-tuning.

El dataset de ajuste es `MahtaFetrat/Mana-TTS`, un corpus de sintesis de voz en persa. No se especifican el numero de horas, la composicion exacta del corpus, ni si hubo etapas de RLHF o DPO (poco habituales en ASR). Tampoco se documentan hiperparametros, esquema de aumentacion de datos ni detalles del entrenamiento, por lo que la reproducibilidad es limitada.

## Capacidades

- Reconocimiento automatico del habla en persa (transcripcion de audio a texto).
- Compatible con el pipeline `automatic-speech-recognition` de Hugging Face y con la libreria NeMo.
- Ajuste eficiente de parametros (PEFT) sobre un modelo base grande, lo que permite adaptaciones rapidas a dominios concretos.
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica ni deteccion de idioma.
- No se documenta soporte de tool calling ni de agentes (no aplica a un modelo ASR).
- Capacidad multilingue limitada al persa segun la model card.

## Casos de uso

- Transcripcion de reuniones y entrevistas en persa: el modelo convierte audio en texto para actas y busquedas posteriores, aprovechando que esta especializado en farsi.
- Subtitulado automatico de contenido audiovisual en persa: se puede integrar en pipelines de postproduccion para generar subtitulos base que luego se revisan manualmente.
- Asistentes de voz para atencion al cliente en persa: transcripcion de llamadas para analitica y control de calidad, con el modelo desplegado en servidores con NeMo.
- Generacion de datos para TTS y modelos de voz: al estar ajustado sobre un corpus TTS, puede servir para alinear y validar transcripciones en pipelines de sintesis.
- Investigacion en ASR de bajos recursos: punto de partida para experimentos de PEFT y comparativas de adaptacion al persa.
- Indexacion y busqueda de archivos de audio en persa: transcripcion masiva para construir indices de texto consultables.
- Prototipado rapido en entornos NeMo: al distribuirse en formato `.nemo`, se integra en flujos existentes de NVIDIA sin conversion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,9 GB, lo que sugiere que el modelo en precision completa o mixta cabe en GPUs de gama media, pero no se confirma.
- GPU recomendadas: no disponible. Por el tamano del repo, es plausible que quepa en GPUs consumer (RTX 3060/4070 o superiores), pero es una estimacion no verificada.
- Opciones de despliegue: NVIDIA NeMo (formato nativo), pipeline `automatic-speech-recognition` de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a ASR NeMo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatinAminsabouri/fastconformer-fa-peft | no disponible (base large, 27,14 % entrenado) | no disponible | Persa | CC-BY-4.0 | Hugging Face |
| nvidia/stt_fa_fastconformer_hybrid_large | no disponible (large) | no disponible | Persa | no disponible en la informacion | Hugging Face / NGC |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio por ventana | Multilingue (incluye persa) | MIT | Hugging Face / OpenAI |

La comparativa con Whisper es orientativa: Whisper es multilingue y de proposito general, mientras que este modelo esta especializado en persa mediante ajuste fino. No hay datos de benchmarks que permitan comparar precision entre ambos.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de la calidad de transcripcion frente al modelo base ni frente a alternativas.
- Entrenado sobre un corpus TTS (`Mana-TTS`), lo que puede introducir sesgo hacia voz sintetica y reducir el rendimiento en habla espontanea, con ruido o con acentos diversos.
- Solo soporta persa; no es adecuado para otros idiomas.
- Riesgo de alucinacion y errores en nombres propios, terminos tecnicos y numeros, habitual en modelos ASR.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base de NVIDIA, que pueden imponer restricciones adicionales.
- Informacion de entrenamiento incompleta (sin horas de audio, hiperparametros ni esquema de evaluacion), lo que dificulta la reproducibilidad.
- Modelo con muy poca traccion (16 descargas, 0 likes) y sin validacion de la comunidad; no recomendable como dependencia critica de produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MatinAminsabouri/fastconformer-fa-peft
- Modelo base: https://huggingface.co/nvidia/stt_fa_fastconformer_hybrid_large
- Dataset de ajuste: https://huggingface.co/datasets/MahtaFetrat/Mana-TTS
- Documentacion de NVIDIA NeMo: https://github.com/NVIDIA/NeMo
