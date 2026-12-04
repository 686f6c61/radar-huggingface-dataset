# cloud0day3/spero-1

## Resumen

Spero-1 es un modelo de síntesis de voz (text-to-speech) en inglés publicado por PatientDesk AI / Spero Voice Lab bajo licencia Apache-2.0. No es un modelo entrenado desde cero, sino un ajuste fino del backbone Qwen3-TTS-12Hz-1.7B-Base de Qwen, sobre el que se aplican adaptadores LoRA post-entrenados con técnicas de preferencia (DPO para la voz spero-f1 y GRPO para la voz spero-m1). El repositorio distribuye únicamente los pesos de los adaptadores (~462 MB en FP32 `.safetensors`) junto con etiquetas de hablante de 2048 dimensiones, además del stack de inferencia propietario `spero_tts`.

El modelo resuelve el problema de generar habla inglesa natural con baja latencia para aplicaciones conversacionales: declara un time-to-first-audio (TTFA) en streaming de 152 ms y un rendimiento de 2,85–3,74× tiempo real en GPU Blackwell para tomas completas de seis flujos. El autor lo posiciona como número 1 en Design Arena, si bien no se aportan detalles metodológicos de esa clasificación.

La relevancia actual reside en su combinación de licencia permisiva, velocidad de streaming y un stack de decodificación optimizado (Triton BF16, muestreo heterogéneo de seis flujos, normalización de texto en lote y reordenamiento prosódico sin MOS). El modelo está limitado al inglés y su entrenamiento no es reproducible, ya que los datos y el código de entrenamiento no se publican.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-TTS-12Hz (codec de 12,5 Hz, salida a 24 kHz) con adaptadores LoRA post-entrenados |
| Parámetros totales | 1,7B en el backbone Qwen3-TTS; adaptadores LoRA de ~462 MB en FP32 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en FP32; decodificación en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (pesos y código de inferencia; datos y código de entrenamiento no liberados) |
| Formato de pesos | `.safetensors` (LoRA FP32) + etiquetas de hablante 2048-d |

## Arquitectura y entrenamiento

Spero-1 parte del backbone Qwen3-TTS-12Hz-1.7B-Base, un modelo TTS de Qwen que opera con un codec de 12,5 Hz y genera audio a 24 kHz. Sobre esa base se aplican adaptadores LoRA post-entrenados mediante técnicas de optimización por preferencias: DPO para la voz spero-f1 y GRPO para la voz spero-m1. El repositorio no detalla el volumen de datos de preferencia, la composición del dataset ni la metodología de anotación.

El componente diferencial es el stack de inferencia `spero_tts`, que incluye decodificación en un único grafo Triton en BF16 sin pérdida, muestreo heterogéneo de seis flujos, normalización de texto en lote, filtrado de defectos `D-sel` en paralelo por lotes y reordenamiento prosódico físico sin MOS. Estos componentes buscan reducir latencia y mejorar la naturalidad prosódica en producción, aunque el código de entrenamiento no se distribuye.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con dos voces predefinidas: spero-f1 (ajustada con DPO) y spero-m1 (ajustada con GRPO).
- Generación en streaming con TTFA declarado de 152 ms, adecuada para diálogo en tiempo real.
- Normalización de texto en lote para manejar números, fechas y formatos difíciles dentro de la misma pasada.
- Muestreo heterogéneo de seis flujos que permite generar varias tomas en paralelo y seleccionar la mejor.
- Filtrado de defectos `D-sel` para descartar muestras con artefactos antes de la entrega.
- Reordenamiento prosódico sin MOS para seleccionar la toma con mejor prosodia percibida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, solo inglés.
- Modo thinking, visión o audio de entrada: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo genera respuestas habladas en inglés con TTFA de 152 ms, lo que permite integrarlo en agentes telefónicos o de chat de voz donde la latencia percibida es crítica; las dos voces permiten alternar agentes masculinos y femeninos.
- Respuestas de correo electrónico leídas en voz alta: la normalización de texto en lote maneja direcciones, fechas y cifras sin preprocesado adicional, lo que simplifica la generación de resúmenes de audio para bandejas de entrada.
- Narración de contenido editorial: la prosodia reordenada sin MOS y las tomas múltiples en paralelo permiten generar locuciones de calidad para artículos, newsletters o audiolibros cortos sin intervención manual.
- Anuncios y avisos corporativos: frases como cierres de oficina o cambios de horario se sintetizan con claridad y velocidad, y el streaming permite publicarlos como audio en paneles o altavoces conectados.
- Integración en pipelines de CI/CD para pruebas de voz: al ser Apache-2.0 y ejecutarse en Triton/BF16, puede desplegarse en contenedores para validar regresiones de audio en cada build.
- Prototipado de asistentes de voz en inglés: la API alojada en spero.audio es compatible con el SDK de OpenAI, lo que permite sustituir un proveedor cerrado por este modelo sin reescribir el cliente.
- Generación de audio para demos y vídeos: las dos voces y la salida a 24 kHz cubren narraciones de producto y tutoriales con calidad suficiente para publicación.

