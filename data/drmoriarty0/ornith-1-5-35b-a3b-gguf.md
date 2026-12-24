# DrMoriarty0/Ornith-1.5-35B-A3B-GGUF

## Resumen

Ornith-1.5-35B-A3B-GGUF es el repositorio de cuantizaciones GGUF del modelo Ornith-1.5-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35.505.251.456 parámetros totales desarrollada por ornith-ai y redistribuida por el usuario DrMoriarty0. El repositorio ofrece 15 niveles de cuantización generados con el método mAPEX2, que combina asignación per-tensor con una escala de 15 pasos para equilibrar tamaño de archivo y divergencia KL respecto a los logits del modelo base en BF16.

El valor principal de esta publicación es la escalera de cuantizaciones con métricas KLD medidas explícitamente, lo que permite elegir un compromiso entre huella de memoria y fidelidad de salida, desde 35.943 GiB (Tier 1, KLD 0,0160) hasta 8.498 GiB (Tier 15, KLD 0,8358). Los archivos están pensados para inferencia con llama.cpp y herramientas compatibles, con cuantización asistida por matriz de importancia (imatrix) y etiquetas de compatibilidad con endpoints.

La licencia MIT de ambos repositorios facilita su adopción en entornos comerciales, aunque el autor no publica idiomas soportados, pipeline ni documentación técnica del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (dirigido por el sufijo A3B; detalles no disponibles) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mAPEX2 en 15 niveles (Tier 1 a Tier 15), con imatrix; cuantizaciones estándar mediante llama-quantize sin receta mAPEX2 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio hereda de ornith-ai/Ornith-1.5-35B-A3B una arquitectura de mezcla de expertos con 35.505.251.456 parámetros totales. El sufijo A3B del nombre sugiere 3.000 millones de parámetros activos por token, aunque la model card no lo confirma ni detalla número de expertos, dimensión de hidden state, capas ni mecanismo de enrutamiento. Tampoco se indican datos sobre tokens de entrenamiento, composición del corpus, ni fases de RLHF o DPO. La model card menciona capas MTP/NextN, lo que apunta a decodificación multi-token integrada en el modelo base.

La contribución técnica de este repositorio es el proceso de cuantización mAPEX2: un paquete propio combinado con `llama-quantize` mediante `--tensor-type-file` para aplicar asignaciones per-tensor en una escala de 15 pasos. La salida se mide con `llama-perplexity --kl-divergence` frente a un archivo `base_logits.kld` generado con el dataset `combined_all_micro-light.txt`. El autor advierte que el eje X de las gráficas de tamaño-KLD corresponde al tamaño sin capas MTP/NextN (estimación de VRAM), mientras que las tablas recogen el tamaño real del archivo descargable.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Razonamiento y generación de código: no confirmado en la información disponible.
- Tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles (sin idiomas declarados).
- Decodificación multi-token potencial gracias a las capas MTP/NextN citadas en la model card.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Cuantizaciones con métricas KLD medidas frente a BF16.

## Casos de uso

- Despliegue en servidores con VRAM limitada: las 15 cuantizaciones permiten instalar el modelo en GPUs de distintas capacidades, desde Tier 1 (35,943 GiB) hasta Tier 15 (8,498 GiB), seleccionando el compromiso calidad/latencia con las métricas KLD publicadas.
- Inferencia local en estaciones de trabajo: los niveles Tier 9–Tier 15 (13,792 GiB a 8,498 GiB) caben en configuraciones multi-GPU de consumo y en Mac con memoria unificada, usando llama.cpp.
- Evaluación comparativa de cuantizaciones: la escalera mAPEX2 con KLD medido sirve como referencia metodológica para estudiar el impacto de la cuantización en modelos MoE.
- Pipelines conversacionales: la etiqueta `conversational` del repositorio indica uso previsto como asistente de chat, con coste de cómputo por token reducido gracias al formato MoE.
- Integración en backend compatible con endpoints: permite exponer el modelo detrás de una API unificada para aplicaciones ya integradas con clientes estándar de OpenAI.
- Prototipado de despliegues multi-token: las capas MTP/NextN habilitan probar decodificación especulativa en llama.cpp para reducir latencia por token.
- Entornos con exigencias de licencia permisiva: la licencia MIT cubre redistribución y uso comercial del transformer cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u similares). Solo se documenta la escalera de calidad medida como divergencia KL respecto a los logits BF16 del modelo base:

| Tier | Tamaño (GiB) | KLD |
|---:|---:|---:|
| 1 | 35,943 | 0,0160 ± 0,0003 |
| 2 | 32,068 | 0,0165 ± 0,0003 |
| 3 | 28,677 | 0,0176 ± 0,0003 |
| 4 | 24,693 | 0,0232 ± 0,0003 |
| 5 | 22,193 | 0,0300 ± 0,0004 |
| 6 | 19,776 | 0,0422 ± 0,0005 |
| 7 | 17,685 | 0,0753 ± 0,0007 |
| 8 | 15,573 | 0,1142 ± 0,0010 |
| 9 | 13,792 | 0,1934 ± 0,0015 |
| 10 | 11,818 | 0,2902 ± 0,0020 |
| 11 | 10,943 | 0,3592 ± 0,0025 |
| 12 | 10,069 | 0,4982 ± 0,0031 |
| 13 | 9,197 | 0,6748 ± 0,0038 |
| 14 | 8,697 | 0,7958 ± 0,0044 |
| 15 | 8,498 | 0,8358 ± 0,0045 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 36 GiB (Tier 1) y aproximadamente 8,5 GiB (Tier 15) solo para pesos; hay que añadir KV cache según contexto y número de peticiones concurrentes.
- GPU recomendadas: Tier 1–Tier 3 requieren GPUs de 40–80 GiB (A100 80 GB, H100 80 GB, H200) o reparto en varias GPUs. Tiers medios (Tier 5–Tier 8, 15,6–22,2 GiB) encajan en RTX 4090 24 GB y L40S 48 GB. Tiers altos (Tier 13–Tier 15, 8,5–9,2 GiB) caben en RTX 3090/4080 16 GB, RTX 4090 24 GB y equipos Apple con memoria unificada de 16 GB o más.
- Cabe en consumer GPU: sí, en Tier 9 a Tier 15 con GPUs de 16–24 GB (RTX 3090, RTX 4080/4090); los Tiers inferiores requieren solución multi-GPU o GPU de centro de datos.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y backends compatibles con endpoints; vLLM y TGI requieren conversión a safetensors y no se documentan aquí.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma familia ni cuantizaciones publicadas por terceros con métricas KLD para contrastar. La única referencia interna es el propio ornith-ai/Ornith-1.5-35B-A3B en BF16, del que dependen las cuantizaciones como punto de referencia de calidad.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; una evaluación de sesgo es responsabilidad del adoptante.
- Riesgo de alucinación: no se ha publicado evaluación del modelo base; en Tier 13–Tier 15 el KLD supera 0,67 y la degradación de calidad es notable, con mayor probabilidad de incoherencias.
- Ventana de contexto, idiomas y comportamiento multilingüe no disponibles; no asumir un soporte concreto sin validar.
- Licencia MIT tanto del modelo base como del repositorio de cuantizaciones, sin restricciones comerciales conocidas, pero conviene conservar los avisos de copyright.
- El autor indica que las gráficas de VRAM se calculan sin capas MTP/NextN; la memoria real de ejecución puede superar la estimación en esos niveles.
- KLD se midió sobre un dataset concreto (`combined_all_micro-light.txt`); el rendimiento en otras distribuciones de texto puede diferir.
- El repositorio tiene 289,5 GB en total: descargar solo el Tier necesario y verificar checksums.
- El repositorio registra 0 descargas y 0 likes: falta validación por la comunidad.

## Enlaces

- Hugging Face (cuantizaciones): https://huggingface.co/DrMoriarty0/Ornith-1.5-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
