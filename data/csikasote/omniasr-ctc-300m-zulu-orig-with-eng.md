# csikasote/omniASR-CTC-300m-Zulu-ORIG-with-ENG

## Resumen

omniASR-CTC-300m-Zulu-ORIG-with-ENG es un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura Wav2Vec2 con cabecera CTC, publicado por el usuario csikasote en Hugging Face. Se trata de una conversion del checkpoint original `omniASR_CTC_300M_v2` del proyecto OmniLingual ASR de Meta (fairseq2) al formato de la libreria transformers, de modo que pueda cargarse con `Wav2Vec2ForCTC` y `AutoProcessor` sin depender del ecosistema fairseq2.

El modelo cuenta con 325.983.920 parametros (aproximadamente 326 M), un encoder de 24 capas, tamano oculto de 1024, 16 cabezas de atencion y una capa feed-forward de 4096. Emite logits CTC sobre un vocabulario SentencePiece de 10.288 tokens, lo que le permite transcribir habla en multiples idiomas segun la model card, aunque no se detalla la lista concreta de lenguas ni el papel exacto del sufijo "Zulu" y "with-ENG" en el nombre.

Su relevancia es acotada pero practica: ofrece una via directa para usar un checkpoint OmniLingual en pipelines estandar de transformers con paridad numerica verificada frente al original (tolerancia `atol=1e-4`). El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado informacion adicional sobre su entrenamiento, datos o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con cabecera CTC (`Wav2Vec2ForCTC`) |
| Parametros totales | 325.983.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | multiples idiomas segun la model card; lista concreta no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 1,3 GB) |
| Capas del encoder | 24 |
| Tamano oculto | 1024 |
| Cabezas de atencion | 16 |
| FFN intermedio | 4096 |
| Vocabulario | 10.288 (SentencePiece) |
| Framework origen | fairseq2 (OmniLingual ASR) |
| Frecuencia de muestreo | 16.000 Hz |

## Arquitectura y entrenamiento

La arquitectura es un encoder Wav2Vec2 estandar con 24 capas transformer, tamano oculto 1024, 16 cabezas de atencion y FFN de 4096, seguido de una proyeccion lineal que produce logits CTC sobre un vocabulario SentencePiece de 10.288 entradas. El modelo original procede del proyecto OmniLingual ASR de Meta, entrenado en fairseq2 como checkpoint `omniASR_CTC_300M_v2`; esta version es una conversion de pesos a transformers verificada numericamente contra el original con `atol=1e-4` sobre una muestra de audio reservada.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de tecnicas de ajuste (RLHF, DPO u otras) ni innovaciones tecnicas adicionales mas alla del propio esquema CTC. Tampoco se documenta si el sufijo "Zulu" indica un ajuste especifico para zulu o simplemente el nombre del experimento, ni que aporta exactamente el sufijo "with-ENG".

## Capacidades

- Reconocimiento automatico del habla (transcripcion) mediante decodificacion CTC greedy sobre logits.
- Salida de logits CTC por frame, lo que permite decodificacion con modelos de lenguaje externos si se desea.
- Transcripcion multilingue segun la model card, sin lista detallada de idiomas.
- Entrada de audio a 16 kHz; el ejemplo oficial remuestrea con torchaudio si es necesario.
- No soporta tool calling ni function calling (es un modelo puramente acustico).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision ni audio generativo; solo ASR.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte audio a 16 kHz en texto mediante decodificacion CTC, adecuado para pipelines batch donde se prioriza simplicidad de despliegue sobre calidad puntera.
- Subtitulado automatico de contenido audiovisual: al integrarse en transformers, puede encadenarse con un alineador temporal para generar subtitulos en multiples idiomas segun la cobertura linguistica del checkpoint.
- Prototipado rapido de ASR en investigacion: sirve como linea base reproducible (paridad verificada con fairseq2) para comparar tecnicas de decodificacion CTC o de aumento de datos.
- Preprocesamiento de corpus de habla para entrenamiento de otros modelos: transcripcion masiva de audio en bruto antes de filtrar o anotar.
- Sistemas de dictado en aplicaciones de escritorio o moviles con backend ligero: 326 M parametros permiten inferencia en CPU o GPU modesta, aunque la latencia real no esta documentada.
- Investigacion linguistica comparada: al proceder de un proyecto multilingue, permite analizar el comportamiento de un mismo checkpoint sobre distintas lenguas y estudiar errores por idioma.
- Integracion en pipelines de accesibilidad: transcripcion en vivo de audio para personas con discapacidad auditiva, siempre que se valide la calidad en el idioma objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la paridad numerica frente al checkpoint original fairseq2 (`atol=1e-4`), que no constituye una evaluacion de calidad ASR (WER/CER).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos, mas activaciones; en la practica, entre 2 y 4 GB dependiendo de la duracion del audio y del batch.
- En fp16/bf16: alrededor de 0,7 GB de pesos, con margen adicional para activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo es pequeno y no requiere hardware de datacenter.
- Cabe en GPU de consumo sin problema; tambien puede ejecutarse en CPU para audios cortos, aunque el throughput no esta documentado.
- Opciones de despliegue: transformers con PyTorch (via `Wav2Vec2ForCTC`), Hugging Face Inference Endpoints (tag `endpoints_compatible`), y potencialmente ONNX Runtime si se exporta. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (son entornos orientados a LLM, no a ASR CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| omniASR-CTC-300m-Zulu-ORIG-with-ENG | 326 M | audio 16 kHz, ventana no especificada | no disponible | Hugging Face (0 descargas) |
| wav2vec2-large-960h (Facebook) | 317 M | audio 16 kHz | MIT/Apache (segun variante) | ampliamente usado |
| Whisper small (OpenAI) | 244 M | audio 16 kHz, ventana de 30 s | MIT | ampliamente usado |
| MMS-300m (Meta) | 300 M | audio 16 kHz | CC-BY-NC 4.0 | Hugging Face |

La comparacion con alternativas es cualitativa: no hay datos de WER publicados para este checkpoint, por lo que no puede establecerse una jerarquia de calidad frente a wav2vec2-large-960h, Whisper small o MMS-300m. La ventaja principal de este modelo es su origen en el proyecto OmniLingual y su paridad verificada con fairseq2; la desventaja es la ausencia de licencia declarada y de evaluacion publica.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor o al proyecto OmniLingual original.
- Sin resultados de benchmarks ASR (WER/CER): la calidad real de transcripcion es desconocida.
- La lista de idiomas soportados no esta documentada; el nombre sugiere zulu e ingles, pero no se confirma.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas o repetitivas, tipico de decodificacion CTC greedy sin modelo de lenguaje.
- Sensible a la calidad del audio y al ruido; sin informacion sobre robustez en dominios ruidosos.
- Requiere audio a 16 kHz; otros muestreos deben remuestrearse, lo que puede introducir artefactos.
- Modelo con 0 descargas y 0 likes: sin validacion por parte de la comunidad, lo que aumenta el riesgo de comportamiento inesperado en produccion.
- No apto para tareas de generacion de texto, razonamiento o agentes; su unico proposito es ASR.
- La fecha de creacion del repositorio (2026-12-09) y la falta de documentacion adicional impiden verificar el historial de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/csikasote/omniASR-CTC-300m-Zulu-ORIG-with-ENG
- Repositorio OmniLingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
- No se han encontrado otros enlaces relevantes (papers, blogs o demos) en la busqueda web disponible.
