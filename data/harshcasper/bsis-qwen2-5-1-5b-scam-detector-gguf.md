# harshcasper/bsis-qwen2.5-1.5b-scam-detector-GGUF

## Resumen

BSIS Scam Detector GGUF es la exportación cuantizada del modelo `harshcasper/bsis-qwen2.5-1.5b-scam-detector`, un detector de estafas por SMS y WhatsApp desarrollado por HarshCasper dentro del pipeline BSIS (Bharat Scam Identification System). Se construye sobre Qwen2.5-1.5B mediante un ajuste fino con LoRA posteriormente fusionado en fp16, y su función es leer un único mensaje y devolver un JSON estricto con tres campos: `scam_probability`, `tactics` y `warning`. El modelo está diseñado para ejecutarse íntegramente offline en dispositivos móviles, sin conexión a servidores externos.

La relevancia del modelo reside en su enfoque de privacidad y cobertura lingüística: cubre 23 idiomas, con especial énfasis en lenguas indias (hindi, bengalí, maratí, tamil, telugu, guyaratí, canarés, malabar, oriya, punyabí, urdu, asamés, entre otras) además del inglés, y está pensado para usuarios indios que reciben mensajes fraudulentos en su idioma materno. El formato GGUF permite su despliegue en Android mediante PocketPal AI o en escritorio con llama.cpp y Ollama.

Con 1.543.714.304 parámetros (aproximadamente 1,5B), el modelo ocupa 1,53 GiB en cuantización Q8_0 y 940,5 MiB en Q4_K_M, lo que lo sitúa en el rango de dispositivos consumer y teléfonos de gama media-alta. La licencia Apache 2.0 facilita su uso comercial, aunque las métricas publicadas por el autor muestran limitaciones importantes de recall en datos reales que conviene considerar antes de desplegarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA fusionado |
| Parámetros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; el prompt se trunca a 640 tokens en la verificación y la generación se limita a 320 tokens |
| Tipos de cuantización | Q8_0 (8 bits, 1,53 GiB) y Q4_K_M (4 bits, 5,08 BPW, 940,5 MiB); también existe fp16 GGUF de referencia |
| Idiomas soportados | hi, en, bn, mr, ta, te, gu, kn, ml, or, pa, ur, as, brx, doi, kok, ks, mai, mni, ne, sa, sat, sd (23 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde safetensors fp16 con `convert_hf_to_gguf.py` y cuantizado con `llama-quantize`, llama.cpp b12608) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only con atención causal estándar. Sobre esta base se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos fp16, dando lugar al modelo `harshcasper/bsis-qwen2.5-1.5b-scam-detector`. La exportación GGUF se realizó con las herramientas de llama.cpp (versión b12608), generando tres variantes: fp16 de referencia, Q8_0 y Q4_K_M.

Los datos de entrenamiento provienen del dataset `harshcasper/bsis` y son íntegramente sintéticos, generados por la "BSIS red-team arena" sobre Sarvam Token Factory. No se utilizaron mensajes reales de usuarios. El modelo está entrenado para responder exclusivamente con un JSON estricto cuando se le proporciona un system prompt fijo (que debe reproducirse literalmente, ya que forma parte del entrenamiento). No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es el formato de salida estructurado y la especialización en un único turno de clasificación con localización del aviso de advertencia en el idioma del usuario.

## Capacidades

- Clasificación de mensajes SMS y WhatsApp como estafa o seguros, devolviendo una probabilidad entre 0,0 y 1,0.
- Salida en JSON estricto con tres claves obligatorias: `scam_probability`, `tactics` y `warning`.
- Identificación de tácticas de fraude mediante identificadores de la taxonomía BSIS (por ejemplo, `social_friend_emergency`, `urgency`, `authority`, `social_proof`).
- Generación de advertencias localizadas en el idioma del usuario (hindi, hinglish, etc.).
- Cobertura multilingüe de 23 idiomas, con foco en lenguas indias y inglés.
- Ejecución offline en dispositivo, sin dependencia de red.
- Soporte de conversación de un solo turno (single-turn) con system prompt fijo.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtro de primera pasada en aplicaciones móviles de mensajería: el modelo se integra en PocketPal AI o en una app Android propia para analizar cada SMS entrante y mostrar una advertencia si `scam_probability` supera 0,5. Su tamaño de 1,53 GiB en Q8_0 permite ejecutarlo en teléfonos de gama media sin conexión.
- Detección de estafas en lenguas indias regionales: un usuario que recibe un mensaje fraudulento en tamil, bengalí o maratí obtiene una advertencia en su propio idioma, algo que los filtros basados en inglés no cubren.
- Módulo de seguridad en teclados o apps de SMS de terceros: el modelo puede invocarse localmente para clasificar mensajes antes de que el usuario interactúe con enlaces o números sospechosos.
- Herramienta de concienciación ciudadana: despliegue en quioscos o apps educativas que permiten al usuario pegar un mensaje y recibir una evaluación inmediata con explicación de las tácticas detectadas.
- Análisis por lotes en entornos con requisitos de privacidad: al ejecutarse offline con llama.cpp, permite procesar corpus de mensajes sin enviar datos a servidores externos, útil para ONG o investigadores que trabajan con datos sensibles.
- Filtro previo en pasarelas SMS empresariales: integrado como paso de triaje antes de un clasificador más costoso, reduce el volumen de mensajes que llegan a modelos mayores, aceptando su limitado recall como compromiso de coste.

