# Interactify/NemoChonk-Nano-95B-Slipstream

## Resumen

NemoChonk-Nano-95B-Slipstream es un empaquetado de pesos derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por Interactify y optimizado para su motor de inferencia Slipstream sobre NVIDIA DGX Spark (GB10, arquitectura Blackwell `sm_121a`, 128 GB de memoria unificada). No es un fine-tune nuevo ni un modelo independiente: es el modelo base de Mistral preconvertido a un formato binario propio (`weights.vbin` + `index.json`) con cuantización nativa MXFP4 para los 512 expertos enrutados y MXFP8 para los pesos densos, DSA, compartidos, GDP y cabeza de salida.

El objetivo es eliminar el repacking en tiempo de ejecución y explotar las unidades MXFP de Blackwell: el paquete incluye además un drafter MTP (multi-token prediction) de 3 profundidades, caché KV en FP8 y el tokenizador Tekken v15 convertido a BPE de Hugging Face. Con ello se alcanzan hasta 1.048.576 tokens de contexto sobre 1 o 2 DGX Spark y unas tasas medidas de 43,99 tok/s (TP1) y 72,72 tok/s (TP2) en generación de código.

Su relevancia es de nicho pero clara: demuestra una ruta de despliegue de un MoE de ~95B parámetros totales con ~7B activos en hardware de escritorio con memoria unificada, sin GPUs de centro de datos, y con verificación de paridad bit a bit frente a una referencia FP32 en el orden de los top-6 logits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer con DSA (atención dispersa) y cabeza/drafter MTP; empaquetado para el motor Slipstream |
| Parametros totales | ~95B (según el nombre del modelo base; no se detalla en la ficha) |
| Parametros activos | ~7B (A7B, según el nombre del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M × 2 slots con caché KV en FP8) |
| Tipos de cuantizacion | MXFP4 nativo sin pérdida en los 512 expertos enrutados; MXFP8 en pesos densos, DSA, compartidos, GDP y cabeza; caché KV en FP8; drafter MTP de 3 profundidades |
| Idiomas soportados | No disponible (la model card no enumera idiomas) |
| Licencia | Mistral 5 Ecosystem Open Weight License (`other`) |
| Formato de pesos | Propietario de Slipstream: `weights.vbin` + `index.json` por directorio; no son safetensors ni GGUF |

Tamaños de los artefactos publicados: 55,84 GB para la colocación TP1 (1× DGX Spark) y 28,93 GB por rango para TP2 (2× DGX Spark). El repositorio completo ocupa 84,8 GB.

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture of Experts de Mistral con 512 expertos enrutados, atención dispersa (DSA) y capas densas, GDP y compartidas, más una cabeza de salida. Sobre esa base, Interactify aplica una conversión de precisión sin pérdida a formatos de bloque microscalado de Blackwell: MXFP4 para todos los expertos enrutados y MXFP8 para el resto de matrices. Se incluye un drafter MTP de una capa MoE+DSA con 3 profundidades para decodificación especulativa, y el tokenizador Tekken v15 se convierte a BPE estándar de Hugging Face con paridad exacta declarada.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, la composición de los datos ni sobre fases de RLHF o DPO: la model card de este repositorio describe únicamente el empaquetado y el motor de ejecución, no el procedimiento de entrenamiento del modelo base. Las innovaciones destacables son de inferencia, no de entrenamiento: precarga cero-repacking, decodificación especulativa con grafos CUDA de 1 a 1M tokens, y cuantización de la caché KV en FP8 para sostener ventanas de 1M con dos slots simultáneos.

## Capacidades

