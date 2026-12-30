# latentvoice/MedVoxtral-Realtime-4B

## Resumen

MedVoxtral-Realtime-4B es un modelo de reconocimiento automático del habla (ASR) en tiempo real especializado en conversaciones entre médico y paciente, desarrollado por latentvoice. Se trata de un ajuste fino mediante LoRA del modelo `mistralai/Voxtral-Mini-4B-Realtime-2602`, orientado a mejorar la transcripción de terminología clínica y, en particular, la precisión en nombres de medicamentos.

El modelo conserva la arquitectura de streaming del modelo base: un componente de lenguaje de unos 3,4 mil millones de parámetros combinado con un codificador de audio causal de 970 millones de parámetros, con un retardo configurable entre 80 ms y 2,4 s. La relevancia actual reside en que ofrece una alternativa de código abierto (licencia Apache 2.0) para transcripción médica en directo, un dominio donde los modelos generalistas suelen fallar en nombres de fármacos. Es interoperable con vLLM y Transformers, lo que facilita su despliegue en entornos de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Voxtral realtime (codificador de audio causal + modelo de lenguaje transformer) |
| Parámetros totales | No disponible (recuento sin verificar); el modelo base se describe como ~3,4B de lenguaje + 970M de audio |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; límites de sesión gestionados por `--max-model-len` (45.000 tokens para 1 hora de audio; ~3 horas por defecto) |
| Tipos de cuantización | bf16 (pesos fusionados); LoRA en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers y formato nativo Mistral / vLLM), más adaptador LoRA (`peft`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Voxtral realtime del modelo base: un codificador de audio causal de 970M de parámetros acoplado a un modelo de lenguaje de aproximadamente 3,4B. El entrenamiento se realizó mediante LoRA (r=16, alpha=32) sobre el modelo base y posteriormente se fusionaron los pesos en bf16. El resultado es un modelo que funciona como sustituto directo del base tanto en vLLM como en Transformers.

La entrada consiste en audio mono de 16 kHz en streaming. El retardo del streaming es configurable mediante el archivo `tekken.json` (clave `transcription_delay_ms`), con un valor enviado de 480 ms. Los mismos pesos funcionan con distintos retardos, cambiando solo la configuración. No se detallan en la información disponible los datos exactos de entrenamiento (número de tokens, composición del dataset ni si hubo RLHF/DPO adicional).

## Capacidades

- Reconocimiento automático del habla en inglés en tiempo real con streaming continuo.
- Retardo configurable entre 80 ms y 2,4 s (recomendado 480 ms).
- Transcripción orientada a diálogos médico-paciente, con mejor precisión en medicamentos.
- Compatible con vLLM (endpoint WebSocket de tiempo real) y Transformers.
- Distribución de un adaptador LoRA independiente (187 MB) usable con `peft` sobre el modelo base.
- Soporte de `mistral-common` para tokenización y audio.
- No dispone de capacidades de visión, tool calling ni agentes descritas en la información disponible.

## Casos de uso

- Transcripción en vivo de consultas médicas: el modelo convierte la conversación en texto con retardos de 480 ms, adecuado para interfaces de captura en directo donde el retardo debe ser imperceptible.
- Documentación clínica asistida: el texto generado puede alimentar sistemas de generación de notas clínicas posteriormente revisadas por un profesional, reduciendo el tiempo de transcripción manual.
- Mejora de precisión en medicamentos: al priorizar el reconocimiento de nombres de fármacos (drug recall del 81,5% frente al 73,1% del base), sirve para flujos donde se registra medicación.
- Integración en plataformas de telemedicina: mediante el endpoint WebSocket de vLLM, el modelo puede incrustarse en aplicaciones de videoconsulta para transcripción en directo.
- Pipelines de transcripción por lotes en entornos sanitarios: con el formato Transformers se pueden procesar grabaciones existentes en infraestructura propia, con cuantización bf16 y control de hardware.
- Sistemas de revisión con supervisión humana: dado que no es un dispositivo médico, su salida puede usarse como borrador en herramientas de revisión clínica donde un profesional valida el texto.
- Investigación en ASR médico: el adaptador LoRA permite ajustes adicionales sobre el base sin recargar los pesos completos, útil para experimentar con vocabularios especializados.

## Benchmarks y rendimiento

Evaluados por el autor en PriMock57 (57 consultas simuladas de atención primaria, 4.338 enunciados y 130 menciones de medicamentos), con normalización de texto Whisper English:

| Retardo | Modelo | WER ↓ | Drug recall ↑ | WER en enunciados con fármacos ↓ |
|---|---|---|---|---|
| 480 ms (recomendado) | Voxtral-Mini-4B-Realtime-2602 (base) | 12,98% | 73,1% (95/130) | 10,86% |
| 480 ms | MedVoxtral-Realtime-4B | 11,69% | 81,5% (106/130) | 7,92% |
| 240 ms | Voxtral-Mini-4B-Realtime-2602 (base) | 14,92% | 69,2% (90/130) | 12,60% |
| 240 ms | MedVoxtral-Realtime-4B | 12,61% | 80,0% (104/130) | 9,54% |

El WER baja 1,3 puntos a 480 ms y 2,3 puntos a 240 ms. La métrica de drug recall se calcula sobre 130 menciones, por lo que debe interpretarse como tendencia (aproximadamente ±7 puntos) y no como cifra precisa. Todos los resultados llevan la marca de no verificados del `model-index`.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica una única GPU con 16 GB o más para vLLM en bf16.
- GPU recomendadas: una GPU con ≥16 GB de VRAM (por ejemplo, A100, H100, RTX 4090 u otras de gama profesional).
- ¿Cabe en GPU de consumo? Sí, en modelos con 16 GB o más como la RTX 4090.
- Opciones de despliegue: vLLM (recomendado, con endpoint WebSocket de tiempo real) y Transformers (`transformers >= 5.2`, `mistral-common[audio]`). Uso del adaptador LoRA con `peft`.
- Configuración vLLM específica: `--tokenizer-mode mistral --config-format mistral --load-format mistral --compilation-config '{"cudagraph_mode": "PIECEWISE"}'`; temperatura 0; `--max-model-len` dimensionado al tiempo de sesión (45.000 para una hora).
- Latencia y throughput: no se publican valores de throughput; el retardo publicado es de 480 ms (recomendado) y 240 ms como alternativa, con rango de configuración de 80 ms a 2,4 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/retardo | WER (PriMock57) | Licencia |
|---|---|---|---|---|
| MedVoxtral-Realtime-4B | ~3,4B LM + 970M audio | Retardo 80 ms–2,4 s (envío a 480 ms) | 11,69% (480 ms) / 12,61% (240 ms) | Apache 2.0 |
| Voxtral-Mini-4B-Realtime-2602 (base) | ~3,4B LM + 970M audio | Retardo configurable 80 ms–2,4 s | 12,98% (480 ms) / 14,92% (240 ms) | Apache 2.0 |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada; la única comparativa evaluada es frente a su modelo base.

## Limitaciones y advertencias

- No es un dispositivo médico: puede cometer errores, incluso en nombres de fármacos; el autor exige revisión humana antes de cualquier uso clínico.
- Solo soporta inglés; no hay soporte multilingüe.
- El drug recall se calcula sobre 130 menciones, con un margen aproximado de ±7 puntos, por lo que la mejora debe tratarse como tendencia.
- Los benchmarks están marcados como no verificados en el `model-index`.
- Sesgos conocidos no documentados en la información disponible.
- Riesgo de alucinación en reconocimiento automático de habla no cuantificado en la ficha; conviene validar en producción.
- Restricción de licencia: Apache 2.0 permite uso comercial, sin restricciones adicionales conocidas.
- El despliegue en vLLM exige configuración específica de mistral y gestión del contexto según la duración de la sesión.
- Archivo `tekken.json` controla el retardo; cambiarlo altera el comportamiento sin cambiar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/latentvoice/MedVoxtral-Realtime-4B
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Paper (referencia arxiv): arxiv:2602.11298
- Documentación vLLM de clientes realtime: https://docs.vllm.ai/en/latest/examples/speech_to_text/realtime/
- `mistral-common` (audio): https://github.com/mistralai/mistral-common
