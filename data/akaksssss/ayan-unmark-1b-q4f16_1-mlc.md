# Akaksssss/Ayan-Unmark-1B-q4f16_1-MLC

## Resumen

Ayan-Unmark-1B es un ajuste fino de Llama-3.2-1B orientado a una tarea muy concreta: reescribir texto generado por IA para que resulte indistinguible de la prosa humana, preservando hechos, nombres, cifras y significado. Lo publica el usuario Akaksssss en Hugging Face y se distribuye ya cuantizado en formato `q4f16_1` para su ejecución en navegador mediante WebGPU a través de la librería MLC-LLM y el runtime `@mlc-ai/web-llm` (versión 0.2.89). El modelo base es `unsloth/Llama-3.2-1B`, un transformer decoder-only denso de aproximadamente 1.240 millones de parámetros con 16 capas y ventana de contexto de 131.072 tokens en su configuración original.

El interés del artefacto no reside en la arquitectura (heredada íntegramente de Llama-3.2) sino en el pipeline de entrenamiento declarado: SFT de parámetros completos en BF16 seguido de DPO con un detector neuronal adversarial como señal de recompensa. El resultado es un modelo especializado en "humanización" de texto, empaquetado en 22 shards que suman 663,0 MiB (695.242.752 bytes, 163 tensores), lo que permite inferencia local en el navegador sin compilación previa.

