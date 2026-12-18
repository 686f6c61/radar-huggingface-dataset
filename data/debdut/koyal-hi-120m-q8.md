# debdut/koyal-hi-120m-q8

## Resumen

koyal-hi-120m-q8 es una version cuantizada a 8 bits del modelo de reconocimiento automatico del habla (ASR) `adalat-ai/koyal-hi-120m-1.0`, publicada por el usuario debdut en Hugging Face. Se trata de un modelo especializado en transcripcion de audio en hindi (escritura devanagari), disenado para inferencia offline sobre audio mono de 16 kHz. Su arquitectura es un hibrido Conformer con decodificacion TDT-CTC, con 17 capas y una dimension de modelo de 512.

El modelo resuelve la transcripcion de voz a texto en hindi con preservacion de ortografia rica (puntuacion y numerales), y destaca por su reducido coste de despliegue: 146,4 MB en disco, 542 MB de memoria pico y un tiempo de carga de 0,10 s, con un RTFx de 126,1x. Es relevante para escenarios de ASR en produccion o en dispositivos con recursos limitados donde se necesite transcripcion en hindi sin depender de servicios en la nube.

El nombre del repositorio indica 120M, pero los metadatos del Hub reportan 48.008.638 parametros en los pesos completos, una discrepancia que conviene tener en cuenta al estimar requisitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 48.008.638 (segun metadatos del Hub; el nombre del repo indica 120M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | Q8 (8 bits) |
| Idiomas soportados | Hindi (devanagari) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer hibrida con decodificacion TDT-CTC (Token-and-Duration Transducer combinado con Connectionist Temporal Classification). Consta de 17 capas con d_model=512, extraccion de caracteristicas con 80 bancos de filtros mel, factor de reduccion temporal (striding) de x4 y un rango de duraciones de 0 a 4. La decodificacion TDT greedy permite emitir tokens junto con su duracion, lo que reduce el coste computacional frente a decodificacion autoregresiva clasica.

No se dispone de informacion sobre el numero de tokens de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo original es `adalat-ai/koyal-hi-120m-1.0`, y esta version ha sido convertida y cuantizada a 8 bits, preservando las capacidades de decodificacion TDT greedy, el procesamiento offline de audio mono a 16 kHz y la ortografia rica con puntuacion y numerales.

## Capacidades

- Reconocimiento automatico del habla en hindi (devanagari) sobre audio mono de 16 kHz en modo offline.
- Decodificacion TDT greedy con emision conjunta de tokens y duraciones.
- Preservacion de ortografia rica: puntuacion y numerales en la transcripcion.
- Inferencia de bajo coste: 0,10 s de carga, 542 MB de memoria pico y RTFx de 126,1x.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.
- No dispone de capacidades de vision, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingue limitada al hindi; no se declaran otros idiomas.

## Casos de uso

- Transcripcion de reuniones y llamadas en hindi: el modelo procesa audio mono de 16 kHz en modo offline con un RTFx de 126,1x, lo que permite transcribir horas de audio en minutos y sin conexion a servicios externos.
- Subtitulado y generacion de actas para medios en hindi: la preservacion de puntuacion y numerales facilita generar transcripciones legibles listas para publicacion o archivado.
- Atencion al cliente con voz en hindi: puede integrarse en pipelines de call centers para transcribir llamadas y alimentar sistemas de analisis de calidad o busqueda de texto completo.
- Aplicaciones moviles o embebidas sin conectividad: con 146,4 MB en disco y 542 MB de memoria pico, cabe en dispositivos con recursos limitados y permite dictado o notas de voz en hindi completamente offline.
- Accesibilidad y dictado por voz: transcripcion en tiempo real o diferida para usuarios que necesiten escribir en hindi mediante voz, con coste de inferencia minimo.
- Generacion de datasets etiquetados: transcripcion masiva de corpus de audio en hindi para construir conjuntos de datos de entrenamiento o evaluacion de otros modelos.
- Sistemas de busqueda y recuperacion sobre audio: indexar contenido hablado en hindi convirtiendo primero el audio a texto con este modelo y despues aplicando busqueda textual.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los de la model card:

| Metrica | Valor |
|---|---|
| WER (Word Error Rate) | 7,69% |
| CER (Character Error Rate) | 1,89% |
| RTFx | 126,1x |
| Tamano en disco | 146,4 MB |
| Tiempo de carga | 0,10 s |
| Memoria pico | 542,0 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB segun la memoria pico reportada (542 MB) para la version Q8; el modelo es muy ligero.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Funciona correctamente en RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: la model card muestra un flujo con `hf download` y un binario `KoyalBench` (Swift/IndicFlexBench). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: RTFx de 126,1x, es decir, procesa audio aproximadamente 126 veces mas rapido que tiempo real; tiempo de carga de 0,10 s.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa rigurosa con modelos alternativos de ASR en hindi (parametros, contexto, rendimiento y licencia de los candidatos no estan disponibles). Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo original `adalat-ai/koyal-hi-120m-1.0` antes de desplegarlo en produccion.
- Idioma unico: solo soporta hindi (devanagari); no es adecuado para otros idiomas ni para mezcla de idiomas sin evaluacion previa.
- Entrada restringida: requiere audio mono de 16 kHz; audio estereo, otras frecuencias de muestreo o formatos no conformes pueden degradar el WER.
- Discrepancia de parametros: el nombre del repositorio indica 120M pero los metadatos del Hub reportan 48.008.638 parametros; conviene validar el tamano real antes de planificar recursos.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede producir errores en audio con ruido, acentos marcados o vocabulario tecnico; el WER de 7,69% implica un margen de error no despreciable en entornos ruidosos.
- Sin soporte de agentes ni tool calling: no debe usarse para tareas de razonamiento, generacion de codigo o conversacion; su ambito es exclusivamente la transcripcion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- Documentacion de despliegue limitada: el flujo de uso mostrado depende de un binario especifico (KoyalBench) y de un endpoint local, sin integraciones estandar documentadas.

## Enlaces

- [Hugging Face: debdut/koyal-hi-120m-q8](https://huggingface.co/debdut/koyal-hi-120m-q8)
- [Modelo original: adalat-ai/koyal-hi-120m-1.0](https://huggingface.co/adalat-ai/koyal-hi-120m-1.0)