- Generación de texto autorregresiva con ventana de hasta 1.048.576 tokens y dos slots concurrentes.
- Decodificación especulativa mediante drafter MTP propio (2,13 tokens por paso en TP1; 2,25 tokens por paso en TP2), con paridad verificada `draft == serial` al 100 %.
- Codificación y generación de código de forma destacada: las mediciones publicadas se hacen sobre prompts de código (43,99 tok/s en TP1 y 72,72 tok/s en TP2).
- Atención dispersa (DSA) para contextos largos y dispersos, con rendimiento medido a 4K con contexto disperso (74,69 tok/s en TP2).
- Razonamiento y matemáticas: no disponibles como capacidades verificadas en la información proporcionada.
- Visión y audio: no disponibles.
- Tool calling, function calling y razonamiento multi-paso en agentes: no disponibles en la información proporcionada.
- Multilingüismo: no disponible; la model card no lista idiomas.
- Integración con servidor compatible con OpenAI y Anthropic a través del router de Slipstream en el puerto 8080, con carga de modelos bajo demanda.

## Casos de uso

- Despliegue de un MoE de ~95B con ~7B activos en un único DGX Spark: el paquete TP1 ocupa 55,84 GB sobre 128 GB de memoria unificada, de modo que el modelo cabe entero en una máquina de escritorio con arquitectura Blackwell y rinde a 43,99 tok/s en código sin necesidad de clúster.
- Escalado a dos nodos para mayor rendimiento: la colocación TP2 reparte 28,93 GB por rango y sube a 72,72 tok/s en código y 2.512 tok/s de prefill a 4K, adecuado para servir a varios usuarios desde un par de Spark.
- Análisis de repositorios y contexto masivo: con ventana de 1.048.576 tokens y dos slots simultáneos, el modelo puede procesar tree completos de código o documentación extensa sin troceado manual, beneficiándose de la atención dispersa (DSA) en contextos de tipo 4K disperso.
- Asistente de código en local para entornos con requisitos de soberanía de datos: el formato contiene el tokenizador Tekken v15 convertido y la licencia es la de pesos abiertos de Mistral, por lo que el despliegue puede operar completamente on-premise sobre el motor Slipstream.
- Sustitución de backends con API compatible: el router de Slipstream expone un endpoint OpenAI + Anthropic en el puerto 8080, lo que permite apuntar clientes existentes al modelo sin reescribir integraciones, siempre que el backend traducible sea el de este paquete.
- Banco de pruebas de cuantización MXFP4/MXFP8: la paridad declarada de 6/6 en el orden de los top-6 logits frente a referencia FP32 y la paridad bit a bit `draft == serial` lo convierten en un caso de referencia para validar conversiones a formatos microscalados en Blackwell.
- Inferencia con contexto largo y baja memoria de KV: la caché KV en FP8 con dos slots de 1M permite escenarios de conversación o análisis de documentos donde el coste de memoria de la caché sería prohibitivo en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son internas del motor, medidas sobre NVIDIA DGX Spark:

| Metrica | TP1 (1× DGX Spark) | TP2 (2× DGX Spark) |
|---|---|---|
| Decode en código | 43,99 tok/s | 72,72 tok/s |
| Decode serial | 34,15 tok/s (2,13 tok/paso) | 52,12 tok/s (2,25 tok/paso) |
| Decode a 4K con contexto disperso | no disponible | 74,69 tok/s (65,65 tok/s por HTTP en vivo) |
| Prefill a 4K | 470 tok/s | 2.512 tok/s |
| Paridad de cuantización | 6/6 en orden de top-6 logits vs referencia FP32 | 6/6 en orden de top-6 logits vs referencia FP32 |
| Integridad especulativa | 100 % bit-exact `draft == serial` | 100 % bit-exact `draft == serial` |
| Paridad de tokenizador | 100 % exacta Tekken v15 BPE | 100 % exacta Tekken v15 BPE |
| Ventana de contexto | Hasta 1.048.576 tokens (2 slots, KV en FP8) | Hasta 1.048.576 tokens (2 slots, KV en FP8) |

## Requisitos de hardware