## Benchmarks y rendimiento

Verificación del autor sobre una muestra estratificada de 50 filas del conjunto de test chatml de BSIS (25 estafas, 25 seguros, semilla 1930, decodificación greedy, máximo 320 tokens, prompt limitado a 640 tokens, llama.cpp b12608):

| Métrica | f16 GGUF | Q8_0 | Q4_K_M |
|---|---|---|---|
| JSON estricto válido | 94,0% | 100,0% | 96,0% |
| Claves requeridas presentes | 94,0% | 100,0% | 96,0% |
| Exactitud (accuracy) | 0,68 | 0,66 | 0,62 |
| Precisión | 0,6957 | 0,6538 | 0,5882 |
| Recall | 0,64 | 0,68 | 0,80 |
| F1 | 0,6667 | 0,6667 | 0,678 |
| Tasa de falsos positivos (FPR) | 0,28 | 0,36 | 0,56 |
| Tokens/s (M3, Metal) | 44,1 | 61,3 | 62,3 |

El autor advierte que la muestra de 50 filas implica pasos gruesos en las métricas (0,04 por fila en FPR) y que estos números deben leerse como una comprobación de cordura, no como un benchmark formal. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para Q8_0 y 1,0 GB para Q4_K_M, más overhead del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, Apple Silicon (M1 en adelante) y GPUs integradas modernas.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU de los últimos años; también en CPU.
- Despliegue en móvil: PocketPal AI en Android (Play Store o F-Droid) con carga de modelo local.
- Opciones de despliegue en escritorio: llama.cpp (`llama-cli`), Ollama (el repo incluye un Modelfile listo), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 61,3 tokens/s en Q8_0 y 62,3 tokens/s en Q4_K_M sobre Apple M3 con Metal, según el autor. No se documentan cifras para otras plataformas.
- El prompt debe renderizarse con la plantilla chat completa (system prompt fijo más mensaje de usuario con prefijo `SENDER: `); el modelo no produce JSON válido sin ese system prompt exacto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BSIS Scam Detector GGUF (este modelo) | 1,5B | no disponible | Detección de estafas en 23 idiomas indios, salida JSON | Apache 2.0 | Hugging Face, GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens (según la familia Qwen2.5) | Instrucciones generales, multilingüe | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B (sin ajuste) | 1,5B | 32.768 tokens | Modelo base de lenguaje | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de otros detectores de estafas comparables con las mismas características (tamaño, idiomas indios, formato GGUF y licencia permisiva). La comparación con la familia Qwen2.5 se ofrece como referencia de la base sobre la que se construye, no como alternativa funcional: el ajuste fino especializa el modelo en una tarea de clasificación con salida estructurada, a costa de perder capacidades generales de instrucción.

## Limitaciones y advertencias

- Recall bajo en datos reales: el autor reporta un recall de 0,2889 para el modelo fp16 sobre el conjunto de SMS del mundo real, lo que significa que la mayoría del spam de ese conjunto no se detecta. Los archivos cuantizados heredan esta limitación. Debe tratarse como filtro de primera pasada, nunca como veredicto final.
- Q4_K_M desplaza veredictos en mensajes seguros: la FPR sube de 0,28 (f16) a 0,56 (Q4_K_M), con un caso documentado de una alerta legítima de débito bancario clasificada como estafa (0,95) cuando el fp16 devolvía 0,05. Usar Q8_0 si las falsas alarmas importan más que el almacenamiento.
- Riesgo de alucinación en identificadores de táctica: tácticas fuera de las vistas en entrenamiento pueden inventarse en mensajes poco habituales; deben validarse contra la taxonomía BSIS.
- Muestra de verificación pequeña: 50 filas implican métricas con pasos gruesos; los números son una comprobación de cordura, no un benchmark.
- Datos de entrenamiento sintéticos: generados por la red-team arena de BSIS sobre Sarvam Token Factory, sin mensajes reales de usuarios; el rendimiento en distribución real puede diferir del de la muestra sintética.
- Dependencia estricta del system prompt: el modelo solo produce JSON cuando se incluye el system prompt exacto de entrenamiento; cambiarlo rompe el formato de salida.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad del modelo para decisiones automatizadas de seguridad.
- Cobertura de contexto: el prompt se limita a 640 tokens en la verificación y la generación a 320; mensajes muy largos o conversaciones multi-turno no están soportados de forma nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshcasper/bsis-qwen2.5-1.5b-scam-detector-GGUF
- Modelo base (fp16): https://huggingface.co/harshcasper/bsis-qwen2.5-1.5b-scam-detector
- Dataset BSIS: https://huggingface.co/datasets/harshcasper/bsis
- Repositorio GitHub del proyecto BSIS: https://github.com/HarshCasper/BSIS
- PocketPal AI (Google Play): https://play.google.com/store/apps/details?id=com.pocketpalai
- PocketPal AI (F-Droid): https://f-droid.org/packages/com.pocketpalai/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
