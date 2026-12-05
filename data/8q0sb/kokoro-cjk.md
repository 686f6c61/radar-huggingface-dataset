# 8q0sb/kokoro-cjk

## Resumen

kokoro-cjk es un checkpoint ajustado (fine-tune) del modelo de síntesis de voz Kokoro-82M de hexgrad, publicado por el usuario 8q0sb. Su objetivo es extender el TTS original, centrado en inglés, para que hable también mandarín, japonés y coreano dentro de una única voz consistente (`af_heart`), incluyendo cambios de idioma dentro de una misma frase (code-switching). Mantiene la arquitectura StyleTTS2 del modelo base y un vocabulario de 178 tokens, de los cuales 126 están activos como tokens IPA.

La relevancia del modelo está en su propuesta de "drop-in": el autor indica que `kokoro-v1_0.pth` puede sustituir directamente al checkpoint de `hexgrad/Kokoro-82M`, conserva los 114 IDs de token originales y reutiliza 12 IDs que estaban sin usar para etiquetas de idioma, tonos del mandarín, marcadores de acento tonal del japonés y marcadores laríngeos y de coda del coreano. Con 82M parámetros, es un modelo muy ligero para TTS multilingüe.

Además incluye un sidecar opcional de extensión de banda (24 kHz a 48 kHz) y se declara compatible con TensorRT 11 en FP16. El repositorio ocupa 116,1 GB, un tamaño desproporcionado respecto al peso real del modelo, que sugiere que la mayor parte del espacio corresponde a checkpoints intermedios y ablaciones conservados en el historial de Git.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (text-to-speech), fine-tune de hexgrad/Kokoro-82M |
| Parametros totales | 82M (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | FP16 (compatible con TensorRT 11 FP16); no se documentan otras |
| Idiomas soportados | en, zh, ja, ko (incluye code-switching entre ellos) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pth` (checkpoint) y `.pt` (voice pack y sidecar) |
| Frecuencia de muestreo | 24 kHz nativa; 48 kHz opcional mediante sidecar BWE |
| Vocabulario | 178 tokens (126 activos IPA, 114 IDs originales preservados) |
| Voz incluida | `af_heart` (voz única para los cuatro idiomas) |

## Arquitectura y entrenamiento

El modelo parte de Kokoro-82M, un TTS basado en StyleTTS2 con 82M parámetros. El fine-tune de 8q0sb conserva la arquitectura y el vocabulario base de 178 tokens, de los cuales 126 están activos como tokens IPA. La innovación principal es la reasignación de 12 IDs de token que estaban sin usar en el modelo original: cuatro etiquetas de idioma explícitas (Ⓐ, Ⓩ, Ⓙ, Ⓚ), cinco marcadores de tono del mandarín (→, ↗, ↓, ↘, ˧), un marcador de downstep de acento tonal del japonés (ꜜ) y marcadores laríngeos y de coda del coreano.

No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS). El autor menciona que los checkpoints intermedios y las ablaciones permanecen accesibles en el historial de Git del repositorio. Se incluye además un sidecar opcional de extensión de banda con dos filtros FIR (`bwe_24k_to_48k.pt`) para elevar la salida de 24 kHz a 48 kHz.

## Capacidades

- Síntesis de voz en inglés, mandarín, japonés y coreano con una única voz consistente (`af_heart`).
- Code-switching: cambio de idioma dentro de una misma frase sin cambiar de voz.
- Modelado de tonos del mandarín mediante marcadores dedicados en el vocabulario.
- Modelado de acento tonal (pitch-accent) del japonés, incluido el downstep.
- Marcadores laríngeos y de coda para el coreano.
- Salida nativa a 24 kHz, ampliable a 48 kHz con el sidecar BWE opcional.
- Compatibilidad declarada con TensorRT 11 en FP16 para inferencia acelerada.
- Sustitución directa del checkpoint de Kokoro-82M sin cambiar el pipeline.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz multilingües en Asia Oriental: el modelo permite atender a usuarios en inglés, mandarín, japonés y coreano con una sola voz, lo que simplifica la integración y mantiene la consistencia de marca.
- Lectura de textos con términos extranjeros: en documentación técnica o noticias en japonés con nombres en inglés, el code-switching evita el cambio brusco de voz o la pronunciación forzada.
- Audiolibros y contenido editorial: la salida a 24 kHz y la extensión opcional a 48 kHz permiten generar audio de calidad aceptable para publicación, con un modelo de solo 82M parámetros.
- Sistemas de atención al cliente telefónica: el tamaño reducido y la compatibilidad con TensorRT 11 FP16 facilitan el despliegue en GPUs modestas con baja latencia.
- Localización de vídeos y pódcast: generación de pistas de voz en cuatro idiomas desde un mismo guion, manteniendo el timbre de la voz entre versiones.
- Accesibilidad y lectura de pantalla: integración en lectores que alternan idiomas, ya que el modelo conserva los 114 tokens originales y puede sustituir a Kokoro-82M sin reescribir el pipeline.
- Prototipado rápido de interfaces de voz: al ser un drop-in del checkpoint base, equipos que ya usan Kokoro pueden probar soporte CJK cambiando solo el archivo de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 82M parámetros en FP16 el peso del modelo ronda los 164 MB, por lo que la VRAM necesaria es muy reducida.
- GPU recomendadas: cualquier GPU con soporte para TensorRT 11 FP16; el autor declara compatibilidad nativa con TensorRT 11 FP16.
- GPU de consumo: por tamaño, cabe en GPUs de consumo como las RTX 4090 o inferiores; no se confirma en la información disponible una lista concreta.
- Opciones de despliegue: TensorRT 11 (declarado); el ecosistema de Kokoro-82M admite habitualmente otros runners, pero no se detallan en la model card.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 116,1 GB, aunque el checkpoint publicado es mucho menor; conviene descargar solo los archivos necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kokoro-cjk | 82M | en, zh, ja, ko | no aplica (TTS) | Apache 2.0 | Hugging Face |
| hexgrad/Kokoro-82M | 82M | en (principalmente) | no aplica (TTS) | Apache 2.0 | Hugging Face |
| Modelos TTS multilingües de gran tamano | no disponible | varios | no aplica (TTS) | variable | no disponible |

La comparación directa más relevante es con el modelo base: kokoro-cjk añade tres idiomas y code-switching manteniendo el mismo tamaño y licencia, a costa de una única voz (`af_heart`) y de un vocabulario extendido que requiere usar el `config.json` propio.

## Limitaciones y advertencias

- Una sola voz (`af_heart`): no hay variedad de timbres ni voces por idioma.
- El vocabulario ampliado a 178 tokens exige usar el `config.json` del repositorio; un pipeline que cargue la configuración original de Kokoro-82M puede fallar o ignorar los marcadores nuevos.
- No se documentan sesgos lingüísticos, de género o de acento; al ser un fine-tune sobre un modelo entrenado mayoritariamente en inglés, la calidad en zh, ja y ko puede ser desigual.
- Riesgo de pronunciación incorrecta o alucinación de audio en entradas ambiguas, fuera de dominio o con code-switching muy denso.
- El repositorio de 116,1 GB incluye checkpoints históricos y ablaciones; descargar el repo completo es innecesario y costoso.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las voces utilizadas.
- Modelo con 0 descargas y 2 likes en el momento de la consulta: poca validación externa.
- No se documentan cuantizaciones más allá de FP16 ni requisitos de latencia para producción.

## Enlaces

- Hugging Face: https://huggingface.co/8q0sb/kokoro-cjk
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
