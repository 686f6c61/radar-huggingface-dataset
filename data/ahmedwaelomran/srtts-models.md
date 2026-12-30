# AhmedWaelOmran/srtts-models

## Resumen

`AhmedWaelOmran/srtts-models` es un repositorio de espejo que aloja los checkpoints en dispositivo utilizados por el motor de texto a voz SRTTS para Android. No contiene pesos entrenados por el autor del repositorio, sino copias de los modelos Phonon 40m en árabe y en inglés, ambos procedentes de la familia `gradium/phonon-40m-*`, junto con una voz clonada ("hasnaa2") en formato safetensors.

El propósito declarado es permitir que la aplicación descargue los pesos sin requerir un token de Hugging Face. El paquete se distribuye parcialmente en formato GGUF (etiqueta `gguf`) y el tamaño total del repositorio es de 0,1 GB. La información pública disponible es muy limitada: no se especifican arquitectura, número de parámetros, longitud de contexto ni datos de entrenamiento más allá del nombre "40m" que aparece en los checkpoints de origen.

La relevancia de este repositorio es acotada: sirve como depósito de artefactos para un runtime de TTS concreto (xn-ptts, licencia MIT OR Apache-2.0), no como un modelo generalista evaluable. Cualquier uso en producción debe remitirse a los repositorios originales de `gradium`, que conservan sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints de TTS, familia Phonon 40m) |
| Parametros totales | no disponible (el nombre de los checkpoints de origen sugiere ~40M, dato no verificado en este repositorio) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (etiqueta del repositorio); safetensors para la voz clonada |
| Idiomas soportados | arabe y ingles (subdirectorios `ar/` y `en/`) |
| Licencia | CC BY-NC 4.0 para los pesos de Phonon (uso no comercial); runtime MIT OR Apache-2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de los checkpoints en este repositorio. La model card únicamente indica que se trata de checkpoints de texto a voz para ejecución en dispositivo ("on-device") dentro del motor SRTTS para Android, organizados en dos carpetas por idioma: `ar/` con Photon 40m Arabic y `en/` con Photo 40m English, ambos derivados de los modelos de `gradium`.

Tampoco se detallan datos de entrenamiento (número de tokens, composición del dataset, técnicas de ajuste como RLHF o DPO) ni innovaciones técnicas. La única información adicional es que `ar/default-voice.safetensors` corresponde a la voz "hasnaa2", clonada con consentimiento de la hablante. El runtime asociado, `gradium-ai/xn-ptts`, se distribuye bajo doble licencia MIT OR Apache-2.0, pero los pesos mantienen su licencia original.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe y en inglés mediante checkpoints Phonon 40m.
- Ejecución en dispositivo ("on-device") orientada a Android a través del motor SRTTS.
- Selección de voz mediante el archivo safetensors `ar/default-voice.safetensors` (voz "hasnaa2").
- Distribución de pesos en formato GGUF para su carga por el runtime.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Lectura de texto en aplicaciones Android: el runtime SRTTS puede cargar los checkpoints `ar/` y `en/` desde este repositorio sin necesidad de token de Hugging Face, lo que simplifica la descarga inicial en la app.
- Asistentes de accesibilidad con voz en árabe o inglés: integración de un TTS local en dispositivo para leer notificaciones o contenido de pantalla sin depender de servicios en la nube.
- Navegación y avisos por voz sin conexión: al ejecutarse localmente, los checkpoints permiten generar audio en escenarios sin red, con el coste de cómputo asumido por el dispositivo.
- Aplicaciones de aprendizaje de idiomas: reproducción de texto en árabe e inglés con una voz concreta ("hasnaa2") para ejercicios de pronunciación o dictado.
- Prototipado de interfaces conversacionales: uso del runtime xn-ptts con estos pesos para validar un flujo de voz a texto en un dispositivo antes de escalar a un modelo mayor.
- Distribución interna de artefactos: el repositorio actúa como espejo para equipos que necesitan versionar los pesos del motor sin depender del acceso autenticado a los repositorios originales de `gradium`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no publica el número de parámetros ni el consumo de memoria de los checkpoints.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el uso previsto es en dispositivo (Android), no en GPU de servidor.
- Opciones de despliegue: el runtime indicado es `gradium-ai/xn-ptts` (MIT OR Apache-2.0); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 0,1 GB, lo que acota el espacio en disco necesario para almacenar los artefactos, pero no permite inferir requisitos de memoria en ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AhmedWaelOmran/srtts-models | no disponible | no disponible | arabe, ingles | CC BY-NC 4.0 (pesos) | Hugging Face (espejo) |
| gradium/phonon-40m-ar | ~40M (segun nombre, no verificado) | no disponible | arabe | CC BY-NC 4.0 | Hugging Face (origen) |
| gradium/phonon-40m-en | ~40M (segun nombre, no verificado) | no disponible | ingles | CC BY-NC 4.0 | Hugging Face (origen) |

Los dos modelos de `gradium` son la fuente de los checkpoints aquí espejados; no se dispone de datos de rendimiento para comparar con otras alternativas de TTS de la misma categoría.

## Limitaciones y advertencias

- Licencia no comercial: los pesos Phonon se distribuyen bajo CC BY-NC 4.0, por lo que el uso comercial de los checkpoints no está permitido sin autorización adicional.
- Repositorio espejo: el autor no entrena los modelos ni garantiza su integridad; cualquier corrección o actualización debe buscarse en los repositorios originales de `gradium`.
- Información técnica ausente: no se publican arquitectura, número de parámetros, contexto ni datos de entrenamiento, lo que impide evaluar el rendimiento o los requisitos reales de cómputo.
- Voz clonada: `ar/default-voice.safetensors` corresponde a una voz clonada con consentimiento; su reutilización fuera del ámbito autorizado puede plantear problemas legales o éticos.
- Idiomas limitados: solo se declaran árabe e inglés; no hay soporte documentado para castellano ni para otros idiomas.
- Sin métricas de calidad: no existen benchmarks ni evaluaciones publicadas que permitan comparar la naturalidad o la precisión del TTS frente a alternativas.
- Alcance del recuento de parámetros sin verificar: el tamaño de los pesos no debe inferirse a partir de las etiquetas ni del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AhmedWaelOmran/srtts-models
- Repositorio de origen (árabe): https://huggingface.co/gradium/phonon-40m-ar
- Repositorio de origen (inglés): https://huggingface.co/gradium/phonon-40m-en
- Runtime SRTTS: https://github.com/gradium-ai/xn-ptts
