# basyauma-tech/Haas-ja-v1.5-lite

## Resumen

Haas-ja-v1.5-lite es una versión comprimida y cuantizada del modelo de reconocimiento automático del habla (ASR) japonés Haas-ja-v1.5 de Third Intelligence, Inc., publicada por Basyauma Technologies LLC (合同会社馬車馬テクノロジーズ). El modelo original se ha reducido hasta unos 129 MB (frente a los 1.232 MB del original en bf16, una reducción del 89,50 %) manteniendo una precisión muy cercana: 3,6547 % de CER en el conjunto de test de Google FLEURS japonés frente al 3,2323 % del modelo original.

Se distribuye en formato MLX (Apple Silicon) y safetensors, con cuantización de 8 bits y una codificación entrópica rANS sobre pesos ternarios en su mayoría. Está pensado para transcripción offline en macOS y Linux, sin enviar audio a servicios externos, lo que lo hace relevante para aplicaciones de privacidad, dispositivos con recursos limitados y despliegue local en portátiles Apple Silicon.

La arquitectura subyacente es FastConformer con decodificación TDT (Token-and-Duration Transducer), con unos 127 millones de parámetros totales, y se ofrece en tres variantes (Standard, Small y Accurate) con distintos equilibrios entre tamaño y precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 126.992.816 (~127 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (cuantizacion por matriz con escalas por capa; pesos mayoritariamente ternarios {-1, 0, +1} codificados con rANS) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una versión cuantizada y destilada de Haas-ja-v1.5 de Third Intelligence. La arquitectura es un encoder FastConformer de 24 capas con decodificación TDT, un esquema transducer que predice tanto tokens como duraciones, lo que permite alineamientos más eficientes que CTC o attention encoder-decoder clásicos en ASR.

El proceso de compresión cuantiza individualmente las 264 matrices del encoder, midiendo el impacto de cada una sobre la salida de las capas posteriores. A las matrices con mayor impacto se les asigna una granularidad más fina, y se ajustan las escalas por capa y globalmente para aproximar la salida del modelo original. En la variante Standard, el 93,25 % de los pesos enteros son −1, 0 o +1, y el resto conserva valores de magnitud 2 o superior; la distribución se codifica con rANS. Para la destilación se usaron 2.112 audios del split de train de Google FLEURS japonés sin las transcripciones de referencia; los splits de dev y test no se usaron en el entrenamiento. El modelo original se entrenó sobre Google FLEURS japonés (dataset citado en la model card).

## Capacidades

- Reconocimiento automático del habla en japonés, con transcripción offline.
- Dos estilos de salida seleccionables mediante `--mode`: `verbatim` (incluye titubeos y repeticiones tal como se pronuncian) e `intended` (los elimina).
- Decodificación con búsqueda por haz (beam width 6 en las evaluaciones publicadas).
- Ejecución en macOS sobre Apple Silicon (MLX) y en Linux ARM64 sobre CPU.
- No soporta modo de foco por hablante, reconocimiento en streaming ni vocabulario personalizado (estas funciones están disponibles en la implementación oficial del modelo original).
- No es un modelo de lenguaje: no genera texto libre, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción offline de reuniones y notas de voz en Mac: el modelo procesa audio localmente sin enviar datos a la nube, con un consumo de memoria de aproximadamente 1 GB y una velocidad de unas 156 veces el tiempo real en Apple M5 Max.
- Subtitulado de vídeos y podcasts en japonés: la salida `verbatim` o `intended` permite generar subtítulos ajustados al estilo deseado y revisar después las marcas de tiempo.
- Aplicaciones de privacidad y cumplimiento normativo: al ejecutarse íntegramente en local, encaja en flujos donde el audio no puede salir del dispositivo (sanidad, legal, grabaciones internas).
- Transcripción en servidores Linux ARM64 sin GPU: la variante CPU permite desplegar en entornos edge o contenedores con requisitos mínimos de memoria.
- Herramientas de accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones grabadas en japonés.
- Integración en pipelines de análisis de audio: alimentar sistemas de búsqueda, indexación o resumen de grabaciones japonesas una vez transcritas, combinando este ASR con un LLM posterior.
- Prototipado en iOS/Android: el decodificador de pesos en C++ se puede compilar para arm64 móvil, aunque requiere un runtime adicional para la inferencia completa.

## Benchmarks y rendimiento

Evaluación sobre Google FLEURS japonés (revisión 70bb2e84b976b7e960aa89f1c648e09c59f894dd), CER estricto con `jacer 1.2.0` (`cer_strict`), modo `verbatim` y beam width 6:

| Split | Utterances | MLX bf16 (original) | Standard | Small | Accurate |
|---|---:|---:|---:|---:|---:|
| test | 650 | 3,2323 % | 3,6547 % | 3,6455 % | 3,6088 % |
| dev | 266 | 2,2068 % | 2,5967 % | 2,6513 % | 2,6279 % |
| train | 2.292 | 2,6632 % | 2,8047 % | 2,7975 % | 2,7397 % |
| Total (referencia) | 3.208 | 2,7439 % | 2,9636 % | 2,9611 % | 2,9104 % |

En test, el intervalo de confianza al 95 % de la diferencia frente al original es +0,227 a +0,628 puntos. El test contiene 8.511,12 segundos de audio y 32.670 caracteres de referencia; la variante Standard comete 1.194 errores (809 sustituciones, 219 borrados, 166 inserciones) frente a 1.056 del original.

Rendimiento medido en Apple M5 Max (128 GB), macOS 27.2, Python 3.12.15, MLX 0.32.4: 647 utterances (8.473,62 s de audio) procesadas en 54,21 s, unas 156 veces el tiempo real, con pico de asignación MLX de ~840 MB y RSS máximo de ~1,01 GB. No se han publicado resultados de benchmarks para otros conjuntos de datos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~840 MB de pico en MLX y ~1,01 GB de RSS máximo en la medición publicada (Standard). El tamaño en disco es de 129,32 MB (Standard), 124,11 MB (Small) y 134,58 MB (Accurate).
- GPU recomendadas: Apple Silicon (M1 o posterior) mediante MLX; en Linux, CPU ARM64 con glibc 2.35 o superior.
- Cabe en cualquier Mac con Apple Silicon y en equipos Linux ARM64 con al menos 2 GB de RAM; no requiere GPU dedicada.
- Opciones de despliegue: paquete `haas-ja-local` con backend MLX (macOS) o MLX CPU (Linux); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son formatos GGUF ni transformers estándar).
- Latencia y throughput: ~156× tiempo real en Apple M5 Max con beam width 6; no se han publicado mediciones en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER test FLEURS ja | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.5-lite (Standard) | ~127 M | no disponible | 3,6547 % | Apache 2.0 | Hugging Face (MLX/safetensors) |
| Haas-ja-v1.5 (original, MLX bf16) | ~127 M | no disponible | 3,2323 % | Apache 2.0 (derivado) | Hugging Face (repo separado) |
| Whisper large-v3 (referencia) | 1.550 M | 30 s de audio | no disponible en la informacion | MIT | OpenAI / Hugging Face |
| Whisper small (referencia) | 244 M | 30 s de audio | no disponible en la informacion | MIT | OpenAI / Hugging Face |

