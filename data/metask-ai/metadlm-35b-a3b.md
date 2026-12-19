# metask-ai/MetaDlm-35B-A3B

## Resumen

MetaDlm-35B-A3B es un modelo de lenguaje multimodal de tipo block-diffusion desarrollado por Metask Lab, publicado con pesos abiertos bajo licencia Apache-2.0. Se trata de un fine-tuning del modelo base Qwen/Qwen4-35B-A3B que combina una arquitectura MoE (35,04B parametros totales, 3B activos) con una arquitectura dual-stream denominada OVERTONE, que separa un flujo de borrador paralelo de solo lectura (+1,35 GiB de memoria GPU) de un backbone autorregresivo que verifica de forma sin perdida (0 B de mutacion de pesos).

El modelo esta orientado a decodificacion paralela mediante difusion por bloques, con una longitud de contexto nativa de 1.048.576 tokens (1M) y soporte multimodal de texto, imagen y video (hasta 224K). Su propuesta principal es reducir la latencia en contextos largos manteniendo la verificacion exacta del backbone, lo que lo situa como una alternativa a los LLM autorregresivos clasicos para cargas de trabajo con ventanas de contexto muy grandes.

Su relevancia actual radica en que combina tres elementos poco frecuentes en un unico checkpoint abierto: arquitectura MoE eficiente en inferencia, contexto de 1M tokens y decodificacion paralela con verificacion exacta, con un rendimiento declarado de hasta 3.265,6 tok/s en 1xH200 en modo `auto`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con block-diffusion y arquitectura dual-stream OVERTONE (Gated DeltaNet) |
| Parametros totales | 35,04B (35B segun el autor) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 113,9 GB) |

## Arquitectura y entrenamiento

MetaDlm-35B-A3B se construye sobre Qwen/Qwen4-35B-A3B como modelo base y anade una arquitectura de difusion por bloques (block-diffusion) con un diseno dual-stream llamado OVERTONE. El flujo de borrador paralelo es de solo lectura y ocupa aproximadamente 1,35 GiB de memoria GPU adicional, mientras que el backbone autorregresivo actua como verificador sin mutar sus pesos (0 B de mutacion), lo que permite decodificacion especulativa con verificacion exacta. El modelo emplea capas Gated DeltaNet, segun las etiquetas de la model card, y esta disenado para decodificacion paralela de bloques en lugar de generacion token a token.

La model card menciona tres modos de servicio (incluido un modo `auto` que cambia los lotes pesados a un decodificador de 4 tokens) y una aceleracion de 2,04x-2,37x en decodificacion paralela de contexto largo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta integrado con SGLang como runtime de despliegue y requiere `custom_code` en transformers.

## Capacidades

- Generacion de texto y razonamiento en dominios matematicos, cientificos y de conocimiento general.
- Comprension multimodal de imagen y video (hasta 224K), con pipeline `image-text-to-text`.
- Razonamiento sobre contexto largo nativo de 1M tokens, con decodificacion paralela acelerada.
- Capacidades multilingues limitadas a ingles y chino.
- Modo de decodificacion `auto` con verificacion exacta del backbone y decodificacion especulativa.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes tecnicos o expedientes de cientos de miles de tokens en una sola pasada gracias a su contexto nativo de 1M, evitando estrategias de chunking y recuperacion.
- Comprension de video de larga duracion: con soporte de video hasta 224K y contexto de 1M, es adecuado para resumir grabaciones, extraer eventos o responder preguntas sobre material audiovisual.
- Razonamiento matematico y cientifico asistido: sus resultados declarados en MATH-500 (98,2%) y GPQA Diamond (84,85%) lo hacen util para tutoria avanzada, generacion de problemas y verificacion de derivaciones.
- Revision de codigo sobre repositorios completos: el contexto de 1M permite cargar varios ficheros simultaneamente para detectar inconsistencias entre modulos, aunque no se documenta tool calling.
- Atencion al cliente multilingue (en/zh): conversaciones multi-turno con historial largo en ingles y chino, aprovechando la ventana de contexto extendida.
- Servicio de inferencia de alto throughput: con hasta 3.265,6 tok/s en 1xH200 en modo `auto`, es adecuado para despliegues con muchos usuarios concurrentes donde la latencia de decodificacion es critica.
- Analisis de imagenes tecnicas: diagramas, capturas de pantalla o figuras cientificas combinadas con preguntas textuales dentro del pipeline `image-text-to-text`.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Tarea | Resultado (modo Auto) |
|---|---|---|
| AIME 2026 (avg@8) | Razonamiento matematico | 93,75% |
| MATH-500 | Razonamiento matematico | 98,2% |
| GPQA Diamond | Razonamiento cientifico | 84,85% |
| Humanity's Last Exam (Text-Only) | Conocimiento de frontera | 23,4% |
| AA-LCR (n=100) | Razonamiento en contexto largo | 77,0% |

