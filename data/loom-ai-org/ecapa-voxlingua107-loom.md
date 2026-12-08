# loom-ai-org/ecapa-voxlingua107-loom

## Resumen

ECAPA-VoxLingua107-Loom es la exportación al formato GGUF del motor loom.cpp del modelo `speechbrain/lang-id-voxlingua107-ecapa`, un identificador de idioma hablado desarrollado originalmente por SpeechBrain y entrenado sobre el corpus VoxLingua107. El modelo recibe un clip de audio en formato mono a 16 kHz y devuelve una distribución de probabilidad sobre 107 idiomas, lo que lo convierte en una pieza de infraestructura para pipelines de voz que necesitan enrutar o etiquetar audio según el idioma detectado. La exportación la mantiene el proyecto loom-ai-org y no modifica los pesos originales: solo los reempaqueta en un único fichero GGUF autodescriptivo que incluye grafos, tokenizador y el driver de inferencia.

La relevancia de esta ficha no está en el modelo base, publicado hace años y ampliamente utilizado, sino en el formato de distribución. Frente a un checkpoint de SpeechBrain que requiere PyTorch y su ecosistema, este GGUF se ejecuta con `loom-py-rt` y el motor loom.cpp, lo que simplifica el despliegue en entornos donde no se quiere arrastrar una pila de deep learning completa.

Arquitectónicamente es una red ECAPA-TDNN de solo 21,3 millones de parámetros, orientada a clasificación de audio y no a generación de texto. No es un modelo de lenguaje: no razona, no genera código ni mantiene conversaciones. Su función es acotada y medible: dada una muestra de voz de unos pocos segundos, estimar el idioma con una distribución completa sobre el conjunto de etiquetas de VoxLingua107.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red neuronal convolucional con atención de canal y estadísticas agrupadas) |
| Parametros totales | 21.259.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa un clip completo por llamada; no hay ventana de tokens) |
| Tipos de cuantizacion | no disponible (el repo distribuye un único GGUF; la model card no detalla variantes) |
| Idiomas soportados | 107 idiomas: ab, af, am, ar, as, az, ba, be, bg, bi, bo, br, bs, ca, ceb, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fo, fr, gl, gn, gu, gv, ha, haw, hi, hr, ht, hu, hy, ia, id, is, it, he, ja, jv, ka, kk, km, kn, ko, la, lm, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sco, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ud, uz, vi, war, yi, yo, zh |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (fichero `ecapa-voxlingua107.gguf`) |

## Arquitectura y entrenamiento

El modelo base es una ECAPA-TDNN de SpeechBrain, una variante de red convolucional con mecanismo de atención de canal y agrupación de estadísticas que se ha consolidado como referencia en tareas de reconocimiento de hablante e identificación de idioma. La exportación conserva los pesos sin modificar y los empaqueta en un GGUF que transporta su propia topología de grafo, el driver de inferencia y, si procede, el tokenizador. El modelo no incluye cabecera de generación ni mecanismos de decodificación especulativa: la salida es directamente una capa softmax sobre las 107 clases de idioma.

El entrenamiento original se realizó sobre VoxLingua107, un corpus de voz extraída de YouTube con muestras de pocos segundos por idioma. No se dispone en la información proporcionada de detalles sobre el número exacto de horas, la composición del dataset ni si hubo etapas de ajuste fino adicionales. La model card del export no documenta procesos de RLHF ni DPO, algo esperable en un clasificador de audio y no en un modelo generativo.

## Capacidades

- Identificación de idioma hablado: devuelve una distribución de probabilidad sobre 107 idiomas para un clip de audio mono a 16 kHz.
- Salida etiquetada con código y nombre de idioma (`"en: English"`, por ejemplo), lo que facilita el postprocesado.
- Acceso a las N mejores predicciones mediante `result.top(n)`, útil porque los idiomas emparentados comparten probabilidad.
- Inferencia de una sola pasada por clip, sin estado ni memoria entre llamadas.
- Integración con el ecosistema loom.cpp: el GGUF embebe el driver y expone `model.driver_source` para consultar los argumentos aceptados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni ninguna capacidad de modelo de lenguaje.

## Casos de uso

