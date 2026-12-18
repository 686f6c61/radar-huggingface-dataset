# debdut/bhatiyali-gguf-mixed_4_8_tight

## Resumen

Bhatiyali 120M (GGUF Mixed 4/8 Tight) es una cuantizacion en formato GGUF del modelo `kazalbrur/bangla-asr-conformer-120m-dialects`, un sistema de reconocimiento automatico del habla (ASR) de arquitectura Conformer-CTC con 121,5 millones de parametros, especializado en bengali (`bn`) y sus dialectos regionales. Lo publica el usuario de Hugging Face `debdut` como artefacto listo para `transcribe-cpp`, una implementacion en C++ orientada a inferencia local de bajo consumo.

El modelo resuelve la transcripcion de audio en bengali en entornos con recursos limitados: el archivo GGUF ocupa 113,6 MB en disco, carga en 0,16 s y alcanza un RTFx de 4,9 (es decir, transcribe unas 4,9 veces mas rapido que el tiempo real). Su mezcla de cuantizacion `Q4_K` en las capas feed-forward y `Q8_0` en las capas de atencion busca un equilibrio entre tamano y precision, con un WER global del 16,45 % y un CER del 6,51 % sobre el conjunto de evaluacion del autor.

Es relevante ahora porque demuestra un patron de despliegue de ASR en el borde (edge) para idiomas de bajos recursos: un modelo de 120M comprimido a ~114 MB que puede ejecutarse en CPU sin GPU dedicada, algo poco habitual para modelos de voz con cobertura dialectal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC (encoder Conformer con cabeza CTC) |
| Parametros totales | 121.519.745 (~121,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | GGUF mixta: `Q4_K` en FFN y `Q8_0` en atencion |
| Idiomas soportados | Bengali / Bangla (`bn`) y dialectos regionales |
| Licencia | no disponible |
| Formato de pesos | GGUF (original upstream presumiblemente safetensors; no confirmado) |

## Arquitectura y entrenamiento

La arquitectura es un Conformer-CTC, un encoder de tipo transformer convolucional (Conformer) entrenado con funcion de perdida CTC para transcripcion de voz sin necesidad de alineamientos forzados. El modelo upstream, `kazalbrur/bangla-asr-conformer-120m-dialects`, esta orientado a bengali con variacion dialectal, lo que explica que la evaluacion reportada se desglose por idioma (`bn`).

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, el uso de tecnicas de aumento de datos o de ajuste fino adicional. La innovacion destacable de esta ficha concreta es la estrategia de cuantizacion mixta: se mantienen las capas de atencion en `Q8_0` (mas sensibles a la perdida de precision) mientras que las capas FFN, mas redundantes, se comprimen a `Q4_K`, logrando 113,6 MB de disco con un impacto medido de WER del 16,45 % y CER del 6,51 %. El artefacto esta empaquetado para `transcribe-cpp`, lo que permite inferencia nativa en C++ sin dependencias de Python.

## Capacidades

- Transcripcion de voz a texto (ASR) en bengali y dialectos regionales.
- Salida a nivel de caracter o palabra mediante cabeza CTC (no se especifica el tokenizador concreto).
- Inferencia en CPU mediante `transcribe-cpp`, con tiempos de carga muy bajos (0,16 s).
- Procesamiento rapido: RTFx de 4,9 sobre el benchmark del autor.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo de pensamiento.
- Capacidad multilingue limitada a bengali (`bn`); no hay evidencia de soporte de otros idiomas.
- No se documenta deteccion de hablante, puntuacion automatica ni marcas de tiempo a nivel de palabra.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en bengali: el modelo puede procesar grabaciones de audio completas en CPU con un RTFx de 4,9, lo que permite transcribir llamadas de varios minutos en segundos y alimentar sistemas de analitica o control de calidad.
- Subtitulado y archivado de contenido audiovisual en bengali: al ocupar solo 113,6 MB y cargar en 0,16 s, es viable integrarlo en pipelines de procesamiento por lotes en servidores sin GPU.
- Asistentes de voz en el borde para hablantes de bengali: su tamano reducido permite desplegarlo en dispositivos con poca memoria (Raspberry Pi, moviles o portatiles modestos) para dictado o comandos por voz.
- Investigacion linguistica sobre dialectos bengalies: el modelo upstream esta entrenado especificamente para dialectos regionales, por lo que sirve para transcribir corpus dialectales y estudiar variacion fonetica.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo casi real de conversaciones o clases en bengali, con latencia baja gracias al RTFx.
- Integracion en aplicaciones de notas de reunion para equipos bengaliparlantes: transcripcion local sin enviar audio a servicios en la nube, lo que reduce riesgos de privacidad y costes de API.
- Evaluacion comparativa de cuantizaciones GGUF: al ser un artefacto `mixed_4_8_tight`, sirve como referencia para medir el impacto de la cuantizacion mixta frente a variantes uniformes en tareas ASR.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Metrica | Valor |
|---|---|
| Tamano en disco | 113,6 MB |
| Memoria pico | no disponible |
| Tiempo de carga | 0,16 s |
| RTFx | 4,9 |
| WER global | 16,45 % |
| CER global | 6,51 % |
| WER / CER por idioma (`bn`) | 16,45 % / 6,51 % |

No se han publicado resultados de benchmarks comparativos (por ejemplo, frente a Whisper o wav2vec2) en la informacion disponible. Tampoco se especifica el conjunto de evaluacion utilizado para calcular WER y CER.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el modelo cabe holgadamente en menos de 1 GB de VRAM dado su tamano de 113,6 MB en disco.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (GTX 1050, RTX 3060, RTX 4090, etc.), aunque el diseno apunta a ejecucion en CPU.
- Opciones de despliegue: `transcribe-cpp` (formato nativo del artefacto); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que esos motores estan orientados a LLM y no a modelos ASR Conformer-CTC.
- Latencia y throughput: RTFx de 4,9 y tiempo de carga de 0,16 s segun el autor; no se especifica la CPU o GPU empleada en la medicion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como referencia estructural, los modelos ASR comparables en tamano serian variantes de wav2vec2-base (~95M), Whisper small (~244M) o Whisper base (~74M), pero no se han publicado metricas de esta ficha frente a ellos, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo upstream (`kazalbrur/bangla-asr-conformer-120m-dialects`) antes de desplegarlo en produccion.
- Cobertura linguistica restringida a bengali (`bn`) y dialectos; no apto para otros idiomas.
- WER del 16,45 % implica una tasa de error considerable para aplicaciones sensibles (transcripcion legal, medica o financiera); conviene revisar humano en esos casos.
- Riesgo de alucinacion o transcripcion erronea en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento.
- No se documenta el conjunto de evaluacion ni las condiciones acusticas del benchmark, por lo que el WER real en produccion puede diferir.
- La cuantizacion mixta `Q4_K`/`Q8_0` introduce perdida de precision respecto al modelo original; no se publica la comparativa de WER entre la version cuantizada y la version upstream.
- Dependencia de `transcribe-cpp`: no hay soporte documentado en otros motores, lo que limita la portabilidad.
- No se documentan marcas de tiempo, puntuacion ni diarizacion de hablantes; si se necesitan, habra que anadirlas en postprocesado.
- Fecha de creacion del repositorio en 2026-12-18 y 0 descargas / 0 likes: artefacto muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/bhatiyali-gguf-mixed_4_8_tight
- Modelo upstream: https://huggingface.co/kazalbrur/bangla-asr-conformer-120m-dialects
- No se han encontrado otros enlaces (papers, blogs, repositorios de `transcribe-cpp` o demos) en la informacion proporcionada.
