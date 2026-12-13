# Jaadu611/phonos

## Resumen

Phonos es un sistema de restauracion de voz neuronal presentado por el desarrollador independiente Jaadu611 (usuario de Hugging Face) bajo licencia MIT. Se distribuye como un checkpoint cuantizado de 78,7 MB que implementa extension de ancho de banda hasta 44,1 kHz, desreverberacion acustica y reparacion de distorsion severa sobre grabaciones de voz degradadas. El modelo se publica como pipeline `audio-to-audio` y esta pensado para recuperacion forense y postproduccion de audio telefonico o de radio.

La propuesta tecnica se apoya en el framework VoiceFixer de Haohe Liu et al. (Interspeech 2022), sobre el que el autor anade una cuantizacion mixta selectiva NF4/FP8, un mecanismo de excitacion armonica de alta frecuencia y una inferencia autonoma sin dependencias externas. El resultado es un checkpoint extremadamente compacto que, segun la model card, se ejecuta en menos de 950 MB de VRAM a 11,8 veces tiempo real en GPUs de consumo.

Su relevancia actual reside en la relacion entre calidad de restauracion y coste computacional: la mayoria de los restauradores de voz de alta fidelidad requieren varios GB de VRAM y no caben en equipos de campo o en flujos de trabajo con muchos archivos. Phonos propone un compromiso agresivo de cuantizacion para habilitar procesamiento masivo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoiceFixer (framework de restauracion neuronal de voz), con cuantizacion mixta NF4/FP8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | mixta NF4/FP8 (checkpoint de 78,7 MB) |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoint de 78,7 MB; el repositorio ocupa 0,1 GB) |

## Arquitectura y entrenamiento

Phonos hereda la arquitectura de VoiceFixer, un sistema de restauracion de voz que combina un analisis espectral de la senal con un modelo neuronal generativo para reconstruir las componentes degradadas. Sobre esa base, el autor incorpora tres contribuciones propias: cuantizacion mixta selectiva NF4/FP8 para reducir el checkpoint a 78,7 MB, un mecanismo de excitacion de presencia armonica de alta frecuencia que sintetiza los armonicos perdidos por encima del corte de banda, y una capa de inferencia autonoma sin dependencias.

La model card no detalla el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron etapas de ajuste fino con RLHF o DPO (tecnicas propias del modelado de lenguaje, no directamente aplicables a restauracion de audio). Tampoco se especifica si el modelo parte de pesos preentrenados de VoiceFixer o si se reentrena desde cero. Toda esta informacion figura como no disponible.

## Capacidades

- Extension de ancho de banda hasta 44,1 kHz: sintetiza armonicos de alta frecuencia ausentes en grabaciones limitadas a 4-8 kHz (telefonia, radio).
- Desreverberacion acustica: deconvoluciona respuestas de impulso de sala con tiempos de reverberacion superiores a 0,8 s.
- Reparacion de recorte de forma de onda (declipping): corrige saturaciones de tope plano.
- Restauracion de distorsion severa: orientado a recuperacion forense de audio degradado.
- Inferencia ultrarrapida: 11,8 veces tiempo real en GPU de consumo.
- Ejecucion con huella de memoria reducida: menos de 950 MB de VRAM.
- Procesamiento de audio a audio (pipeline `audio-to-audio`).
- Interfaz de linea de comandos incluida en el repositorio de GitHub.

## Casos de uso

- Recuperacion forense de grabaciones telefonicas: el modelo puede procesar audio limitado a banda telefonica (4 kHz) y sintetizar armonicos hasta 22,05 kHz para mejorar la inteligibilidad en pericias, con la advertencia de que la reconstruccion es sintetica y no evidencia original.
- Restauracion de archivos de radio historicos: grabaciones con corte de banda y saturacion pueden pasar por el pipeline `audio-to-audio` para recuperar presencia espectral y eliminar recorte de forma de onda.
- Limpieza de audio para transcripcion automatica: aplicar Phonos como preprocesado antes de un ASR reduce reverberacion y distorsion, lo que puede mejorar la tasa de error de palabra en entornos reverberantes.
- Postproduccion de podcast y video: eliminacion de eco de sala en grabaciones caseras con T60 superior a 0,8 s sin necesidad de hardware dedicado.
- Procesamiento por lotes en equipos modestos: con menos de 950 MB de VRAM y 11,8x tiempo real, un portatil con GPU de consumo puede restaurar horas de audio en minutos.
- Despliegue en entornos con recursos limitados: el checkpoint de 78,7 MB permite distribuir el modelo en dispositivos de borde o contenedores ligeros para restauracion en tiempo casi real.
- Preprocesado en pipelines de datos de voz: normalizar la calidad de un corpus heterogeneo antes de entrenar otros modelos de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara metricas de eficiencia: checkpoint de 78,7 MB, menos de 950 MB de VRAM y 11,8 veces tiempo real en GPU de consumo. No se aportan valores de PESQ, STOI, SI-SDR ni comparaciones objetivas de calidad de restauracion.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 950 MB segun la model card.
- GPU recomendadas: no se especifican modelos concretos; el autor indica "consumer GPUs".
- Cabe en GPU de consumo: si, dado el requisito de menos de 950 MB de VRAM, es compatible con practicamente cualquier GPU dedicada moderna e incluso con GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: la model card solo documenta la CLI del repositorio de GitHub (`cli.py`) y la libreria `phonos`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de audio.
- Latencia y throughput: 11,8 veces tiempo real en GPU de consumo, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phonos | no disponible (checkpoint 78,7 MB) | no aplica | 11,8x tiempo real, <950 MB VRAM | MIT | Hugging Face y GitHub |
| VoiceFixer (Liu et al., 2022) | no disponible | no aplica | no disponible en esta ficha | no disponible en esta ficha | GitHub y pesos publicos |
| Otros restauradores de voz | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparativa se limita a VoiceFixer, del que Phonos deriva, porque la informacion proporcionada no incluye datos de otros sistemas de restauracion de voz comparables. No se dispone de cifras de calidad objetiva para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La extension de banda es sintetica: los armonicos reconstruidos por encima del corte original no son evidencia forense valida y no deben presentarse como recuperacion de informacion original.
- No se han publicado evaluaciones objetivas de calidad (PESQ, STOI), por lo que la mejora real frente a VoiceFixer original no esta cuantificada.
- El modelo esta etiquetado para ingles; no hay informacion sobre su comportamiento en otros idiomas ni sobre sesgos asociados al corpus de entrenamiento.
- Riesgo de artefactos y alucinacion espectral: la excitacion armonica puede introducir componentes que no existian en la senal original.
- La model card no documenta el corpus de entrenamiento, lo que impide evaluar sesgos demograficos o de dominio.
- Licencia MIT: permite uso comercial y modificacion, pero el usuario debe verificar las obligaciones de atribucion derivadas de VoiceFixer y de sus dependencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- No se especifica el formato exacto de los pesos ni la compatibilidad con frameworks estandar de inferencia de audio.

## Enlaces

- Hugging Face: https://huggingface.co/Jaadu611/phonos
- Repositorio GitHub: https://github.com/jaadu611/phonos
- VoiceFixer (framework base): https://github.com/haoheliu/voicefixer
- Paper de VoiceFixer (Liu et al., Interspeech 2022): no disponible en la informacion proporcionada.