## Benchmarks y rendimiento

| Métrica | Valor declarado |
|---|---|
| TTFA en streaming | 152 ms |
| Rendimiento en tomas completas de 6 flujos | 2,85–3,74× tiempo real (GPU Blackwell) |
| Frecuencia de muestreo de salida | 24 kHz |
| Codec | 12,5 Hz |
| Clasificación Design Arena | #1 (sin metodología publicada) |

No se han publicado resultados de benchmarks estándar (MOS, WER, MCD, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el backbone es de 1,7B parámetros y los adaptadores suman ~462 MB en FP32, por lo que en BF16 el conjunto debería caber en GPUs de 8–16 GB, aunque el autor no publica cifras.
- GPU recomendadas: el rendimiento declarado (2,85–3,74× RT) se midió en GPU Blackwell; se espera funcionamiento en A100, H100 y RTX 4090, pero no hay datos publicados.
- ¿Cabe en GPU de consumo? Probablemente sí en RTX 4090 y superiores, dado el tamaño del backbone, pero no confirmado por el autor.
- Opciones de despliegue: el stack propio `spero_tts` con Triton; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA de 152 ms y 2,85–3,74× tiempo real en Blackwell; sin datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spero-1 | 1,7B (backbone) + LoRA | no disponible | inglés | Apache-2.0 | Pesos + stack de inferencia |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B | no disponible | multiidioma (según Qwen) | Apache-2.0 | Pesos base en Hugging Face |
| Alternativas TTS open-weight de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otros modelos TTS de la misma categoría no está disponible en la información proporcionada; el único comparable documentado es el backbone Qwen3-TTS del que deriva.

## Limitaciones y advertencias

- Solo admite inglés; no se declaran capacidades multilingües.
- El entrenamiento no es reproducible: los datos y el código de entrenamiento no se publican, solo los pesos de los adaptadores y el stack de inferencia.
- Solo se distribuyen dos voces (spero-f1 y spero-m1); no se documenta clonación de voz ni control fino de estilo.
- Riesgo de alucinación y de errores de pronunciación en nombres propios, siglas o dominios especializados no cubiertos por el dataset de preferencia.
- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre Qwen3-TTS, hereda los sesgos del backbone y de los datos de preferencia, que no se describen.
- El rendimiento declarado (TTFA de 152 ms, 2,85–3,74× RT) se midió en GPU Blackwell; no hay garantías en otras arquitecturas.
- La clasificación "#1 en Design Arena" no incluye metodología ni fecha de evaluación.
- La API alojada tiene coste de 20 USD por millón de caracteres; el uso comercial de los pesos está permitido por Apache-2.0, pero conviene revisar la licencia del backbone Qwen3-TTS.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/cloud0day3/spero-1
- GitHub: https://github.com/0daycloud/spero-1
- Playground y API: https://spero.audio
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
