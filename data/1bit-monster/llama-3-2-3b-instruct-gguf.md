# 1bit-MONSTER/Llama-3.2-3B-Instruct-GGUF

## Resumen

Repositorio GGUF de Llama 3.2 3B Instruct, un modelo conversacional de 3.212.749.888 parámetros desarrollado por Meta y cuantizado originalmente por bartowski. Este repositorio concreto lo re-aloja sin modificaciones (mirror del commit `5ab33fa94d1d04e903623ae72c95d1696f09f9e8` de bartowski) y añade métricas de rendimiento medidas para el motor de inferencia 1bit sobre AMD Strix Halo.

El archivo distribuido es `Llama-3.2-3B-Instruct-Q4_K_M.gguf`, una cuantización Q4_K_M de 2.0 GB de tamaño total de repositorio. El autor advierte explícitamente que este archivo queda por debajo de su umbral de calidad: mide un 93,0 % de coincidencia same top-1 (KLD media de 0,0202) frente al BF16 del modelo base, cuando su criterio para una cuantización anunciada es del 95 %. Recomienda usar Q8_0 o superior si se prioriza la calidad.

Es relevante como ejemplo de distribución verificada y medida de un modelo pequeño de instrucciones, útil para ejecución local en hardware consumer y en GPUs integradas con memoria unificada como el Ryzen AI MAX+ 395.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Llama 3.2; no se detalla en la información proporcionada) |
| Parámetros totales | 3.212.749.888 (3,21 B) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (única incluida en el repo); se recomienda Q8_0 o mayor para calidad |
| Idiomas soportados | no disponibles |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el corpus de entrenamiento, el número de tokens de preentrenamiento ni el proceso de alineación (RLHF/DPO) en la información proporcionada. Los metadatos únicamente identifican el modelo base como `meta-llama/Llama-3.2-3B-Instruct`, de 3,21 mil millones de parámetros en precisión completa.

La única innovación técnica documentada en este repositorio es la cuantización: se trata de un fichero Q4_K_M generado por bartowski, con uso de `imatrix` según las etiquetas del repo, re-alojado byte a byte sin reconversión. El autor publica una evaluación de fidelidad de la cuantización: 93,0 % de coincidencia same top-1 y KLD media de 0,0202 frente al BF16, medida sobre 16 ventanas de 512 tokens de wikitext-2 en CPU el 2026-11-29.

## Capacidades

- Generación de texto conversacional en modo instrucciones (etiqueta `conversational`).
- Razonamiento y generación de código: no documentado en la información disponible.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentado; los idiomas aparecen como "no disponibles" en los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no documentado en la información disponible.
- Compatibilidad con endpoints estándar de inferencia (etiqueta `endpoints_compatible`).

## Casos de uso

