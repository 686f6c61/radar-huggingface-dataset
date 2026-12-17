# 1bit-MONSTER/SmolLM3-3B-GGUF

## Resumen

SmolLM3-3B-GGUF es un espejo (mirror) del repositorio de cuantizaciones GGUF publicado por ggml-org para el modelo base SmolLM3-3B de Hugging Face TB (HuggingFaceTB). El autor, 1bit-MONSTER, no ha cuantizado ni convertido los pesos: redistribuye los bytes originales de ggml-org en la revisión `4965cb60b150737b68a0408c36aeefb65078f894` y añade mediciones propias de rendimiento orientadas a su motor de inferencia (1bit engine) sobre hardware Strix Halo.

El archivo principal es `SmolLM3-Q4_K_M.gguf`, una cuantización de 4 bits del modelo de 3.075.098.624 parámetros. El propio autor advierte de que esta cuantización queda por debajo de su umbral de calidad: mide un 89,7 % de coincidencia en top-1 (KLD medio 0,0403) frente al fichero f16 de referencia, cuando su criterio para una cuantización "anunciada" es del 95 %. Para uso con calidad recomienda un Q8_0 o superior del mismo modelo.

Su relevancia es logística más que técnica: sirve como punto de descarga alternativo con métricas verificadas para el motor 1bit, y como ejemplo de buena práctica de trazabilidad (hash de referencia, metodología de medición y aviso explícito de degradación). El modelo subyacente, SmolLM3-3B, es un transformer denso de 3B parámetros bajo licencia Apache 2.0, pensado para despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de SmolLM3-3B) |
| Parametros totales | 3.075.098.624 (3,08 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en el repo) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,9 GB |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Revision de origen | ggml-org/SmolLM3-3B-GGUF @ 4965cb60b150737b68a0408c36aeefb65078f894 |
| Descargas / likes | 299 / 0 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el entrenamiento del modelo: es un espejo de pesos ya cuantizados. La información disponible indica únicamente que el modelo base es SmolLM3-3B de Hugging Face TB, un transformer denso de 3.075.098.624 parámetros, y que la cuantización Q4_K_M procede del proyecto llama.cpp (ggml-org), que la generó a partir de los pesos originales.

La única aportación técnica propia del repositorio es la evaluación de la cuantización: comparación frente a `SmolLM3-f16.gguf` de ggml-org (revisión `4965cb60`, sha256 de referencia `8e6ad54cf7426bd8…`) usando `llama-perplexity --kl-divergence` (fork 345dbad3c) sobre 8 ventanas de 512 tokens de wikitext-2 en CPU, con fecha 2026-12-16. Resultado: 89,7 % de coincidencia en top-1 y KLD medio de 0,0403. No se detalla el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Ejecutable mediante llama.cpp y motores compatibles con GGUF.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada (el repositorio no las documenta; dependen del modelo base SmolLM3-3B).
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Despliegue en CPU o GPU integrada con llama.cpp: el fichero Q4_K_M de 1,9 GB cabe en memoria de equipos sin GPU dedicada y permite ejecutar un modelo de 3B parámetros en local, útil para prototipos y pruebas de integración.
- Evaluación de motores de inferencia: el repositorio incluye métricas medidas con el 1bit engine (pp512: 3003 tok/s, tg128: 93,1 tok/s en Strix Halo con backend Vulkan), por lo que sirve como referencia reproducible para comparar motores y backends sobre el mismo fichero.
- Chat conversacional ligero en entornos con recursos limitados: la etiqueta `conversational` y el tamaño reducido lo hacen apto para asistentes de texto en portátiles o servidores pequeños, siempre que la calidad de Q4_K_M sea aceptable para la tarea.
- Integración en pipelines de CI/CD como modelo de prueba: al ser un GGUF pequeño y con licencia Apache 2.0, puede usarse en tests automáticos de aplicaciones que consumen modelos locales sin coste de licencia ni infraestructura GPU grande.
- Punto de descarga alternativo con trazabilidad: para equipos que necesitan verificar el origen de los pesos (hash de la revisión de ggml-org y sha256 de referencia del f16), este repo documenta la cadena de procedencia.
- Base para cuantizaciones superiores: el propio autor recomienda usar Q8_0 o mayor para calidad; este repo puede servir como punto de partida para generar o localizar esas variantes del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de calidad de cuantización y de rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs f16 | 89,7 % | `llama-perplexity --kl-divergence`, 8 × 512 wikitext-2, CPU, 2026-12-16 |
| KLD medio vs f16 | 0,0403 | Misma medición |
| Umbral de calidad del autor | 95 % | Criterio para cuantizaciones "anunciadas" |
| pp512 | 3003 tok/s | Strix Halo, backend Vulkan (retirado del motor) |
| tg128 | 93,1 tok/s | Strix Halo, backend Vulkan (retirado del motor) |

