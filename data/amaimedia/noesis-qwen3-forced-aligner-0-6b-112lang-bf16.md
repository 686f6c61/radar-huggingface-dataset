# AMAImedia/NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-BF16

## Resumen

NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-BF16 es un modelo de alineamiento forzado (forced alignment) y predicción de marcas temporales publicado por AMAImedia como parte de su plataforma NOESIS de automatización de doblaje multilingüe. Se construye como un fine-tuning del Qwen/Qwen3-ForcedAligner-0.6B de Alibaba, ampliando la cobertura original de 11 idiomas hasta 112 mediante un entrenamiento unificado con LoRA fusionado. La tarea del modelo no es transcribir audio, sino alinear un par texto-habla y devolver marcas temporales a nivel de palabra o carácter para fragmentos de hasta 5 minutos de duración.

El modelo es relevante para pipelines de subtitulado, doblaje y sincronización labial, donde la precisión de los timestamps condiciona directamente la calidad del producto final. Frente al modelo base, la contribución principal es la cobertura idiomática: 101 idiomas con datos de entrenamiento y 11 idiomas heredados del modelo original sin datos adicionales. El checkpoint ocupa 1,8 GB en formato safetensors con pesos BF16 y 917.728.896 parámetros reales, lo que lo sitúa en la franja de modelos pequeños desplegables en hardware de consumo.

