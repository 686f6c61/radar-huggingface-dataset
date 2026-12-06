# Akaksssss/Ayan-Unmark-1B-q4f32_1-MLC

## Resumen

Ayan-Unmark-1B es un ajuste fino de Llama-3.2-1B-Instruct orientado a una tarea muy concreta: reescribir texto generado por IA para que suene a prosa humana natural, conservando hechos, nombres, cifras y significado. Lo desarrolla el usuario Akaksssss y se distribuye empaquetado en formato MLC (`q4f32_1`), pensado para ejecutarse en el navegador mediante WebGPU a través de la librería `@mlc-ai/web-llm` (version 0.2.89), sin compilación previa por parte del usuario.

El modelo parte de la base `unsloth/Llama-3.2-1B`, sobre la que se aplicó un ajuste supervisado (SFT) a parámetros completos en BF16 seguido de un DPO con un detector neuronal adversarial como señal de preferencia, según declara el autor en la model card. El resultado es un modelo de 1B parámetros con una única función: humanizar borradores de texto, con un formato de prompt de completado en texto plano en lugar de las cabeceras de chat habituales de Llama 3.

Su relevancia es acotada pero clara: ofrece una vía de despliegue 100% local en el navegador (WebGPU, WASM) para una tarea de posprocesado lingüístico, con un peso de tan solo 663 MiB. No es un modelo de propósito general ni un asistente conversacional, y su uso previsto está limitado a la reescritura de estilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama-3.2-1B) |
| Parametros totales | 1B (aproximado, heredado de Llama-3.2-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-3.2-1B) |
| Tipos de cuantizacion | `q4f32_1` (22 shards, 163 tensores, 663.0 MiB) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | MLC (shards MLC + `model_lib` WASM WebGPU) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-1B, un transformer decoder-only de 1B parámetros. Sobre esa base, el autor aplicó un ajuste fino supervisado (SFT) de parámetros completos en BF16 y, posteriormente, un DPO (Direct Preference Optimization) en el que la señal de preferencia proviene de un detector neuronal adversarial de texto generado por IA. Es decir, el modelo se optimiza para minimizar la probabilidad de ser clasificado como IA por un discriminador, manteniendo la fidelidad semántica del texto original. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni los hiperparámetros del DPO.

La innovación principal no está en la arquitectura sino en el empaquetado: los pesos se cuantizan a `q4f32_1` y se distribuyen junto con un `model_lib` WASM precompilado para WebGPU, lo que permite ejecutar inferencia en el navegador sin compilación local. El formato de prompt es de completado en texto plano, con BOS `128000` y EOS `128001`, y no emplea las cabeceras de chat de Llama 3.

## Capacidades

- Reescritura de estilo: transforma borradores de texto (presumiblemente generados por IA) en prosa que imita escritura humana.
- Preservación de contenido: el prompt exige mantener intactos hechos, nombres, números y significado.
- Ejecución en navegador: inferencia local vía WebGPU con `@mlc-ai/web-llm@0.2.89`.
- Completado de texto en formato raw, sin cabeceras de chat.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, modo de razonamiento ni multilingüismo específico.

## Casos de uso

- Humanización de borradores en el navegador: un editor web podría integrar el modelo vía web-llm para que el usuario reescriba un texto sin enviar datos a un servidor, aprovechando el peso reducido (663 MiB) y la ejecución WebGPU local.
- Posprocesado de contenido editorial: reescribir textos generados por IA antes de publicarlos en blogs o newsletters, conservando cifras y nombres, con el formato de prompt `### Draft` / `### Humanized`.
- Herramienta de escritura asistida en aplicaciones web estáticas: al no requerir backend, encaja en apps desplegadas como sitio estático que necesitan una función de reescritura sin infraestructura de servidor.
- Prototipado rápido de pipelines de detección-evasión: útil para investigadores que estudian la robustez de detectores de texto IA frente a reescrituras adversariales.
- Reescritura de textos en entornos con requisitos de privacidad: al ejecutarse íntegramente en el cliente, el contenido no abandona el dispositivo del usuario.
- Demostraciones educativas de ajuste fino y DPO: sirve como ejemplo reproducible de SFT + DPO adversarial sobre un modelo pequeño y de su empaquetado para WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete `q4f32_1` ocupa 663.0 MiB; la inferencia WebGPU reserva memoria del adaptador gráfico del navegador, del orden de 1 GB o más según buffers y contexto.
- GPU recomendadas: cualquier GPU con soporte WebGPU (integrada o dedicada); no se documentan requisitos mínimos concretos.
- Cabe en GPU de consumo: sí, por tamaño; la viabilidad depende del soporte WebGPU del navegador y del sistema.
- Despliegue: `@mlc-ai/web-llm` 0.2.89 en navegador con WebGPU; el `model_lib` WASM precompilado se sirve desde el repositorio de binarios de MLC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ayan-Unmark-1B | 1B | no disponible | MLC q4f32_1 (WebGPU) | llama3.2 | Hugging Face (0 descargas) |
| Llama-3.2-1B-Instruct | 1B | no disponible en esta ficha | safetensors, GGUF, MLC | llama3.2 | Hugging Face (amplia) |
| unsloth/Llama-3.2-1B | 1B | no disponible en esta ficha | safetensors | llama3.2 | Hugging Face |

La comparación se limita a la familia base, ya que no se dispone de datos de rendimiento de Ayan-Unmark-1B ni de alternativas específicas de humanización de texto con métricas publicadas.

## Limitaciones y advertencias

- Modelo de tarea única: no está diseñado como asistente conversacional ni de propósito general; su uso fuera de la reescritura de estilo puede dar resultados pobres.
- Riesgo de alucinación y de alteración de contenido: aunque el prompt exige preservar hechos y cifras, un modelo de 1B puede modificar detalles inadvertidamente; requiere revisión humana.
- Idiomas: no se documentan; probablemente limitado al inglés por la base y el prompt, pero no está confirmado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de la licencia Llama 3.2 antes de un despliegue en producción.
- Trazabilidad y madurez: repositorio con 0 descargas y 0 likes, creado recientemente; sin benchmarks ni validación independiente publicada.
- Dependencia de WebGPU: el despliegue en navegador requiere soporte WebGPU del navegador y del sistema, lo que excluye entornos sin esa capacidad.
- Uso ético: la finalidad de evadir detectores de texto IA plantea riesgos de transparencia; debe considerarse el contexto de aplicación y las políticas de la plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/Akaksssss/Ayan-Unmark-1B-q4f32_1-MLC
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B
- Librería web-llm: https://github.com/mlc-ai/web-llm
- Binarios MLC (model_lib WASM): https://raw.githubusercontent.com/mlc-ai/binary-mlc-llm-libs/main/web-llm-models/v0_2_87/base/Llama-3.2-1B-Instruct-q4f32_1_cs1k-webgpu.wasm
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