- Ejecución local en GPU integrada AMD Strix Halo: el repositorio incluye el comando `1bit serve -m Llama-3.2-3B-Instruct-Q4_K_M.gguf --device hrx`, pensado para el Ryzen AI MAX+ 395 con GPU Radeon 8060S y NPU XDNA 2 sobre Linux, donde el modelo de 2 GB cabe holgadamente en la memoria unificada.
- Asistente conversacional de bajo consumo en portátiles: con 3,21 B de parámetros y un GGUF de Q4_K_M, se puede servir localmente en equipos sin GPU dedicada de gama alta para tareas de chat y resumen.
- Prototipado rápido de aplicaciones de chat: la cuantización Q4_K_M ofrece un equilibrio de tamaño y velocidad adecuado para pruebas de producto donde la fidelidad al BF16 no es crítica.
- Pruebas de motor de inferencia: el repo publica métricas de `pp512` y `tg128` sobre Strix Halo con backend Vulkan, por lo que sirve como caso de referencia para comparar rutas de ejecución (Vulkan frente a HRX) en llama.cpp.
- Evaluación de degradación por cuantización: el dato medido (93,0 % same top-1, KLD 0,0202) permite usar el fichero como muestra de referencia en estudios de impacto de Q4_K_M en modelos de 3 B.
- Pipelines de CI en CPU: la cuantización de 2 GB es manejable en contenedores o runners sin acelerador para tareas de generación corta y verificación de prompts.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| Throughput de prompt (`pp512`) | 2775 tok/s | Strix Halo, backend Vulkan, medido en 2026-09 |
| Throughput de generación (`tg128`) | 85,8 tok/s | Strix Halo, backend Vulkan, medido en 2026-09 |
| Same top-1 frente a BF16 | 93,0 % | 16 × 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD media frente a BF16 | 0,0202 | 16 × 512 tokens de wikitext-2, CPU, 2026-11-29 |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas de rendimiento del backend Vulkan tienen la advertencia del autor de que ese backend fue eliminado del motor y que las mediciones con la ruta HRX están pendientes de repetirse.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa aproximadamente 2,0 GB (tamaño del repo), por lo que la huella de memoria en carga es de unos 2-2,5 GB con overhead de contexto.
- GPU recomendadas: el repositorio está optimizado para AMD Strix Halo (Ryzen AI MAX+ 395, GPU Radeon 8060S y NPU XDNA 2) mediante la ruta HRX del motor 1bit; no se documentan otras GPU.
- Cabe en GPU consumer: sí, con 2 GB de pesos cabe en cualquier GPU consumer actual (RTX 3060 6 GB o superior, así como GPU integradas con memoria unificada), según el tamaño del archivo.
- Opciones de despliegue: llama.cpp (formato GGUF), el motor 1bit (`1bit serve`), y por compatibilidad de formato, otros runners GGUF; no se documentan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: `pp512` de 2775 tok/s y `tg128` de 85,8 tok/s en Strix Halo con Vulkan (medición de 2026-09); pendiente de re-medición en la ruta HRX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Llama 3.2 3B Instruct Q4_K_M) | 3,21 B | no disponible | 93,0 % same top-1 vs BF16; 2775/85,8 tok/s en Strix Halo | Llama 3.2 Community | Hugging Face (616 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21 B | no disponible | Referencia de fidelidad para la cuantización | Llama 3.2 Community | Hugging Face |
| bartowski/Llama-3.2-3B-Instruct-GGUF | 3,21 B | no disponible | Mismo archivo Q4_K_M, origen de los bytes | Llama 3.2 Community | Hugging Face |

No se dispone en la información proporcionada de comparativas contra modelos de otros fabricantes de tamaño equivalente (por ejemplo, familias Mistral o TinyLlama, mencionadas solo como parte de la familia de repositorios del autor).

## Limitaciones y advertencias

- Calidad de cuantización: el propio autor advierte que el fichero queda por debajo de su umbral (93,0 % same top-1 frente a un objetivo del 95 %) y recomienda Q8_0 o superior para uso donde importe la calidad.
- Riesgo de alucinación: inherente a un modelo de 3,21 B; no se publican evaluaciones de fiabilidad en la información disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no aparecen en la información disponible; conviene consultar la model card del modelo base.
- Licencia: Llama 3.2 Community License; exige atribución "Built with Llama" y una licencia separada si el producto o servicio supera los 700 millones de usuarios activos mensuales. La Acceptable Use Policy de Meta también aplica y no se distribuye en el repositorio.
- Métricas obsoletas: los números de rendimiento proceden de un backend Vulkan ya eliminado del motor; las mediciones en la ruta HRX están pendientes.
- Modelo base y derechos: este repositorio solo re-aloja la conversión de un tercero; las obligaciones de licencia y atribución recaen sobre el modelo base de Meta y la cuantización de bartowski.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Llama-3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia del modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE.txt
- Acceptable Use Policy de Meta: https://www.llama.com/llama3-2/use-policy/
- Cuantización original de bartowski: https://huggingface.co/bartowski/Llama-3.2-3B-Instruct-GGUF
- Motor 1bit (GitHub, Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guía de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales del autor: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
