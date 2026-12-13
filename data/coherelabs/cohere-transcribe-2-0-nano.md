# CohereLabs/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos desarrollado por Cohere y Cohere Labs. Con 456 millones de parametros, es la variante compacta de Cohere Transcribe 2 y esta disenado para transcripcion multilingue en 14 idiomas, con deteccion automatica de idioma, marcas de tiempo a nivel de palabra y capacidad de alineacion forzada. Su licencia Apache 2.0 y su tamano reducido lo hacen especialmente atractivo para despliegues en produccion con requisitos de latencia y coste ajustados.

La arquitectura es un encoder-decoder basado en Conformer: un encoder FastConformer con rotary position embeddings, normalizacion QK, SwiGLU y RMSNorm extrae representaciones acusticas, mientras que un decoder Transformer ligero con grouped-query attention genera los tokens. Dos cabezas auxiliares sobre el encoder se encargan de la temporizacion de palabras con una resolucion de 10 ms. El modelo acepta audio en forma de onda que se convierte a espectrograma log-Mel, con remuestreo automatico a 16 kHz y conversion a mono.

La relevancia actual del modelo radica en que supera a la version anterior de Cohere (cohere-transcribe-03-2026) en promedio en los 14 idiomas con una cuarta parte de los parametros. Ofrece modos de transcripcion verbatim (conserva muletillas y repeticiones) o limpia, lo que cubre tanto casos de analisis linguistico fino como de subtitulado y documentacion. Su integracion nativa en Transformers a partir de la version 5.27.0 simplifica su adopcion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder-decoder (FastConformer + Transformer decoder) |
| Parametros totales | 456.018.823 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio dividido automaticamente en segmentos de 35 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer encoder-decoder. El encoder es un FastConformer que incorpora rotary position embeddings, normalizacion QK, activaciones SwiGLU y RMSNorm para extraer representaciones acusticas robustas. El decoder es un Transformer ligero con grouped-query attention que genera los tokens de transcripcion. Sobre el encoder se anaden dos cabezas pequenas que predicen la temporizacion de las palabras con una resolucion de 10 ms, aprovechando la misma pasada del encoder que se usa para transcribir.

El entrenamiento se realizo desde cero con un objetivo supervisado de entropia cruzada sobre los tokens de salida. Para las cabezas de marcas de tiempo se utilizo Bayes-risk CTC y entropia cruzada binaria. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta disenado para procesar audio de entrada como forma de onda convertida a espectrograma log-Mel, con remuestreo automatico a 16 kHz y promedio de canales a mono cuando el audio es multicanal.

## Capacidades

- Transcripcion automatica del habla en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino mandarin.
- Deteccion automatica del idioma hablado, con opcion de fijar manualmente el idioma mediante codigo.
- Generacion de marcas de tiempo a nivel de palabra con resolucion de 10 ms.
- Alineacion forzada (forced alignment) para sincronizar transcripciones con audio.
- Dos modos de transcripcion: verbatim (conserva muletillas y repeticiones) y limpia.
- Procesamiento de audio de mas de 35 segundos mediante division automatica en puntos de silencio y reensamblado mediante indices de fragmento.
- Entrada flexible: rutas de archivo, URLs o arrays de audio a 16 kHz mono, asi como listas de los mismos.
- Decodificacion greedy por defecto, con opcion de beam search mediante el parametro `num_beams`.

## Casos de uso