La arquitectura subyacente es la familia Qwen3-ASR, un modelo de alineamiento no autorregresivo (NAR) según las etiquetas del autor, con licencia Apache 2.0 y librería de inferencia qwen-asr. La fecha de publicación indicada en la model card es el 20 de mayo de 2026, con última actualización del repositorio en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR, alineador no autorregresivo (NAR) para predicción de timestamps |
| Parametros totales | 917.728.896 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card indica alineamiento de hasta 5 minutos de habla) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se listan otros formatos en la informacion disponible |
| Idiomas soportados | 112 (101 entrenados + 11 heredados del base: en, zh, es, pt, ru, ja, de, fr, ko, it, yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Modelo base | Qwen/Qwen3-ForcedAligner-0.6B |
| Libreria de inferencia | qwen-asr |
| Tamano del repositorio | 1,8 GB |
| Metodo de ajuste | LoRA r=32 / alpha=64, NF4 en base + computo bf16, fusionado en el checkpoint final |

## Arquitectura y entrenamiento

El modelo parte del alineador Qwen3-ForcedAligner-0.6B, un componente de la familia Qwen3-ASR de Alibaba. Según las etiquetas del autor, se trata de un alineador no autorregresivo: en lugar de generar la secuencia de timestamps token a token, predice el alineamiento de forma directa sobre el par texto-audio. El checkpoint publicado incorpora un LoRA fusionado (r=32, alpha=64) entrenado sobre el modelo base con cuantización NF4 en los pesos congelados y cómputo en bf16.

El entrenamiento se realizó en una única ejecución sobre la versión anterior de 98 idiomas, sin pasos intermedios v4 ni v5. El conjunto de datos comprende 239.429 elementos y 532,1 horas de audio con anotaciones de referencia. Se empleó un sampler estratificado por idioma con una fracción objetivo de nuevos idiomas de 0,15 y una ponderación de pérdida por muestra de 1,0 para datos de referencia, 0,7 para pseudoetiquetas propias y 0,5 para etiquetas generadas con MMS. El entrenamiento se ejecutó con `transformers.Trainer` y un `pad_collate` personalizado, durante 7.482 pasos (una época), con una pérdida final de 0,55 sin divergencias, en 27 horas y 23 minutos sobre una RTX 3060 Laptop de 6 GB.

## Capacidades

- Alineamiento forzado texto-habla: recibe un par de transcripción y audio y devuelve marcas temporales a nivel de palabra o carácter.
- Predicción de timestamps para fragmentos de hasta 5 minutos de habla, según la model card.
- Cobertura multilingüe de 112 idiomas, incluidos español, catalán, gallego, euskera, portugués, francés, alemán, árabe, hindi, chino, japonés, coreano y una amplia lista de lenguas africanas y de Asia meridional.
- Soporte para doblaje y subtitulado: los timestamps generados alimentan la sincronización de subtítulos y la automatización de doblaje de la plataforma NOESIS.
- Integración con la API `Qwen3ForcedAligner.from_pretrained(...)`, con la misma interfaz y disposición de archivos que las versiones anteriores del bundle.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión ni audio generativo.

## Casos de uso

- Generación de subtítulos con sincronización precisa: el modelo alinea la transcripción con el audio y produce timestamps por palabra, lo que permite construir ficheros SRT o ASS con tiempos ajustados al habla real en lugar de estimaciones proporcionales.
- Doblaje automatizado: dentro de la plataforma NOESIS, los timestamps alimentan la sustitución de pistas de voz y el ajuste de duración de las locuciones dobladas, manteniendo la sincronía con el original.
- Karaoke y resaltado de texto sincronizado: la salida por palabra permite iluminar cada término a medida que se pronuncia, un caso documentado por el autor con vídeos MP4 de prueba para los 112 idiomas.
- Control de calidad de transcripciones: comparar los timestamps del alineador con los de un ASR independiente permite detectar desajustes, omisiones o alucinaciones en la transcripción.
- Investigación lingüística y fonética de corpus: la alineación a nivel de palabra sobre 112 idiomas facilita la anotación temporal de corpus orales y el análisis de duraciones y pausas.
- Localización de contenido audiovisual multilingüe: un mismo pipeline puede procesar material en lenguas de bajos recursos cubiertas por el bundle (yoruba, xhosa, wolof, bambara, etc.) sin cambiar de modelo.
- Preprocesado para entrenamiento de TTS: los timestamps permiten segmentar audiolibros y material de voz en unidades alineadas con su texto para construir datasets de síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una evaluación propia basada en la tasa estricta de `bad_order` agrupada en cuatro niveles (TIER A: 44 idiomas con 0 %; TIER B: 20 idiomas con 1-10 %; TIER C: 23 idiomas con 10-25 %; TIER D: 14 idiomas con más del 25 %) y una revisión por escucha humana del fundador sobre los 112 idiomas, que concluye que los tres primeros niveles son correctos y que el cuarto rinde mejor de lo que sugiere la métrica estricta. No se proporcionan cifras comparativas con otros alineadores ni valores absolutos de precisión temporal en milisegundos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 2 GB solo para pesos, más el overhead de activaciones y del codificador de audio; el repositorio completo ocupa 1,8 GB.
- Cabe en GPU de consumo: el propio autor entrenó el modelo en una RTX 3060 Laptop de 6 GB, por lo que la inferencia es viable en tarjetas de 6-8 GB (RTX 3060, RTX 4060, RTX 4070).
- GPU recomendadas para producción con concurrencia: A100, H100 o L40S para servir múltiples peticiones en paralelo; en un solo flujo, cualquier GPU consumer moderna es suficiente.
- Despliegue: al usar la librería qwen-asr y pesos safetensors, la integración natural es el ecosistema `transformers`/`qwen-asr`; no se documentan en la información disponible recetas para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG | 917,7 M | 112 | no disponible (hasta 5 min de audio) | Apache 2.0 | Fine-tuning LoRA del alineador Qwen3, cobertura ampliada |
| Qwen/Qwen3-ForcedAligner-0.6B | no disponible | 11 | no disponible | Apache 2.0 | Modelo base de Alibaba, sin extensión idiomática |
| Otros alineadores forzados (p. ej. basados en wav2vec2 o CTC) | variable | variable | no disponible | variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo alinea, no transcribe: requiere una transcripción previa correcta; los errores en el texto de entrada se propagan a los timestamps.
- La cobertura de 112 idiomas no es homogénea: 11 idiomas dependen exclusivamente del modelo base sin datos de entrenamiento adicional, y 14 idiomas presentan más del 25 % de `bad_order` en la métrica estricta del autor.
- Parte de los datos de entrenamiento procede de pseudoetiquetas propias (peso 0,7) y de etiquetas MMS (peso 0,5), lo que puede introducir sesgos sistemáticos en lenguas de bajos recursos.
- La evaluación presentada es interna y cualitativa (escucha humana del fundador), sin comparación con benchmarks estándar ni con líneas base independientes.
- Riesgo de desalineación en audio con ruido, solapamiento de hablantes, música de fondo o cambios de velocidad; no se documentan pruebas en estas condiciones.
- La longitud de contexto no se especifica; la referencia a 5 minutos de habla es una indicación funcional, no un límite técnico verificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo base de Qwen.
- La model card incluye llamadas a donaciones y datos de hardware personal del autor; no afectan a la licencia, pero deben ignorarse como fuente técnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMAImedia/NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Organización AMAImedia: https://www.amaimedia.com
- Perfil del autor en X: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Paper referenciado en los tags (arXiv:2601.21337): https://arxiv.org/abs/2601.21337
