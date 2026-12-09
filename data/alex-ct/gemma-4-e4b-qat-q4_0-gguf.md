# Alex-CT/gemma-4-E4B-QAT-Q4_0-GGUF

## Resumen

Gemma-4-E4B-QAT-Q4_0 es una cuantización GGUF del modelo google/gemma-4-E4B-it, publicada por el usuario Alex-CT. Se trata de un build de producción personal orientado a llama.cpp sobre GPUs Pascal (sm_61). El autor ha realizado un "splice" personalizado: el cuerpo del modelo cuantizado en Q4_0 (procedente del checkpoint QAT original) se combina con tablas de búsqueda Q8_0, una técnica que mejora la fidelidad de la cuantización sin aumentar significativamente el tamaño ni el coste computacional.

El modelo base es un Gemma de cuarta generación en variante E4B (8.134.102.314 parámetros totales según safetensors), multimodal y con soporte de decodificación especulativa mediante MTP (multi-token prediction). El repositorio incluye tres ficheros: el modelo principal (6,3 GB), un draft MTP para decodificación especulativa (60 MB) y un proyector de visión en Q8_0 (560 MB).

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización poco habitual (splice Q4_0 + tablas Q8_0) con métricas de calidad declaradas por el autor (KLD 0,001412 frente al original QAT BF16); por otro, advierte de que el build solo está validado en un fork específico de llama.cpp, lo que limita su uso en producción con runtimes estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), con MTP para decodificacion especulativa |
| Parametros totales | 8.134.102.314 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (flag `--ctx-size 131072` en la config del autor) |
| Tipos de cuantizacion | Q4_0 (cuerpo) + tablas Q8_0 (splice); proyector de vision en Q8_0; draft MTP en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B-it es un transformer multimodal de la familia Gemma 4, con capacidad de procesamiento de imagen y texto (se distribuye un proyector de visión `mmproj-Q8_0.gguf`). El checkpoint original emplea QAT (quantization-aware training), lo que permite cuantizar a 4 bits con pérdida de calidad reducida en comparación con una cuantización post-entrenamiento convencional. El modelo incorpora además MTP (multi-token prediction), que se usa aquí como draft para decodificación especulativa.

La innovación de este repositorio no está en el entrenamiento sino en la cuantización: el autor ha realizado un splice del cuerpo Q4_0 con tablas de búsqueda Q8_0 (build "qat-q4_0+q8tables"). Según la model card, la calidad se ha medido con KLD (divergencia KL) de 0,001412 frente al original QAT BF16 sobre wiki.test.raw con 2 × 8192 tokens, aproximadamente un 11 % inferior al cuerpo Q4_0 sin splice, con tamaño y velocidad prácticamente idénticos. No se detallan la composición del dataset de entrenamiento ni si hubo RLHF/DPO, ya que esa información corresponde al modelo base y no se incluye en la model card.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Procesamiento multimodal de imagen y texto mediante el proyector de visión incluido.
- Decodificación especulativa con draft MTP (`--spec-type draft-mtp`), orientada a reducir latencia.
- Contexto largo de hasta 131.072 tokens en la configuración del autor.
- Compatible con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPUs Pascal (sm_61): el build está pensado y validado para tarjetas de la generación Pascal mediante el fork `llama.cpp-pascal`, lo que permite reutilizar hardware antiguo para servir un modelo de 8B en 4 bits.
- Procesamiento de documentos largos: con 131.072 tokens de contexto, el modelo puede ingerir contratos, informes o expedientes completos en una sola pasada sin truncar.
- Análisis de imágenes en local: el proyector de visión Q8_0 permite tareas de descripción, OCR aproximado o respuesta a preguntas sobre imágenes sin depender de APIs externas.
- Asistentes conversacionales con latencia reducida: el draft MTP y la decodificación especulativa reducen el coste por token en despliegues interactivos de un solo usuario o baja concurrencia.
- Experimentación con cuantización QAT: sirve como referencia práctica para estudiar el impacto del splice Q4_0 + tablas Q8_0 frente a cuantizaciones estándar.
- Prototipado de pipelines multimodales en llama.cpp: integración del modelo principal, el proyector de visión y el draft en un único servidor con flags documentados.
- Evaluación comparativa de calidad de cuantización: el KLD declarado permite reproducir la medición frente al BF16 original en un corpus de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de calidad declarado es la divergencia KL (KLD 0,001412 frente al QAT BF16 original, wiki.test.raw, 2 × 8192 tokens), que el autor sitúa un 11 % por debajo del cuerpo Q4_0 sin splice. No se aportan cifras de throughput ni de latencia.

## Requisitos de hardware

- VRAM estimada: el modelo principal ocupa 6,3 GB; sumando el proyector de visión (560 MB) y el draft MTP (60 MB), el conjunto ronda los 7 GB en disco y una cantidad similar en VRAM si se cargan todas las capas en GPU (`--n-gpu-layers 999`).
- GPU recomendadas: el autor lo ha validado en Pascal (sm_61); por tamaño, cabe en GPUs consumer con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070, etc.) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: sí, siempre que se disponga de al menos ~8 GB de VRAM para el conjunto completo.
- Opciones de despliegue: llama.cpp, concretamente el fork `AlexSkellington/llama.cpp-pascal` (build 10975+). El autor indica que llama.cpp estándar no está probado con este build; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-QAT-Q4_0 (este) | 8,13 B | 131.072 | Q4_0 + tablas Q8_0 | Apache-2.0 | Solo validado en fork Pascal de llama.cpp |
| google/gemma-4-E4B-it (base) | 8,13 B | no disponible | BF16 (original) | Apache-2.0 | Referencia de calidad QAT; requiere runtime estándar |
| Otras cuantizaciones GGUF del mismo base | 8,13 B | según build | Q4_0, Q5_K_M, Q8_0, etc. | Apache-2.0 | Sin splice Q8_0; compatibles con llama.cpp estándar |

No se dispone de información sobre modelos alternativos de otros fabricantes con los que comparar parámetros, contexto y rendimiento de forma fiable.

## Limitaciones y advertencias

- Compatibilidad restringida: el splice y la ruta de decodificación especulativa MTP solo están validados en el fork `llama.cpp-pascal` (sm_61, build 10975+). El autor no garantiza su funcionamiento en llama.cpp estándar.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.
- Calidad de cuantización: aunque el KLD declarado es bajo, sigue siendo una pérdida respecto al BF16 original; para tareas sensibles conviene comparar contra el checkpoint completo.
- Idiomas soportados no documentados: no se especifica qué lenguas cubre el modelo ni su calidad relativa.
- Riesgo de alucinación: inherente a los modelos generativos; no se aportan evaluaciones de factualidad.
- Sesgos: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar los términos del modelo base google/gemma-4-E4B-it por si imponen condiciones adicionales.
- Fecha de creación futura (2026-12-08): conviene confirmar la vigencia y el estado de mantenimiento del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alex-CT/gemma-4-E4B-QAT-Q4_0-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Fork de llama.cpp para Pascal: https://github.com/AlexSkellington/llama.cpp-pascal
