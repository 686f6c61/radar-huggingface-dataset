# AMAImediacom/Qwen3.5-35B-A3B-MiniCPM-o-5_5-MLX-fp16

## Resumen
Se trata de una publicación comunitaria de AMAImediacom (identificador `AMAImediacom/Qwen3.5-35B-A3B-MiniCPM-o-5_5-MLX-fp16`) que empaqueta una variante del modelo ómnimodal MiniCPM-o 5.5 de OpenBMB. El modelo base se presenta como el primer agente ómnimodal nativo en dúplex completo: procesa vídeo y audio en directo mientras habla, razona y ejecuta herramientas sobre una misma línea temporal. La arquitectura declarada es un MoE de 35B parámetros totales con 3B activos (35B-A3B).

El repositorio se publica en formato safetensors con código personalizado (`minicpm-o`, `minicpm-v`), orientado al pipeline `any-to-any` y etiquetado como extracción de características y agente ómnimodal. El tamaño del repositorio es de 34,3 GB y la licencia declarada es Apache 2.0, con idiomas soportados inglés y chino.

La relevancia actual radica en su propuesta de dúplex completo nativo con llamada a herramientas (OmniAgent-Flow), decodificación intercalada por multiplexación temporal (TDM) y optimizaciones de inferencia local como Lookahead Expert Scheduling 2.0 (LES 2.0). No obstante, se trata de una reedición de terceros: las descargas y los "likes" son cero y el autor no documenta el proceso de conversión ni la verificación de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer de mezcla de expertos) con percepción y generación ómnimodal; tags `minicpmo` y `minicpm-v`; código personalizado |
| Parametros totales | 35B (según la nomenclatura 35B-A3B del nombre y de la model card) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; el nombre indica fp16 y MLX, sin documentarse otras cuantizaciones |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors; el repositorio declara además etiquetas `onnx` y `transformers`; el nombre sugiere pesos orientados a MLX en fp16 |

## Arquitectura y entrenamiento
La model card describe un MoE de 35B parámetros totales y 3B activos construido sobre una arquitectura ómnimodal que unifica entrada de vídeo, audio y texto con generación de voz. La innovación central es la multiplexación temporal (TDM): percepción continua de vídeo y audio, generación de habla, razonamiento de longitud variable y ejecución de herramientas se intercalan en una única línea temporal, lo que permite continuar percibiendo y conversando mientras se ejecutan herramientas y reaccionar a interrupciones del usuario (barge-in).

En el plano de inferencia se documenta Lookahead Expert Scheduling 2.0 (LES 2.0), que extiende la planificación anticipada de expertos entre capas desde la decodificación hasta la fase de prefill. Según la card, esto reduce la huella de memoria un 82 % (de 42,4 a 7,58 GiB) y la latencia P95 de decisión a nivel de fotograma de 2,28 s a 0,88 s. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se detalla el proceso de conversión realizado por AMAImediacom sobre los pesos originales.

## Capacidades
- Percepción y generación ómnimodal simultánea: vídeo en directo, audio y texto, con salida de voz.
- Dúplex completo nativo: interacción en tiempo real con gestión de turnos y respuesta proactiva.
- Llamada a herramientas nativa en modo dúplex ("full-duplex omni-modal tool calling") mediante OmniAgent-Flow.
- Ejecución de agentes en primer plano y en segundo plano en paralelo, con AgentBus y memoria compartida (CPM-o Desktop), con integración de agentes externos como Codex y Claude Code.
- Paradigma DuFlex: el comportamiento de percepción, turnos y acciones se controla mediante context streams multimodales, prompts de comportamiento y esquemas de herramientas sin máquinas de estado externas.
- Razonamiento de longitud variable intercalado con la conversación.
- Multilingüismo limitado a inglés y chino según los metadatos.
- Extracción de características (tag `feature-extraction`) y pipeline `any-to-any`.

## Casos de uso
- Atención al cliente por voz en tiempo real: el modelo mantiene una conversación dúplex mientras consulta sistemas internos mediante herramientas, sin cortar el audio al usuario; su gestión de barge-in permite interrumpir y corregir la intención sobre la marcha.
- Doblaje y localización automatizada: encaja en la plataforma de doblaje multilingüe de AMAImedia (NOESIS) para sincronizar voz y vídeo en inglés y chino, con detección de segmentos de habla y generación de locución.
- Asistentes de escritorio con agentes en segundo plano: mediante CPM-o Desktop, el modelo mantiene una conversación de baja latencia en primer plano y despacha tareas largas a agentes como Codex o Claude Code sin bloquear el diálogo.
- Análisis de vídeo en directo con acciones: vigilancia o asistencia remota donde el modelo percibe el flujo de vídeo, describe lo que ocurre y ejecuta herramientas (registro de eventos, notificaciones) mientras sigue hablando con el operador.
- Interfaces de accesibilidad: control por voz y visión para usuarios con discapacidad visual o motora, con respuestas habladas y ejecución de acciones sobre aplicaciones.
- Pruebas de agentes ómnimodales en investigación: evaluación de políticas de gestión de turnos, respuesta proactiva y barge-in mediante DuFlex, con latencias de decisión por fotograma en el orden de 0,88 s en hardware local (según la card).
- Despliegue local en dispositivos Apple: los pesos en formato MLX fp16 permiten explorar inferencia en equipos con Apple Silicon, aunque la memoria requerida queda por verificar al no publicarse cifras para esta conversión.

