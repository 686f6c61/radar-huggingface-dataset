# HectorRguez/ZONOS3-Mini-Batch-GGUF

## Resumen

ZONOS3-Mini-Batch-GGUF es un repositorio de pesos preconvertidos a formato GGUF para el motor de síntesis de voz `zonos3-batch`, un motor offline escrito en C++/CUDA que ejecuta por lotes el modelo de text-to-speech Zyphra/ZONOS3-Mini. No se trata de un modelo nuevo, sino de una distribución de artefactos listos para inferencia: un backbone en F16 sin cuantizar y dos variantes del vocoder (ZAC) empaquetadas en F16 para eliminar la conversión en CPU durante el arranque en frío.

El modelo subyacente, ZONOS3-Mini, es un TTS de Zyphra con 886 millones de parámetros y licencia Apache 2.0, orientado a síntesis de voz multilingüe y clonación de voz. Este repositorio lo hace desplegable en producción sobre GPU con un consumo de VRAM declarado de 4,5 GB y un rendimiento de 364 veces tiempo real sobre una NVIDIA L4, lo que lo sitúa en el terreno de la generación de audiolibros y pipelines de voz de gran volumen.

El interés actual del repositorio radica en que combina un modelo TTS abierto con un motor de inferencia por lotes optimizado y artefactos GGUF preconfeccionados, reduciendo la fricción de despliegue en entornos CUDA y permitiendo generar horas de audio en minutos sobre hardware de gama media profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal (modelo base Zyphra/ZONOS3-Mini); backbone + vocoder ZAC empaquetado en GGUF |
| Parametros totales | 886.318.952 (dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (backbone y vocoder); no se ofrecen variantes Q4/Q5/Q8 |
| Idiomas soportados | en, es, fr, de, it, pt, zh, ko, hi, te |
| Licencia | Apache 2.0 (pesos); codigo del motor MIT |
| Formato de pesos | GGUF (backbone-f16.gguf, zac-full.gguf, zac-keep2.gguf) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: distribuye pesos convertidos desde los safetensors de Zyphra/ZONOS3-Mini (commit `a50e141`) a GGUF en precisión F16. La arquitectura interna del modelo base no se detalla en la información disponible; lo que sí se documenta es la estructura de artefactos del motor `zonos3-batch`: un backbone (`backbone-f16.gguf`) y dos empaquetados del vocoder ZAC (`zac-full.gguf`, de 2,0 GB frente a los 2,2 GB del F32 upstream, y `zac-keep2.gguf`, de 354 MB frente a 452 MB). Estos empaquetados se generan con la herramienta `zonos3-prepack` y su objetivo es evitar la conversión en CPU al arrancar.

La innovación técnica destacable es de infraestructura, no de modelado: el motor C++/CUDA procesa lotes de síntesis con un arranque en frío de aproximadamente 8 segundos y un throughput de 364 veces tiempo real en una NVIDIA L4. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Síntesis de texto a voz (text-to-speech) offline sobre GPU CUDA.
- Generación por lotes de audio de larga duración: el ejemplo publicado sintetiza un audiolibro de 16,5 horas.
- Multilingüe en diez idiomas: inglés, español, francés, alemán, italiano, portugués, chino, coreano, hindi y telugu.
- Voces identificadas en los ejemplos de la model card (Imogen, Jett, Thaddeus, Rodrigo), lo que sugiere soporte de voces o estilos predefinidos, incluida una voz en español.
- Dos perfiles de vocoder: `full` (mayor fidelidad, 2,0 GB) y `keep2` (versión reducida, 354 MB) para priorizar memoria o velocidad.
- Distribución mediante imágenes Docker CUDA precompiladas (`ghcr.io/hectorrguez/zonos3-batch:{full,keep2}`) y wrapper de Python.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Producción de audiolibros: el motor está diseñado para síntesis por lotes y el benchmark publicado cubre un audiolibro completo de 16,5 horas en una sola GPU L4, lo que permite convertir manuscritos largos en audio en una fracción del tiempo de reproducción.
- Generación de voz para contenido editorial multilingüe: con diez idiomas soportados, un mismo pipeline puede producir versiones en español, inglés, francés o hindi de un mismo texto sin cambiar de modelo.
- Doblaje y localización de vídeo: la síntesis por lotes permite procesar guiones segmentados por escena y generar pistas de voz por idioma de forma desatendida.
- Sistemas de accesibilidad: conversión de documentos y artículos a audio para lectores de pantalla o plataformas de accesibilidad, ejecutable de forma totalmente offline y sin dependencia de APIs externas.
- Preproducción de voz en estudios: generación rápida de borradores de locución para maquetas, animáticas y revisiones de guion antes de la grabación con actores.
- Despliegue en infraestructura propia con requisitos de privacidad: al ser offline y con licencia Apache 2.0, encaja en entornos donde el texto no puede salir a servicios en la nube, como sanidad, legal o administración pública.
- Automatización de contenidos para podcasts y boletines: síntesis programada de resúmenes o artículos en audio dentro de un pipeline CI/CD o un cron job sobre contenedores Docker.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de rendimiento del motor, no de calidad del audio:

| Metrica | Valor |
|---|---|
| Throughput en NVIDIA L4 | 364× tiempo real |
| Arranque en frío | ~8 s |
| VRAM en inferencia | 4,5 GB |
| Prueba de referencia | Audiolibro de 16,5 h sintetizado en una L4 |
| Tamano repo | 4,3 GB |

No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de voz) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,5 GB según la model card, con el vocoder `keep2`; el vocoder `full` ocupa 2,0 GB frente a 354 MB del reducido, por lo que el perfil `full` requiere más memoria.
- GPU recomendadas: NVIDIA L4 (medida publicada); cualquier GPU CUDA con al menos ~5-6 GB de VRAM libre debería poder ejecutar el perfil `keep2`, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: probable en tarjetas con 8 GB o más (RTX 3060 Ti, 4060, 4070), si bien no hay validación publicada para estas.
- Opciones de despliegue: imágenes Docker CUDA `ghcr.io/hectorrguez/zonos3-batch:full` y `:keep2`, más wrapper de Python. No se documenta soporte para llama.cpp, Ollama, vLLM ni TGI, ya que el motor es propio.
- Latencia y throughput: 364× tiempo real en L4 y ~8 s de arranque en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZONOS3-Mini-Batch-GGUF | 886 M | 10 | Apache 2.0 | GGUF + motor C++/CUDA | 364× RT en L4, 4,5 GB VRAM, voces clonables |
| Zyphra/ZONOS3-Mini (upstream) | 886 M | 10 | Apache 2.0 | safetensors | Mismo modelo sin motor de lotes ni GGUF |
| Alternativas TTS abiertas (p. ej. XTTS, Piper) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

