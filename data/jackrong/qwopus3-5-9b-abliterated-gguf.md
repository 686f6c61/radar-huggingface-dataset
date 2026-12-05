# Jackrong/Qwopus3.5-9B-Abliterated-GGUF

## Resumen

Qwopus3.5-9B-Abliterated-GGUF es una distribucion en formato GGUF de un modelo multimodal de la familia Qwopus, desarrollado por el usuario Jackrong sobre la base de Qwen3.5-9B de Alibaba. Se trata de un modelo de 9.197 millones de parametros (9,2B) que combina capacidades de generacion de codigo, razonamiento y vision (pipeline image-text-to-text), y que ha sido sometido a un proceso de "abliteration" para reducir la tasa de rechazos ante peticiones sensibles sin degradar sus capacidades tecnicas.

El modelo hereda la arquitectura hibrida de Qwen3.5-9B, que alterna capas de atencion lineal y atencion completa en una proporcion 3:1, lo que permite manejar contextos largos con un coste computacional menor que un transformer de atencion completa puro. La version abliterated parte de Qwopus3.5-9B-Coder-Flash-v2, un modelo post-entrenado con RL (GSPO) orientado a comprimir el razonamiento y reducir el "overthinking" en bucles de agente.

Su relevancia actual radica en que ofrece un modelo de 9B con vision, contexto largo, soporte multilingue (incluido espanol) y licencia Apache 2.0, empaquetado en GGUF para su despliegue en llama.cpp y entornos de consumo. La reduccion de rechazos (del 98% al 3% en prompts sensibles segun el autor) lo hace atractivo para aplicaciones que requieren baja friccion conversacional, aunque con las advertencias de seguridad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (3:1 atencion lineal / atencion completa), base Qwen3.5-9B |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K (evaluado a 128K segun la model card) |
| Tipos de cuantizacion | GGUF (incluye Q8_0; otras variantes no detalladas) |
| Idiomas soportados | en, zh, ko, ja, ru, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 30,7 GB); compatible con transformers y llama.cpp |
| Modelo base | Jackrong/Qwopus3.5-9B-Coder-Flash-v2 (fundamento: Qwen/Qwen3.5-9B) |
| Pipeline | image-text-to-text (multimodal, vision) |
| Fecha de creacion | 2026-11-21 |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura hibrida de Qwen3.5-9B, que intercala capas de atencion lineal con capas de atencion completa en una relacion 3:1. Esta combinacion reduce el coste de atencion en contextos largos (hasta 128K tokens) manteniendo la capacidad de recuperacion de informacion de la atencion completa. El modelo es multimodal: procesa entrada de imagen y texto (image-text-to-text) y genera texto, lo que lo habilita para tareas de vision-lenguaje ademas de codigo y razonamiento.

El linaje de entrenamiento parte de Qwen3.5-9B, sobre el que se aplico un SFT (supervised fine-tuning) de calidad en la version v1 (Qwopus3.5-9B-Coder-Flash), con datos curados de codigo, depuracion, uso de herramientas y trayectorias de agente. Sobre esa base, la v2 (Coder-Flash-v2) aplica una pasada de RL con GSPO cuyo reward shaping penaliza el razonamiento defensivo, la verificacion circular y el exceso de tokens de pensamiento, premiando trayectorias concisas y de alta senal. La version abliterated parte de v2 y aplica la tecnica de abliteration para eliminar direcciones de rechazo en el espacio de activaciones, reduciendo la tasa de negativas del 98% al 3% en 100 prompts sensibles, manteniendo sintaxis de codigo (30/30) y cumplimiento benigno (20/20) sin bucles de repeticion. El autor reporta que el modelo usa aproximadamente un 28% menos de tokens de razonamiento por pregunta que el Qwen3.5-9B base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think), optimizado para cadenas de razonamiento concisas.
- Generacion y depuracion de codigo, con soporte para tareas de programacion y agentes de edicion (read, reason, call tools, edit, test).
- Capacidades matematicas y STEM (evaluado en MMLU-Pro de matematicas, fisica y quimica).
- Vision multimodal: procesa imagenes junto con texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling, heredado del entrenamiento de agente de la linea Coder-Flash.
- Razonamiento agentico multi-paso y bucles iterativos de codigo.
- Multilingue: ingles, chino, coreano, japones, ruso y espanol.
- Modo "abliterated": baja tasa de rechazos ante peticiones sensibles (3% en la evaluacion del autor).
- Compatible con endpoints y despliegue via llama.cpp y transformers.

## Casos de uso