## Benchmarks y rendimiento
Los datos de evaluación figuran en la model card del modelo original MiniCPM-o 5.5. Son cifras declaradas por el autor del modelo base y no constan verificaciones independientes en la información disponible.

| Benchmark | MiniCPM-o 5.5 | Doubao-Seed-Realtime-1.0 | GPT-Live-1 | Gemini 4 Live |
|---|---|---|---|---|
| Omni-StreamingEval | 76,6 | 61,5 | no disponible | no disponible |
| FDB v1.5 | 86,4 | no disponible | 80,1 | no disponible |
| FDB v3 | 60,0 | no disponible | no disponible | 59,0 |

La card afirma que MiniCPM-o 5.5 alcanza el estado del arte en modelos ómnimodales por debajo de 100B parámetros. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto o código en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible para este repositorio concreto. Como referencia, la card del modelo base cita una huella de 7,58 GiB tras aplicar LES 2.0 y optimizaciones de cuantización (frente a 42,4 GiB sin ellas), cifra que corresponde al modelo optimizado y no necesariamente a estos pesos fp16 de 34,3 GB.
- GPU recomendadas: no disponible. La card menciona ejecución en tiempo real en M4 iPad con las optimizaciones anteriores y trabajo de cuantización del autor en una RTX 3060 Laptop de 6 GB y, para modelos de 9B o más, alquiler de H200/Blackwell.
- Encaje en GPU de consumo: no confirmado para esta conversión; 34,3 GB de repositorio exceden la VRAM de las GPU de consumo habituales en fp16.
- Opciones de despliegue: `transformers` con código personalizado (`trust_remote_code`) y, por el nombre del repositorio, MLX para Apple Silicon; también se etiqueta `onnx`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para esta conversión. La card del modelo base cita una latencia P95 de decisión por fotograma de 0,88 s con LES 2.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Omni-StreamingEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-MiniCPM-o-5_5-MLX-fp16 (esta conversión) | 35B totales / 3B activos | no disponible | 76,6 (cifra del modelo base) | Apache 2.0 | Hugging Face, 0 descargas |
| MiniCPM-o 5.5 (OpenBMB) | 35B totales / 3B activos | no disponible | 76,6 | no disponible en la información | publicación oficial, según la card |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | 61,5 | propietaria | API comercial |
| GPT-Live-1 | no disponible | no disponible | no disponible en Omni-StreamingEval; 80,1 en FDB v1.5 | propietaria | API comercial |
| Gemini 4 Live | no disponible | no disponible | no disponible en Omni-StreamingEval; 59,0 en FDB v3 | propietaria | API comercial |

## Limitaciones y advertencias
- Conversión de terceros: no se documenta el proceso de conversión a MLX fp16, la validación numérica frente a los pesos originales ni los scripts utilizados; el repositorio no tiene descargas ni "likes".
- Riesgo de alucinación: no se evalúa en la información disponible; en tareas de agente con herramientas, la ejecución de acciones sobre la base de percepciones erróneas es un riesgo relevante.
- Idiomas: solo inglés y chino; no hay soporte declarado de castellano.
- Longitud de contexto: no disponible; limita la planificación de conversaciones largas o de sesiones con muchos turnos.
- Licencia Apache 2.0 declarada, pero la card no detalla términos adicionales ni restricciones de uso comercial de los componentes del modelo base.
- Los benchmarks proceden de la card del modelo base, no de esta conversión; no hay mediciones independientes para los pesos MLX fp16.
- La card incluye un banner de donaciones y enlaces externos; conviene tratarlos como contenido promocional no verificado.
- Requisitos de hardware sin documentar para esta variante: no se indica VRAM mínima, soporte de cuantización ni latencias medidas para MLX fp16.
- Compatibilidad de despliegue limitada: no se declara soporte para motores de inferencia de servidor como vLLM o TGI.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/Qwen3.5-35B-A3B-MiniCPM-o-5_5-MLX-fp16
- GitHub de MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o
- Documentación de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- Repositorio CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog de OpenBMB: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground (global): https://platform.modelbest.ai/playground/duplex
- Playground (CN): https://platform.modelbest.cn/playground/duplex
- Guía de API (global): https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API (CN): https://platform.modelbest.cn/console/docs/api/o5_5
- README en chino: https://huggingface.co/openbmb/MiniCPM-o-5_5/blob/main/README_zh.md
- Artículos referenciados: arXiv 2604.27393, arXiv 2509.18154, arXiv 2408.01800
- Sitio del autor: https://www.amaimedia.com
- Perfil en X: https://x.com/AMAImediacom
- Telegram del autor: https://t.me/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
