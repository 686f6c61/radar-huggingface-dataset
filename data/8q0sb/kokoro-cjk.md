# 8q0sb/kokoro-cjk

## Resumen

kokoro-cjk es un checkpoint afinado de Kokoro-82M, el modelo de síntesis de voz (text-to-speech) de 82 millones de parámetros desarrollado originalmente por hexgrad. Este ajuste, publicado por el usuario 8q0sb, extiende el modelo base para que hable inglés, chino mandarín, japonés y coreano con una única voz consistente (`af_heart`), incluyendo cambios de idioma dentro de una misma frase (code-switching). El checkpoint funciona como reemplazo directo del modelo original, manteniendo su configuración y su integración en el ecosistema Kokoro.

La relevancia de esta variante está en su enfoque multilingüe sobre una arquitectura muy ligera: 82 millones de parámetros y un repositorio de solo 0,4 GB, lo que permite desplegarla en hardware modesto. En lugar de añadir modelos separados por idioma, el autor reutiliza el vocabulario de tokens IPA del modelo base y asigna identificadores nuevos a etiquetas de idioma y a marcas fonéticas específicas del chino, el japonés y el coreano.

El modelo se publica bajo licencia Apache 2.0 y está pensado para pipelines de TTS en producción que necesiten cubrir varios idiomas asiáticos con una sola voz y una sola arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (Kokoro-82M), con `n_token = 178` |
| Parametros totales | 82 millones (modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible; compatible con TensorRT 11 FP16 segun la model card |
| Idiomas soportados | en, zh, ja, ko (con code-switching entre ellos) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`.pth`), voz en `.pt`; sidecar opcional `.pt` para extension de banda |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura StyleTTS2 de Kokoro-82M, un sistema de síntesis de voz ligero basado en predicción de estilos y decodificación acústica. El checkpoint mantiene los 114 identificadores de token originales del modelo base y asigna 12 identificadores previamente sin uso a etiquetas explícitas de idioma (`Ⓐ`, `Ⓩ`, `Ⓙ`, `Ⓚ`), a tonos del mandarín (`→`, `↗`, `↓`, `↘`, `˧`), a la marca de descenso tonal del japonés (`ꜜ`) y a marcadores laríngeos y de coda del coreano. De este modo, el vocabulario fonético se amplía sin romper la compatibilidad con el modelo original.

La model card no detalla el volumen de datos de entrenamiento, la composición del corpus ni si se emplearon técnicas de alineamiento o ajuste por preferencias. Sí indica que el checkpoint es compatible de forma nativa con TensorRT 11 en FP16 y que incluye un sidecar opcional de extensión de banda (`bwe/bwe_24k_to_48k.pt`) que eleva la salida de 24 kHz a 48 kHz mediante filtros FIR duales.

## Capacidades

- Síntesis de voz multilingüe en inglés, chino mandarín, japonés y coreano.
- Code-switching: cambio de idioma dentro de una misma emisión manteniendo una voz consistente (`af_heart`).
- Modelado de tonos del mandarín mediante etiquetas dedicadas en el vocabulario de tokens.
- Modelado de acento tonal (pitch-accent) del japonés con marca de downstep.
- Modelado de marcadores laríngeos y de coda del coreano.
- Salida de audio a 24 kHz, con extensión opcional a 48 kHz mediante el sidecar BWE.
- Compatibilidad como reemplazo directo de `hexgrad/Kokoro-82M` (misma configuración, `n_token = 178`).
- Inferencia en FP16 con TensorRT 11.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por tratarse de un modelo TTS.

## Casos de uso

- Asistentes de voz multilingües: un único modelo y una única voz pueden atender consultas en inglés, chino, japonés y coreano, lo que simplifica el despliegue frente a mantener un modelo por idioma.
- Lectura de contenidos con términos extranjeros: el code-switching permite pronunciar correctamente nombres propios o tecnicismos en otro idioma dentro de una frase en el idioma principal, algo habitual en noticias y documentación técnica.
- Audiolibros y locución automatizada: la salida a 24 kHz y la extensión opcional a 48 kHz permiten generar audio de calidad aceptable para narración sin infraestructura pesada.
- Atención al cliente por voz en la región asiática: al cubrir cuatro idiomas con 82 millones de parámetros, el coste por instancia es bajo y facilita el escalado horizontal en entornos con GPUs modestas.
- Sistemas de accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces de asistencia, donde el tamaño reducido permite ejecución local.
- Doblaje y localización de contenido corto: generación de pistas de voz en varios idiomas manteniendo el mismo timbre, útil para prototipos y demos.
- Pruebas de integración en pipelines TTS existentes: al ser un reemplazo directo del checkpoint Kokoro-82M, puede sustituir al modelo original en un pipeline ya montado sin cambios de configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 82 millones de parámetros, el checkpoint en FP16 ocupa del orden de 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte para TensorRT 11 o PyTorch en FP16; la model card menciona compatibilidad nativa con TensorRT 11 FP16.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (0,4 GB de repositorio).
- Opciones de despliegue: el ecosistema Kokoro (PyTorch) y TensorRT; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kokoro-cjk (este) | 82 M | en, zh, ja, ko | apache-2.0 | `.pth` / `.pt` | Voz unica con code-switching |
| hexgrad/Kokoro-82M | 82 M | en (principal) | apache-2.0 | `.pth` / `.pt` | Modelo base del que deriva |
| Alternativas TTS multilingues de gran tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos demograficos, acusticos ni de idioma; no hay evaluacion de equidad disponible.
- Al ser un modelo generativo de audio, puede producir pronunciaciones incorrectas o artefactos en textos fuera del dominio de entrenamiento; no se han publicado metricas de calidad (MOS, WER) que lo cuantifiquen.
- El code-switching y las marcas foneticas dependen de que el texto de entrada se etiquete correctamente; un uso incorrecto de las etiquetas de idioma o tono puede degradar la salida.
- La cobertura se limita a en, zh, ja y ko; no se documenta soporte para castellano ni para otros idiomas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de voz utilizados, ya que la model card no detalla la procedencia del corpus de entrenamiento.
- El sidecar de extension de banda a 48 kHz es opcional y su calidad no esta evaluada en la informacion disponible.
- El repositorio tiene un numero muy bajo de descargas (46) y de likes (1), lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/8q0sb/kokoro-cjk
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
