# disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G es un empaquetado en formato Basalt v3 de un modelo MoE de DeepSeek, derivado de la release GGUF "abliterated" de OrcaRouter, que a su vez parte de los pesos base de DeepSeek-V4.1-Flash-1214. El autor del repositorio es disillusioned y el objetivo es ofrecer una variante de precisión mixta (etiquetada 256G) ejecutable en una GPU de consumo mediante offload dinámico de expertos desde NVMe.

El paquete es solo texto: incluye tokenizador, plantilla de chat y una tabla Engram de n-gramas de 110,6 GB en cuantización IQ4_NL, mientras que los pesos de visión y DSpark se han omitido. La reducción de comportamiento de rechazo ("abliteration") la realizó OrcaRouter sobre el modelo original; el pack de Basalt se limita a convertir y verificar esa release.

Su relevancia práctica es que demuestra inferencia de un MoE grande con presupuesto de memoria muy ajustado (15,6 GiB en GPU, 7,8 GiB en RAM y 195,8 GiB de expertos respaldados por NVMe) sobre una RTX 5090 de 32 GB, con un rendimiento medido de 6,86-8,00 tok/s en decodificación. Es material de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tabla Engram de n-gramas; pesos en precisión mixta |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens configurados (no probado a longitud completa) |
| Tipos de cuantizacion | Expertos enrutados: IQ2_S, IQ3_XXS, IQ3_S, MXFP4; tabla Engram en IQ4_NL; KV cache en FP8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | Basalt (.basalt); origen en GGUF |
| Tamano del repositorio | 347,1 GB (archivo único de 347,06 GB) |
| Libreria | basalt (Basalt 0.8.0) |
| Modelo base | orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture of experts con pesos en precisión mixta: los expertos enrutados se almacenan en cuatro formatos de cuantización distintos (IQ2_S, IQ3_XXS, IQ3_S y MXFP4) y se leen bajo demanda desde NVMe según qué expertos active cada token. Adicionalmente incorpora una tabla Engram de n-gramas de 110,6 GB cuantizada en IQ4_NL, que en la máquina de pruebas excede la RAM disponible (64 GB) y se lee desde disco solapada con otras operaciones.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO; la model card no los documenta. La innovación destacable del empaquetado es el esquema de colocación de memoria de Basalt: 15,6 GiB de pesos en GPU, 7,8 GiB en RAM y 195,8 GiB de expertos en NVMe, con presupuesto configurable de expertos residentes en host (`--resident-budget-gib`) y reserva de RAM (`--ram-reserve-mib`). La variante "abliterated" proviene de OrcaRouter, que redujo el comportamiento de rechazo del modelo base; no se detalla la técnica empleada.

## Capacidades

- Generación de texto en inglés y chino; el paquete es solo texto (sin visión ni audio, ya que los pesos de visión y DSpark se omiten).
- Razonamiento con modo "thinking" desactivable; las pruebas locales se ejecutaron con thinking off.
- Llamada a herramientas (tool calling) y recuperación tras errores de herramienta: 5/5 y 2/2 en las comprobaciones locales con fixtures.
- Salida estructurada: JSON (2/2) y esquemas (1/1) en las pruebas locales.
- Seguimiento de instrucciones (2/2) y precisión de respuesta (5/6) en un conjunto reducido de 18 peticiones.
- Procesamiento de entradas largas: se probó una petición de prefill de 5.015 tokens con resultado correcto.
- No hay evidencia publicada de capacidades de agente multi-paso más allá de las pruebas de tool calling con fixtures.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar el efecto de la abliteración en un MoE grande, comparando respuestas con la versión original de DeepSeek-V4.1-Flash-1214 en condiciones controladas (greedy, seed fijo).
- Evaluación de inferencia con offload NVMe: sirve como banco de pruebas para medir latencia y throughput de Basalt con expertos respaldados por disco en hardware de consumo (RTX 5090 + 64 GB RAM + NVMe PCIe 5.0).
- Experimentos de cuantización mixta: al combinar IQ2_S, IQ3_XXS, IQ3_S y MXFP4 en distintos expertos, permite analizar el impacto de cada formato en calidad y velocidad de decodificación.
- Generación de texto en inglés y chino en entornos de laboratorio: con 131.072 tokens de contexto configurados, es adecuado para tareas de resumen o análisis de documentos largos siempre que se acepte el rendimiento de 6,86-8,00 tok/s.
- Pruebas de salida estructurada y tool calling: los resultados locales (JSON 2/2, schema 1/1, tool calls 5/5) lo hacen utilizable para validar pipelines de function calling antes de migrar a un modelo de producción.
- Estudio de la tabla Engram: la tabla de n-gramas de 110,6 GB en IQ4_NL permite investigar el impacto de este componente en la perplejidad y en el coste de lectura desde disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos son mediciones locales de Basalt 0.8.0 con un cliente, un warmup, KV en FP8, decodificación greedy, seed 42 y thinking off; el throughput es la mediana de cinco peticiones en streaming de 128 tokens:

