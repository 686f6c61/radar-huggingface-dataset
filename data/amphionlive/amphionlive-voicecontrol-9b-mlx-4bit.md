# AmphionLive/AmphionLive-VoiceControl-9B-MLX-4bit

## Resumen

AmphionLive-VoiceControl-9B es un modelo multimodal orientado al control por voz desarrollado por AmphionLive. Toma flujo de audio (speech en streaming) y produce texto en pantalla y llamadas a herramientas (tool calls) mediante XML, sin sintetizar voz de salida. Esta variante concreta es una cuantización MLX affine de 4 bits del checkpoint base de 9B de parámetros, pensada para ejecución en Apple Silicon mediante el runtime MLX.

El modelo corresponde al paso 10.000 de la etapa 3 del entrenamiento del checkpoint base, con reloj de entrada de 80 ms y generación de texto independiente de ese reloj. Incluye el codificador de voz Nemotron convertido bajo su propia licencia y cabezas duplex separadas para la gestión del flujo de audio y la generación de texto.

Su relevancia radica en la combinación de voz en streaming y tool calling en un mismo modelo de 9B, con una licencia Apache 2.0 para el backbone de texto y pesos publicados en safetensors (8 GB en el repo). No obstante, requiere un runtime compatible con VoiceControl; no funciona con pipelines de texto genéricos. La cuantización a 4 bits con group size 64 reduce el peso en memoria respecto al BF16 fundido, pero introduce riesgos de comportamiento diferencial que el propio autor advierte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de texto transformer con cuantización MLX affine 4-bit (group size 64) y cabezas duplex separadas; incluye codificador de voz Nemotron convertido |
| Parámetros totales | 9B (checkpoint base); parámetros exactos de esta cuantización no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX affine 4-bit con group size 64 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (backbone de texto); codificador bajo OpenMDW-1.1 |
| Formato de pesos | Safetensors (tamaño de repo: 8,0 GB) |

## Arquitectura y entrenamiento

El modelo se basa en un backbone de texto de 9B de parámetros cuantizado con MLX affine 4-bit y group size 64, complementado con cabezas duplex separadas que procesan el flujo de audio entrante. El codificador de voz es una conversión del Nemotron speech encoder, distribuido bajo licencia OpenMDW-1.1. La entrada se procesa con un reloj de 80 ms, mientras que la generación de texto es independiente de ese reloj. Una "yield head" con estado nulo aprendido gestiona el comportamiento durante la generación de texto. El modelo no incluye pesos de Talker ni síntesis de voz.

El checkpoint corresponde al paso 10.000 de la etapa 3 del entrenamiento, con llamadas a herramientas en XML con enfoque "tool-first". No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo base dispone de un checkpoint BF16 fundido y de módulos LoRA y audio sin fundir en la rama `lora-10k`. No se han detallado innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Procesamiento de voz en streaming con reloj de entrada de 80 ms.
- Generación de texto en pantalla a partir de la entrada de audio.
- Llamadas a herramientas (tool calling) en formato XML con enfoque tool-first.
- Gestión independiente del reloj de entrada durante la generación de texto mediante yield head con estado nulo aprendido.
- Arquitectura duplex con cabezas separadas para audio y texto.
- Capacidades multilingües: no disponibles.
- Visión, audio de salida y síntesis de voz: no disponibles (el modelo no sintetiza voz).

## Casos de uso

