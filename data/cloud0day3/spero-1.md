# cloud0day3/spero-1

## Resumen

Spero-1 es un modelo de síntesis de voz (text-to-speech) en inglés publicado por PatientDesk AI / Spero Voice Lab bajo licencia Apache-2.0. No es un modelo entrenado desde cero, sino un conjunto de adaptadores LoRA (462 MB en FP32, formato `.safetensors`) más etiquetas de hablante de 2048 dimensiones, montados sobre el backbone Qwen/Qwen3-TTS-12Hz-1.7B-Base (Apache-2.0, 12,5 Hz, salida a 24 kHz). El repositorio incluye además el stack de inferencia completo (`spero_tts`), con decodificación Triton en BF16, muestreo heterogéneo de 6 streams, normalización de texto en lote, gating de defectos `D-sel` y reranking de prosodia físico sin MOS.

El modelo resuelve el problema de generar voz natural y de baja latencia para casos de atención al cliente, correo y narración, con dos voces post-entrenadas: `spero-f1` (ajustada con DPO) y `spero-m1` (ajustada con GRPO). Su propuesta diferencial es la latencia: 152 ms de TTFA en streaming causal y un rendimiento de 2,85–3,74× tiempo real para una toma completa de 6 canales sobre GPU Blackwell.

Es relevante ahora porque combina pesos abiertos con un stack de producción listo para usar, algo poco habitual en TTS de calidad. El autor declara el puesto #1 en Design Arena, aunque no se aportan detalles metodológicos de ese ranking en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre Qwen3-TTS-12Hz-1.7B-Base (transformer TTS, 12,5 Hz, salida 24 kHz) |
| Parametros totales | Backbone de 1.7B; adaptadores LoRA de 462 MB en FP32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (adaptadores publicados); BF16 en el stack de inferencia Triton; no se documentan otras |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (pesos y código de inferencia; datos y código de entrenamiento no liberados) |
| Formato de pesos | `.safetensors` (LoRA FP32) + etiquetas de hablante de 2048 dimensiones |

## Arquitectura y entrenamiento

Spero-1 se construye sobre el backbone Qwen3-TTS-12Hz-1.7B-Base, un modelo TTS que opera a 12,5 Hz y sintetiza audio a 24 kHz. Sobre él se aplican adaptadores LoRA en FP32 (462 MB) y etiquetas de hablante de 2048 dimensiones verificadas por SHA-256. El pipeline de inferencia propietario, `spero_tts`, implementa decodificación en un solo grafo con Triton en BF16 sin pérdida, muestreo heterogéneo de 6 streams, normalización de texto dentro del lote, gating de defectos `D-sel` en paralelo por lote, reranking de prosodia físico sin MOS y streaming causal con aproximadamente 150 ms de latencia.

El post-entrenamiento se realizó con técnicas de alineamiento por preferencias: la voz `spero-f1` se ajustó con DPO y la voz `spero-m1` con GRPO. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni los detalles del pipeline de RLHF más allá de las siglas. Tampoco se liberan los datos ni el código de entrenamiento, solo los pesos resultantes y el stack de inferencia.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida a 24 kHz.
- Dos voces preentrenadas: `spero-f1` (DPO) y `spero-m1` (GRPO).
- Streaming causal con aproximadamente 152 ms de TTFA (tiempo hasta el primer audio).
- Decodificación en un solo grafo con Triton en BF16 sin pérdida.
- Muestreo heterogéneo de 6 streams y generación de tomas paralelas (6-take).
- Normalización de texto en lote, orientada a números, fechas y formatos difíciles.
- Gating de defectos `D-sel` por lote para filtrar artefactos acústicos.
- Reranking de prosodia físico sin MOS para seleccionar la mejor toma.
- API alojada compatible con el SDK de OpenAI en spero.audio.
- No se documentan capacidades de clonación de voz, multilingüismo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Atención al cliente automatizada: el modelo está entrenado y evaluado con prompts de llamadas de soporte (reembolsos, cambios de entrega) y su streaming de 152 ms permite respuestas conversacionales con poca sensación de espera.
- Agentes de voz en telefonía: la baja latencia y el streaming causal encajan en pipelines de IVR o contact center donde cada cien milisegundos afecta a la naturalidad percibida.
- Narración de correos y comunicaciones internas: los ejemplos de la model card cubren correos profesionales; el modelo puede leer mensajes largos manteniendo prosodia estable gracias al reranking de prosodia.
- Lectura de números, fechas e importes: la normalización de texto en lote está pensada para dominios con datos numéricos, útil en banca, seguros o logística.
- Generación de audio para e-learning y audiolibros: dos voces disponibles y salida a 24 kHz permiten producir material narrado de forma automatizada.
- Integración en aplicaciones vía API compatible con OpenAI: equipos que ya usan el SDK de OpenAI pueden cambiar el endpoint a spero.audio sin reescribir su cliente.
- Producción por lotes en GPU: el rendimiento de 2,85–3,74× tiempo real en Blackwell permite sintetizar grandes volúmenes de texto en pipelines offline.

