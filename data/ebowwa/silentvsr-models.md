# ebowwa/silentvsr-models

## Resumen

SilentVSR-models es un repositorio de modelos de reconocimiento visual del habla (Visual Speech Recognition, VSR), tambien conocido como lectura de labios automatica, publicado por el usuario ebowwa en Hugging Face. El repositorio empaqueta pesos convertidos al formato CoreML de Apple, derivados de los modelos base AD1TEYA/lip-reading-model y aaahmet/silent-lip-reader-model, y esta orientado a la inferencia local en dispositivos Apple mediante el framework CoreML. La tarea que resuelve es la transcripcion de habla a partir unicamente de la senal visual de la boca y el rostro, sin audio, lo que lo hace util en escenarios con ruido extremo, audio ausente o requisitos de privacidad.

El modelo se etiqueta como pipeline de reconocimiento automatico del habla y emplea decodificacion CTC sobre representaciones visuales, con soporte declarado unicamente para ingles. El repositorio ocupa 1,1 GB y esta bajo licencia MIT, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. No se dispone de informacion publica sobre arquitectura exacta, numero de parametros, longitud de contexto ni volumen de entrenamiento en la informacion proporcionada.

Su relevancia actual radica en la conversion a CoreML, que permite ejecutar lectura de labios en hardware Apple (Apple Silicon y Neural Engine) sin depender de GPU dedicadas, un nicho poco cubierto por los modelos VSR habituales, que suelen distribuirse en PyTorch. No obstante, la ausencia de benchmarks publicados, de documentacion tecnica detallada y de descargas o likes hace que deba evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de lectura de labios; decodificacion CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos cuantizados en formato CoreML (el tag indica base_model:quantized); niveles concretos no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | CoreML (.mlmodel / .mlpackage); repo de 1,1 GB |
| Modalidad de entrada | video o secuencia de fotogramas faciales (visual, sin audio) |
| Tarea | reconocimiento visual del habla (VSR) / lectura de labios |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Modelos base | AD1TEYA/lip-reading-model, aaahmet/silent-lip-reader-model |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. Por las etiquetas del repositorio (visual-speech-recognition, lip-reading, ctc, auto-avsr) y por la naturaleza de la tarea, se trata de un modelo que procesa secuencias de fotogramas del rostro o de la region bucal y emite una secuencia de caracteres mediante decodificacion CTC (Connectionist Temporal Classification), el esquema habitual en reconocimiento de habla sin alineamiento forzado. El prefijo "auto-avsr" sugiere vinculacion con la linea de trabajo Auto-AVSR (audio-visual speech recognition), aunque no se confirma que el modelo utilice audio en inferencia: las etiquetas indican entrada puramente visual.

El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO. Tampoco se detalla el proceso de conversion a CoreML ni las tecnicas de cuantizacion aplicadas mas alla de la etiqueta generica de modelo cuantizado. Cualquier afirmacion sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, destilacion) careceria de respaldo en la informacion disponible y por tanto se omite.

## Capacidades

- Reconocimiento visual del habla: transcripcion de palabras a partir de video del rostro, sin necesidad de pista de audio.
- Decodificacion CTC: genera secuencias de caracteres alineadas temporalmente con los fotogramas de entrada.
- Inferencia en dispositivo: los pesos en formato CoreML permiten ejecucion local en hardware Apple con Neural Engine.
- Funcionamiento en entornos silenciosos o con ruido: al prescindir del audio, es robusto frente a contaminacion acustica.
- Privacidad por diseno: el procesamiento puede realizarse sin enviar video a servidores externos.
- Idiomas: unicamente ingles segun los metadatos.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multimodales adicionales (vision general, audio, thinking mode): no disponibles; la unica modalidad es el habla visual.

## Casos de uso

