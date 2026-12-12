# litert-community/MiniCPM5-1B

## Resumen

MiniCPM5-1B (LiteRT-LM) es la conversión al formato LiteRT-LM (anteriormente TensorFlow Lite) del modelo denso MiniCPM5-1B de OpenBMB, publicada por la comunidad litert-community. El objetivo es permitir inferencia completamente local en dispositivos móviles y hardware de borde, empaquetando los pesos en ficheros `.litertlm` con cuantización mixta para reducir huella de memoria y latencia. El modelo base es un transformer causal de tipo `LlamaForCausalLM` con 1.080.632.832 parámetros totales (679.552.512 no correspondientes a embeddings), 24 capas y atención GQA con 16 cabezas de consulta y 2 de clave-valor.

La relevancia de esta ficha reside en que traslada a un runtime de Google (LiteRT-LM) un modelo de la serie MiniCPM5 pensado para asistentes locales, agentes de código y flujos de tool calling en el dispositivo. Mantiene la ventana de contexto nativa de 131.072 tokens del modelo original y el modo de razonamiento híbrido mediante etiquetas think, activable con `enable_thinking`. La licencia Apache 2.0 facilita su integración comercial.

Esta versión concreta no incluye pesos en safetensors ni GGUF: solo distribuye artefactos `.litertlm` optimizados para el runtime LiteRT-LM 0.18.0 o superior, con tres recetas de cuantización distintas (W4 mixta para CPU, W4 optimizada para GPU y W8 dinámica). El repositorio ocupa 9,2 GB, lo que refleja la suma de los tres artefactos empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, `LlamaForCausalLM` |
| Parametros totales | 1.080.632.832 (~1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | W4 mixta INT4-block32 (lineales) / INT8 (embedding y lm_head) con activaciones FP32; W8 dinámica weight-only con activaciones FP32 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso estándar con 24 capas, normalización y atención con GQA de 16 cabezas de consulta y 2 de clave-valor, lo que reduce el coste de caché KV en contextos largos. Con 1.080 millones de parámetros totales y 679,5 millones no-embedding, el diseño prioriza un equilibrio entre capacidad y huella en dispositivos con memoria limitada. La ventana de contexto nativa es de 131.072 tokens, adecuada para conversaciones multi-turno y documentos extensos en el dispositivo.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original. Sí se documenta que el checkpoint incorpora un modo de razonamiento híbrido a través de una plantilla con etiquetas think, controlado por el parámetro `enable_thinking`, de modo que un único checkpoint actúa como asistente rápido o como razonador deliberado. La conversión a LiteRT-LM aplica cuantización post-entrenamiento: W4 mixta (INT4 por bloques de 32 en capas lineales, INT8 en embedding y cabeza de salida) con activaciones FP32, y una variante W8 dinámica weight-only con asignación estática de memoria de prefill.

## Capacidades

- Generación de texto y razonamiento deliberado mediante modo thinking activable.
- Generación de código, con rendimiento destacado en su clase según la model card.
- Uso de herramientas (tool calling / function calling) parseado por el propio runtime LiteRT-LM.
- Flujos de agente multi-paso y razonamiento encadenado.
- Capacidades multilingües limitadas a inglés y chino.
- Ejecución completamente local en Android y escritorio mediante LiteRT-LM.
- Modo asistente rápido (thinking desactivado) para baja latencia.
- Integración con la aplicación Edge Gallery para importación y prueba en dispositivo.

## Casos de uso

- Asistentes locales en Android: el modelo puede ejecutarse íntegramente en el dispositivo mediante LiteRT-LM y la app Edge Gallery, permitiendo conversaciones privadas sin conexión y con contexto de hasta 131.072 tokens para historiales largos.
- Agentes de código en el borde: con tool calling gestionado por el runtime, puede integrarse en editores o terminales móviles para autocompletar, explicar y refactorizar fragmentos de código sin enviar datos a la nube.
- Automatización de tareas con funciones externas: el parseo de llamadas a herramientas por parte de LiteRT-LM facilita encadenar consultas a APIs locales (calendario, ficheros, sensores) en aplicaciones móviles.
- Procesamiento de documentos extensos en dispositivo: la ventana de 131.072 tokens permite resumir contratos, informes o correos largos localmente, útil en entornos con requisitos de confidencialidad.
- Razonamiento matemático y STEM asistido: el modo thinking permite abordar problemas de varios pasos en aplicaciones educativas o de productividad sin depender de servidores.
- Despliegue embebido en hardware de borde: la cuantización W4/W8 reduce la huella de memoria, lo que permite ejecutar el modelo en dispositivos con recursos limitados para asistentes de campo o kioscos.
- Prototipado rápido en escritorio: la CLI `litert-lm` permite lanzar el modelo desde Hugging Face con un solo comando, adecuado para evaluaciones técnicas antes de integrarlo en una app.

## Benchmarks y rendimiento

La model card publica una comparativa de precisión entre la línea base en bf16 y la cuantización W4 sobre un benchmark de evaluación agregado (porcentajes):

| Categoria | FP (bf16) | W4 |
|---|---|---|
| Global | 66,16 | 60,91 |
| STEM | 58,07 | 53,36 |
| Ciencias sociales | 77,91 | 70,87 |
| Humanidades | 67,65 | 64,35 |
| Otros | 68,71 | 62,14 |
| Difíciles | 47,08 | 44,23 |

Las evaluaciones se realizaron con modo thinking desactivado, temperatura 0,6, top-p 0,95 y semilla 0. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; con ~1B parámetros y cuantización W4/W8 la huella de pesos se sitúa en el rango de cientos de megabytes, apta para memoria unificada de móviles modernos.
- GPU recomendadas: no se especifican modelos concretos; existe una variante `gpu_opt` optimizada para ejecución en GPU dentro de LiteRT-LM.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; el foco es hardware móvil y de borde.
- Opciones de despliegue: LiteRT-LM 0.18.0 o superior (CLI `litert-lm`, app Edge Gallery en Android); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| MiniCPM5-1B (LiteRT-LM, esta ficha) | ~1,08B | 131.072 | Apache 2.0 | `.litertlm`, LiteRT-LM |
| MiniCPM5-1B (openbmb, original) | ~1,08B | 131.072 | Apache 2.0 | Pesos BF16 en safetensors |
| Alternativas de ~1B de otras familias | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a otros modelos de la misma clase.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos de ~1B parámetros, especialmente en razonamiento complejo o dominios especializados.
- La cuantización W4 reduce la precisión global en unos 5,25 puntos porcentuales respecto a bf16 y más de 7 puntos en ciencias sociales, según la tabla publicada.
- Problema conocido del runtime: con un prefacio de conversación que incluye herramientas y ningún mensaje, la plantilla de chat falla con `Failed to apply template: undefined value`.
- Dependencia estricta de LiteRT-LM 0.18.0 o superior; no es utilizable con runtimes estándar de Hugging Face sin conversión.
- El repositorio solo contiene artefactos `.litertlm`; para otros formatos debe acudirse al modelo base de OpenBMB.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de las dependencias del runtime antes de un despliegue comercial.

## Enlaces

- Repositorio LiteRT-LM en Hugging Face: https://huggingface.co/litert-community/MiniCPM5-1B
- Modelo original (BF16): https://huggingface.co/openbmb/MiniCPM5-1B
- GitHub de OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Documentación de LiteRT: https://ai.google.dev/edge/litert
- Documentación de LiteRT-LM: https://ai.google.dev/edge/litert-lm
- App Edge Gallery (Google Play): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Releases de Edge Gallery: https://github.com/google-ai-edge/gallery/releases
- Wiki de Edge Gallery: https://github.com/google-ai-edge/gallery/wiki
- Paper de referencia: https://arxiv.org/abs/2506.07900