| Workload | Trials validos | Decode (tok/s) | TTFT (s) |
|---|---:|---:|---:|
| Prose | 5/5 | 8,00 [5,67-8,25] | 5,30 |
| Code | 5/5 | 6,86 [4,10-7,84] | 5,84 |

Comprobaciones funcionales locales (18 peticiones, límite de 128 tokens, tool calls con fixtures nunca ejecutados):

| Check | 256G |
|---|---:|
| Answer accuracy | 5/6 |
| Instruction following | 2/2 |
| JSON | 2/2 |
| Schema | 1/1 |
| Tool calls | 5/5 |
| Tool recovery | 2/2 |
| Total | 17/18 |

Escenarios teóricos con la tabla Engram completa en RAM (no medidos, con ahorros ilustrativos de 1 ms y 5 ms por token): Prose pasaría de 8,00 a 8,07 y 8,34 tok/s; Code de 6,86 a 6,91 y 7,10 tok/s. El autor advierte que no se pudo ejecutar un benchmark completo emparejado ni reproducir la calidad, rechazo y caveats del modelo upstream.

## Requisitos de hardware

- Configuración probada: NVIDIA GeForce RTX 5090 con 32 GB de VRAM (Blackwell, SM 120), 64 GB de RAM de sistema y Samsung 9100 PRO de 2 TB en NVMe PCIe 5.0 para almacenamiento y lectura de expertos bajo demanda.
- Colocación de pesos al arranque en Basalt 0.8.0: 15,6 GiB en GPU, 7,8 GiB en RAM y 195,8 GiB de expertos respaldados por NVMe (sin contar KV cache ni buffers temporales).
- Presupuesto de host configurable: el ejemplo usa `--resident-budget-gib 8` y `--ram-reserve-mib 6144`; la memoria libre determina cuántos expertos se leen desde NVMe.
- No cabe en GPU de consumo sin offload: requiere almacenamiento NVMe de alta velocidad (se recomienda PCIe 5.0) y al menos 64 GB de RAM para el esquema probado.
- Despliegue: Basalt 0.8.0 (release oficial, sin compilación desde fuentes), con driver NVIDIA compatible, cuBLAS 13 y `uv`. El servidor se lanza con `./bin/basalt serve --model ... --kv fp8 --max-context 131072`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput medidos: TTFT mediano de 5,30 s (prosa) y 5,84 s (código); decodificación de 8,00 y 6,86 tok/s. En una petición Basalt esperó 30 s a que hubiera RAM libre, y los tiempos de primer token individuales pueden superar las medianas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G | no disponible | 131.072 configurados | 6,86-8,00 tok/s en RTX 5090 con offload NVMe | MIT | Hugging Face (formato Basalt) |
| orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (GGUF) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | MIT | Hugging Face (pesos base) |

No se dispone de datos de parámetros, contexto ni benchmarks de las dos alternativas en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo "abliterated": OrcaRouter redujo el comportamiento de rechazo, por lo que puede generar contenido dañino. El autor lo etiqueta explícitamente como uso de investigación y exige salvaguardas antes de cualquier despliegue.
- Solo texto: los pesos de visión y DSpark se han omitido en este empaquetado.
- Idiomas limitados a inglés y chino; no hay evidencia de rendimiento en castellano.
- El límite de contexto de 131.072 tokens está configurado pero no se ha probado a longitud completa.
- Rendimiento muy bajo para uso interactivo: 6,86-8,00 tok/s y TTFT de más de 5 s en la configuración probada; además, la espera por RAM libre puede añadir decenas de segundos.
- La tabla Engram de 110,6 GB excede los 64 GB de RAM de la máquina de pruebas, lo que introduce lecturas desde disco cuyo coste no se aisló en los logs.
- Las comprobaciones funcionales (17/18) son un conjunto reducido de 18 peticiones con fixtures; el propio autor advierte que no establecen paridad con benchmarks ni reproducen las métricas de calidad, rechazo y caveats del modelo upstream.
- Requiere hardware y software específicos (Basalt 0.8.0, cuBLAS 13, NVMe PCIe 5.0); no hay soporte documentado en otros motores de inferencia.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; la única métrica es 5/6 en precisión de respuesta sobre 6 preguntas.
- Licencia MIT heredada de los pesos base de DeepSeek; el uso comercial está permitido por la licencia, pero el comportamiento del modelo abliterated puede incumplir políticas de uso aceptable de plataformas de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-256G
- Modelo base (GGUF abliterated de OrcaRouter): https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF
- Revisión concreta del modelo base: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF/tree/5eb4c98642af002456366f559d3b27419d2cc53b
- Notas de uso del modelo base: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF/blob/5eb4c98642af002456366f559d3b27419d2cc53b/README.md
- Pesos base de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release Basalt 0.8.0: https://github.com/jesdga95/basalt/releases/tag/v0.8.0
- Requisitos de plataforma de Basalt: https://github.com/jesdga95/basalt/blob/v0.8.0/docs/platforms.md#release-archives
- Instalación de uv: https://docs.astral.sh/uv/getting-started/installation/
