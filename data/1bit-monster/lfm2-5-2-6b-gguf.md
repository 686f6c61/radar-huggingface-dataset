# 1bit-MONSTER/LFM2.5-2.6B-GGUF

## Resumen

LFM2.5-2.6B-GGUF es un espejo del archivo GGUF Q4_K_M publicado originalmente por Liquid AI para su modelo LFM2.5-2.6B, un modelo de lenguaje de arquitectura híbrida con 2.697.198.592 parámetros. El repositorio lo mantiene el usuario 1bit-MONSTER, que se limita a re-alojar los bytes originales de Liquid AI sin recuantizar ni reconvertir, y añade mediciones de rendimiento propias sobre hardware Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S).

El interés de esta ficha no está en el modelo en sí, sino en la advertencia que acompaña al artefacto: el autor del espejo mide la calidad de esta cuantización Q4_K_M frente al BF16 del modelo base y obtiene un 76,7 % de coincidencia en top-1 (KLD media de 0,2866) sobre 16 ventanas de 512 tokens de wikitext-2, por debajo de su umbral interno del 95 % para una cuantización que considere aceptable. Es, por tanto, un artefacto útil para pruebas de rendimiento y despliegue en hardware modesto, pero no recomendado como opción de calidad.

La licencia es la LFM Open License v1.0, que permite uso no comercial y de investigación, y uso comercial solo por debajo de 10 millones de dólares de facturación anual; por encima de ese umbral se requiere una licencia separada de Liquid AI. El repositorio ocupa 1,7 GB y contiene un único archivo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida (LFM2, según Liquid AI); detalles concretos no disponibles en la información proporcionada |
| Parametros totales | 2.697.198.592 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo incluido en este repo) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0); uso no comercial e investigación libres, uso comercial permitido por debajo de 10 M USD de facturación anual |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card del espejo describe el modelo como de "arquitectura híbrida LFM2", propiedad de Liquid AI, pero no aporta detalles sobre la composición de capas, el mecanismo de atención ni la naturaleza exacta de la hibridación. Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otro ajuste por preferencias.

Lo único verificable desde este repositorio es el proceso de cuantización: el archivo Q4_K_M procede de LiquidAI/LFM2.5-2.6B-GGUF en la revisión e7caca5d835a3901a8e0d63e94009429bafafdfc, re-alojado sin modificaciones. La medición de degradación (76,7 % de same top-1, KLD media 0,2866 frente al BF16) se realizó el 29 de noviembre de 2026 sobre 16 ventanas de 512 tokens de wikitext-2 en CPU.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como "conversational" y el autor indica que el archivo responde correctamente a una pregunta conocida en su comprobación.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere integración con infraestructura de inferencia estándar.
- Razonamiento, código, matemáticas y capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de cuantizaciones en hardware de consumo: el archivo sirve para medir el impacto real de Q4_K_M frente a BF16 en un modelo de 2,7 B de parámetros, con una referencia publicada de 76,7 % de same top-1 que permite calibrar expectativas antes de desplegar otras cuantizaciones.
- Despliegue en equipos con GPU integrada AMD: las mediciones sobre Ryzen AI Max+ 395 (Radeon 8060S) con 99 capas descargadas a GPU muestran 2.633 tok/s de prefill y 101 tok/s de generación, lo que lo hace viable para prototipos interactivos en portátiles o mini-PC con memoria unificada.
- Pruebas de integración con llama.cpp: al ser un GGUF estándar, se puede cargar con llama.cpp, Ollama u otros runners compatibles para validar pipelines antes de invertir en cuantizaciones de mayor calidad.
- Generación de texto conversacional de baja latencia en local: con 101 tok/s de generación, es adecuado para asistentes de escritorio o demos donde la calidad no sea crítica y prime la respuesta rápida sin conexión.
- Comparación de motores de inferencia: el autor documenta diferencias entre el backend Vulkan retirado (3.297 tok/s de prefill) y el backend HRX actual (2.633 tok/s), lo que permite usar el modelo como carga de trabajo de referencia para comparar backends.
- Filtrado previo en pipelines de datos: para tareas de clasificación o etiquetado aproximado donde un 76,7 % de coincidencia con el modelo completo sea suficiente, el coste computacional de Q4_K_M en hardware modesto puede compensar la pérdida de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos medidos son de rendimiento de inferencia y de fidelidad de la cuantización:

