# 1bit-MONSTER/SmolLM3-3B-GGUF

## Resumen

`1bit-MONSTER/SmolLM3-3B-GGUF` es un repositorio de cuantización GGUF del modelo SmolLM3-3B de HuggingFaceTB, publicado por el usuario 1bit-MONSTER. No se trata de un modelo nuevo ni de una cuantización propia: el propio autor declara que se limita a re-alojar los bytes de `ggml-org/SmolLM3-3B-GGUF` en la revisión `4965cb60b150737b68a0408c36aeefb65078f894`, sin reconvertir ni recuantizar. El contenido del repositorio es un único archivo `SmolLM3-Q4_K_M.gguf` de aproximadamente 1,9 GB.

Su relevancia es acotada pero práctica: proporciona un artefacto GGUF Q4_K_M listo para el motor de inferencia `1bit` sobre GPUs AMD Strix Halo (Ryzen AI MAX+ 395), con métricas medidas por el autor. El autor advierte explícitamente que el archivo queda por debajo de su propio umbral de calidad (95 % de coincidencia top-1), ya que mide 89,7 % de coincidencia top-1 y una KLD media de 0,0403 frente al f16 de referencia, y recomienda usar Q8_0 o superior si la calidad es prioritaria.

El modelo base SmolLM3-3B tiene 3.075.098.624 parámetros y se distribuye bajo licencia Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base. Según los metadatos, se trata de SmolLM3-3B de HuggingFaceTB, con 3.075.098.624 parámetros. El autor no aporta detalles sobre tipo de transformer, datos de entrenamiento, número de tokens ni métodos de alineación como RLHF o DPO; toda esa información queda fuera de la model card y debería consultarse en la del modelo base.

Lo que sí documenta el autor son los datos de evaluación de la cuantización: sobre 8 secuencias de 512 tokens de wikitext-2, en CPU y con `llama-perplexity --kl-divergence` (fork 345dbad3c), el archivo Q4_K_M alcanza un 89,7 % de coincidencia top-1 y una KLD media de 0,0403 frente a `SmolLM3-f16.gguf` de `ggml-org/SmolLM3-3B-GGUF`. El autor fija su umbral de calidad para cuantizaciones anunciadas en el 95 % y concluye que este archivo queda por debajo.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y es compatible con endpoints.
- Ejecución local mediante llama.cpp y el motor `1bit` (ruta GGUF sobre HRX GPU / Strix Halo).
- Razonamiento, código, matemáticas, tool calling y capacidades multilingües: no documentadas en la información proporcionada; heredables del modelo base SmolLM3-3B pero no verificadas en esta ficha.

## Casos de uso

- Inferencia local en PC con Ryzen AI MAX+ 395 (Strix Halo): el archivo Q4_K_M de 1,9 GB se ejecuta con `1bit serve -m SmolLM3-Q4_K_M.gguf --device hrx` aprovechando el backend Vulkan/HRX documentado por el autor. Con 128 tokens generados a unos 93,1 tok/s, es adecuado para prototipado interactivo en local.
- Aplicaciones de chat en escritorio o portátil: el modelo es conversacional según los tags y cabe en memoria de un equipo de gama media con 2-4 GB de RAM/VRAM libres para pesos.
- Pruebas de latencia y throughput en pipelines de inferencia: el autor publica cifras medidas (pp512 de 3003 tok/s, tg128 de 93,1 tok/s) que sirven como referencia para comparar backends en Strix Halo.
- Experimentación con cuantizaciones: útil como punto de partida para medir el impacto de Q4_K_M frente a f16/Q8_0 en tareas de wikitext-2 u otros conjuntos, replicando la metodología del autor.
- Integración con endpoints compatibles: el tag `endpoints_compatible` permite servirlo detrás de APIs de inferencia gestionadas o locales que consuman formato GGUF.
- Uso educativo y demostraciones offline: el reducido tamaño del repo (1,9 GB) y la licencia Apache 2.0 facilitan su distribución en talleres y entornos sin conectividad a modelos en la nube.

