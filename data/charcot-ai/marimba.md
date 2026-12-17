# charcot-ai/marimba

## Resumen

Marimba es un modelo de clasificación de audio orientado a sistemas de voz conversacionales, desarrollado por Charcot. Su función es responder preguntas tipadas (sí/no, probabilidad o elección entre opciones) sobre una ventana de audio de ocho segundos: si alguien está hablando, si ha terminado su turno, qué idioma se habla, si se ha pronunciado un término concreto o cuántos hablantes hay en la ventana. El backbone es Qwen3-ASR-0.6B congelado, sobre el que se ha entrenado un adaptador; todas las preguntas referidas a la misma ventana comparten una única pasada del encoder, lo que reduce el coste computacional frente a ejecutar varios modelos especializados.

El modelo resuelve un problema típico de los pipelines de voz en tiempo real: la detección de fin de turno (turn-taking), la actividad de voz (VAD), la identificación de idioma y el cambio de hablante suelen requerir modelos separados con latencias y calibraciones distintas. Marimba unifica esas tareas en una sola inferencia con salidas probabilísticas consistentes y latencias de milisegundos en GPU consumer-grade. Con 0,1 GB de repo y licencia Apache 2.0, está pensado para integrarse en agentes de voz, sistemas de atención al cliente y aplicaciones de transcripción en streaming.

La relevancia actual radica en que los asistentes de voz necesitan decidir cuándo intervenir con precisión y baja latencia; Marimba ofrece AUROC de 0,93 en detección de fin de turno y 0,98 en detección de cambio de hablante en VoxConverse, con un coste de 13-161 ms por pregunta según la tarea en una NVIDIA L4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre backbone Qwen3-ASR-0.6B congelado (transformer encoder de audio) |
| Parametros totales | 0,6B (backbone) + adaptador; total exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 8 segundos (últimos 8 s del clip; clips más cortos se rellenan por la izquierda con máscara de validez) |
| Tipos de cuantizacion | No disponible (la librería soporta `float32`; el benchmark usa `bf16`) |
| Idiomas soportados | 30 idiomas en identificación de idioma; la model card declara en, pt, es como idiomas principales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

Marimba se construye sobre Qwen3-ASR-0.6B, cuyo encoder de audio permanece congelado, y añade un adaptador entrenado para responder preguntas tipadas sobre la representación de audio. El modelo recibe audio mono a 16 kHz, lo recorta a los últimos ocho segundos y lo procesa en una única pasada del encoder; las distintas preguntas sobre la misma ventana reutilizan esa representación. Las salidas se estructuran en tres tipos: `noul` (decisión booleana con probabilidad), `score` (probabilidad continua) y `choice` (distribución normalizada sobre opciones suministradas). La identificación de idioma es de conjunto cerrado: las probabilidades se normalizan sobre las opciones proporcionadas, con una opción `Other` que agrega el resto de idiomas soportados.

El entrenamiento utiliza el dataset `pipecat-ai/smart-turn-data-v3.2-train` y se evalúa con `charcot-ai/marimba-bench`. No se detalla en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica principal es la unificación de múltiples tareas de análisis de voz (VAD, fin de turno, identificación de idioma, keyword spotting, detección de cambio de hablante, conteo de hablantes) en un único modelo con una sola pasada de encoder por ventana, con latencias de 13 ms (fin de turno) a 2,35 s (detección de término) en una NVIDIA L4 a bf16 y batch size 1.

## Capacidades

- Detección de fin de turno (turn-end detection) con salida probabilística (`score`).
- Detección de actividad de voz (VAD) con salida booleana (`noul`).
- Identificación de idioma en conjunto cerrado sobre 30 idiomas (`choice`).
- Detección de términos pronunciados (keyword spotting) con salida booleana (`noul`).
- Detección de cambio de hablante (speaker-change detection) con salida booleana o probabilística.
- Comparación de mismo hablante entre las dos mitades de cuatro segundos de la ventana.
- Conteo de hablantes en categorías 0/1/2/3+ (`choice`).
- Detección experimental de información personal (PII) en audio, que requiere un detector de texto PII externo no incluido.
- Procesamiento de audio mono a 16 kHz con ventana de 8 segundos; clips más cortos se rellenan por la izquierda con máscara de validez.
- No realiza transcripción de voz a texto ni diarización con línea temporal; no identifica personas.

## Casos de uso