- VRAM/memoria: 55,84 GB de pesos para TP1 sobre 128 GB de memoria unificada; 28,93 GB por rango para TP2 en dos nodos. A esto se suma la caché KV en FP8, que no se cuantifica en la ficha (solo se indica FP8 y dos slots de 1M).
- GPU compatibles: NVIDIA DGX Spark con GB10 (arquitectura Blackwell, objetivo `sm_121a`). El paquete está compilado específicamente para esa arquitectura; no se indica compatibilidad con A100, H100 ni RTX serie 40/50.
- ¿Cabe en GPU de consumo? No en el sentido convencional: el formato está pensado para memoria unificada de 128 GB de un DGX Spark. No hay información de que funcione en RTX 4090 (24 GB) u otras consumer GPU.
- Colocaciones soportadas: TP1 (un Spark) y TP2 (dos Sparks, un rango por nodo), con nombres de directorio alineados con `server/models.json` del motor.
- Opciones de despliegue: exclusivamente el motor Slipstream de Interactify (`server/slipstream.py serve`), con router multi-modelo opcional (`server/router-ctl.sh start`) que expone OpenAI + Anthropic en el puerto 8080. No hay conversión disponible a vLLM, llama.cpp, Ollama ni TGI en la información proporcionada, ya que los pesos no están en safetensors ni GGUF.
- Latencia y throughput: según la tabla de benchmarks anteriores; perfil de ejecución `--profile balanced` documentado.
- Descarga: mediante `python3 server/slipstream.py pull nemochonk-nano-95b` o con el CLI `hf` usando filtros `--include` por directorio.

## Comparativa con modelos similares

No se dispone de datos de rendimiento público del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Slipstream (este) | ~95B totales / ~7B activos | Hasta 1.048.576 tokens | Slipstream (`weights.vbin` + `index.json`) | Mistral 5 Ecosystem Open Weight License | Hugging Face; requiere motor Slipstream y DGX Spark |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | ~95B totales / ~7B activos | No disponible en esta ficha | No disponible en esta ficha | Mistral 5 Ecosystem Open Weight License | Hugging Face; pesos no empaquetados para Slipstream |
| Otras alternativas MoE abiertas de escala similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Formato propietario: los pesos no son safetensors ni GGUF. Solo cargan en el motor Slipstream de Interactify y solo sobre Blackwell `sm_121a` (DGX Spark). No es posible desplegarlo con vLLM, llama.cpp, Ollama o TGI sin trabajo adicional no documentado.
- No es un fine-tune: es una conversión del modelo base. Los sesgos, la calidad y la cobertura lingüística son los del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, del que no se documentan en esta ficha ni idiomas ni evaluación de sesgos.
- Riesgo de alucinación: no se reporta ninguna evaluación de fidelidad factual ni de tasas de alucinación en la información disponible; las métricas publicadas solo cubren velocidad, paridad numérica y paridad de tokenizador.
- Idiomas: la model card no enumera idiomas soportados. No asumir un multilingüismo verificado.
- Licencia: Mistral 5 Ecosystem Open Weight License (categoría `other`), con el texto enlazado en el repositorio del modelo base. Es una licencia de pesos abiertos con condiciones específicas; antes de uso comercial conviene revisar sus términos de redistribución y atribución, que no se resumen en la ficha.
- Memoria: la ventana anunciada de 1M tokens con dos slots depende de la caché KV en FP8, cuyo consumo exacto no se detalla. Planificar el despliegue sobre 128 GB asumiendo los 55,84 GB de pesos más el crecimiento de KV con el contexto.
- Madurez: el repositorio se creó el 2026-12-29 y registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de despliegue en producción ni de revisión de terceros.
- Cifras de rendimiento: las tasas de tok/s proceden de mediciones del propio autor sobre DGX Spark y no se han reproducido de forma independiente.
- Reproducibilidad: no se informa de datos de entrenamiento ni de evaluación académica, de modo que la comparación con otros modelos de la misma familia no puede hacerse con números.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Interactify/NemoChonk-Nano-95B-Slipstream
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (texto de Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor de inferencia Slipstream: https://github.com/Interactify/slipstream
