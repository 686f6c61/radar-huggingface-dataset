# mojonk/young-sheldon-rvc

## Resumen

Young Sheldon RVC es un modelo de conversion de voz (voice conversion) basado en RVC v2 a 40 kHz, publicado en Hugging Face por el usuario mojonk el 19 de diciembre de 2026. El modelo reproduce la voz del personaje Young Sheldon a partir de clips de audio de entrada, manteniendo el contenido hablado o cantado del audio original pero sustituyendo el timbre por el del personaje.

El repositorio, de 0,2 GB, contiene el archivo de pesos (`.pth`) y el indice de caracteristicas (`.index`) necesarios para el pipeline de inferencia de RVC. El entrenamiento se realizo en una GPU alquilada en RunPod con una RTX 3090, sobre un conjunto de 603 clips que suman 20,2 minutos de audio, durante 200 epocas. No se trata de un modelo de lenguaje: es una herramienta de sintesis y conversion de voz pensada para aplicaciones de doblaje, covers musicales y experimentacion con voces sinteticas.

Su relevancia es acotada pero concreta: el ecosistema RVC permite clonar voces con cantidades muy pequenas de audio, y este checkpoint ofrece una voz especifica con instrucciones de ajuste de tono (pitch) y parametros de inferencia documentados por el autor. La licencia es `other`, sin terminos detallados en la informacion disponible, por lo que su uso comercial queda en una zona ambigua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2, 40 kHz (red neuronal de conversion de voz, familia RVC) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable (modelo de audio, no de texto); fragmentos de audio de duracion no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en `float32`/`.pth`, sin variantes cuantizadas documentadas) |
| Idiomas soportados | no disponibles; el modelo opera sobre audio y no depende de idioma de texto |
| Licencia | other (terminos no especificados en la informacion disponible) |
| Formato de pesos | `.pth` (PyTorch) + `.index` (indice de caracteristicas FAISS para RVC) |

Datos adicionales del entrenamiento: 603 clips, 20,2 minutos de audio, 200 epocas, entrenado en RunPod con RTX 3090 en diciembre de 2026. Tasa de muestreo de 40 kHz.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de RVC (Retrieval-based Voice Conversion) en su version 2 a 40 kHz. RVC combina un extractor de contenido (HuBERT-Soft) que representa el contenido fonetico del audio fuente, un codificador de hablante/timbre, un estimador de pitch (F0) y un decoder tipo VITS/HiFi-GAN que reconstruye la onda de audio a 40 kHz. La variante v2 amplia la dimension del vector de contenido y mejora la calidad de la reconstruccion respecto a v1.

El entrenamiento se realizo sobre 603 clips de la voz de Young Sheldon (20,2 minutos en total) durante 200 epocas en una RTX 3090 alquilada en RunPod. No se documentan tecnicas adicionales como fine-tuning con RLHF, destilacion o decodificacion especulativa; es un pipeline de entrenamiento RVC convencional. La informacion disponible no detalla la composicion exacta del dataset, la duracion one-shot ni la tasa de compresion del indice.

## Capacidades

- Conversion de voz (voice conversion) de audio hablado y cantado hacia la voz de Young Sheldon.
- Ajuste de pitch (f0-up-key) configurable: el autor recomienda `0` o `+12` semitonos para voces cantadas sobre instrumental, y `+6` a `+10` semitonos (con `+7` como defecto) para hablar o a capella con voz masculina adulta; `0` para voces femeninas o infantiles.
- Seguimiento de pitch con RMVPE (estimador de F0 robusto) recomendado por el autor.
- Control de mezcla de indice (`index rate` de 0,75 a 0,80) y proteccion (`protect` de 0,33) para equilibrar fidelidad de timbre y estabilidad.
- Uso en covers musicales (singing voice conversion) y doblaje o voz sintetica hablada.
- No es un modelo de lenguaje: no genera texto, codigo, razonamiento ni soporta tool calling ni agentes.
- No soporta texto-a-voz (TTS) directamente; necesita un audio fuente de entrada.

## Casos de uso