- Transcripcion en entornos con ruido extremo: en plantas industriales, aeropuertos o recintos deportivos donde el audio es ininteligible, el modelo puede recuperar el contenido hablado a partir del video del rostro, complementando o sustituyendo al ASR acustico.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos a partir de la articulacion labial en retransmisiones donde no existe pista de audio limpia o esta desincronizada.
- Comunicaciones seguras y privadas: al ejecutarse en CoreML sobre dispositivo local, permite transcribir conversaciones sin transmitir video a la nube, adecuado para entornos con requisitos de confidencialidad.
- Analisis forense de video: recuperacion de contenido verbal en grabaciones de vigilancia sin audio o con audio degradado, siempre que la calidad del plano facial sea suficiente.
- Interfaces hombre-maquina sin voz: control por lectura de labios en espacios donde hablar esta prohibido o el audio no es practico (bibliotecas, salas de reunion silenciosas, entornos con ruido de fondo constante).
- Prototipado rapido en macOS/iOS: gracias a la conversion CoreML, un desarrollador puede integrar lectura de labios en una app Apple en horas, sin infraestructura de GPU dedicada, para validar producto antes de invertir en modelos mayores.
- Investigacion en VSR: como punto de partida cuantizado y ligero para experimentos de comparacion o ajuste fino sobre los modelos base AD1TEYA y aaahmet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de WER (Word Error Rate), CER ni comparaciones con otros sistemas VSR, y cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que no existen evaluaciones de la comunidad que puedan citarse.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser formato CoreML, la inferencia se ejecuta en memoria unificada de Apple Silicon o en GPU/Neural Engine del dispositivo, no en VRAM de GPU discreta.
- GPU recomendadas: hardware Apple con Neural Engine (serie M1/M2/M3/M4 y equivalentes en iPhone/iPad); no aplica a GPU NVIDIA/AMD en su formato actual.
- Cabe en GPU de consumo: si, en el ecosistema Apple; para GPU de consumo x86 seria necesario reconvertir los pesos a otro runtime (PyTorch/ONNX), lo que no esta documentado en el repositorio.
- Opciones de despliegue: CoreML (Core ML Tools, Vision framework en iOS/macOS); no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo VSR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilentVSR-models (este) | VSR (lectura de labios), solo ingles | no disponible | no disponible | MIT | Gated en Hugging Face, CoreML |
| AD1TEYA/lip-reading-model | VSR | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| aaahmet/silent-lip-reader-model | VSR | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Auto-AVSR (referencia academica) | AVSR (audio+video) | no disponible en esta ficha | no disponible | no disponible | Repositorio de investigacion |

La comparacion cuantitativa no es posible con la informacion disponible: no se han publicado parametros, contexto ni metricas de ninguno de los modelos citados. La principal diferencia de SilentVSR-models frente a sus modelos base es el empaquetado en CoreML y la cuantizacion, orientados a despliegue en dispositivo Apple.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad (WER/CER) que permita estimar su rendimiento real.
- Dependencia de la calidad visual: el rendimiento cae drasticamente con oclusiones de la boca, angulos de camara desfavorables, mala iluminacion, baja resolucion o movimiento.
- Solo ingles: no admite otros idiomas, lo que limita su uso en el mercado hispanohablante sin reentrenamiento.
- Sesgos potenciales: al derivar de modelos base sin documentacion de dataset, se desconocen sesgos demograficos (edad, etnia, genero) en la precision de lectura de labios.
- Riesgo de alucinacion: la decodificacion CTC puede producir transcripciones plausibles pero incorrectas cuando la senal visual es ambigua; no debe usarse como unica fuente en contextos criticos.
- Licencia MIT declarada, pero acceso restringido: es necesario aceptar condiciones en Hugging Face; conviene verificar que las condiciones del gate no impongan restricciones adicionales al uso comercial.
- Procedencia incierta: el autor no documenta el proceso de entrenamiento ni la conversion; los modelos base podrian tener sus propias licencias no reflejadas.
- Madurez baja: 0 descargas y 0 likes indican ausencia de validacion por la comunidad; no recomendable en produccion sin evaluacion propia.
- Formato CoreML: no es directamente portable a servidores x86/NVIDIA sin conversion adicional no documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ebowwa/silentvsr-models
- Modelo base AD1TEYA/lip-reading-model: https://huggingface.co/AD1TEYA/lip-reading-model
- Modelo base aaahmet/silent-lip-reader-model: https://huggingface.co/aaahmet/silent-lip-reader-model