La comparación con otros modelos TTS abiertos no puede completarse con rigor porque la información disponible no incluye sus especificaciones; se indica como no disponible.

## Limitaciones y advertencias

- El repositorio no contiene un modelo propio: es una conversión de pesos. Cualquier limitación del modelo base Zyphra/ZONOS3-Mini se hereda íntegramente.
- Solo se distribuyen pesos en F16; no hay cuantizaciones de menor precisión, lo que limita el ahorro de VRAM frente a otras distribuciones GGUF.
- El motor `zonos3-batch` es específico y no es compatible con el ecosistema llama.cpp/Ollama estándar; el despliegue exige Docker con CUDA o compilación del motor C++.
- No se documentan métricas de calidad de audio (MOS, WER, similitud de hablante), por lo que la evaluación cualitativa queda a cargo del usuario.
- Riesgo de uso indebido en clonación de voz: la licencia Apache 2.0 no impone restricciones de uso, por lo que la responsabilidad ética y legal recae en el desplegador.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- No se especifican sesgos lingüísticos ni de acento por idioma; el rendimiento en hindi, telugu o coreano no está verificado en la información disponible.
- La fecha de creación del repositorio (2026-12-07) es posterior a la fecha habitual de consulta, lo que conviene verificar antes de citarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HectorRguez/ZONOS3-Mini-Batch-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Motor zonos3-batch (GitHub): https://github.com/HectorRguez/zonos3-batch
- Herramienta de empaquetado: https://github.com/HectorRguez/zonos3-batch/blob/main/cpp/zonos3-prepack.cpp
- Imágenes Docker: ghcr.io/hectorrguez/zonos3-batch:full y ghcr.io/hectorrguez/zonos3-batch:keep2
- Benchmarks gráficos: https://huggingface.co/HectorRguez/ZONOS3-Mini-Batch-GGUF/resolve/main/assets/gpu-benchmarks.svg
