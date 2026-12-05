# Mrbizarro/ltx-2.5-mlx-q8

## Resumen

LTX-2.5 MLX Q8 es una conversión del modelo de generación de vídeo LTX-2.5 de Lightricks para ejecutarse de forma nativa en Apple Silicon mediante el framework MLX. El trabajo de conversión y cuantización lo firma Mrbizarro (proyecto Phosphene), que distribuye estos pesos como derivado cuantizado a 8 bits del modelo original. El modelo genera vídeo y audio de forma conjunta a partir de texto, imagen o audio, y está pensado para inferencia completamente local y offline en equipos Mac.

La relevancia de este paquete es práctica: permite ejecutar un modelo de difusión de vídeo con audio sincronizado en hardware de consumo de Apple, sin GPU dedicada ni servicios en la nube. El transformer de difusión se cuantiza a 8 bits con tamaño de grupo 64, mientras que el resto de componentes (conector de texto, VAE de vídeo, VAE de audio, vocoder, upscalers y predictor de duración) se mantienen en bf16. El repositorio ocupa unos 30 GB.

La información pública disponible es limitada en cuanto a arquitectura interna y datos de entrenamiento del modelo base; la model card se centra en el proceso de conversión, los ficheros incluidos, los requisitos de memoria por chip y las condiciones de licencia. El modelo base es Lightricks/LTX-2.5 y requiere un codificador de texto Gemma 4 específico (Mrbizarro/gemma4-12b-ltx25-q4), ya que el codificador de Gemma 3 usado por LTX-2.3 lee los prompts de forma incorrecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (video y audio) convertido a MLX; componentes auxiliares VAE, vocoder y upscalers |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con group size 64 en el transformer de difusion; resto de componentes en bf16 |
| Idiomas soportados | en |
| Licencia | ltx-2.x-community-license-agreement |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El paquete es una conversión de formato y una cuantización del modelo LTX-2.5 de Lightricks, no un modelo entrenado por el autor de la conversión. El núcleo es un transformer de difusión que genera simultáneamente vídeo y audio; el fichero `transformer-distilled.safetensors` (20,6 GB) contiene esa parte cuantizada a 8 bits. Alrededor del transformer se distribuyen un conector de texto en bf16 (6,3 GB), un VAE de codificación y otro de decodificación de vídeo, un VAE de audio y un vocoder, dos upscalers latentes (espacial x2 y temporal x2) y un predictor de duración (`duration_head.safetensors`) que determina la longitud del clip.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación; la model card no los detalla. La conversión se realizó con los scripts `convert_ltx_mlx.py` y `quantize_ltx.py` del proyecto Phosphene, y el layout de pesos es el que carga el runtime MLX dgrauet/ltx-2-mlx. El autor indica que no se eliminó ningún componente respecto al modelo original y que no hubo reentrenamiento. La cuantización a 8 bits se justifica frente al pack de 4 bits porque en este último se pierde buena parte del parecido facial en personajes entrenados.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación de vídeo a partir de audio (audio-to-video).
- Generación conjunta de vídeo y audio sincronizado (text-to-audio-video), incluida la pista de sonido en la misma pasada.
- Control de la duración del clip mediante el predictor de duración incluido.
- Reescalado latente espacial y temporal x2 mediante upscalers dedicados.
- Soporte de personajes y voces entrenados (la model card recomienda el pack Q8 precisamente para preservar rostros entrenados).
- Ejecución completamente local y offline en Apple Silicon.
- Capacidades de tool calling, agentes o razonamiento multi-step: no disponibles (el modelo es generativo de vídeo/audio, no un LLM conversacional).
- Capacidades multilingües: limitadas al inglés según los metadatos de idioma.

## Casos de uso

- Creación de clips cortos para redes sociales: el modelo genera vídeos de unos 5 segundos con audio en resoluciones de 1024x576 o 768x448, adecuado para prototipos rápidos de contenido sin depender de servicios en la nube.
- Prototipado de storyboards con sonido: a partir de una descripción textual se obtiene un clip con pista de audio, útil para previsualizar escenas antes de una producción mayor.
- Animación de imágenes fijas: la modalidad image-to-video permite dar movimiento a ilustraciones o fotografías, un flujo habitual en publicidad y diseño gráfico.
- Doblaje y sincronización con audio de entrada: la modalidad audio-to-video permite generar vídeo coherente con una pista de voz o sonido dada, útil para avatares o presentaciones.
- Personajes y voces entrenados: la model card indica que el pack Q8 preserva mejor los rostros entrenados que el de 4 bits, por lo que encaja en flujos de creación de personajes recurrentes para series cortas o branding.
- Trabajo offline en entornos con requisitos de privacidad: al ejecutarse localmente en un Mac, los prompts y materiales no salen del equipo, lo que resulta adecuado para estudios con material sensible.
- Iteración rápida en equipos de diseño: con tiempos medianos de 1 min 20 s a 6 min por clip de 5 segundos según el chip, permite ciclos de prueba y ajuste razonables en un portátil o sobremesa Mac.

## Benchmarks y rendimiento