No se han publicado en la información disponible comparativas directas con otros modelos ASR japoneses. Frente al original de Third Intelligence, la versión lite reduce el tamaño un 89,50 % a cambio de ~0,4 puntos de CER en test.

## Limitaciones y advertencias

- La precisión cae en audio con solapamiento de voces, ruido, dialectos o nombres propios; la propia model card recomienda contrastar grabaciones importantes con el audio original.
- Solo soporta japonés; no es multilingüe.
- No soporta modo de foco por hablante, streaming ni vocabulario personalizado, funciones que sí ofrece la implementación oficial del modelo original.
- Es un derivado no oficial de Basyauma Technologies LLC, sin relación de asociación, aprobación o patrocinio con Third Intelligence, Inc.
- Licencia Apache 2.0: uso comercial permitido con atribución; el dataset de evaluación Google FLEURS está bajo CC BY 4.0.
- El modelo no genera texto libre ni razonamiento: es exclusivamente un sistema ASR y no debe usarse como LLM.
- La medición de velocidad y memoria corresponde a un Apple M5 Max; en Linux CPU el rendimiento será sustancialmente menor y no se han publicado cifras.
- Riesgo de alucinación en transcripción: como todo ASR, puede producir palabras plausibles no pronunciadas, especialmente con audio degradado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-lite
- Modelo original: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Versión MLX bf16 del autor: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx
- Versión anterior lite: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Documentación de evaluación y reproducción: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-lite/blob/main/docs/mobile.md
- Resultados de evaluación: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-lite/tree/main/evaluation
- Sumas SHA256: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-lite/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-lite/blob/main/LICENSE
- NOTICE: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-lite/blob/main/NOTICE
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- uv: https://docs.astral.sh/uv/
