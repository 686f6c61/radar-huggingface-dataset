# copperscout1/longcat-avatar-serve

## Resumen

longcat-avatar-serve es un repositorio de despliegue (no un modelo de pesos en sí) publicado por el usuario copperscout1 en Hugging Face. Su función es servir como handler de inferencia para el modelo LongCat-Video-Avatar 1.6 de Meituan, montado desde el repositorio `meituan-longcat/LongCat-Video-Avatar-1.6` en la ruta `/repository` y ejecutado mediante un script `boot.sh`. El endpoint asociado se denomina `longcat-avatar-1-6` y su tarea es la generación de vídeo a partir de una imagen y una pista de audio (speech-image-to-video).

El repositorio no contiene información sobre la arquitectura interna del modelo subyacente más allá de las referencias técnicas del pipeline de inferencia: un DiT (Diffusion Transformer) en BF16, un codificador de texto, un modelo Whisper para el procesamiento de audio y un VAE para la decodificación de vídeo. El perfil de velocidad descrito apunta a un despliegue optimizado para una sola GPU con escalado a cero, orientado a producción.

La relevancia de este repositorio es fundamentalmente operativa: documenta cómo ejecutar LongCat-Video-Avatar 1.6 con optimizaciones concretas (FlashAttention-2, torch.compile, cuantización INT8 opcional, separación de vocales configurable) y con un perfil de generación de segmentos cortos de vídeo a 480p y 25 fps. No se dispone de datos sobre parámetros, contexto, licencia ni idiomas del modelo subyacente en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para vídeo, con codificador de texto, Whisper para audio y VAE de decodificación |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (por defecto); INT8 opcional mediante `LONGCAT_USE_INT8=1` o automática bajo 100 GiB de memoria |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el handler monta el repositorio `meituan-longcat/LongCat-Video-Avatar-1.6`) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo subyacente. A nivel de inferencia, el pipeline combina un DiT en BF16 que opera sobre el vídeo, un codificador de texto para el prompt positivo y el modelo Whisper para el procesamiento de la pista de audio. La decodificación de vídeo corre a cargo de un VAE que se mantiene en modo eager. El esquema de muestreo utiliza destilación en 8 pasos, con DMD (Distribution Matching Distillation) para los primeros 4 pasos y OPSD para los últimos 4.

Las innovaciones técnicas destacables son de despliegue: FlashAttention-2 en GPUs Hopper y SDPA de cuDNN en Blackwell mediante `LONGCAT_ATTN=sdpa`; `torch.compile` aplicado a los bloques del DiT y al VAE, con warm-up previo al estado `ready`; y una gestión de memoria que, por debajo de 100 GiB, mantiene el codificador de texto y Whisper en CPU durante la decodificación y el VAE en modo eager para evitar fallos del decodificador Wan con la tarjeta llena. La separación de vocales está desactivada por defecto y se activa con `LONGCAT_SEPARATE_VOCALS=1`.

## Capacidades

- Generación de vídeo a partir de imagen y audio (speech-image-to-video), con un segmento de 93 fotogramas a 25 fps y unos 3,7 segundos de duración.
- Sincronización labial guiada por audio: la pista WAV transporta las palabras y el prompt positivo debe describir una boca visible, no el texto hablado.
- Generación a 480p con muestreo destilado en 8 pasos.
- Procesamiento de audio mediante Whisper integrado en el pipeline.
- Separación de vocales opcional sobre la pista de entrada.
- Servicio HTTP con entrada JSON: `inputs.image` e `inputs.audio` en base64, y respuesta con `video` en base64 (MP4) y `fps` 25.
- Despliegue con escalado a cero y perfil de una sola GPU.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de avatares parlantes para vídeo corporativo: a partir de un retrato y una locución grabada, el endpoint produce un clip de unos 3,7 segundos a 480p y 25 fps, adecuado para piezas breves de comunicación interna o marketing.
- Doblaje y localización de contenido: sustituyendo la pista de audio por la versión en otro idioma y manteniendo la imagen de origen, el modelo regenera la sincronización labial sin necesidad de regrabar al presentador.
- Prototipado de asistentes virtuales con rostro: el despliegue con escalado a cero permite levantar el servicio solo cuando hay peticiones, lo que encaja en entornos de demo o preproducción con tráfico intermitente.
- Pruebas de concepto en investigación de síntesis de vídeo: el repositorio expone las palancas de rendimiento (INT8, FlashAttention-2, SDPA, torch.compile) para comparar configuraciones sobre una misma GPU.
- Generación de contenido para redes sociales: clips cortos de un personaje concreto a partir de un retrato fijo y un audio pregrabado, con coste controlado por segmento.
- Integración en pipelines de producción de vídeo: la API JSON con base64 permite encadenar la generación con sistemas de composición, subtitulado o publicación automatizada.
- Evaluación de infraestructura: el perfil de memoria (por encima y por debajo de 100 GiB) sirve para dimensionar GPUs H200 o alternativas con INT8 en cargas de vídeo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio únicamente describe un perfil de velocidad cualitativo: un segmento de 93 fotogramas a 25 fps (unos 3,7 segundos) a 480p con 8 pasos de destilación en una GPU H200.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio distingue dos regímenes, por encima y por debajo de 100 GiB de memoria de GPU.
- GPU recomendadas: H200 (perfil de referencia, con FlashAttention-2 en Hopper); GPUs Blackwell con SDPA de cuDNN mediante `LONGCAT_ATTN=sdpa`.
- Por debajo de 100 GiB, el codificador de texto y Whisper se mantienen en CPU durante la decodificación y el VAE opera en modo eager para evitar fallos por falta de memoria.
- Cuantización INT8 disponible con `LONGCAT_USE_INT8=1` o automática bajo 100 GiB.
- No se indica compatibilidad con GPUs de consumo; el perfil descrito apunta a aceleradores de centro de datos.
- Opciones de despliegue: handler propio con `boot.sh` y endpoint HTTP; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles más allá de la duración del segmento generado (unos 3,7 segundos de vídeo por invocación).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto ni rendimiento que permitan una comparación rigurosa con otros modelos de generación de avatares parlantes.

## Limitaciones y advertencias

- El repositorio es un handler de inferencia, no una model card completa: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Licencia no disponible, por lo que no puede confirmarse el uso comercial del modelo subyacente ni del propio handler.
- Idiomas soportados no disponibles; el comportamiento multilingüe del audio de entrada no está documentado.
- Riesgo de alucinación visual y de artefactos en la sincronización labial no evaluado en la información disponible.
- El prompt positivo debe describir una boca visible y no las palabras habladas; un uso incorrecto degrada el resultado.
- La separación de vocales está desactivada por defecto porque el audio de Grok ya es seco; con otras fuentes de audio puede requerir activarla.
- El perfil de memoria exige planificación: por debajo de 100 GiB se desplazan componentes a CPU, lo que afecta a la latencia.
- No se documentan límites de longitud de audio ni de resolución más allá de los 480p del perfil descrito.
- Ausencia total de descargas y likes en el momento de la consulta: no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/copperscout1/longcat-avatar-serve
- Modelo subyacente referenciado: https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.6