- Covers musicales: convertir una pista vocal a la voz de Young Sheldon aplicando la clave de pitch recomendada (`0` o `+12`) para mantener la armonia con el instrumental, usando `index rate` 0,75-0,80 y `protect` 0,33.
- Doblaje y fandom: sustituir la voz de clips hablados (entrevistas, videos) por la del personaje, con ajuste de pitch de +6 a +10 semitonos si la voz original es masculina adulta.
- Experimentacion con datos de entrenamiento ligeros: el modelo sirve como referencia para estudiar cuanta calidad se obtiene con solo 20,2 minutos de audio y 200 epocas, util en estudios sobre IA generativa de voz.
- Generacion de personajes de voz para prototipos de videojuegos o animacion, cambiando la voz de lineas grabadas por actores.
- Creacion de contenido en redes: transformar narraciones o frases habladas en contenido con timbre reconocible de personaje, con las precauciones legales correspondientes.
- Investigacion sobre deteccion de deepfakes y deteccion de audio sintetico, usando el checkpoint como muestra negativa de referencia.
- Pruebas de pipeline RVC en local: el modelo y su indice caben en 0,2 GB, lo que facilita validar la cadena completa de inferencia con RMVPE en un equipo domestico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MCD, WER, MOS, similitud de hablante) ni comparativas numericas con otros modelos RVC.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los modelos RVC v2 a 40 kHz suelen inferirse en menos de 4 GB de VRAM en FP32, alojando peso (0,2 GB) y buffers de audio.
- GPU recomendadas: el autor entreno en RTX 3090; para inferencia son suficientes GPUs consumer de gama media (RTX 3060, RTX 4060, RTX 4090) o incluso CPU, con mayor latencia.
- Cabe en GPU consumer: si, es un modelo muy pequeno (0,2 GB), apto para cualquier GPU consumer con unos pocos GB de VRAM.
- Opciones de despliegue: inferencia mediante RVC WebUI, RVC CLI y el ecosistema de proyectos open source de RVC (por ejemplo, Applio o W-Okada). No aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del hardware y de la duracion del audio. No se publican tiempos de inferencia.

## Comparativa con modelos similares

No se dispone de comparativas oficiales en la informacion proporcionada. Se omiten cifras no verificadas.

| Modelo | Tipo | Tamano del repositorio | Licencia | Disponibilidad |
|---|---|---|---|---|
| mojonk/young-sheldon-rvc | RVC v2, 40 kHz | 0,2 GB | other | Hugging Face |
| Otros checkpoints RVC v2 de la comunidad | RVC v2 | no disponible | variable | Hugging Face / Discord de RVC |
| Modelos TTS generativos (no conversion) | TTS | no disponible | variable | distinta categoria |

## Limitaciones y advertencias

- Licencia `other` sin terminos detallados: no queda claro si se permite uso comercial. Conviene ponerse en contacto con el autor o tratar el modelo como no comercial por defecto.
- La voz clonada corresponde a un personaje/actor real; su uso puede afectar derechos de imagen, derechos de voz y derechos de propiedad intelectual del personaje. No se recomienda publicar contenido monetizado sin permiso del titular.
- Riesgo de uso indebido (deepfakes de voz, suplantacion): el modelo debe aplicarse con consentimiento y fin etiquetado como sintetico.
- Dataset muy pequeno (603 clips, 20,2 minutos), lo que puede provocar artefactos en habla rapida, ruido de fondo o voces fuente muy diferentes al timbre de entrenamiento.
- La calidad depende fuertemente del ajuste de pitch, del estimador F0 (RMVPE recomendado) y de los parametros de indice y proteccion; configuraciones incorrectas degradan la inteligibilidad.
- El modelo trabaja sobre contenido fonetico extraido por HuBERT; audio fuente muy degradado o con musica prominente puede empeorar la conversion.
- No es multilingue en sentido estricto: la conversion es independiente del idioma, pero el dataset de entrenamiento solo cubre audio en ingles del personaje, lo que puede limitar la naturalidad en otros idiomas.
- Riesgo de alucinacion no aplica como tal (no es un LLM), pero puede haber artefactos y derivas tonales en partes sin voz o con silencios largos.
- No se documentan requisitos minimos de version de RVC ni compatibilidades del archivo `.pth` con versiones concretas del software.
- Solo soporta una voz; no incluye variantes, ni modo TTS, ni control de emocion.

## Enlaces

- Hugging Face: https://huggingface.co/mojonk/young-sheldon-rvc
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
