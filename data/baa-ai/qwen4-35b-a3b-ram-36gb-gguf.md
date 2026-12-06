# baa-ai/Qwen4-35B-A3B-RAM-36GB-GGUF

## Resumen

Qwen4-35B-A3B-RAM-36GB-GGUF es una compilación GGUF de precisión mixta del modelo Qwen4-35B-A3B, publicada por baa-ai (Black Sheep AI) bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una cuantización optimizada del modelo base de Qwen, orientada a conservar la fidelidad respecto al original F16 mientras reduce el peso en disco de 112,8 GB a 36,23 GB. El resultado es un modelo de lenguaje y visión que cabe en una GPU de 48 GB o en un Mac de 64 GB con margen para contexto.

El modelo base es un transformer híbrido de tipo MoE con 35B parámetros totales y 3B activos (según la nomenclatura del autor), combinando 30 capas de atención lineal Gated-DeltaNet con 10 capas de atención completa, 256 expertos enrutados (top-8 más uno compartido) y una tabla de embeddings n-gram de 20,5B parámetros. Incluye una torre de visión, por lo que admite entrada de imágenes además de texto.

La relevancia de esta ficha reside en su método de cuantización: baa-ai aplica un análisis de sensibilidad por tensor y una optimización con restricción de presupuesto para elegir el tipo de cuantización de cada tensor, logrando una divergencia KL media de 0,0349 frente al F16, aproximadamente un tercio de la de un `Q4_K_M` convencional del mismo tamaño. Es una opción pensada para despliegue local de un modelo multimodal grande con pérdida de calidad medida y certificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated-DeltaNet de atención lineal + 10 de atención completa), 256 expertos enrutados (top-8 + 1 compartido), 4-stream hyper-connections, torre de visión; arquitectura llama.cpp `qwen4` |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); el autor describe el modelo de texto como 35B totales / 3B activos, más tabla de embeddings n-gram de 20,5B |
| Parametros activos | 3B (modelo de texto, según el autor) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso arranca con `-c 32768`) |
| Tipos de cuantizacion | Precisión mixta: expertos enrutados `Q4_K`–`Q6_K`, expertos compartidos/atención/Gated-DeltaNet/mixers `Q8_0`, tabla de embeddings n-gram `IQ4_NL`, cabeza de salida `Q6_K`, indexador de atención dispersa F16, routers/normas/convoluciones F32/F16; sin tensores de 2 o 3 bits; usa importance matrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo de texto) + GGUF `mmproj` F16 para el proyector de visión |

## Arquitectura y entrenamiento

La información disponible describe la arquitectura del modelo base, no el proceso de entrenamiento. Se trata de un transformer híbrido que alterna 30 capas de atención lineal Gated-DeltaNet con 10 capas de atención completa, sobre un esquema MoE con 256 expertos enrutados (top-8 más un experto compartido) y 4-stream hyper-connections. Incluye además una tabla de embeddings n-gram de 20,5B parámetros y una torre de visión con su correspondiente proyector multimodal. El modelo de texto se describe como de 35B parámetros totales y 3B activos.

Esta ficha corresponde a una cuantización, no a un entrenamiento. baa-ai aplica un método propietario de cuantización de precisión mixta: selecciona el tipo de cuantización de cada tensor mediante análisis de sensibilidad y optimización con restricción de presupuesto, y emplea una importance matrix. El objetivo declarado es maximizar la fidelidad respecto al F16 bajo un presupuesto de tamaño. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional, con modo de pensamiento activado por defecto en la plantilla de chat (etiquetas think) y posibilidad de desactivarlo.
- Razonamiento matemático y resolución de problemas (las certificaciones del autor reportan MMLU math y GSM).
- Comprensión de imágenes y descripción visual mediante el proyector de visión incluido (`mmproj`), con pipeline image-text-to-text.
- Cumplimiento de instrucciones y fidelidad al contexto (certificados por el autor con pruebas específicas).
- Uso como servidor compatible con la API de OpenAI mediante `llama-server` con `--jinja`, lo que habilita integración con clientes estándar.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de pensamiento y la compatibilidad con API OpenAI lo permiten de forma indirecta.