La model card incluye tiempos de render reales de usuarios de Phosphene para un clip de 5 segundos con sonido a calidad Balanced, medidos sobre el pack base de 4 bits (el pack de 8 bits no tiene tiempos públicos propios). Los datos provienen de 36.699 renders en 1.106 Macs entre el 10 de agosto y el 22 de octubre de 2026.

| Mac | Memoria | Resolucion | Tiempo mediano |
|---|---|---|---|
| M5 Max | 64 GB | 1024x576 | 1 min 20 s |
| M3 Ultra | 96 GB | 1024x576 | 1 min 55 s |
| M5 Pro | 48 GB | 1024x576 | 2 min 30 s |
| M4 Max | 64 GB | 1024x576 | 3 min |
| M4 Pro | 48 GB | 1024x576 | 6 min |
| M1 Max | 64 GB | 1024x576 | 5 min 30 s |
| M4 Pro | 24 GB | 768x448 | 3 min 50 s |
| M5 | 16 GB | 768x448 | 4 min 55 s |
| M4 | 16 GB | 768x448 | 10 min 40 s |

No se han publicado resultados de benchmarks de calidad (FVD, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon exclusivamente (MLX). No hay soporte para CUDA ni ROCm en este paquete.
- VRAM/memoria unificada: el repositorio completo ocupa unos 30 GB, por lo que se necesita un Mac con memoria unificada suficiente para cargar pesos y trabajar; la tabla de tiempos incluye equipos desde 16 GB, aunque en ese caso se limita a 768x448.
- Memoria recomendada: 48 GB o más para 1024x576 con holgura; 64 GB en adelante para los chips Max y Ultra.
- Chips probados: M1 Max, M3 Ultra, M4, M4 Pro, M4 Max, M5, M5 Pro, M5 Max.
- Cabe en GPU de consumo de Apple: sí, en modelos con 16 GB o más, con resolución reducida en los de menor memoria.
- Opciones de despliegue: app Phosphene (Mac, instalación en un clic o vía Pinokio) o el runtime MLX dgrauet/ltx-2-mlx cargando manualmente los pesos.
- Codificador de texto obligatorio: Mrbizarro/gemma4-12b-ltx25-q4 (el de Gemma 3 de LTX-2.3 no es compatible).
- Latencia: según la tabla anterior, entre 1 min 20 s y 10 min 40 s por clip de 5 segundos, incluida la carga del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5 MLX Q8 (este) | Video + audio | 8 bits + bf16 | Apple Silicon (MLX) | LTX-2.x Community | Hugging Face |
| Mrbizarro/ltx-2.5-mlx (pack 4 bits) | Video + audio | 4 bits | Apple Silicon (MLX) | LTX-2.x Community | Hugging Face |
| Lightricks/LTX-2.5 (original) | Video + audio | bf16 | GPU NVIDIA (referencia) | LTX-2.x Community | Hugging Face |
| Mrbizarro/ltx-2.5-mlx-hq | Add-on de alta calidad | no disponible | Apple Silicon (MLX) | LTX-2.x Community | Hugging Face |

El pack de 4 bits del mismo autor es la alternativa directa cuando la memoria es escasa; la model card advierte que pierde fidelidad en rostros entrenados. El modelo original de Lightricks es la referencia de calidad sin cuantizar y requiere hardware distinto. El add-on HQ es necesario para los tiers High, Extend y Keyframes.

## Limitaciones y advertencias

- Licencia restrictiva: es un derivado bajo la LTX-2.x Community License Agreement; una entidad con ingresos anuales de 10 millones de dólares o más necesita una licencia de pago de Lightricks para cualquier uso que no sea no comercial.
- Restricciones de uso recogidas en la Sección 4 y el Anexo A (política de uso aceptable) del acuerdo; deben consultarse antes de cualquier despliegue.
- Obligación de propagar la licencia con cualquier redistribución de los pesos.
- Idioma: solo inglés según los metadatos; los prompts en otros idiomas no están soportados oficialmente.
- Dependencia de un codificador de texto específico (Gemma 4); usar otro produce lecturas incorrectas de los prompts.
- Plataforma única: requiere Apple Silicon y MLX; no es utilizable en GPU NVIDIA o AMD.
- Riesgo de alucinación visual y artefactos propios de los modelos de difusión de vídeo; no se documentan tasas ni evaluaciones de calidad.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un modelo de generación visual, hereda los sesgos del dataset de entrenamiento del modelo base, no detallado.
- Los tiempos publicados corresponden al pack de 4 bits; el rendimiento del pack de 8 bits puede diferir.
- El autor de la conversión no está afiliado a Lightricks; el soporte del modelo base corresponde al desarrollador original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mrbizarro/ltx-2.5-mlx-q8
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Codificador de texto requerido: https://huggingface.co/Mrbizarro/gemma4-12b-ltx25-q4
- Add-on de alta calidad: https://huggingface.co/Mrbizarro/ltx-2.5-mlx-hq
- Codigo del modelo base: https://github.com/Lightricks/LTX-2
- Licencia LTX-2.x: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Runtime MLX: https://github.com/dgrauet/ltx-2-mlx
- App Phosphene: https://phosphene.video
- Requisitos por Mac: https://phosphene.video/mac-requirements/
- Benchmarks: https://phosphene.video/benchmarks/
- Repositorio Phosphene: https://github.com/mrbizarro/Phosphene