- Enrutamiento de llamadas en centros de contacto: el modelo clasifica el idioma del cliente en los primeros segundos de audio y deriva la llamada al agente o al modelo de ASR adecuado. Su tamaño de 21 millones de parámetros permite ejecutarlo en el mismo nodo de telefonía sin GPU dedicada.
- Etiquetado de corpus de voz: en la construcción de datasets multilingües, se pasa cada clip por el modelo y se filtra o corrige la etiqueta de idioma original, leyendo las tres primeras predicciones para los casos ambiguos.
- Preprocesado de pipelines de ASR: antes de transcribir, se detecta el idioma para seleccionar el modelo acústico y el modelo de lenguaje correctos, evitando transcribir con el idioma equivocado.
- Moderación y análisis de contenido audiovisual: plataformas que suben vídeos pueden clasificar automáticamente el idioma de la pista de audio para indexación, subtitulado o cumplimiento normativo.
- Investigación en lingüística computacional: el modelo sirve como línea base reproducible para estudios de identificación de idioma y para comparar con aproximaciones más recientes, al estar disponible en un formato portable.
- Despliegue en dispositivos de borde: con 21 millones de parámetros y un único fichero GGUF de 0,3 GB de repositorio, cabe en entornos con recursos limitados donde no se puede instalar PyTorch, como Raspberry Pi o contenedores mínimos.
- Verificación de idioma en sistemas de atención automatizada: comprobar que el usuario habla el idioma que el sistema espera antes de continuar el flujo, con una llamada de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 21,3 millones de parámetros, el peso en FP32 ronda los 85 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una GTX 1650 rinden de sobra para este modelo.
- Cabe en GPU consumer: sí, en cualquier modelo con memoria suficiente para el fichero GGUF y los buffers de audio.
- Opciones de despliegue: `loom-py` (paquete `loom-py-rt` en PyPI) sobre el motor loom.cpp. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. Al procesar un clip completo por llamada y no aceptar lotes con padding, el throughput vendrá determinado por el número de clips y no por el tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ECAPA-VoxLingua107-Loom (este) | 21,3 M | 107 | GGUF (loom.cpp) | Apache 2.0 | Export portable del modelo de SpeechBrain |
| speechbrain/lang-id-voxlingua107-ecapa | 21,3 M | 107 | PyTorch (SpeechBrain) | Apache 2.0 | Modelo base original, requiere pila PyTorch |
| whisper-large-v3 (detección de idioma) | 1.550 M | ~99 | safetensors, GGUF | MIT | Detección como subproducto de un modelo generativo mucho mayor |
| VoxLingua107 original (paper) | no disponible | 107 | no disponible | no disponible | Referencia académica del corpus y del enfoque |

La comparación relevante es con el modelo base de SpeechBrain: mismos pesos, misma licencia, distinto formato de distribución. Frente a usar Whisper para detectar idioma, este modelo es dos órdenes de magnitud más pequeño y su salida es una distribución calibrada sobre 107 clases, aunque Whisper ofrece transcripción además de detección.

## Limitaciones y advertencias

- Una llamada por clip: el export no acepta `length`, por lo que no se pueden pasar lotes con padding; el relleno se interpretaría como parte del audio.
- Confusión entre idiomas emparentados: la propia model card del modelo base cita bosnio, croata y serbio, y las lenguas escandinavas como casos de confusión habitual. Conviene leer las tres primeras predicciones y no solo la primera.
- Calidad del audio: el modelo se entrenó con voz extraída de YouTube y espera audio mono a 16 kHz; muestras ruidosas, con música o con varios hablantes pueden degradar la precisión.
- Sesgo de dominio: al proceder de un corpus de YouTube, puede rendir peor en dominios alejados, como llamadas telefónicas de banda estrecha o audio de estudio con características distintas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con confianza alta en clips cortos o de baja calidad.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del corpus VoxLingua107 si se redistribuyen datos derivados.
- Madurez del ecosistema: la librería `loom-py-rt` y el motor loom.cpp son proyectos recientes con 41 descargas y 0 likes en el momento de la consulta; la documentación disponible es la del propio repositorio.
- Sin benchmarks publicados: no hay métricas de precisión verificables en la información proporcionada, por lo que cualquier evaluación en producción debe hacerse con un conjunto propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/ecapa-voxlingua107-loom
- Modelo base: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Motor loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- API loom-py: https://github.com/loom-ai-org/loom-py
- Paquete en PyPI: https://pypi.org/project/loom-py-rt/