- Asistentes de voz con acciones: el modelo transforma comandos de voz en llamadas XML a herramientas, lo que permite integrarlo en asistentes que ejecutan acciones como abrir aplicaciones, enviar mensajes o ajustar ajustes del sistema, con confirmación previa obligatoria en acciones con efectos secundarios.
- Automatización de escritorio supervisada: en combinación con un ejecutor externo (no incluido en el modelo), se puede emplear para transcribir comandos de voz en texto y despachar herramientas tras verificar el objetivo y los argumentos.
- Accesibilidad: generación de texto en pantalla en tiempo real a partir de voz para personas con dificultades motoras o auditivas, aprovechando la independencia de la generación de texto respecto al reloj de 80 ms.
- Prototipado en Apple Silicon: gracias a la cuantización MLX 4-bit y al uso del runtime MLX, es adecuado para experimentación local en equipos con chips de Apple, reduciendo la huella de memoria frente al BF16.
- Investigación en modelos duplex de voz: el checkpoint permite reproducir el paso 10.000 de la etapa 3 y comparar el comportamiento de las cabezas duplex y la yield head frente a la versión BF16 o a los módulos LoRA sin fundir.
- Integración en pipelines de agentes con entrada de voz: el tool calling en XML facilita la conexión con orquestadores de agentes que interpretan llamadas estructuradas, siempre que se use un runtime compatible con VoiceControl.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 8,0 GB, correspondiente a los pesos en safetensors de la cuantización 4-bit; la memoria de inferencia dependerá del runtime MLX y del contexto.
- GPU recomendadas: no disponibles; la cuantización MLX está orientada a Apple Silicon (chips M-series).
- Cabida en GPU de consumo: no disponible de forma explícita; no se confirma compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: requiere un runtime compatible con VoiceControl que use MLX; no es compatible con pipelines de texto genéricos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el reloj de entrada es de 80 ms y la generación de texto es independiente de dicho reloj.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-VoiceControl-9B-MLX-4bit | 9B (base) | No disponible | Sin benchmarks publicados | Apache 2.0 (texto) / OpenMDW-1.1 (codificador) | Hugging Face (AmphionLive) |
| AmphionLive-VoiceControl-9B (BF16 fundido) | 9B | No disponible | Sin benchmarks publicados | Apache 2.0 / OpenMDW-1.1 | Hugging Face (AmphionLive) |
| AmphionLive-VoiceControl-9B (LoRA sin fundir, rama lora-10k) | 9B base | No disponible | Sin benchmarks publicados | Apache 2.0 / OpenMDW-1.1 | Hugging Face (rama lora-10k) |

No se dispone de información sobre modelos comparables de otros autores que combinen voz en streaming y tool calling en el mismo rango de parámetros.

## Limitaciones y advertencias

- Requiere un runtime compatible con VoiceControl; un pipeline de texto genérico no puede procesar voz con estos archivos.
- El modelo no incluye un ejecutor de escritorio; el despacho de acciones debe implementarse externamente.
- Seguridad de ejecución: el autor recomienda exigir confirmación para acciones con efectos secundarios. En cinco pruebas sintéticas de negación en inglés, el checkpoint original de 10k emitió cuatro comandos de cierre no deseados (no se ejecutó ninguna acción). Se debe verificar de forma independiente el objetivo y los argumentos antes de despachar herramientas.
- Las variantes cuantizadas pueden comportarse de forma distinta al checkpoint original; la cuantización MLX 4-bit puede degradar la precisión de las llamadas a herramientas.
- Idiomas soportados no disponibles; la validación de negación reportada se hizo en inglés sintético.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Restricciones de licencia: el backbone de texto está bajo Apache 2.0, pero el codificador de voz incluido se rige por OpenMDW-1.1, por lo que conviene revisar ambos términos para uso comercial.
- No sintetiza voz; no incluye pesos de Talker.

## Enlaces

- Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B-MLX-4bit
- Modelo base (BF16 fundido): https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Rama LoRA sin fundir: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B/tree/lora-10k
- Paper (arXiv 2612.13684): https://arxiv.org/abs/2612.13684
- Dataset EmiliaDuplex (edición estéreo completa): https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Dataset EmiliaDuplex-Compact: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact
- Página de demo: https://emiliaduplex.github.io/
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Experiencia en vivo: https://amphionlive.github.io/
- Licencia del codificador (OpenMDW-1.1): https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B-MLX-4bit/blob/main/LICENSE-ENCODER.txt
