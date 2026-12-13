# cloud0day3/spero-1

## Resumen

Spero-1 es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por PatientDesk AI / Spero Voice Lab, publicado bajo licencia Apache-2.0. Se distribuye como un adaptador LoRA sobre el backbone Qwen/Qwen3-TTS-12Hz-1.7B-Base, un modelo de 1.700 millones de parámetros que opera a 12,5 Hz de tasa de frames y genera audio a 24 kHz. El repositorio incluye tanto los pesos post-entrenados (unos 462 MB en FP32 en formato `.safetensors`, junto con etiquetas de hablante de 2048 dimensiones) como la pila de inferencia de producción completa (`spero_tts`).

El modelo incorpora dos voces predefinidas: `spero-f1`, ajustada mediante DPO, y `spero-m1`, ajustada mediante GRPO. La propuesta diferencial es su enfoque en latencia baja y despliegue eficiente: decodificación causal en streaming con un TTFA (time-to-first-audio) de 152 ms, decodificación Triton en BF16 de grafo único, muestreo heterogéneo de 6 flujos y un mecanismo de reordenación prosódica física sin MOS. El autor lo posiciona como número 1 en Design Arena.

Es relevante ahora porque combina un backbone abierto con un stack de inferencia optimizado para producción y una licencia permisiva (Apache-2.0) que permite uso comercial, algo poco habitual en modelos TTS de calidad alta. No obstante, el entrenamiento se limita al inglés y no se han liberado los datos ni el código de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre backbone TTS Qwen3-TTS-12Hz-1.7B (transformer, no disponible el detalle interno) |
| Parámetros totales | 1.700 millones (backbone); adaptador LoRA de ~462 MB en FP32 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP32 para los pesos publicados; BF16 en la pila de inferencia Triton; no se detallan otros formatos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (pesos y código de inferencia; datos y código de entrenamiento no liberados) |
| Formato de pesos | `.safetensors` (adaptadores LoRA FP32) + etiquetas de hablante 2048-d; verificación SHA-256 |

## Arquitectura y entrenamiento

Spero-1 no es un modelo entrenado desde cero, sino un ajuste fino mediante adaptadores LoRA sobre Qwen3-TTS-12Hz-1.7B-Base, un backbone de síntesis de voz que trabaja a 12,5 Hz y produce audio a 24 kHz. El ajuste se realizó con técnicas de alineación por preferencias: la voz `spero-f1` se entrenó con DPO (Direct Preference Optimization) y la voz `spero-m1` con GRPO (Group Relative Policy Optimization). El repositorio publica únicamente los pesos post-entrenados y el stack de inferencia; ni los datos de entrenamiento ni el código de entrenamiento están disponibles.

La innovación técnica destacable está en la pila de inferencia `spero_tts`: decodificación Triton en BF16 de grafo único sin pérdida, muestreo heterogéneo de 6 flujos, normalización de texto dentro del lote, compuerta de defectos `D-sel` en paralelo por lotes, reordenación prosódica física sin MOS y streaming causal con un TTFA de aproximadamente 152 ms. El modelo completo de 6 tomas alcanza entre 2,85× y 3,74× tiempo real sobre hardware Blackwell. No se especifica el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con dos voces predefinidas (`spero-f1` y `spero-m1`).
- Generación de audio en streaming causal con latencia de primer audio de ~152 ms.
- Renderizado de texto conversacional (llamadas de soporte, correos) y de contenido con números y fechas difíciles (prosodia controlada).
- Normalización de texto dentro del lote para procesar entradas heterogéneas.
- Muestreo heterogéneo de 6 flujos y compuerta de defectos por lotes para calidad consistente.
- API alojada compatible con el SDK de OpenAI en spero.audio.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento (thinking); el modelo es exclusivamente TTS.

## Casos de uso

- Atención al cliente automatizada: el modelo genera respuestas de voz naturales en llamadas de soporte (reembolsos, cambios de entrega) con prosodia adecuada para conversación multi-turno, como muestran los ejemplos de la model card.
- Lectura de correos y notificaciones: convierte correos transaccionales en audio claro y natural, útil para asistentes de accesibilidad o resúmenes por voz.
- Narración de contenido editorial: la voz `spero-f1` (DPO) está orientada a prosa narrativa y comunicaciones formales, adecuada para audiolibros cortos o boletines.
- Anuncios con números y fechas: el modelo maneja cifras y fechas con prosodia controlada, útil en sistemas de información de vuelos, banca o logística.
- Integración en pipelines de streaming: con 152 ms de TTFA y decodificación Triton, encaja en agentes de voz en tiempo real que necesitan respuesta hablada inmediata.
- Prototipado rápido mediante API: la API de spero.audio es compatible con el SDK de OpenAI, lo que permite sustituir un TTS propietario por este modelo sin reescribir el cliente.
- Despliegue autoalojado: al ser Apache-2.0 y publicar el stack de inferencia, equipos con requisitos de privacidad pueden ejecutarlo en su propia infraestructura.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| TTFA en streaming | 152 ms |
| Velocidad en 6 tomas completas | 2,85–3,74× tiempo real (Blackwell) |
| Posición en Design Arena | #1 (según el autor) |
| MOS | No disponible (el modelo usa reordenación sin MOS) |

No se han publicado resultados de benchmarks objetivos (como MMLU, HumanEval o GSM8K, no aplicables a TTS) ni métricas de calidad de voz tipo MOS, WER o similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el backbone de 1,7B en BF16 requiere del orden de 3,4 GB solo para pesos, más overhead de la pila Triton y buffers de audio.
- GPU recomendadas: hardware Blackwell para las cifras de velocidad publicadas (2,85–3,74× RT); no se detallan modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: no confirmado; un backbone de 1,7B en BF16 es plausible en GPUs consumer con 8 GB o más, pero no hay dato oficial.
- Opciones de despliegue: librería `spero-tts` con decodificación Triton; API alojada en spero.audio compatible con el SDK de OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA de 152 ms y 2,85–3,74× RT en 6 tomas sobre Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Spero-1 | 1,7B (backbone) + LoRA | No disponible | Inglés | Apache-2.0 | TTFA 152 ms; stack Triton; 2 voces |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B | No disponible | No disponible | Apache-2.0 | Backbone base sin ajuste de preferencias |
| Alternativas TTS abiertas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con otros modelos TTS de la misma categoría; los datos de la tabla se limitan a lo documentado.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El entrenamiento se realizó sobre un backbone ajeno (Qwen3-TTS); los sesgos del backbone pueden heredarse y no se documentan sesgos específicos.
- Riesgo de alucinación o artefactos prosódicos en textos fuera de dominio; el autor incluye una compuerta de defectos, lo que sugiere que existen modos de fallo conocidos.
- Los datos y el código de entrenamiento no se han liberado, lo que limita la reproducibilidad y la auditoría.
- La licencia Apache-2.0 permite uso comercial de pesos y código de inferencia, pero no cubre los datos de entrenamiento (no publicados).
- Las cifras de velocidad (2,85–3,74× RT) se midieron sobre hardware Blackwell; el rendimiento en otras GPU puede diferir.
- No se documentan la longitud de contexto ni los límites de longitud de texto de entrada.
- La afirmación de ser número 1 en Design Arena proviene del autor y no se ha verificado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cloud0day3/spero-1
- Paper: https://arxiv.org/abs/2612.08475
- GitHub: https://github.com/0daycloud/spero-1
- Playground y API: https://spero.audio
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
