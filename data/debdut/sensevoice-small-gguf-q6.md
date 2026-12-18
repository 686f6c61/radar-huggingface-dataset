# debdut/sensevoice-small-gguf-q6

## Resumen

SenseVoiceSmall (GGUF Q6) es una cuantización en formato GGUF del modelo de reconocimiento automático de voz FunAudioLLM/SenseVoiceSmall, publicada por el usuario debdut en Hugging Face. El modelo original emplea una arquitectura SAN-M (Self-Supervised Audio Network, variante de transformer para audio) con cabecera CTC para transcripción de voz, y esta conversión lo empaqueta en un único fichero GGUF de 198,1 MB con 919 tensores, verificado mediante `gguf.GGUFReader`.

La relevancia de esta ficha es acotada: se trata de una conversión de terceros, con 0 descargas y 0 likes en el momento de la consulta, sin model card detallada sobre el proceso de cuantización ni resultados de benchmarks propios. Su interés práctico radica en que permite ejecutar un modelo ASR multilingüe (chino, inglés, japonés, coreano y cantonés) en entornos con recursos limitados, siempre que el runtime de inferencia soporte la arquitectura `sensevoice`, que según la propia model card todavía no está implementada en `transcribe-cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAN-M (Self-Supervised Audio Network) con cabecera CTC; arquitectura `sensevoice` en GGUF |
| Parametros totales | 234.000.287 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K y Q8_0 (fichero publicado: Q6) |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja), coreano (ko), cantonés (yue) |
| Licencia | no disponible |
| Formato de pesos | GGUF (919 tensores, 198,1 MB en disco) |

## Arquitectura y entrenamiento

El modelo upstream, FunAudioLLM/SenseVoiceSmall, es un sistema de reconocimiento de voz basado en la arquitectura SAN-M con decodificación CTC (Connectionist Temporal Classification), orientado a transcripción de audio en varios idiomas asiáticos y en inglés. La conversión aquí publicada conserva esa arquitectura y la serializa en GGUF con cuantización Q6_K (y se menciona Q8_0 como alternativa), lo que reduce el peso en disco hasta 198,1 MB frente a los pesos originales.

No se dispone de información sobre el número de tokens o horas de audio empleados en el entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino supervisado o refuerzo. Tampoco se documenta en la model card ninguna innovación técnica adicional más allá de la propia arquitectura SAN-M CTC. La verificación realizada por el autor se limita a comprobar que el fichero GGUF se abre correctamente con `gguf.GGUFReader` y contiene 919 tensores; no se aportan métricas de calidad de transcripción tras la cuantización.

## Capacidades

- Reconocimiento automático de voz (ASR) en chino, inglés, japonés, coreano y cantonés.
- Transcripción de audio a texto mediante decodificación CTC.
- Soporte multilingüe limitado a los cinco idiomas indicados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta visión, audio generativo, modo thinking ni otras capacidades especiales.
- No se documenta detección de idioma, puntuación ni marcas de tiempo en esta conversión.

## Casos de uso

- Transcripción de reuniones y notas de voz en entornos de escritorio: al ocupar menos de 200 MB en disco, el modelo puede cargarse en portátiles sin GPU dedicada para convertir grabaciones cortas en texto.
- Subtitulado de vídeo en inglés o chino: integrado en un pipeline de procesamiento de audio, permite generar transcripciones que después se sincronizan como subtítulos.
- Procesamiento por lotes de archivos de audio en servidores pequeños: su tamaño reducido facilita ejecutar varias instancias en paralelo en máquinas con poca memoria.
- Prototipado de asistentes de voz multilingües: sirve como componente ASR en pruebas de concepto que cubran chino, inglés, japonés, coreano o cantonés.
- Indexación y búsqueda de contenido hablado: transcribir archivos de audio para alimentar un índice de búsqueda textual en aplicaciones internas.
- Evaluación de cuantizaciones GGUF para audio: útil para investigadores que quieran comparar la calidad de Q6 frente a los pesos originales en tareas de transcripción.
- Despliegue en dispositivos con recursos muy limitados: su huella de 198 MB lo hace candidato para entornos embebidos, siempre que exista un runtime compatible con la arquitectura `sensevoice`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica aportada por el autor es el tamaño en disco (198,1 MB) y la verificación estructural del GGUF (919 tensores). No hay datos de WER, CER ni comparativas de calidad tras la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con la cuantización Q6 (fichero de 198,1 MB más buffers de activación y audio).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada.
- Cabe en GPU consumer y también en CPU, dado el reducido tamaño del modelo.
- Opciones de despliegue: el autor indica que `transcribe-cpp` no soporta todavía la arquitectura `sensevoice`; no se documentan otros runtimes compatibles (llama.cpp, Ollama, vLLM, TGI) para esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall GGUF Q6 (esta ficha) | 234 M | no disponible | zh, en, ja, ko, yue | no disponible | GGUF vía Hugging Face (0 descargas) |
| FunAudioLLM/SenseVoiceSmall (upstream) | 234 M | no disponible | zh, en, ja, ko, yue | no disponible en esta ficha | Pesos originales en Hugging Face |
| Whisper small (referencia de la misma categoría) | ~244 M | 30 s de audio | multilingüe amplio | MIT | Amplia, múltiples runtimes |

La comparación con Whisper small es solo orientativa por tamaño y tarea; no se dispone de datos de rendimiento de esta conversión GGUF para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es una conversión de terceros (usuario debdut), no una publicación oficial de FunAudioLLM; la ficha no detalla el proceso de cuantización ni su impacto en la calidad.
- Sin resultados de benchmarks ni métricas de WER/CER tras la cuantización Q6.
- La licencia no está indicada en la información disponible; antes de uso comercial debe verificarse la licencia del modelo upstream.
- El soporte de runtimes es limitado: `transcribe-cpp` no soporta aún la arquitectura `sensevoice`, lo que restringe las opciones de despliegue.
- Cobertura lingüística acotada a cinco idiomas; no se documenta comportamiento en castellano.
- Riesgo de alucinación en transcripciones con audio ruidoso o fuera de dominio, habitual en modelos ASR, aunque no se cuantifica en esta ficha.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validación independiente.
- No se documenta longitud máxima de audio soportada, ni si el modelo incluye detección de idioma o puntuación.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/debdut/sensevoice-small-gguf-q6
- Modelo upstream: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Repositorio FunAudioLLM: https://github.com/FunAudioLLM/SenseVoice