## Benchmarks y rendimiento

La información disponible incluye métricas de velocidad, pero no resultados de benchmarks de calidad estándar (MOS, MMLU, etc.). Se presentan los datos publicados:

| Metrica | Valor | Contexto |
|---|---|---|
| TTFA en streaming | 152 ms | Streaming causal |
| Rendimiento full 6-take | 2,85–3,74× tiempo real | GPU Blackwell |
| Ranking Design Arena | #1 | Declarado por el autor, sin metodología publicada |
| Frecuencia de muestreo | 24 kHz | Salida de audio |
| Tasa del backbone | 12,5 Hz | Qwen3-TTS-12Hz |

No se han publicado resultados de benchmarks de calidad (MOS, CMOS, WER) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El backbone es de 1,7B parámetros y los adaptadores suman 462 MB en FP32; en BF16 el conjunto debería caber holgadamente en GPUs de consumo, pero no se confirma en la documentación.
- GPU recomendadas: el autor reporta cifras de rendimiento sobre GPU Blackwell; no se detallan otros modelos.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras consumer, aunque el tamaño del backbone lo hace plausible.
- Despliegue: el stack propio `spero_tts` con Triton; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 152 ms de TTFA y 2,85–3,74× tiempo real en Blackwell para 6 tomas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. Se ofrece una comparación estructural limitada:

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Spero-1 | 1,7B (backbone) + LoRA | No disponible | Apache-2.0 | Inglés | Streaming 152 ms, 2 voces |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B | No disponible | Apache-2.0 | No disponible | Backbone base sin post-entrenamiento |
| Alternativas TTS open source | No disponible | No disponible | No disponible | No disponible | Sin datos en la información disponible |

No se han publicado comparativas de rendimiento con otros modelos TTS en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de multilingüismo.
- Solo dos voces (`spero-f1` y `spero-m1`); no se documenta clonación de voz ni voces adicionales.
- Riesgo de alucinación acústica y artefactos en textos fuera de dominio; el gating `D-sel` mitiga pero no elimina este riesgo.
- No se publican datos de entrenamiento ni código de entrenamiento, lo que limita la reproducibilidad y la auditoría de sesgos.
- No se documentan sesgos demográficos, acentos o dialectos cubiertos.
- El ranking #1 en Design Arena es una afirmación del autor sin metodología publicada; debe tratarse con cautela.
- La licencia Apache-2.0 permite uso comercial de pesos y código de inferencia, pero no cubre los datos de entrenamiento (no liberados).
- El rendimiento reportado se midió en GPU Blackwell; el comportamiento en otras GPUs no está documentado.
- La API alojada tiene coste de 20 USD por millón de caracteres; el uso self-hosted requiere montar el stack `spero_tts` con Triton.

## Enlaces

- Hugging Face: https://huggingface.co/cloud0day3/spero-1
- GitHub: https://github.com/0daycloud/spero-1
- Playground y API: https://spero.audio
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
