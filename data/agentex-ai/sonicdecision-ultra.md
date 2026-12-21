# agentex-ai/SonicDecision-Ultra

## Resumen

SonicDecision-Ultra es un modelo de clasificación de texto y enrutamiento de decisiones desarrollado por agentex-ai, publicado bajo licencia Apache 2.0. Forma parte de la línea de tres niveles SonicDecision (Nano, Pro y Ultra) y está diseñado para ejecutarse de forma local y autohospedada con un consumo de recursos muy reducido: el checkpoint en cuantización Q4_g64 ocupa 327,3 MiB y se apoya en un backbone denominado Harrier-0.6B con ventana de contexto de 32K tokens mediante RoPE.

El modelo resuelve el problema de enrutar y clasificar consultas con baja latencia y coste cero de API, separando un "Sistema 1" rápido (clasificación directa con cabezales ligeros y expertos residuales ProtoMoE) de una escalada calibrada hacia un "Sistema 2" (un LLM mayor) cuando la confianza es insuficiente. Es relevante porque ofrece probabilidades calibradas (ECE-15 de 0,0599 tras temperatura óptima T_opt=1,171) y un rendimiento en latencia de 40,83 ms P50 a batch 1 y 785,9 QPS a batch 32 sobre A100-80GB.

La línea completa incluye soporte multilingüe (inglés y chino, más multilingüe en Pro), capacidades multimodales opcionales mediante un DINOv2-small congelado en Q8_0 y un SDK disponible en cinco lenguajes (Python, Go, TypeScript, Rust y C++).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Harrier-0.6B con RoPE de 32K, cabezales ligeros ProtoMoE y expertos residuales LoRA; opcionalmente con DINOv2-small congelado para visión |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el repo ocupa 5,2 GB y el checkpoint Q4_g64 327,3 MiB) |
| Parametros activos | No disponible (no se confirma que sea MoE en el sentido estricto; se describe como "proto-moe" con expertos residuales enchufables de 0,9–2,3 MiB en Q8_0) |
| Longitud de contexto | 32K tokens (RoPE) |
| Tipos de cuantizacion | Q4_g64 (checkpoint principal de 327,3 MiB), Q8_0 (expertos residuales y DINOv2-small de 23,8 MiB), ONNX (pilot_heads.onnx de 45,19 MiB) |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

SonicDecision-Ultra combina un backbone transformer Harrier-0.6B con RoPE de 32K tokens y una arquitectura de enrutamiento en dos capas: un "MenuFamiliarityGate" basado en similitud coseno (umbral 0,70) que decide si la consulta cae dentro del dominio conocido o debe delegarse al backbone congelado en modo zero-shot, y un conjunto de seis expertos residuales ProtoMoE enchufables (0,9–2,3 MiB en Q8_0) entrenados sobre particiones oficiales de train de datasets públicos (incluyendo twitter-financial y FiQA-2018 con cero solapamiento contra Financial PhraseBank) con early stopping interno 85/15 y sin fuga de datos de test/eval/OOD.