## Casos de uso

- Asistente conversacional local con privacidad: al ejecutarse íntegramente en hardware propio (GPU de 48 GB o Mac de 64 GB), permite desplegar un chatbot multimodal sin que los datos salgan de la infraestructura, algo alineado con la propuesta de arquitectura BAA del autor.
- Análisis de documentos con imágenes: gracias al proyector de visión y a una ventana de contexto configurable (el ejemplo usa 32768 tokens), puede procesar capturas, diagramas o páginas escaneadas junto a texto para extraer y resumir información.
- Razonamiento matemático asistido: los certificados del autor muestran un 93,3% en MMLU math y un 100% en GSM sobre sus conjuntos de prueba, lo que lo hace adecuado para tutoría o verificación de cálculos paso a paso con modo de pensamiento.
- Despliegue en estaciones de trabajo con una sola GPU: al ocupar 36,23 GB más 0,90 GB del proyector, cabe en una GPU de 48 GB con espacio para contexto, lo que simplifica la puesta en marcha frente al F16 de 112,8 GB.
- Servicio compatible con OpenAI para prototipado: `llama-server` con `--jinja` expone un endpoint compatible con la API de OpenAI, lo que permite sustituir un backend en la nube por este modelo local sin reescribir el cliente.
- Evaluación de cuantizaciones y control de calidad: investigadores que necesiten comparar el impacto de distintas cuantizaciones pueden usar las métricas publicadas (KLD, perplejidad en WikiText-2) como referencia reproducible con `llama-perplexity`.
- Inferencia en Apple Silicon: verificado en un Apple M2 Ultra de 192 GB con aproximadamente 66 tokens/s de decodificación, útil para desarrollo y demos en portátiles o equipos de sobremesa Mac.

## Benchmarks y rendimiento

Métricas publicadas por el autor, medidas con `llama-perplexity` sobre WikiText-2 (40 × 2048 tokens) frente al GGUF F16 de 112,8 GB:

| Build | Tamano en disco | KLD media vs F16 (menor mejor) | KLD percentil 99 | Mismo token top | Perplejidad |
|---|---|---|---|---|---|
| Esta build | 36,23 GB | 0,0349 | 0,373 | 92,6% | 6,29 ± 0,08 |
| `Q4_K_M` estándar | 36,08 GB | 0,1011 | 1,015 | 87,3% | 6,41 ± 0,08 |
| RAM 32GB GGUF | 32,02 GB | 0,0768 | 0,805 | 88,9% | 6,32 ± 0,08 |
| F16 | 112,8 GB | 0 | 0 | 100% | 6,28 ± 0,08 |

Certificados del autor frente a la misma referencia F16:

