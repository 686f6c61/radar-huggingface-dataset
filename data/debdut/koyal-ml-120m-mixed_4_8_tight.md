# debdut/koyal-ml-120m-mixed_4_8_tight

## Resumen

koyal-ml-120m-mixed_4_8_tight es un modelo de reconocimiento automatico del habla (ASR) en malayalam, convertido y cuantizado por el usuario debdut a partir del modelo original adalat-ai/koyal-ml-120m-1.0. Se trata de un modelo hibrido Conformer con decodificacion TDT-CTC (Token-and-Duration Transducer combinada con Connectionist Temporal Classification) de 17 capas, dimension de modelo 512 y 80 canales mel, con striding x4 y duraciones discretas de 0 a 4.

El modelo esta orientado a transcripcion offline de audio mono a 16 kHz, preserva ortografia rica (puntuacion y numerales en escritura malayalam) y emplea decodificacion TDT voraz (greedy). Su relevancia practica radica en el reducido coste de despliegue: 105,1 MB en disco, carga en 0,10 s, pico de memoria de 687,7 MB y un RTFx de 140,3x, lo que lo hace apto para entornos con recursos limitados o procesamiento por lotes de gran volumen.

La model card reporta un WER global del 14,17 % y un CER del 1,98 % en el conjunto de evaluacion del autor. No se dispone de informacion sobre licencia, composicion del dataset de entrenamiento ni proceso de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 37.686.718 (metadatos del Hub); la model card no desglosa el recuento |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | cuantizacion mixta 4/8 bits (segun el sufijo "mixed_4_8_tight"); no se detalla el esquema exacto |
| Idiomas soportados | malayalam (escritura malayalam) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada de audio | offline, mono, 16 kHz |
| Tamano en disco | 105,1 MB |
| Pico de memoria | 687,7 MB |
| Tiempo de carga | 0,10 s |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer hibrida con cabecera TDT-CTC. El Conformer combina bloques de auto-atencion con convoluciones para capturar dependencias locales y globales en la secuencia de espectrogramas mel (80 canales). La cabecera hibrida TDT-CTC predice tanto tokens como duraciones (0-4), lo que permite emitir varios frames por token y reducir la longitud de la secuencia decodificada; la decodificacion es voraz (greedy). El encoder aplica striding x4 sobre la entrada.

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en ASR). El modelo es una conversion cuantizada del original adalat-ai/koyal-ml-120m-1.0, con cuantizacion mixta 4/8 bits que reduce el peso a 105,1 MB.

## Capacidades

- Transcripcion de voz a texto en malayalam, offline, con audio mono a 16 kHz.
- Decodificacion TDT greedy con prediccion conjunta de tokens y duraciones.
- Preservacion de ortografia rica: puntuacion y numerales en escritura malayalam.
- Eficiencia computacional: RTFx de 140,3x y pico de memoria inferior a 700 MB.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision, audio generativo).
- No se documenta capacidad multilingue: solo malayalam.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en malayalam: el modelo procesa audio mono a 16 kHz y genera texto con puntuacion, adecuado para volcar conversaciones grabadas a texto para analisis posterior.
- Subtitulado y archivado de contenido audiovisual en malayalam: con un RTFx de 140,3x, permite transcribir horas de audio en minutos en una sola GPU o incluso CPU.
- Procesamiento por lotes en entornos con recursos limitados: el pico de memoria de 687,7 MB y el tamano de 105,1 MB permiten ejecutar el modelo en servidores pequenos o dispositivos edge.
- Sistemas de accesibilidad para hablantes de malayalam: dictado y conversion de voz a texto en aplicaciones de escritorio o moviles con requisitos de memoria reducidos.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de grabaciones para construir indices de texto consultables.
- Evaluacion comparativa de ASR en malayalam: el modelo sirve como linea base ligera frente a modelos mas grandes, con metricas reportadas de WER 14,17 % y CER 1,98 %.
- Integracion en pipelines de datos: al cargar en 0,10 s, es viable instanciarlo bajo demanda en funciones serverless o workers efimeros.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER global | 14,17 % |
| CER global | 1,98 % |
| RTFx | 140,3x |
| Tamano en disco | 105,1 MB |
| Tiempo de carga | 0,10 s |
| Pico de memoria | 687,7 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Las metricas anteriores proceden de la model card del autor y no se detalla el conjunto de evaluacion ni el idioma exacto de las pruebas mas alla de malayalam.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pico de memoria reportado es de 687,7 MB, por lo que cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso CPU; no se requieren aceleradores de datacenter como A100 o H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas.
- Opciones de despliegue: la model card muestra el uso mediante el binario KoyalBench (swift/IndicFlexBench) y descarga con hf download; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR Conformer).
- Latencia y throughput estimados: RTFx de 140,3x reportado por el autor; la latencia absoluta no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-ml-120m-mixed_4_8_tight | 37.686.718 (metadatos Hub) | no disponible | WER 14,17 %, CER 1,98 %, RTFx 140,3x | no disponible | Hugging Face |
| adalat-ai/koyal-ml-120m-1.0 | no disponible | no disponible | no disponible | no disponible | Hugging Face (origen de la conversion) |

No se dispone de informacion sobre otros modelos comparables de ASR en malayalam en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta la composicion del dataset de entrenamiento.
- Riesgo de alucinacion: como todo modelo ASR, puede producir transcripciones incorrectas o inventar texto en audio ruidoso; el WER del 14,17 % implica un margen de error significativo.
- Limitaciones de contexto o idioma: solo soporta malayalam en escritura malayalam; no hay soporte multilingue documentado.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor original.
- Caveats para produccion: la cuantizacion mixta 4/8 bits puede degradar la precision frente al modelo original; no se reporta comparativa de WER entre el original y la version cuantizada. El binario de evaluacion (KoyalBench) es especifico del autor y no se documenta una API estandar.
- El modelo es de solo transcripcion (ASR); no genera texto libre ni soporta instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/koyal-ml-120m-mixed_4_8_tight
- Modelo original: https://huggingface.co/adalat-ai/koyal-ml-120m-1.0