| Metrica | Valor | Contexto |
|---|---|---|
| Same top-1 vs BF16 | 76,7 % | 16 × 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,2866 | Mismo experimento |
| pp512 (prefill) | 2.633 ± 294 tok/s | Strix Halo, backend HRX, llama-bench -p 512 -n 128 -r 3 |
| tg128 (generación) | 101 ± 3,8 tok/s | Strix Halo, backend HRX |
| pp512 (Vulkan, retirado) | 3.297 tok/s | Medición de 2026-09 |
| tg128 (Vulkan, retirado) | 107 tok/s | Medición de 2026-09 |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 1,7 GB, por lo que cabe en GPUs con 2 GB o más de memoria dedicada, aunque se recomienda margen para el contexto KV.
- GPU recomendadas: el autor valida el funcionamiento en AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada) usando el backend HRX con `--device HRX0 -ngl 99`. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: sí cabe en cualquier GPU de consumo moderna con 4 GB o más; no se aportan mediciones en RTX 4090 u otras.
- Opciones de despliegue: llama.cpp (ruta GGUF usada por el motor 1bit), y por extensión cualquier runner compatible con GGUF como Ollama o servidores basados en llama.cpp. El autor invoca `1bit serve -m LFM2.5-2.6B-Q4_K_M.gguf --device hrx`.
- Latencia y throughput: 2.633 tok/s de prefill y 101 tok/s de generación en Strix Halo con el backend HRX; cifras medidas en una ventana sobre una máquina compartida, por lo que pueden variar.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base ni de alternativas en la información proporcionada, por lo que la comparación se limita a aspectos verificables del artefacto.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-GGUF (este repo) | 2,70 B | no disponible | Q4_K_M | LFM Open License v1.0 | Hugging Face, 166 descargas |
| LiquidAI/LFM2.5-2.6B (BF16) | 2,70 B | no disponible | BF16 | LFM Open License v1.0 | Hugging Face (referencia de calidad) |
| LiquidAI/LFM2.5-2.6B-GGUF (original) | 2,70 B | no disponible | varias, incluida Q4_K_M | LFM Open License v1.0 | Hugging Face (fuente del espejo) |

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del propio autor: 76,7 % de same top-1 frente a BF16, cuando su criterio para una cuantización aceptable es el 95 %. Para uso en producción con requisitos de calidad, emplear Q8_0 o superior.
- Licencia restrictiva para uso comercial a escala: gratuita solo por debajo de 10 M USD de facturación anual; por encima se necesita licencia separada de Liquid AI.
- Sin datos de sesgos, alucinación ni comportamiento multilingüe en la información disponible; no se puede evaluar el riesgo sin pruebas propias.
- Ventana de contexto desconocida: no se documenta la longitud de contexto, lo que impide planificar cargas con prompts largos.
- Mediciones de rendimiento realizadas en una única máquina compartida y con un backend específico (HRX); no son extrapolables a otras GPU o motores sin validación.
- El repositorio es un espejo, no un desarrollo propio: la responsabilidad sobre el modelo recae en Liquid AI, y las actualizaciones del original no se reflejan automáticamente aquí.
- Sin likes ni pipeline declarado y con solo 166 descargas, hay poca validación comunitaria del artefacto.

## Enlaces

- Repositorio del espejo: https://huggingface.co/1bit-MONSTER/LFM2.5-2.6B-GGUF
- Modelo base BF16: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- GGUF original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-2.6B-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