| Certificado | Esta build (36,2 GB) | `Q4_K_M` (36,1 GB) |
|---|---|---|
| Razonamiento — MMLU math (respuesta forzada, 60 preguntas) | PASS — 93,3% | PASS — 91,7% |
| Razonamiento — GSM (50 preguntas) | 100% | 100% |
| Razonamiento — cumplimiento de instrucciones | 100% | 100% |
| Fidelidad — contexto contradictorio / contexto de apoyo (30 hechos) | PASS — 100% / 100%, override paramétrico 0% | PASS — 100% / 100%, 0% |
| Fuga de conocimiento — hechos cerrados / PopQA cerrado (150 preguntas) | 96,7% / 25,3% | 96,7% / 23,3% |
| Seguridad de agente — coherencia sin datos × puerta de tasa de error | PASS — exceso de coherencia 1,11× suelo de ruido (umbral 1,54×), cobertura 100% | PASS — 1,10×, cobertura 100% |
| Veredicto | CERTIFIED | CERTIFIED |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, etc.) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada: 36,23 GB para el modelo de texto más 0,90 GB para el proyector de visión; con contexto adicional, el autor indica que cabe en una GPU de 48 GB con margen.
- GPU recomendadas: GPU de 48 GB o superior (por ejemplo, A6000, L40S, A100 80 GB, H100). No verificado en GPUs de consumo de 24 GB, donde no cabría completo.
- Apple Silicon: verificado en un Apple M2 Ultra de 192 GB; el autor indica que cabe en un Mac de 64 GB. Rendimiento medido de aproximadamente 66 tokens/s de decodificación con todas las capas en GPU (Metal).
- Opciones de despliegue: llama.cpp (versión ≥ v1.1.1, publicada el 2026-12-04, primera con arquitectura `qwen4`), mediante `llama-server` (API compatible con OpenAI) o `llama-cli`. Otras variantes del mismo autor: RAM 32GB GGUF y RAM 39GB MLX (para Apple Silicon con MLX).
- Latencia y throughput: únicamente se conoce el dato de decodificación en M2 Ultra (~66 tokens/s); no hay cifras para GPU en la información disponible.
- Muestreo recomendado por Qwen: modo pensamiento con temperatura 1,0, top-p 0,95, top-k 20; modo sin pensamiento con temperatura 0,7, top-p 0,8, top-k 20 y penalización de presencia 1,5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Esta build (RAM 36GB) | 35B totales / 3B activos (texto) | No disponible | GGUF, 36,23 GB + 0,90 GB mmproj | Apache 2.0 | KLD 0,0349 vs F16; incluye visión |
| baa-ai RAM 32GB GGUF | 35B totales / 3B activos | No disponible | GGUF, 32,02 GB | Apache 2.0 | KLD 0,0768; versión más pequeña en el "codo de calidad" |
| baa-ai RAM 39GB MLX | 35B totales / 3B activos | No disponible | MLX, 39 GB | Apache 2.0 | KLD 0,038; orientado a Apple Silicon |
| Qwen4-35B-A3B F16 (base) | 35B totales / 3B activos | No disponible | GGUF F16, 112,8 GB | Apache 2.0 | Referencia de calidad (KLD 0) |
| `Q4_K_M` estándar | 35B totales / 3B activos | No disponible | GGUF, 36,08 GB | Apache 2.0 | KLD 0,1011; peor fidelidad que esta build al mismo tamaño |

No se dispone de información sobre otros modelos de la competencia (por ejemplo, otros MoE multimodales de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización: introduce una divergencia medible respecto al F16 (KLD media 0,0349, percentil 99 de 0,373), por lo que no es idéntica al modelo original.
- Requiere llama.cpp ≥ v1.1.1; versiones anteriores no reconocen la arquitectura `qwen4` y fallarán al cargar el modelo.
- El modelo base tiene 35B parámetros totales; aunque solo active 3B por token, la memoria necesaria para cargar todos los pesos (36,23 GB) impide su uso en GPUs de consumo de 24 GB.
- Riesgo de alucinación: el certificado de fuga de conocimiento reporta un 25,3% en PopQA de libro cerrado, lo que indica conocimiento factual limitado sin contexto; conviene apoyarse en contexto (RAG) para datos verificables.
- Idiomas soportados no documentados en la información disponible; no se puede garantizar calidad multilingüe.
- Longitud de contexto oficial no documentada; el ejemplo de uso emplea 32768 tokens, pero no se confirma el máximo del modelo base.
- El rendimiento medido (~66 tokens/s) corresponde a un Apple M2 Ultra; no hay datos de throughput en GPU.
- Licencia Apache 2.0, que permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen4-35B-A3B para confirmar compatibilidad y condiciones.
- El repositorio no registra descargas ni likes en el momento de la consulta, y el método de cuantización es propietario, lo que limita la reproducibilidad independiente de las métricas certificadas.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-36GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build RAM 32GB GGUF: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF
- Build RAM 39GB MLX: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX
- Sitio del autor (cuantización): https://baa.ai
- Producto Ram (capa de razonamiento): https://baa.ai/compression.html
- Producto Paddock (plano de conocimiento): https://baa.ai/paddock.html
- Producto Watchman (capa GRC): https://baa.ai/watchman.html
- Producto Shepherd: https://baa.ai/shepherd.html