La model card reporta ademas una puntuacion agregada de "Core Intelligence (9 Suites)" de 72,32 para MetaDlm-35B-A3B, frente a 70,24 de Clover-35B-A3B-Preview, 61,04 de Mercury 2.5, 60,37 de DiffusionGemma 26B-A4B y 46,62 de LLaDA2.2-Flash. El pico de throughput declarado es de 3.265,6 tok/s en 1xH200 con 32 peticiones concurrentes en modo `auto`.

## Requisitos de hardware

- El repositorio ocupa 113,9 GB en safetensors; el autor no publica cifras de VRAM por cuantizacion.
- El borrador paralelo anade aproximadamente 1,35 GiB de memoria GPU sobre el backbone.
- El pico de throughput declarado (3.265,6 tok/s) se midio en 1xH200 con 32 peticiones concurrentes.
- No se documenta compatibilidad con GPU de consumo (RTX 4090 u otras); el tamano del checkpoint sugiere que no cabe en GPU consumer sin cuantizacion agresiva, pero no hay datos oficiales.
- Runtime recomendado: SGLang (etiqueta `sglang` en la model card). No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Requiere `custom_code` en transformers, por lo que la integracion con runtimes genericos puede requerir pasos adicionales.
- Latencia y throughput en otras configuraciones: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Core Intelligence (9 suites) | Modalidades | Verificacion | Licencia |
|---|---|---|---|---|---|---|
| MetaDlm-35B-A3B | 35B / 3B MoE | 1M | 72,32 | Texto + imagen + video (224K) | Exacta sobre backbone | Apache-2.0 |
| Clover-35B-A3B-Preview | 35B / 3B MoE | 256K cache | 70,24 | Solo texto | Self-verify relajada | Apache-2.0 |
| DiffusionGemma 26B-A4B | 25,2B / 3,8B MoE (+0,55B ViT) | 256K | 60,37 | Texto + imagen + video | No | Open weights |
| LLaDA2.2-Flash | 100B / 6,1B MoE | 128K | 46,62 | Texto / codigo / tools | No (edicion Levenshtein) | Open weights |
| Mercury 2.5 | No divulgado | 260K | 61,04 | Texto / codigo / tools | No | API propietaria |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y aparecen como no verificados en el model-index.
- Solo se soportan ingles y chino; no hay cobertura documentada de castellano ni de otros idiomas.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agenticos.
- El conocimiento de frontera es debil: 23,4% en Humanity's Last Exam (texto), muy por debajo de los resultados en matematicas.
- El modelo requiere `custom_code`, lo que complica la portabilidad entre runtimes y puede introducir dependencias fragiles.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento en dominios sensibles.
- El checkpoint de 113,9 GB y la ausencia de guias de cuantizacion implican requisitos de hardware elevados para despliegue local.
- Aunque la licencia es Apache-2.0, el modelo base (Qwen/Qwen4-35B-A3B) impone sus propios terminos que conviene revisar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/metask-ai/MetaDlm-35B-A3B
- Informe tecnico interactivo 3D: https://lab.metask-ai.com/metadlm
- Repositorio GitHub del runtime: https://github.com/metask-ai/MetaDlm
- Informe tecnico PDF: https://huggingface.co/metask-ai/MetaDlm-35B-A3B/resolve/main/TECHNICAL_REPORT.pdf
- Metask Lab: https://lab.metask-ai.com
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- arXiv: 2611.24636 (referenciado en las etiquetas de la model card)
