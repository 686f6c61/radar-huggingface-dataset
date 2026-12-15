# Erog0291/stew-yanga

## Resumen

Stew Yanga v0.1.1 es un modelo de reconocimiento automático del habla (ASR) multilingüe orientado a lenguas nigerianas, publicado por el usuario Erog0291 bajo licencia Apache 2.0. Cubre cinco variedades lingüísticas: igbo (ig), yoruba (yo), hausa (ha), pidgin nigeriano (pcm) e inglés nigeriano (en). El modelo se distribuye a través de la librería `transformers` y se acompaña de una capa de síntesis de voz (TTS) denominada YarnGPT, según indica la model card.

La propuesta del autor es unificar en un único punto de acceso ("ears") el reconocimiento de voz para las principales lenguas de Nigeria, un ámbito donde los modelos genéricos multilingües presentan tasas de error muy elevadas. La model card reporta mejoras sustanciales en WER frente a una línea base genérica en igbo, yoruba y hausa.

El repositorio principal tiene un tamaño de 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto incipiente o en fase temprana de publicación. No se especifican arquitectura, número de parámetros ni longitud de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; arquitectura concreta no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | igbo (ig), yoruba (yo), hausa (ha), pidgin nigeriano (pcm), inglés nigeriano (en) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; se distribuye vía `transformers`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (no se indica si es un encoder tipo Conformer, Whisper, Wav2Vec2 u otro). La model card describe el componente de reconocimiento como "ears" entrenado con "full FLEURS Nigerian data with noise robustness", es decir, sobre el conjunto FLEURS para las lenguas nigerianas con entrenamiento orientado a robustez frente a ruido.

El acceso se realiza mediante un paquete Python propio (`stew_yanga`) con una clase `StewYanga` y un método `transcribe(ruta_audio, idioma)`. La model card menciona además una capa de voz (TTS) llamada YarnGPT, con receta y muestras alojadas en el repositorio paraguas `Erog0291/stew-audio-0.1`. No se especifican número de tokens de entrenamiento, composición exacta del dataset, ni si hubo etapas de ajuste fino supervisado o preferencias.

## Capacidades

- Reconocimiento automático del habla (ASR) en igbo, yoruba, hausa, pidgin nigeriano e inglés nigeriano.
- Robustez frente a ruido declarada por el autor en el entrenamiento de v0.1.1.
- Interfaz de transcripción por idioma mediante el método `transcribe(archivo, codigo_idioma)`.
- Capa de síntesis de voz (TTS) asociada mediante YarnGPT, disponible en el repositorio paraguas.
- Compatibilidad con `transformers` y con el ecosistema de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Transcripción de llamadas de atención al cliente en pidgin nigeriano e inglés nigeriano: el modelo permite convertir audio de centros de contacto en texto para análisis de calidad, clasificación de incidencias y generación de resúmenes posteriores.
- Subtitulado y accesibilidad para medios en igbo, yoruba y hausa: útil para televisiones regionales y plataformas de vídeo que necesitan subtítulos automáticos en lenguas con escasa cobertura en modelos genéricos.
- Documentación clínica por voz en entornos ruidosos: la robustez frente a ruido declarada lo hace adecuado para consultas donde el audio se captura con micrófonos de baja calidad o en salas concurridas.
- Anonimización y moderación de contenido en plataformas sociales: transcripción de audio publicado en lenguas nigerianas para detección de discurso de odio o contenido sensible antes de su difusión.
- Investigación lingüística y sociolingüística: generación de corpus transcritos de habla nigeriana para estudios de variación dialectal, comparando igbo, yoruba y hausa con una misma herramienta.
- Asistentes de voz locales con TTS combinado: emparejando el ASR con la capa YarnGPT se puede construir un bucle de voz completo (escucha y respuesta hablada) para aplicaciones de información ciudadana o servicios públicos.
- Evaluación comparativa de ASR en lenguas de bajos recursos: el modelo sirve como referencia para medir el impacto de técnicas de robustez frente a ruido en FLEURS.

