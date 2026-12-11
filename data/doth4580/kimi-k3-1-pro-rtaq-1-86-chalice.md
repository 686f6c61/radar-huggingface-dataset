# doth4580/Kimi-K3.1-Pro-RTAQ-1.86-CHALICE

## Resumen

Kimi-K3.1-Pro-RTAQ-1.86-CHALICE es un pack de cuantizacion de tipo VeloQ1 creado por el usuario doth4580 sobre el modelo base moonshotai/Kimi-K3.1-Pro, un modelo multimodal de tipo Mixture of Experts (MoE) desarrollado por Moonshot AI. El modelo original cuenta con 2,8 billones de parametros totales y 104.000 millones de parametros activos, 93 capas (69 KDA y 24 Gated DSA), 896 expertos enrutados con top-16, una ventana de contexto de 1M de tokens y un codificador de vision MoonViT-V2 de 401 millones de parametros.

La aportacion de este pack es comprimir el modelo completo de 2,8 billones de parametros hasta 665,4 GiB (714,5 GB) en disco, con un promedio de 1,86 bits por peso (bpw) en los expertos MoE enrutados, empleando una combinacion de cuantizacion de trellis con asignacion variable de tasa por experto (RTAQ), atenuacion de deriva secuencial (CMPQ) y re-resolucion acoplada de escalas (JointQ), junto con un nucleo denso en NVFP4 (CHALICE) y una espina dorsal en BF16.

El resultado es un modelo que puede desplegarse en un cluster de 8 nodos NVIDIA DGX Spark (GB10, sm_121a, 128 GiB de memoria UMA coherente por nodo), ocupando 82,03 GiB por rango con TP=8 y dejando 22-25 GiB libres por rango con contexto activo de 256K. Esta pensado para inferencia en hardware Blackwell de gama profesional, no para GPU de consumo. El modelo esta soportado por el runtime veloGB10 v0.8.4 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente con 93 capas (69 KDA + 24 Gated DSA), activacion SiTU-GLU, atencion con AttnRes |
| Parametros totales | 2,8 billones (modelo base); 44.091.415.296 en el checkpoint safetensors del pack |
| Parametros activos | 104.000 millones (top-16 de 896 expertos) |
| Longitud de contexto | 1M de tokens en el modelo base; 256K por defecto en el despliegue GB10 |
| Tipos de cuantizacion | VeloQ1: trellis Asym-TFQ5 variable-rate (RTAQ + CMPQ + JointQ) a 1,86 bpw en expertos MoE; CHALICE-NVFP4 en nucleo denso; BF16 en espina dorsal critica; KV cache bf12 |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | kimi-k3.1-pro (licencia propia, "other") |
| Formato de pesos | safetensors (shards nonmoe-*.safetensors) + contenedores binarios TFP5 v5 (moe_L01.tffp5 .. moe_L92.tffp5) + codebook PWV5 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 93 capas que combina 69 capas de atencion KDA (Kimi Delta Attention) con 24 capas de atencion Gated DSA (Deep Sparse Attention), 896 expertos enrutados con activacion top-16 y funcion de activacion SiTU-GLU. Incluye un codificador de vision MoonViT-V2 de 401 millones de parametros para entrada image-text-to-text, y una innovacion denominada AttnRes. El contexto nativo es de 1M de tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

El pack de cuantizacion aplica cuatro tecnicas sobre dos formatos de almacenamiento. Los 247.296 matrices de expertos MoE enrutados (594,08 GiB, 74,26 GiB por rango con TP=8) se almacenan en 92 contenedores TFP5 v5 que comparten un codebook de cuantiles gaussianos PWV5 verificado con XXH64. RTAQ asigna tasa variable por experto en cinco niveles (rx2 de 3 a 8, equivalente a 1,5-4,0 bpw): los 13 expertos criticos para el cierre de razonamiento en cada capa (1,45% del total) se fijan a 3,33 bpw para evitar fallos de terminacion por debajo de 2 bits, mientras que los expertos frios bajan a 1,67 bpw. El promedio resultante es de 1,8635 bpw. CMPQ (lambda = 0,05) atenua la deriva secuencial en la calibracion LDLQ a lo largo de las 92 capas. JointQ re-resuelve las escalas acopladas con busqueda Viterbi de trellis L=16 en SMEM, equilibrado Sinkhorn FP16 y transformada FWHT-128 ortonormal de doble lado, con un 100% de aceptacion en las 92 capas. La calibracion FragCal-DC usa 393.216 tokens, incluidos 8.407 posiciones de cierre de pensamiento sin solapamiento de 32-gramas con las secuencias de evaluacion.

El nucleo denso, la espina dorsal critica y el codificador de vision ocupan 94 shards safetensors (3.376 tensores, 71,33 GiB). De ellos, 314 matrices (13,91 GiB) estan en CHALICE-NVFP4 con tripletas legales en PTX de NVIDIA ModelOpt (peso U8, escala F8_E4M3, escala secundaria F32), sin tensores de signo Hadamard en tiempo de ejecucion ni escalas NaN/Inf. El resto de la espina dorsal se mantiene en BF16.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento extendido (etiquetas think), con proteccion especifica de los expertos de cierre de razonamiento.
- Generacion de codigo en ingles, chino y lenguajes de programacion (tag "code").
- Capacidades multimodales de imagen a texto gracias al codificador MoonViT-V2 de 401M de parametros.
- Soporte de tool calling y function calling heredado del modelo base (no se detalla en la informacion disponible la lista exacta de herramientas soportadas).
- Comportamiento agentico multi-paso adecuado para tareas de larga duracion gracias al contexto de 1M de tokens (256K por defecto en el despliegue GB10).
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Decodificacion especulativa sin perdida con temperatura mayor que cero, emparejando con el drafter DSpark-CHALICE-NVFP4 (1,52 GiB).
- Cache KV bf12 sin perdida y prefix caching habilitados en el runtime veloGB10.
- Salida maxima de 64K tokens por defecto en el despliegue GB10.

