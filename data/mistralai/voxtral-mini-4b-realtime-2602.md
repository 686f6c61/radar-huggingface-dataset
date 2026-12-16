# mistralai/Voxtral-Mini-4B-Realtime-2602

## Resumen

Voxtral Mini 4B Realtime 2602 es un modelo de reconocimiento automático del habla (ASR) multilingüe y en tiempo real desarrollado por Mistral AI. Se construye sobre el modelo base Ministral-3-3B-Base-2512 y combina un codificador de audio causal de aproximadamente 970M de parámetros con un backbone de lenguaje de unos 3,4B de parámetros, sumando 4.429.679.360 parámetros totales. Su principal innovación es una arquitectura nativamente en streaming que permite transcripciones con una latencia inferior a 500 ms, compitiendo con sistemas offline y APIs en tiempo real.

El modelo soporta 13 idiomas (inglés, francés, español, alemán, ruso, chino, japonés, italiano, portugués, neerlandés, árabe, hindi y coreano) y ofrece retardos de transcripción configurables entre 80 ms y 2,4 s en múltiplos de 80 ms, lo que permite ajustar el equilibrio entre latencia y precisión. Con un retardo de 480 ms iguala el rendimiento de los principales modelos ASR offline de código abierto según la model card. Se distribuye en BF16 bajo licencia Apache-2.0, lo que facilita tanto la investigación como el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de audio causal (~970M) + backbone de lenguaje (~3,4B) con atención de ventana deslizante |
| Parámetros totales | 4.429.679.360 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens por defecto en vLLM (equivalente a ~3 h de audio; 1 token de texto = 80 ms) |
| Tipos de cuantización | BF16 (único formato publicado en la model card) |
| Idiomas soportados | 13: en, fr, es, de, ru, zh, ja, it, pt, nl, ar, hi, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería vllm, tag voxtral_realtime) |

## Arquitectura y entrenamiento

Voxtral Mini 4B Realtime se compone de dos bloques principales: un codificador de audio de aproximadamente 970M de parámetros entrenado desde cero con atención causal, que habilita el procesamiento en streaming, y un modelo de lenguaje de unos 3,4B de parámetros derivado de Ministral-3-3B-Base-2512. Tanto el codificador de audio como el backbone LLM emplean atención de ventana deslizante, lo que permite un streaming prácticamente infinito sin degradación por crecimiento del contexto. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El diseño causal del codificador de audio y la configuración de retardos por múltiplos de 80 ms (desde 80 ms hasta 1.200 ms, más el valor independiente de 2.400 ms) son las innovaciones técnicas destacables: permiten al usuario elegir el compromiso entre latencia y precisión mediante el parámetro `transcription_delay_ms` del archivo tekken.json. El modelo está pensado para despliegue en dispositivo con un rendimiento superior a 12,5 tokens por segundo en tiempo real.

## Capacidades

- Transcripción de audio a texto de alta calidad con streaming en tiempo real.
- Multilingüe: 13 idiomas con evaluación publicada en Fleurs.
- Retardo de transcripción configurable entre 80 ms y 2,4 s (múltiplos de 80 ms, más 2.400 ms como valor independiente).
- Streaming continuo con atención de ventana deslizante en codificador y LLM.
- Recomendación de temperatura 0.0 para inferencia determinista.
- Integración con vLLM y sesiones de streaming mediante websockets.
- No se mencionan en la model card capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Subtitulado en directo: el modelo transcribe audio en streaming con retardos desde 80 ms, adecuado para subtítulos en tiempo real en emisiones, eventos o vídeos con baja latencia percibida.
- Asistentes de voz con comprensión del habla: al operar con latencia inferior a 500 ms y 13 idiomas, puede alimentar asistentes conversacionales que requieren respuestas casi inmediatas.
- Transcripción privada de reuniones: con hasta 131.072 tokens de contexto (~3 h de audio) y despliegue en dispositivo, permite grabar reuniones largas sin enviar audio a servicios externos.
- Actas y notas automáticas multilingües: útil en organizaciones con reuniones en varios de los 13 idiomas soportados, generando texto base para resúmenes posteriores.
- Atención al cliente telefónica: la transcripción en tiempo real con retardo configurable permite alimentar sistemas de análisis de llamadas o agentes de soporte con baja latencia.
- Accesibilidad y transcripción en directo para personas con discapacidad auditiva: el streaming continuo y el bajo retardo lo hacen apto para aplicaciones de accesibilidad en aulas, conferencias o videollamadas.
- Pipelines de análisis de audio en producción: integrado en vLLM con websockets, puede procesar flujos de audio continuos para monitorización, moderación o indexación de contenido.

## Benchmarks y rendimiento

Resultados en Fleurs (tasa de error de palabra, menor es mejor) según la model card:

| Modelo | Retardo | AVG | Árabe | Alemán | Inglés | Español | Francés | Hindi | Italiano | Neerlandés | Portugués | Chino | Japonés | Coreano | Ruso |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Voxtral Mini Transcribe 2.0 | Offline | 5,90% | 13,54% | 3,54% | 3,32% | 2,63% | 4,32% | 10,33% | 2,17% | 4,78% | 3,56% | 7,30% | 4,14% | 12,29% | 4,75% |
| Voxtral Mini 4B Realtime 2602 | 480 ms | 8,72% | 22,53% | 6,19% | 4,90% | 3,31% | 6,42% | 12,88% | 3,27% | 7,07% | 5,03% | 10,45% | 9,59% | 15,74% | 6,02% |
| Voxtral Mini 4B Realtime 2602 | 160 ms | 12,60% | 24,33% | 9,50% | 6,46% | 5,34% | 9,75% | 15,28% | 5,59% | 11,39% | 10,01% | 17,67% | 19,17% | 19,81% | 9,53% |
| Voxtral Mini 4B Realtime 2602 | 240 ms | 10,80% | 23,95% | 8,15% | 5,91% | 4,59% | 8,00% | 14,26% | 4,41% | 9,23% | 7,51% | 13,84% | 15,17% | 17,56% | 7,87% |
| Voxtral Mini 4B Realtime 2602 | 960 ms | 7,70% | 20,32% | 4,87% | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |

La model card incluye además una fila a 960 ms cuyo resto de valores no se muestra completo en la información disponible. No se han publicado en la información disponible resultados de benchmarks de MMLU, HumanEval o GSM8K, por no tratarse de un modelo de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,9 GB solo de pesos (4.429.679.360 parámetros × 2 bytes), más overhead de KV cache y activaciones; el repositorio ocupa 17,8 GB.
- GPU recomendadas: la model card enfatiza despliegue en dispositivo con recursos mínimos; no especifica modelos concretos de GPU. Por tamaño, cabe en GPU de consumo con 16 GB o más en BF16 (por ejemplo, RTX 4090) y en GPUs de datacenter como A100 o H100 para mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~16 GB de VRAM para BF16; no se documentan cuantizaciones alternativas en la model card.
- Opciones de despliegue: vLLM (librería declarada, con soporte de streaming por websockets); no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: retardo de transcripción configurable desde 80 ms; rendimiento superior a 12,5 tokens por segundo en tiempo real en dispositivo. Un token de texto equivale a 80 ms de audio; para una reunión de 1 h se recomienda `--max-model-len >= 45000`, y el valor por defecto de vLLM es 131.072 (~3 h).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Fleurs AVG (retardo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voxtral Mini 4B Realtime 2602 | Streaming ASR | 4,43B | 131.072 tokens (~3 h) | 8,72% (480 ms) | Apache-2.0 | Hugging Face (vLLM) |
| Voxtral Mini Transcribe 2.0 | ASR offline | No disponible | No disponible | 5,90% (offline) | No disponible | No disponible |
| Otros modelos ASR en tiempo real de código abierto | Streaming ASR | No disponible | No disponible | Superados según la model card | No disponible | No disponible |

La model card afirma que Voxtral Mini 4B Realtime supera a las líneas base de código abierto existentes en tareas de transcripción en tiempo real y que, a 480 ms, iguala a los principales modelos offline de código abierto y a APIs en tiempo real. No se proporcionan en la información disponible datos numéricos de esos modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; como todo modelo ASR entrenado con datos multilingües, cabe esperar variación de precisión entre idiomas (el árabe y el coreano muestran tasas de error notablemente superiores al inglés o el español en Fleurs).
- Riesgo de alucinación: no se detalla; en ASR, el riesgo se manifiesta como transcripciones incorrectas o inventadas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto e idioma: el contexto práctico está limitado por `--max-model-len` (131.072 tokens por defecto, ~3 h); la model card advierte que, aunque en teoría el streaming es ilimitado, la preasignación de parámetros RoPE limita la longitud máxima. Solo se soportan los 13 idiomas listados.
- Restricciones de licencia: Apache-2.0 permite uso comercial y de investigación; la model card incluye una descripción de acceso restringido (extra_gated_description) con enlace a la política de privacidad de Mistral, que conviene revisar antes de la descarga.
- Caveats para producción: se recomienda temperatura 0.0, uso de websockets para sesiones de streaming y un retardo de 480 ms como punto de equilibrio; la model card no documenta cuantizaciones alternativas a BF16, lo que condiciona el despliegue en hardware muy limitado.
- La información disponible no detalla el dataset de entrenamiento ni posibles técnicas de alineación, lo que limita la evaluación de riesgos de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Blog de Mistral: https://mistral.ai/news/voxtral-transcribe-2
- Demo: https://huggingface.co/spaces/mistralai/Voxtral-Mini-Realtime
- Informe técnico: https://arxiv.org/abs/2602.11298
- Blog de vLLM sobre streaming en tiempo real: https://blog.vllm.ai/2026/01/31/streaming-realtime.html
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Archivo de configuración de retardo: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602/blob/main/tekken.json
- Política de privacidad de Mistral: https://mistral.ai/terms/