Es relevante ahora porque demuestra un patrón de despliegue emergente: modelos pequeños y especializados, cuantizados en 4 bits con activaciones FP16, servidos como WASM en el cliente. Esto elimina costes de GPU en servidor para tareas de post-procesado de texto, aunque a costa de una ventana de contexto efectiva muy limitada en la práctica y de una licencia Llama 3.2 con restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama-3.2), con RoPE y GQA |
| Parametros totales | ~1.240 millones (heredados de Llama-3.2-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base; no confirmada en el artefacto MLC (la compilación WASM referenciada usa `cs1k`, 1.024 tokens) |
| Tipos de cuantizacion | `q4f16_1` (pesos en grupo de 4 bits, activaciones FP16); otros formatos no publicados |
| Idiomas soportados | no disponible (la model card no declara idiomas; el prompt de ejemplo está en inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | MLC-LLM (`q4f16_1`), 22 shards, 663,0 MiB, 163 tensores; `model_lib` WASM precompilado para WebGPU |
| Modelo base | unsloth/Llama-3.2-1B |
| Libreria / runtime | mlc-llm, @mlc-ai/web-llm 0.2.89, WebGPU |
| Formato de prompt | completado de texto crudo, sin cabeceras de chat; BOS 128000, EOS 128001 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3.2-1B sin modificaciones estructurales: transformer decoder-only denso con atención por grupos (GQA), RoPE y normalización RMSNorm. El autor no documenta cambios en la topología, de modo que la innovación está exclusivamente en el ajuste. Según la model card, el entrenamiento consistió en un SFT de parámetros completos en BF16 sobre el modelo base, seguido de una fase de DPO (Direct Preference Optimization) en la que el detector adversarial neuronal actúa como señal para construir pares de preferencia: se penalizan las salidas que el detector clasifica como generadas por IA y se premian las que clasifica como humanas. No se especifican el número de tokens de entrenamiento, la composición del dataset, la mezcla de idiomas ni los hiperparámetros de DPO.

La innovación técnica destacable no es de modelado sino de empaquetado: la cuantización `q4f16_1` en 22 shards y la compilación previa del `model_lib` a WASM permiten ejecutar el modelo en el navegador vía WebGPU sin paso de compilación por parte del usuario. El prompt está diseñado como completado de texto puro, no como chat: una instrucción fija en inglés seguida de las secciones `### Draft:` y `### Humanized:`. Esto implica que el modelo no sigue el formato de turnos de Llama 3 y que inyectar cabeceras de chat degradaría la salida.

## Capacidades

- Reescritura de texto para estilo humano: transforma borradores con marcas estilísticas de IA en prosa con variación sintáctica y ritmo más natural, manteniendo hechos, nombres, cifras y significado.
- Preservación de contenido: el prompt exige explícitamente conservar cada dato y nombre del borrador.
- Generación de texto general: al derivar de Llama-3.2-1B, conserva capacidad básica de completado, aunque el ajuste la sesga hacia la tarea de humanización.
- Multilingüe: potencialmente heredado del modelo base, pero no declarado ni validado por el autor; el prompt de referencia está en inglés.
- Tool calling / function calling: no disponible; no se documenta ni se espera en un ajuste de este tipo.
- Agentes y razonamiento multi-paso: no soportado de forma fiable a este tamaño y con este ajuste.
- Modo thinking, visión o audio: no disponible.
- Ejecución en navegador: capacidad operativa diferencial, vía WebGPU y web-llm, sin backend de GPU en servidor.

## Casos de uso

- Post-procesado de borradores generados por LLM en un CMS: el modelo se invoca como último paso del pipeline editorial para suavizar el estilo antes de publicar, con la ventaja de que corre en el navegador del editor y evita enviar el texto a un servicio externo.
- Herramienta de escritura en aplicaciones web estáticas: integrar web-llm en una SPA para ofrecer "humanizar selección" sin backend, aprovechando los 663 MiB del artefacto y la carga diferida por shards.
- Normalización de estilo en documentación técnica: reescribir descripciones y notas de versión generadas automáticamente para que no suenen a plantilla, manteniendo intactos identificadores, rutas y números de versión.
- Prototipado rápido de productos de edición: validar la percepción de calidad de un texto "humanizado" antes de invertir en un modelo mayor, dado el bajo coste de despliegue del artefacto.
- Procesado por lotes de correos y respuestas de soporte: reescribir respuestas generadas por plantillas o por otro LLM para darles un tono más personal, en un contexto de privacidad donde el texto no sale del cliente.
- Demostraciones y evaluación de detectores de IA: usar el modelo como generador controlado para probar la robustez de clasificadores de texto, ya que su objetivo declarado es precisamente evadir detección.
- Filtrado editorial previo: marcar fragmentos que suenan artificiales y reescribirlos en una sola pasada dentro de un editor basado en navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de humanización, tasas de evasión frente a detectores, evaluaciones humanas ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 663,0 MiB en `q4f16_1`; en inferencia WebGPU la huella de pesos ronda los 0,7 GB, más overhead de activaciones y buffers del runtime (típicamente varios cientos de MB adicionales).
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU estable (Chrome/Edge recientes). No requiere A100 ni H100; está pensado para cliente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con WebGPU; también en iGPU recientes, con rendimiento variable.
- Opciones de despliegue: `@mlc-ai/web-llm` 0.2.89 en navegador con WebGPU (vía principal); MLC-LLM nativo con el mismo artefacto; no se publican pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. Dependen del backend WebGPU del navegador, de la GPU del cliente y del tamaño de la entrada; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ayan-Unmark-1B (este) | ~1,24 B | 131.072 en base; 1.024 en la compilación WASM referenciada | Humanización de texto vía SFT + DPO adversarial | llama3.2 | MLC/WebGPU, 663 MiB |
| unsloth/Llama-3.2-1B (base) | ~1,24 B | 131.072 | Modelo generalista | llama3.2 | Múltiples formatos |
| Llama-3.2-1B-Instruct | ~1,24 B | 131.072 | Chat e instrucciones | llama3.2 | Múltiples formatos |
| Modelos de parafraseo pequeños (p. ej. T5-base, ~220 M) | ~0,22 B | 512 | Parafraseo genérico, no orientado a evasión de detección | Apache 2.0 | safetensors, ONNX |

No se dispone de comparaciones de rendimiento publicadas entre este ajuste y alternativas de humanización; la comparativa anterior es estructural, no de calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar Llama-3.2-1B arrastra los sesgos del modelo base y los del corpus de humanización, no especificado.
- Riesgo de alucinación: el prompt exige preservar hechos, pero un modelo de 1B puede alterar cifras o nombres al reescribir; requiere verificación en usos sensibles.
- Contexto efectivo: aunque el modelo base soporta 131.072 tokens, el `model_lib` WASM referenciado está compilado con `cs1k` (1.024 tokens); entradas más largas pueden truncarse o fallar en el runtime de navegador.
- Formato de prompt rígido: no usa cabeceras de chat de Llama 3; introducirlas degrada la salida. El modelo espera completado de texto crudo con el prefijo exacto.
- Idiomas: no declarados; el prompt está en inglés y el comportamiento en castellano no está validado.
- Licencia: Llama 3.2 Community License, con restricciones para uso comercial a gran escala (cláusula de 700 millones de usuarios mensuales) y obligaciones de atribución; revisar antes de producción.
- Reputación y trazabilidad: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día; sin paper, sin evaluación independiente y sin garantías de mantenimiento.
- Uso dual: la finalidad declarada es evadir detectores de texto generado por IA; esto puede entrar en conflicto con políticas de integridad académica o editorial y con normativas de transparencia sobre contenido sintético.
- Dependencia del runtime: el `model_lib` apunta a una URL externa de GitHub; si desaparece o cambia, el artefacto deja de ser ejecutable sin recompilación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akaksssss/Ayan-Unmark-1B-q4f16_1-MLC
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B
- Librería MLC-LLM: https://github.com/mlc-ai/mlc-llm
- Runtime web-llm: https://github.com/mlc-ai/web-llm
- Binarios WASM de MLC: https://github.com/mlc-ai/binary-mlc-llm-libs
- `model_lib` referenciado: https://raw.githubusercontent.com/mlc-ai/binary-mlc-llm-libs/main/web-llm-models/v0_2_87/base/Llama-3.2-1B-Instruct-q4f16_1_cs1k-webgpu.wasm
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
