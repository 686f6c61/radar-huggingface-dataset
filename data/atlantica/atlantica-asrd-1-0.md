# atlantica/atlantica-asrd-1.0

## Resumen

Atlantica ASRD 1.0 es un modelo de reconocimiento automatico del habla (ASR) especializado en dariya marroqui y arabe, con soporte para code-switching natural entre dariya, frances e ingles. Lo desarrolla el equipo de Atlantica (atlantica.ma) como fine-tuning del checkpoint `mistralai/Voxtral-Mini-4B-Realtime-Arabic`, un modelo de 4.000 millones de parametros co-desarrollado por Mistral AI y el Ministerio de Transicion Digital y Reforma de la Administracion (MTNRA) de Marruecos. El modelo se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: la transcripcion de audio real marroqui, desde notas de voz de WhatsApp y llamadas telefonicas de 8 kHz hasta streaming en vivo con una latencia causal de 480 ms, preservando la mezcla linguistica propia del habla cotidiana (dariya en escritura arabe con terminos franceses en alfabeto latino). Frente a aproximaciones que transliteran foneticamente la dariya al frances, Atlantica mantiene la representacion nativa de cada variedad.

Es relevante para desarrolladores que construyen productos de voz para el mercado marroqui y el Magreb, donde los ASR genericos entrenados en arabe estandar fallan con la dariya coloquial. El modelo se ofrece tanto como pesos abiertos en Hugging Face como a traves de una API gestionada con precios en dirhams y compromiso de retencion cero de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Voxtral-Mini-4B-Realtime-Arabic) |
| Parametros totales | 4.000 millones (4B, segun el checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ary (dariya marroqui), ar (arabe), fr (frances), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |
| Modalidades de entrada | audio (wav, mp3, ogg, m4a, webm, flac; PCM16 16 kHz mono en streaming) |
| Latencia de streaming | 480 ms causal |
| Tamano maximo de fichero (batch) | 25 MB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se sabe que es un fine-tuning del checkpoint `mistralai/Voxtral-Mini-4B-Realtime-Arabic`, que pertenece a la familia Voxtral de Mistral AI, orientada a audio en tiempo real. El sufijo "Realtime" del checkpoint base indica soporte de procesamiento causal por streaming, coherente con la latencia de 480 ms declarada. No se especifican el numero de tokens de entrenamiento, la composicion del dataset de fine-tuning ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la preservacion del code-switching dariya-frances en linea: el modelo emite dariya en escritura arabe y los terminos franceses en alfabeto latino nativo, en lugar de transliterar foneticamente la dariya al frances. La model card tambien reporta cero alucinaciones en trampas de silencio y ruido (ruido blanco, ruido rosa, tono de llamada y silencio), un problema frecuente en modelos ASR de gran tamano.

## Capacidades

- Transcripcion por lotes de audio en multiples formatos (wav, mp3, ogg, m4a, webm, flac) hasta 25 MB por fichero.
- Transcripcion en streaming en tiempo real via WebSocket, con frames PCM16 mono a 16 kHz y latencia causal de 480 ms.
- Reconocimiento de dariya marroqui coloquial, arabe estandar moderno, frances e ingles.
- Manejo de code-switching dariya-frances dentro de una misma emision, preservando la grafia nativa de cada variedad.
- Robustez ante audio telefonico de 8 kHz (calidad de llamada).
- Supresion de alucinaciones en segmentos sin habla (silencio, ruido, tonos).
- Salida en formato `verbose_json` ademas de texto plano.
- Compatibilidad con el SDK de OpenAI para transcripcion de audio (mismo esquema de endpoint).

## Casos de uso

- Transcripcion de notas de voz de WhatsApp: el modelo procesa ficheros de audio de mensajeria (ogg, m4a) hasta 25 MB, adecuado para el volumen tipico de una nota de voz y para el habla coloquial con mezcla de dariya y frances que predomina en ese canal.
- Atencion al cliente telefonica: con soporte de audio de 8 kHz y streaming a 480 ms, puede transcribir llamadas en tiempo real para agentes o sistemas de analitica, manteniendo la dariya nativa en lugar de forzar una transliteracion.
- Subtitulado en vivo de reuniones y eventos: la modalidad de streaming por WebSocket permite emitir deltas de transcripcion a medida que llega el audio, util para actas o subtitulos en entornos bilingues arabe-frances.
- Analitica de contact center: la transcripcion por lotes con `verbose_json` permite procesar grabaciones historicas para mineria de conversaciones, control de calidad y deteccion de motivos de llamada en el mercado marroqui.
- Asistentes de voz para aplicaciones locales: la API compatible con el SDK de OpenAI reduce la friccion de integracion en productos que ya usan ese esquema, y el modelo puede desplegarse con pesos abiertos bajo Apache 2.0.
- Investigacion linguistica sobre dariya: al preservar la grafia nativa y el code-switching, el modelo sirve para construir corpus transcritos de habla marroqui sin la perdida de informacion que introduce la transliteracion fonetica.
- Sistemas de dictado para profesionales bilingues: medicos, abogados o periodistas que alternan dariya y frances pueden dictar en su variedad natural y obtener una transcripcion que respeta ambas grafias.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto `asr-v0.1` (132 clips, NVIDIA L4). Menor tasa de error es mejor.

| Division del benchmark | Atlantica ASRD | Jais-ASR (5,7B) | Mejora |
|---|---:|---:|---:|
| Dariya marroqui, Casablanca (60 clips), WER | 44,9 % | 55,0 % | −10,1 pts |
| Dariya marroqui, Casablanca (60 clips), CER | 16,2 % | 20,6 % | −4,4 pts |
| Telefonia marroqui 8 kHz (12 clips), WER | 51,4 % | 64,0 % | −12,6 pts |
| Arabe estandar moderno, suelo (20 clips), CER | 1,7 % | 3,0 % | −1,3 pts |
| Trampas de alucinacion sin habla (6 clips) | 0,0 % (0/6) | 16,7 % (1/6) | −16,7 pts |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 4B parametros en precision completa requiere del orden de 8-10 GB solo para pesos, mas memoria para el encoder de audio y el estado de decodificacion; las cifras exactas no estan publicadas.
- GPU recomendadas: la model card menciona NVIDIA L4 como hardware de evaluacion. No se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende del formato de pesos y la cuantizacion, que no se detallan.
- Opciones de despliegue: la model card documenta el despliegue via API gestionada (`https://api.atlantica.ma/v1`) con endpoints compatibles con el SDK de OpenAI y WebSocket para streaming. No se mencionan vLLM, llama.cpp, Ollama ni TGI para los pesos abiertos.
- Latencia y throughput: latencia causal de streaming de 480 ms declarada. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlantica ASRD 1.0 | 4B (base) | ary, ar, fr, en | batch hasta 25 MB; streaming 480 ms | Apache 2.0 | Pesos en HF y API gestionada |
| Jais-ASR | 5,7B | arabe (principalmente) | no disponible | no disponible | no disponible |
| Voxtral-Mini-4B-Realtime-Arabic (base) | 4B | arabe | no disponible | Apache 2.0 | Pesos en HF |

La comparativa con Jais-ASR procede del bake-off publicado por el autor: Atlantica supera a Jais-ASR en WER y CER en dariya de Casablanca, telefonia 8 kHz y arabe estandar, y reduce las alucinaciones en trampas de silencio. No se dispone de comparativas con otros modelos ASR multilingues en la informacion proporcionada.

## Limitaciones y advertencias

- En ruido extremo de baja relacion senal-ruido (por ejemplo, mercados callejeros), la supresion agresiva de silencio puede devolver texto vacio; aplicar normalizacion de ganancia moderada o prefiltrado VAD mejora la recuperacion en grabaciones de campo ruidosas.
- Las tasas de error absolutas en dariya coloquial siguen siendo altas (WER del 44,9 % en Casablanca y 51,4 % en telefonia), por lo que no es adecuado para transcripcion de precision sin revision humana en esos dominios.
- El benchmark publicado es pequeno (132 clips) y esta limitado a Casablanca y telefonia; la generalizacion a otras regiones de Marruecos no esta documentada.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar coberturas de acentos, genero o edad.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero la API gestionada tiene condiciones propias (precio en MAD, retencion cero de datos) que conviene revisar antes de integrarla.
- El modelo esta orientado a audio; no procesa texto ni imagen. No hay informacion sobre cuantizacion ni formatos de pesos alternativos para despliegue local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlantica/atlantica-asrd-1.0
- Checkpoint base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-Arabic
- Web del equipo: https://atlantica.ma
- Playground de voz: https://atlantica.ma/playground/voice
- Documentacion de la API: https://atlantica.ma/api
- Space interactivo: https://huggingface.co/spaces/atlantica/atlantica-voice
- Registro CSA STAR: https://cloudsecurityalliance.org/star/registry/atlantica
- Contacto: contact@atlantica.ma