El modelo incorpora calibración de probabilidades por nivel mediante temperatura óptima (T_opt=1,171, tau=0,05855), reduciendo la NLL de 0,6084 a 0,6011 y el ECE-15 de 0,0743 a 0,0599. La escalada calibrada intercepta el 99,6% de los ítems de WinoGrande fuera de capacidad con p_max < 0,60 y los deriva a un Sistema 2 (cualquier LLM mayor). El paquete pilot_heads.onnx (45,19 MiB) agrupa el gate, los expertos residuales y el fallback zero-shot en un único grafo con error máximo de 2,35e-7 y sin ficheros .onnx.data auxiliares. Se menciona el uso de Triton RoPE (PR #238) para acelerar la inferencia en Pro.

## Capacidades

- Clasificación de texto y enrutamiento de decisiones con probabilidades calibradas.
- Razonamiento zero-shot sobre dominios no vistos (OOD) mediante fallback al backbone congelado.
- Capacidades multimodales opcionales con DINOv2-small congelado en Q8_0 (87,8% CIFAR-100 y 99,0% en vídeo de 4 fotogramas en Ultra).
- Soporte multilingüe (inglés y chino; Pro añade multilingüe nativo).
- Escalada calibrada a un Sistema 2 (LLM mayor) cuando la confianza es baja.
- SDK en cinco lenguajes: Python, Go, TypeScript, Rust y C++.
- Exportación a ONNX en un único grafo autocontenido.
- Compatibilidad con endpoints (tag endpoints_compatible) y modo conversacional.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo clasifica la intención del usuario en milisegundos (40,83 ms P50 en Ultra) y decide si responde directamente o escala a un LLM mayor, reduciendo el coste de API.
- Filtrado previo en pipelines de RAG: antes de invocar un modelo generativo, SonicDecision-Ultra evalúa la familiaridad de la consulta con el dominio conocido y evita llamadas innecesarias al Sistema 2.
- Análisis de sentimiento financiero: con 80,04% en Financial PhraseBank en modo zero-shot, puede clasificar titulares y noticias financieras en tiempo real sin depender de servicios en la nube.
- Moderación y clasificación de contenido en edge: con 327,3 MiB en Q4 y exportación ONNX, cabe en dispositivos con recursos limitados para clasificar texto en local.
- Clasificación de imágenes y vídeo en edge: con el módulo DINOv2-small opcional (23,8 MiB) alcanza 87,8% en CIFAR-100 y 99,0% en vídeo de 4 fotogramas, útil para triaje visual de bajo coste.
- Control de calidad en pipelines de datos: el modelo puede etiquetar grandes volúmenes de texto (785,9 QPS a batch 32 en A100) para filtrar, deduplicar o priorizar muestras antes de entrenar otros modelos.
- Detección de consultas fuera de dominio: el gate de familiaridad (umbral coseno 0,70) permite interceptar el 99,6% de ítems fuera de capacidad y derivarlos a un Sistema 2, evitando respuestas erróneas.

## Benchmarks y rendimiento

| Benchmark | Regimen | Nano (63,5 MiB) | Pro (200,2 MiB) | Ultra (327,3 MiB) | Jev 1.14 (API nube, ~92 ms) |
|---|---|---|---|---|---|
| GLUE-SST2 (OOD) | Zero-Shot | 83,5% | 82,5% | 92,0% | — |
| DBpedia-14 (OOD) | Zero-Shot | 77,5% | 88,5% | 93,5% | — |
| GLUE-RTE (OOD) | Zero-Shot | 50,0% | 52,0% | 77,5% | — |
| JudgeBench (350) | Zero-Shot / S2 | 57,4% (100% → S2) | 58,6% (→ S2) | 54,6% (→ S2) | 78,6–83,8% |
| JevBench (hard) (111) | Zero-Shot / Hyb | 34,2% / 82,0% | 33,3% / 82,0% | 29,7% / 82,0% | 87,9–90,0% |
| Financial PhraseBank | Zero-Shot / fin | 65,6% | 69,6% | 80,0% (Zero-Shot) | 77,0% |
| AG News (7.600) | In-Domain train | 92,8% | — | — | — |
| Hyb (24.245 Bench) | — | 82,11% | 83,75% | 85,95% | — |
| OOD no visto | — | — | — | 87,67% | — |
| CIFAR-100 (visión opcional) | — | 87,5% | 71,5% | 87,8% | — |
| Vídeo 4 fotogramas (visión opcional) | — | 97,0% | 91,0% | 99,0% | — |

Métricas de calibración y latencia (A100-80GB, Z_C cacheado):

| Metrica | Nano | Pro | Ultra |
|---|---|---|---|
| T_opt | 1,093 | 1,265 | 1,171 |
| tau | 0,05465 | 0,06325 | 0,05855 |
| NLL | 0,7405 → 0,7382 | 0,715 → 0,6937 | 0,6084 → 0,6011 |
| ECE-15 | 0,0712 | 0,0671 → 0,0616 | 0,0743 → 0,0599 |
| Latencia P50 (bs=1) | 9,35 ms | 11,48 ms | 40,83 ms |
| Latencia P95 (bs=1) | 9,79 ms | 11,79 ms | 43,53 ms |
| Throughput (bs=32) | 3.567,4 QPS | 527,9 QPS | 785,9 QPS |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint Q4_g64 ocupa 327,3 MiB y el módulo de visión opcional 23,8 MiB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: A100-80GB para las métricas publicadas de latencia y throughput; por tamaño, cabe en RTX 4090, RTX 3090 y GPUs de gama media e incluso en dispositivos edge.
- Cabe en GPU consumer: sí, dado el tamaño reducido del checkpoint (327,3 MiB en Q4).
- Opciones de despliegue: ONNX Runtime (grafo pilot_heads.onnx autocontenido), GGUF (compatible con llama.cpp/Ollama), safetensors; SDK propios en Python, Go, TypeScript, Rust y C++.
- Latencia y throughput estimados: 40,83 ms P50 y 43,53 ms P95 a batch 1, y 785,9 QPS a batch 32 en A100-80GB con Z_C cacheado (Ultra).

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonicDecision-Ultra | 327,3 MiB (Q4_g64) | 32K tokens | 85,95% Hyb, 87,67% OOD, 80,04% FPB zero-shot | Apache 2.0 | Hugging Face + GitHub SDK |
| SonicDecision-Pro | 200,2 MiB | 256K tokens (RoPE) | 83,75% Hyb, 91,0% CIFAR-10, multilingüe + multimodal nativo | Apache 2.0 | Hugging Face |
| SonicDecision-Nano | 63,5 MiB | No disponible | 82,11% Hyb, 92,8% AG News, EN+ZH | Apache 2.0 | Hugging Face |
| Jev 1.14 | No disponible (API nube) | No disponible | JudgeBench 78,6–83,8%, JevBench 87,9–90,0% | No disponible | API en la nube (~92 ms) |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- En JudgeBench y JevBench, Ultra obtiene resultados inferiores a Jev 1.14 (54,6% frente a 78,6–83,8% en JudgeBench; 29,7% zero-shot en JevBench), por lo que no sustituye a modelos generales en tareas de razonamiento complejo.
- El rendimiento en dominios fuera de distribución depende del fallback al backbone congelado; en GLUE-RTE zero-shot alcanza solo 77,5% y en JevBench zero-shot 29,7%.
- La escalada a Sistema 2 es necesaria en una fracción significativa de consultas (100% en JudgeBench para Nano), lo que implica coste adicional si se usa un LLM mayor.
- Los expertos ProtoMoE están entrenados sobre dominios específicos (financiero, noticias); su rendimiento fuera de esos dominios no está garantizado.
- Riesgo de alucinación no aplica en el mismo grado que en modelos generativos, pero la clasificación puede ser errónea en consultas ambiguas o fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún no contrastada.
- El modelo se publica con fecha de creación 2026-12-20, por lo que la información de benchmarks procede únicamente de la model card del autor y no ha sido verificada de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/agentex-ai/SonicDecision-Ultra
- GitHub (código y SDK): https://github.com/agentex-ai/SonicDecision
- Modelo Nano: https://huggingface.co/agentex-ai/SonicDecision-Nano
- Modelo Pro: https://huggingface.co/agentex-ai/SonicDecision-Pro
- README en chino: https://huggingface.co/agentex-ai/SonicDecision-Ultra/blob/main/README_zh.md