- Agente de codigo en produccion: el modelo puede integrarse en bucles de CI/CD para leer errores de compilacion, razonar sobre la causa, invocar herramientas de edicion y aplicar parches, gracias a su soporte de tool calling y a la compresion de razonamiento que reduce la latencia por paso.
- Asistente de desarrollo en IDE: autocompletado y generacion de funciones con contexto de hasta 128K tokens, lo que permite incluir archivos completos o repositorios parciales en la ventana de contexto.
- Analisis de documentacion tecnica con imagenes: al ser multimodal, puede extraer informacion de diagramas, capturas de pantalla de errores o esquemas de arquitectura y combinarla con texto para generar explicaciones o codigo.
- Atencion al cliente tecnica multi-turno: conversaciones largas con contexto extenso y baja tasa de rechazos, adecuado para soporte de producto donde se requiere respuestas directas sin friccion excesiva.
- Generacion de codigo en pipelines de datos: tareas de transformacion, scripting y automatizacion donde el modelo debe producir codigo ejecutable rapidamente, beneficiandose de la reduccion de tokens de razonamiento (28% menos que el base).
- Evaluacion y resolucion de problemas STEM: asistencia en matematicas, fisica y quimica con un rendimiento reportado del 89,53% en MMLU-Pro STEM, util para tutoria tecnica o generacion de ejercicios resueltos.
- Procesamiento multilingue: traduccion tecnica y generacion de documentacion en espanol, ingles, chino, coreano, japones y ruso dentro de un mismo modelo.
- Prototipado local en hardware de consumo: al distribuirse en GGUF, puede ejecutarse en llama.cpp u Ollama en equipos con GPU consumer para pruebas y desarrollo offline.

## Benchmarks y rendimiento

El autor reporta resultados en MMLU-Pro STEM (1.500 preguntas: 500 de matematicas, 500 de fisica y 500 de quimica) a contexto de 128K, temperatura 1.0 y top_p 0.95, en cuantizacion Q8_0:

| Benchmark | Qwopus3.5-9B-Abliterated | Qwopus3.5-9B-Coder-Flash-v2 (original) |
|---|---|---|
| MMLU-Pro STEM (global) | 89,53% (1.343/1.500) | 89,60% (1.344/1.500) |
| MMLU-Pro Matematicas | 92,40% | no disponible |
| MMLU-Pro Fisica | 89,20% (446/500) | 87,80% (439/500) |
| MMLU-Pro Quimica | 87,00% | no disponible |
| Tokens de razonamiento (media) | 3.190,3 (mediana 615,0) | 2.073,3 (mediana 477,5) |
| Tokens de razonamiento vs Qwen3.5-9B base | ~28% menos (base: 4.425 media) | no aplica |

No se han publicado en la informacion disponible resultados de otros benchmarks como HumanEval, GSM8K o MMLU general.

## Requisitos de hardware

- VRAM estimada: para 9,2B parametros, en Q8_0 se requieren aproximadamente 10-11 GB; en Q4_K_M, alrededor de 6-7 GB; en Q5_K_M, unos 7-8 GB (estimaciones estandar para este tamano, no confirmadas en la model card).
- GPU recomendadas: A100 o H100 para despliegue en produccion con contexto largo y concurrencia; RTX 4090 (24 GB) para Q8_0 con contexto extendido; RTX 3090/4080 (16-24 GB) para cuantizaciones medias.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o mas en cuantizaciones Q4.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, transformers, y servidores compatibles con endpoints. vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que la compresion de razonamiento reduce el coste por paso en bucles de agente, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Qwopus3.5-9B-Abliterated | 9,2B | 128K | Apache 2.0 | Si (vision) | Baja tasa de rechazo (3%), GGUF |
| Qwopus3.5-9B-Coder-Flash-v2 | 9,2B | 128K | Apache 2.0 | Si (vision) | Modelo original, rechazo 98% |
| Qwen3.5-9B | 9B | 128K | Apache 2.0 (presumible) | Si (vision) | Modelo base, mas tokens de razonamiento (4.425 media) |
| no disponible | - | - | - | - | No se dispone de datos de otros modelos comparables en la informacion |

## Limitaciones y advertencias

- El proceso de abliteration reduce deliberadamente los rechazos de seguridad: el modelo puede generar contenido que el original bloquearia, lo que supone un riesgo en despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en contextos largos o tareas de razonamiento complejo; la evaluacion del autor se limita a MMLU-Pro STEM.
- La evaluacion de rechazos (n=100) y de benchmarks (1.500 preguntas) es limitada y realizada por el propio autor, sin validacion independiente.
- El contexto de 128K puede degradar la calidad en tareas de recuperacion precisa; no se han publicado pruebas de aguja en pajar.
- El soporte de espanol esta declarado, pero no se han publicado evaluaciones especificas de calidad en castellano.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo base Qwen3.5-9B y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El formato GGUF esta pensado para llama.cpp; el rendimiento en vLLM u otros servidores de alto throughput no esta confirmado.
- La fecha de creacion (2026-11-21) y el ecosistema Qwen3.5 son recientes; la comunidad y el soporte de herramientas pueden ser limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jackrong/Qwopus3.5-9B-Abliterated-GGUF
- Modelo base (Coder-Flash-v2): https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder-Flash-v2
- Linaje v1 (Coder-Flash): https://huggingface.co/Jackrong/Qwopus3-5-9B-Coder-Flash
- Modelo fundacional Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de fine-tuning del autor: https://github.com/R6410418/Jackrong-llm-finetuning-guide
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Perfil del autor en X: https://x.com/KyleHessling1