Nota: las cifras de rendimiento se midieron en 2026-09 con el backend Vulkan del 1bit engine, ya eliminado; el motor actual usa la ruta HRX GPU y las mediciones HRX están pendientes de repetirse.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero Q4_K_M ocupa 1,9 GB en disco; en ejecución se necesita aproximadamente esa cantidad más la caché KV, que depende del contexto configurado (no disponible en la información proporcionada).
- GPU recomendadas: no se especifican en el repositorio. El autor reporta mediciones en Strix Halo (APU de AMD) con Vulkan y menciona la ruta HRX GPU del 1bit engine.
- Cabe en GPU de consumo: por tamaño (3B en Q4_K_M), es apto para GPUs de consumo con 4 GB o más de VRAM, aunque el repositorio no lo confirma explícitamente.
- Opciones de despliegue: llama.cpp y el 1bit engine (`1bit serve -m SmolLM3-Q4_K_M.gguf --device hrx`). Otros motores compatibles con GGUF (Ollama, vLLM, TGI) no se mencionan en la información disponible.
- Latencia y throughput: pp512 de 3003 tok/s y tg128 de 93,1 tok/s en Strix Halo con Vulkan (medición de 2026-09, backend retirado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/SmolLM3-3B-GGUF (este) | 3,08 B | No disponible | GGUF Q4_K_M | Apache 2.0 | Espejo de ggml-org con métricas propias; calidad Q4_K_M por debajo del umbral del autor |
| ggml-org/SmolLM3-3B-GGUF | 3,08 B | No disponible | GGUF (incluye f16 y otras cuantizaciones) | Apache 2.0 | Origen de los bytes; referencia f16 para las mediciones |
| HuggingFaceTB/SmolLM3-3B | 3,08 B | No disponible | Safetensors (pesos originales) | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de benchmarks para comparar el rendimiento en tareas frente a alternativas de la misma categoría (otros modelos de 3B); no disponible.

## Limitaciones y advertencias

- Calidad de la cuantización: el propio autor la sitúa por debajo de su umbral (89,7 % top-1 frente al 95 % exigido); recomienda Q8_0 o superior para uso con calidad.
- Riesgo de alucinación: no evaluado en la información proporcionada; es una limitación general de modelos de 3B parámetros.
- Idiomas: no se documentan los idiomas soportados en el repositorio; deben consultarse en la model card del modelo base.
- Contexto: la longitud de contexto no está disponible en la información proporcionada.
- Licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base; no se añaden restricciones adicionales en el repositorio.
- Caveat de producción: las métricas de rendimiento publicadas corresponden a un backend (Vulkan) ya retirado del 1bit engine; las cifras HRX están pendientes de re-medición.
- Trazabilidad: el repositorio afirma redistribuir los bytes de ggml-org sin modificarlos; conviene verificar el sha256 si se requiere integridad en producción.
- El repositorio no incluye información sobre sesgos, seguridad o filtros de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Cuantizaciones de origen (ggml-org): https://huggingface.co/ggml-org/SmolLM3-3B-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