## Casos de uso

- Razonamiento agentico de largo horizonte: el modelo puede mantener cadenas de razonamiento de decenas de miles de tokens gracias al contexto de 1M y a la proteccion de los expertos de cierre de pensamiento, lo que lo hace adecuado para pipelines de agentes que planifican, ejecutan herramientas y verifican resultados en varias iteraciones.
- Generacion y revision de codigo en produccion: con soporte de tool calling y contexto largo, puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de diffs sobre repositorios completos.
- Analisis de documentos multimodales: la combinacion de vision MoonViT-V2 y contexto de 256K-1M permite procesar informes con graficos, capturas de pantalla y tablas junto con texto extenso en una sola pasada.
- Atencion al cliente automatizada en ingles y chino: conversaciones multi-turno con historial largo, gracias a la ventana de contexto y al cache de prefijo que reduce el coste de reprocesar el historial.
- Investigacion asistida: sintesis de literatura cientifica y extraccion de datos de figuras y tablas en PDFs, aprovechando las capacidades de imagen a texto y el razonamiento multi-paso.
- Despliegue en cluster DGX Spark para equipos con hardware Blackwell: el pack esta optimizado para 8 nodos GB10 con TP=8, lo que permite servir el modelo en infraestructura de gama profesional sin GPU de centro de datos.
- Evaluacion comparativa de tecnicas de cuantizacion: el pack documenta con detalle la asignacion de tasas por experto, la calibracion y la verificacion de integridad, por lo que sirve como referencia reproducible para investigadores que estudian cuantizacion sub-2-bit de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de cuantizacion: 1,8635 bpw promedio en los 247.296 matrices enrutadas, 1,8599-1,8601 bpw en las capas interiores L02-L91, 2,0193 bpw en las capas frontera L01 y L92, y relaciones senal-ruido de 16,59 dB en L91 y 17,02 dB en L92. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones comparables.

## Requisitos de hardware

- VRAM estimada: 82,03 GiB por rango con TP=8 sobre 8 nodos GB10, dejando 22-25 GiB libres por rango con contexto activo de 256K y salida maxima de 64K.
- GPU recomendadas: NVIDIA DGX Spark con GB10 (sm_121a, 128 GiB de memoria UMA coherente por nodo). El pack esta disenado y verificado para esta plataforma.
- No cabe en GPU de consumo: el checkpoint completo ocupa 665,4 GiB en disco y requiere un cluster de 8 nodos para inferencia. No es viable en RTX 4090, RTX 5090 ni similares.
- Opciones de despliegue: runtime veloGB10 v0.8.4 o superior (gb10_inference), con decodificacion especulativa sin perdida, vision MoonViT-V2 en GPU, cache KV bf12 y prefix caching. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Drafter opcional: doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4 (1,52 GiB) para decodificacion especulativa sin perdida con temperatura mayor que cero.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-RTAQ-1.86-CHALICE (este pack) | 2,8T / 104B | 1M (256K por defecto en GB10) | VeloQ1 1,86 bpw + NVFP4 + BF16 | kimi-k3.1-pro | Hugging Face, runtime veloGB10 |
| moonshotai/Kimi-K3.1-Pro (base) | 2,8T / 104B | 1M | BF16 original | kimi-k3.1-pro | Hugging Face |
| doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4 | Drafter de 1,52 GiB | no aplica | NVFP4 + BF16 | no disponible | Hugging Face |
| Inferact/Kimi-K3.1-Pro-DSpark | Drafter de 4,62 GiB | no aplica | BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada. La comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion sub-2-bit puede degradar el razonamiento en tareas que no estaban cubiertas por el conjunto de calibracion; el autor protege explicitamente los expertos de cierre de pensamiento, lo que sugiere un riesgo conocido de bucles de razonamiento infinitos en versiones no protegidas.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad factual en este pack.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La licencia "kimi-k3.1-pro" es una licencia propia con terminos no detallados en la informacion disponible; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El pack depende del runtime veloGB10 v0.8.4 o superior y de hardware NVIDIA GB10; no es portable a otros stacks de inferencia sin conversion adicional.
- El checkpoint completo requiere 665,4 GiB en disco y un cluster de 8 nodos para inferencia, lo que limita su uso a infraestructura especializada.
- La integridad de los contenedores esta verificada con XXH64, pero el proceso de cuantizacion es irreversible: no se puede recuperar el modelo base a partir de este pack.
- El modelo esta etiquetado como "custom_code" y "library_name: custom", lo que implica que las herramientas estandar de Hugging Face (transformers, safetensors loader convencional) pueden no cargarlo directamente.
- No se han publicado resultados de benchmarks que permitan validar la perdida de calidad frente al modelo base en tareas concretas.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/doth4580/Kimi-K3.1-Pro-RTAQ-1.86-CHALICE
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Drafter complementario: https://huggingface.co/doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4
- Drafter de referencia: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Runtime veloGB10 v0.8.4: https://github.com/sf-stav/veloGB10/releases/tag/v0.8.4
- Guia de despliegue Kimi-K3.1-Pro: https://github.com/sf-stav/veloGB10/blob/v0.8.4/docs/usage-guides/KIMI_K31_PRO_SETUP.md
- Metodologia VeloQ: https://veloengine.ai/veloq.html