## Benchmarks y rendimiento

| Metrica | Valor | Metodo |
|---|---|---|
| Coincidencia top-1 vs f16 | 89,7 % | 8 × 512 wikitext-2, CPU, 2026-12-16 |
| KLD media vs f16 | 0,0403 | `llama-perplexity --kl-divergence`, fork 345dbad3c |
| Prompt processing (pp512) | 3003 tok/s | Strix Halo, backend Vulkan (medido en 2026-09, backend retirado) |
| Generacion (tg128) | 93,1 tok/s | Strix Halo, backend Vulkan (medido en 2026-09, backend retirado) |

No se han publicado resultados de benchmarks de calidad como MMLU, HumanEval o GSM8K en la información disponible. Las cifras de rendimiento proceden de un backend Vulkan que el autor señala como eliminado y pendiente de remedición sobre la ruta HRX GPU.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,9 GB para el archivo Q4_K_M, más overhead del contexto y del backend.
- GPU recomendadas: AMD Ryzen AI MAX+ 395 (Radeon 8060S) con el motor `1bit`; en general, cualquier GPU o CPU compatible con llama.cpp puede ejecutar el GGUF.
- Cabe en GPU de consumo: sí, por tamaño; el autor valida específicamente el ecosistema Strix Halo y no aporta listas de GPUs NVIDIA o AMD discretas.
- Opciones de despliegue: motor `1bit` (documentado), llama.cpp (el archivo proviene de `ggml-org/SmolLM3-3B-GGUF`), y presumiblemente cualquier runtime compatible con GGUF; vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: pp512 3003 tok/s y tg128 93,1 tok/s en Strix Halo con el backend Vulkan retirado; no hay cifras publicadas para HRX.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/SmolLM3-3B-GGUF | 3.075.098.624 | GGUF Q4_K_M | Apache 2.0 | HF, 504 descargas | Re-host de ggml-org; top-1 89,7 % vs f16 |
| ggml-org/SmolLM3-3B-GGUF | 3.075.098.624 | GGUF (multi-cuantizacion) | Apache 2.0 | HF | Fuente original del archivo re-alojado |
| HuggingFaceTB/SmolLM3-3B | 3.075.098.624 | no disponible (pesos base) | Apache 2.0 | HF | Modelo base sin cuantizar |
| Otras cuantizaciones GGUF de SmolLM3-3B (Q8_0 y superiores) | 3.075.098.624 | GGUF | Apache 2.0 | HF | Recomendadas por el autor para calidad |

La comparativa con modelos de distintos desarrolladores no está disponible en la información proporcionada; dentro del ecosistema SmolLM3-3B, este repo es funcionalmente idéntico a los bytes de `ggml-org` en la revisión indicada.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del autor: 89,7 % de coincidencia top-1 frente al 95 % que consideran aceptable. Para producción de calidad, usar Q8_0 o superior.
- Medidas de rendimiento desactualizadas: los datos de pp512/tg128 se tomaron con un backend Vulkan ya retirado y están pendientes de remedición sobre HRX.
- No es un modelo nuevo ni una cuantización propia: el autor no ha reconvertido ni recuantizado, solo re-aloja bytes; los números de calidad heredan la metodología de llm-perplexity de ggml-org.
- Información incompleta en la model card: no hay arquitectura, contexto, idiomas ni datos de entrenamiento documentados en esta ficha.
- Riesgo de alucinación y sesgos: propios del modelo base SmolLM3-3B; no se documentan advertencias específicas en este repo.
- Licencia Apache 2.0 (permisiva) heredada del modelo base; el autor no añade restricciones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Cuantización original: https://huggingface.co/ggml-org/SmolLM3-3B-GGUF
- Motor `1bit` (GitHub): https://github.com/1bit-MONSTER/engine
- Guía para Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medida: https://1bit.gg/bench.html
- Notas semanales de laboratorio (Space): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