- Atención al cliente automatizada con agentes de voz: el modelo decide en 13 ms si el usuario ha terminado su turno, permitiendo que el agente responda sin cortar al cliente y sin esperas artificiales, gracias a la detección de fin de turno con AUROC 0,93.
- Pipelines de voz en streaming con VAD: integrado en un sistema de captura de audio, Marimba filtra silencios y ruido con AUROC superior a 0,999 en VoxConverse, reduciendo el coste de transcripción al no enviar audio vacío al ASR.
- Enrutamiento multilingüe en call centers: la identificación de idioma en conjunto cerrado (100% de precisión en FLEURS, 93% en Common Voice sobre 300 clips) permite dirigir la llamada al agente o al modelo ASR del idioma correcto antes de transcribir.
- Detección de palabras clave en asistentes de voz: el keyword spotting con AUROC 0,92-0,97 permite activar el asistente solo cuando se pronuncia el término de activación, sin necesidad de un modelo dedicado.
- Análisis de reuniones y diarización ligera: la detección de cambio de hablante (AUROC 0,966 en AMI, 0,980 en VoxConverse) y el conteo de hablantes (exactitud 0,778 en AMI, 0,859 en VoxConverse) permiten segmentar reuniones en tiempo real sin un pipeline de diarización completo.
- Moderación y cumplimiento en audio: la detección experimental de PII en audio, combinada con un detector de texto PII externo, permite marcar clips que contienen datos personales antes de almacenarlos o procesarlos.
- Sistemas de transcripción con control de turnos: en un pipeline ASR + LLM, Marimba aporta la señal de fin de turno y cambio de hablante que el ASR no proporciona, mejorando la segmentación de la transcripción.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Salida | Resultado | Fuente |
|---|---|---|---|
| Fin de turno | `score` | AUROC 0,930 en Smart Turn v3.2 test (Smart Turn v3.2: 0,982 en distribución); 0,716 vs. 0,712 en reuniones ICSI (empate) | arXiv 2611.18330, Table 3 |
| Actividad de voz | `noul` | AUROC 0,986-0,995 en AMI y >= 0,999 en VoxConverse (tres semillas) | arXiv 2611.18330 |
| Idioma | `choice` | 30 idiomas; exactitud en conjunto cerrado 100% en FLEURS, 93% en Common Voice (300 clips cada uno) | arXiv 2611.18330 |
| Término | `noul` | AUROC 0,92 en Common Voice, 0,97 en FLEURS; puntuaciones sin calibrar | arXiv 2611.18330 |
| Mismo hablante | `noul` / `score` | AUROC 0,998 en AMI, 0,996 en VoxConverse (ECAPA: 0,985, 0,995) | arXiv 2611.18330 |
| Cambio de hablante | `noul` / `score` | AUROC 0,966 en AMI, 0,980 en VoxConverse (ECAPA: 0,924, 0,962) | arXiv 2611.18330, Table 4 |
| Conteo de hablantes (0/1/2/3+) | `choice` | Exactitud 0,778 en AMI, 0,859 en VoxConverse (pyannote 3.1: 0,738, 0,836); subestima 3+ | arXiv 2611.18330 |
| Información personal | `noul` | Experimental; requiere detector de texto PII no incluido; F1 0,904 en 200 clips sintéticos pt-BR con detector privado | arXiv 2611.18330 |

Latencia p95 por pregunta en una NVIDIA L4 (bf16, batch size 1): 13 ms para fin de turno, 16 ms para actividad de voz, 161 ms para idioma y 2,35 s para detección de término.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en float32 para el backbone de 0,6B más el adaptador; alrededor de 0,6-0,8 GB en bf16.
- GPU recomendadas: NVIDIA L4 (medida de referencia del autor), A100, H100 para despliegues de alto throughput; RTX 4090 y GPUs consumer de gama media-alta para desarrollo.
- Cabe en GPU consumer: sí, en cualquier GPU con >= 2 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.); también funciona en CPU con dtype float32 según el quickstart.
- Opciones de despliegue: librería `marimba-audio[torch]` con backends `torch` y `cpu`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: p95 de 13 ms (fin de turno), 16 ms (VAD), 161 ms (idioma) y 2,35 s (detección de término) en NVIDIA L4 a bf16 con batch size 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marimba (charcot-ai) | 0,6B + adaptador | Ventana de audio de 8 s | Fin de turno AUROC 0,930; cambio de hablante 0,966-0,980; VAD >= 0,999 en VoxConverse | Apache 2.0 | Hugging Face |
| Smart Turn v3.2 | No disponible | No disponible | Fin de turno AUROC 0,982 en distribución | No disponible | No disponible |
| ECAPA (referencia de speaker) | No disponible | No disponible | Mismo hablante 0,985/0,995; cambio de hablante 0,924/0,962 | No disponible | No disponible |
| pyannote 3.1 | No disponible | No disponible | Conteo de hablantes 0,738/0,836 | No disponible | No disponible |

Marimba iguala o supera a ECAPA en detección de cambio de hablante y a pyannote 3.1 en conteo de hablantes, mientras que Smart Turn v3.2 obtiene mejor AUROC en fin de turno dentro de su distribución (0,982 frente a 0,930), aunque Marimba empata en reuniones ICSI (0,716 vs. 0,712).

## Limitaciones y advertencias

- Las puntuaciones de detección de término no están calibradas; no deben interpretarse como probabilidades absolutas sin calibración previa.
- La detección de información personal es experimental y requiere un detector de texto PII externo que no se incluye en el modelo.
- El conteo de hablantes subestima la categoría 3+ (exactitud 0,778 en AMI y 0,859 en VoxConverse).
- La identificación de idioma es de conjunto cerrado: solo se normaliza sobre las opciones proporcionadas, con una opción `Other` para el resto de los 30 idiomas soportados.
- Las preguntas sobre hablantes devuelven `None` en ventanas con menos de ocho segundos válidos.
- No realiza diarización con línea temporal ni identifica personas; la comparación de mismo hablante se limita a las dos mitades de cuatro segundos de la ventana.
- La ventana de audio está fija en ocho segundos (se recortan los últimos 8 s); clips más largos pierden información anterior.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribución y aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/charcot-ai/marimba
- Paper: https://arxiv.org/abs/2611.18330
- Demo: https://huggingface.co/spaces/charcot-ai/marimba
- Código: https://github.com/Charcot-AI/marimba-api
- Documentación: https://github.com/Charcot-AI/marimba-api/tree/main/docs
- Datos de benchmark: https://huggingface.co/datasets/charcot-ai/marimba-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Web del autor: https://charcot.ai