- Subtitulado y transcripcion de video a gran escala: el modelo genera marcas de tiempo a nivel de palabra con resolucion de 10 ms, lo que permite crear subtitulos sincronizados automaticamente en 14 idiomas sin necesidad de un alineador externo.
- Actas y minutas de reuniones: con el modo verbatim se conservan las intervenciones tal como se pronuncian, y el modo limpio permite generar resumenes legibles; la division automatica en segmentos de 35 segundos facilita el procesamiento de reuniones largas.
- Atencion al cliente basada en voz: el modelo puede transcribir llamadas en tiempo real o en diferido en varios idiomas, con deteccion automatica del idioma para enrutar la conversacion al agente o al sistema de analisis adecuado.
- Analisis linguistico y de calidad de transcripcion: la alineacion forzada y el modo verbatim permiten estudiar pausas, repeticiones y muletillas en corpus orales, util para investigacion en linguistica y en evaluacion de sistemas ASR.
- Generacion de subtitulos para accesibilidad en plataformas educativas: la licencia Apache 2.0 y el tamano de 456 M permiten desplegar el modelo en infraestructura propia sin costes de licencia, transcribiendo clases y seminarios en varios idiomas.
- Indexacion y busqueda de archivos de audio: al producir transcripciones con marcas de tiempo, el modelo permite construir indices buscables sobre archivos de audio y saltar al instante exacto donde se pronuncia un termino.
- Documentacion clinica o legal dictada: el modo limpio y la deteccion de idioma facilitan la transcripcion de dictados en entornos multilingues, con la posibilidad de revisar la transcripcion verbatim para verificar fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo supera a cohere-transcribe-03-2026 en promedio en los 14 idiomas con una cuarta parte de sus parametros, pero no se proporcionan cifras concretas de WER ni de otros benchmarks en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 456 M de parametros, en precision fp16 requiere aproximadamente 1 GB de VRAM para los pesos, mas el espacio necesario para activaciones y buffers de audio; en fp32 serian unos 1,8 GB.
- GPU recomendadas: el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070, RTX 4080 y RTX 4090. Para despliegues de alto rendimiento se pueden usar A100, H100 o L40S, aunque no son necesarias para inferencia individual.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 2-4 GB de VRAM libre, y tambien puede ejecutarse en CPU para transcripciones puntuales.
- Opciones de despliegue: Transformers (version 5.27.0 o superior, con Python 3.11+), y para servicio en linea o inferencia por lotes de alto rendimiento la model card remite a una seccion de serving no detallada en la informacion disponible. No se confirma soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto audio | Licencia | Marcas de tiempo | Alineacion forzada |
|---|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano | 456 M | 14 | segmentos de 35 s | Apache 2.0 | si (10 ms) | si |
| cohere-transcribe-2.0 | no disponible | 14 | no disponible | no disponible | si | si |
| cohere-transcribe-03-2026 | no disponible (4x mayor) | 14 | no disponible | no disponible | no disponible | no disponible |

La model card indica que cohere-transcribe-2.0-nano supera en promedio a cohere-transcribe-03-2026 en los 14 idiomas con una cuarta parte de sus parametros. No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos del modelo en la informacion disponible; como todo sistema ASR, puede presentar diferencias de rendimiento entre acentos, dialectos y variedades regionales dentro de cada idioma.
- Riesgo de alucinacion: los modelos ASR pueden generar texto que no corresponde al audio en condiciones de ruido, silencios largos o audio de baja calidad; se recomienda validacion en dominios criticos.
- Limitacion de contexto: el audio se divide automaticamente en segmentos de 35 segundos, lo que puede afectar a la coherencia en transcripciones de audio muy largo con cambios de hablante frecuentes.
- Cobertura limitada a 14 idiomas; no se garantiza un rendimiento uniforme en todos ellos ni en variantes dialectales no representadas en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los datasets de audio utilizados en produccion para cumplir con normativas de privacidad y proteccion de datos.
- No se especifican en la informacion disponible los requisitos exactos de version de Transformers para todas las funcionalidades (marcas de tiempo, alineacion forzada) ni el soporte en frameworks de serving de alto rendimiento.
- El modelo no realiza diarizacion de hablantes (no se menciona esta capacidad en la informacion disponible), por lo que en conversaciones multi-hablante la transcripcion no atribuye turnos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [Cohere Transcribe 2 (modelo hermano mayor)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [Cohere Transcribe 03-2026 (version anterior)](https://huggingface.co/CohereLabs/cohere-transcribe-03-2026)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0)
- [Cohere](https://cohere.com)
- [Cohere Labs](https://cohere.com/research)