## Benchmarks y rendimiento

La model card reporta tasas de error de palabra (WER, menor es mejor) frente a una línea base genérica:

| Idioma | Stew Yanga v0.1.1 (WER) | Línea base genérica (WER) |
|---|---|---|
| Igbo | 53.5 | 193.8 |
| Yoruba | 61.0 | 100.4 |
| Hausa | 38.7 | 127.2 |

No se reportan resultados para pidgin nigeriano ni inglés nigeriano, ni métricas adicionales (CER, latencia, throughput). No se especifica qué modelo constituye la "línea base genérica".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el número de parámetros ni el formato de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: se indica compatibilidad con `transformers` y con endpoints de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota: el repositorio principal aparece con tamaño 0.0 GB, por lo que los pesos podrían residir en los repositorios por idioma referenciados en la model card (`stew-audio-0.1-asr-ig`, `stew-audio-0.1-asr-yo`, `stew-audio-0.1-asr-ha`) o en el repositorio paraguas `stew-audio-0.1`.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas nigerianos | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Stew Yanga v0.1.1 | ASR | ig, yo, ha, pcm, en | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper (OpenAI) | ASR | cobertura limitada en ig/yo/ha | 39M–1.55B según variante | 30 s de audio | MIT | Hugging Face |
| MMS (Meta) | ASR | cobertura parcial en lenguas africanas | 300M–1B | no disponible | CC-BY-NC 4.0 | Hugging Face |
| Wav2Vec2 XLS-R | ASR | cobertura parcial | 300M–2B | no disponible | Apache 2.0 / CC-BY-NC | Hugging Face |

La comparativa se ofrece a título orientativo: no se dispone de datos de parámetros, contexto ni benchmarks del modelo evaluado más allá del WER reportado frente a una línea base genérica no identificada. Los modelos alternativos se listan por su relevancia en ASR multilingüe, pero sus cifras no proceden de la información proporcionada y deben verificarse antes de usarse en una decisión técnica.

## Limitaciones y advertencias

- WER elevado en igbo (53.5) y yoruba (61.0): aunque mejora ampliamente la línea base, sigue siendo alto para aplicaciones sensibles a la precisión (transcripción legal, médica o de accesibilidad).
- Ausencia de benchmarks para pidgin nigeriano e inglés nigeriano pese a estar declarados como idiomas soportados.
- No se documenta la arquitectura, el número de parámetros ni el formato de pesos, lo que dificulta planificar el despliegue y estimar recursos.
- El repositorio principal tiene tamaño 0.0 GB y 0 descargas: los pesos pueden no estar publicados en ese repositorio o residir en repositorios separados; conviene verificar la disponibilidad real antes de integrarlo.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar obligaciones de redistribución si se empaqueta el modelo.
- Riesgo de sesgo derivado de los datos de entrenamiento (FLEURS): la distribución de hablantes, acentos y dominios puede no representar toda la variación dialectal de cada lengua.
- La capa TTS (YarnGPT) se documenta de forma separada y no forma parte de este repositorio; su licencia y condiciones deben comprobarse por separado.
- No se especifica el preprocesado de audio requerido (frecuencia de muestreo, duración máxima), lo que puede provocar errores en producción si no se consulta el código del paquete `stew_yanga`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Erog0291/stew-yanga
- Repositorio paraguas (audio y TTS): https://huggingface.co/Erog0291/stew-audio-0.1
- Submodelo igbo: https://huggingface.co/Erog0291/stew-audio-0.1-asr-ig
- Submodelo yoruba: https://huggingface.co/Erog0291/stew-audio-0.1-asr-yo
- Submodelo hausa: https://huggingface.co/Erog0291/stew-audio-0.1-asr-ha
- Demo en Spaces: https://huggingface.co/spaces/Erog0291/stew-audio-0.1
