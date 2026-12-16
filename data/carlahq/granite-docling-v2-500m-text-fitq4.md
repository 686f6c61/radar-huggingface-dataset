# carlahq/granite-docling-v2-500m-text-fitq4

## Resumen

`carlahq/granite-docling-v2-500m-text-fitq4` es una cuantización en 4 bits del decodificador de texto del modelo `ibm-granite/granite-docling-v2-500m` de IBM, publicada por el usuario `carlahq` bajo el formato FITQ (una técnica de cuantización propia del ecosistema Morrowmake). El modelo base es un transformer de 500 millones de parámetros especializado en tareas de document understanding (Docling), y esta variante conserva únicamente el decodificador de texto: el encoder de visión y el conector multimodal han sido eliminados del paquete.

La relevancia de esta publicación es doble. Por un lado, demuestra una cuantización de 4 bits por peso (4 bpw) con asignación heurística de precisión por capa (mezcla de trellis t3p5/t4/t5, embedding y head en int8 con pesos atados), reduciendo el repositorio a 0,4 GB. Por otro, está orientada a inferencia en navegador mediante WebGPU a través del runtime `@carlahq/jax-runtime` (carla-jax), lo que la convierte en una pieza pensada para despliegues ligeros en cliente más que para servidores de producción.

Se trata de un artefacto derivado, no de un modelo entrenado desde cero: hereda la arquitectura y los pesos del base model de IBM y solo cambia la representación numérica. El autor declara explícitamente que no emite ninguna garantía de calidad sobre el resultado de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de texto del modelo Granite Docling; sin encoder de visión ni conector) |
| Parámetros totales | 500 M (modelo base); tamaño del artefacto cuantizado: 400.096.448 bytes |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FITQ 4-bit: tronco a 4 bpw (mezcla trellis t3p5 / t4 / t5 con asignador heurístico `auto_width_map.json`); embedding por filas y head en int8; head atada (tied head) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario FITQ; sha256 `0473d2ccbfe850ed188f4cc6b8b830ae89234d51e04a7cb54a9d997b95dda3ac`) |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-docling-v2-500m` es un transformer de 500 millones de parámetros perteneciente a la familia Granite de IBM, orientado a tareas de Docling (comprensión y estructuración de documentos). Esta variante cuantizada conserva exclusivamente el decodificador de texto con las clases nativas de Granite (`granite_docling_text`), de modo que los multiplicadores de embedding, atención, residual y logits se aplican correctamente durante la inferencia.

La cuantización se realizó con el conversor `Morrowmake/fitq` (commit `6d336d2949a39e998f2ec47851d812f8d427322a`, versión v1.0.5-12, árbol limpio) usando λ=ρ=0, es decir, sin compensación secuencial. El tronco se cuantiza a 4 bits por peso mediante una mezcla de trellis t3p5, t4 y t5 asignada por un planificador heurístico (`auto_width_map.json`); el embedding por filas y la head se mantienen en int8, con la head atada al embedding. La calibración se hizo con un conjunto sonda de solo 8 documentos (`calib-manifest.json`), que el propio autor advierte que no es representativo de Docling. No hay datos sobre el entrenamiento original del base model (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

Un detalle relevante: una conversión anterior con λ=0.5 y shim de Llama terminaba prematuramente en EOS y no se publicó. Esto sugiere que el proceso de cuantización es sensible a la configuración y que la variante publicada es la que el autor consideró estable.

## Capacidades

- Generación de texto condicionada a la entrada del decodificador de Granite Docling (el encoder de visión no está incluido, por lo que no hay capacidad de visión en este artefacto).
- Procesamiento de documentos en el pipeline Docling cuando se empareja con el encoder y conector originales del base model.
- Inferencia en navegador mediante WebGPU a través de `@carlahq/jax-runtime` (carla-jax).
- Ejecución con huella de memoria reducida (artefacto de 0,4 GB) gracias a la cuantización de 4 bits.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia de Docling en el navegador: el artefacto está diseñado para consumirse desde `@carlahq/jax-runtime` sobre WebGPU, de modo que un cliente web puede ejecutar el decodificador de texto localmente sin enviar documentos a un servidor. Es adecuado por su tamaño reducido (0,4 GB) y su formato pensado para ese runtime.
- Extracción de estructura documental en dispositivos con poca memoria: al mantener el tronco a 4 bpw y el embedding/head en int8, el modelo cabe en entornos donde la versión fp16 del base model no cabría, permitiendo tareas de parseo de documentos en equipos de gama media.
- Prototipado de pipelines Docling sin GPU de servidor: investigadores que quieran probar el decodificador de Granite Docling en local pueden usar esta variante para validar flujos antes de pasar a la versión completa.
- Evaluación de la propia técnica FITQ: el artefacto sirve como caso de estudio de cuantización 4-bit con asignación heurística por capa y mezcla de trellis, útil para comparar configuraciones (λ=0 frente al intento fallido con λ=0.5).
- Despliegue edge en aplicaciones de gestión documental: en escenarios donde el documento ya llega tokenizado o procesado por otro componente, el decodificador cuantizado puede generar la salida estructurada con un consumo de memoria muy bajo.
- Integración en demos web de carla-jax: el tag `webgpu` y la librería `fitq` indican que el artefacto está pensado para demostraciones interactivas en navegador, donde el tamaño del paquete descargado es un factor crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no emite ninguna afirmación de calidad sobre la cuantización y que el conjunto de calibración (8 documentos) no es representativo.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 400.096.448 bytes (aproximadamente 0,4 GB), por lo que la inferencia requiere del orden de 0,5-1 GB de memoria una vez cargados pesos y buffers de activación, aunque no se han publicado mediciones.
- GPU recomendadas: no disponibles. El tag `webgpu` sugiere ejecución en GPUs accesibles desde navegador (integradas o dedicadas con soporte WebGPU), pero no hay lista de modelos validados.
- Cabe en GPU de consumo: sí, por tamaño (0,4 GB), aunque la compatibilidad real depende del runtime `@carlahq/jax-runtime` y de WebGPU.
- Opciones de despliegue: `@carlahq/jax-runtime` (carla-jax, WebGPU) es el runtime declarado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.fitq` es propietario, por lo que no son compatibles sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `carlahq/granite-docling-v2-500m-text-fitq4` | 500 M (base) | No disponible | Apache-2.0 | `.fitq` (4-bit) | Solo decodificador de texto; runtime WebGPU |
| `ibm-granite/granite-docling-v2-500m` | 500 M | No disponible | Apache-2.0 | Pesos originales de IBM | Modelo base completo, incluye visión y conector |
| Otras cuantizaciones 4-bit de Granite Docling | No disponible | No disponible | Apache-2.0 (heredada) | GGUF / otros | No se dispone de datos en la información proporcionada |

La comparación natural es con el base model de IBM: misma arquitectura y licencia, pero el artefacto de `carlahq` elimina el encoder de visión y el conector y reduce el tronco a 4 bpw, a cambio de perder la capacidad multimodal completa y de no ofrecer garantías de calidad.

## Limitaciones y advertencias

- El artefacto no incluye el encoder de visión ni el conector: no puede procesar imágenes por sí solo y solo es utilizable como decodificador de texto dentro de un pipeline Docling que aporte esas piezas.
- La calibración se realizó con 8 documentos, que el autor califica de no representativos; el comportamiento en documentos reales y diversos puede degradarse de forma no medida.
- El autor no emite ninguna afirmación de calidad: no hay benchmarks, evaluaciones ni comparaciones con el base model en fp16.
- Un intento previo de conversión (λ=0.5 con shim de Llama) terminaba prematuramente en EOS, lo que indica fragilidad del proceso de cuantización ante cambios de configuración.
- El formato `.fitq` es propietario y requiere el runtime `@carlahq/jax-runtime`; no es directamente cargable en vLLM, llama.cpp, Ollama o TGI.
- Licencia Apache-2.0 heredada del base model de IBM: permite uso comercial, pero conviene revisar los términos del modelo original y del runtime asociado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación (2026-12-16) es posterior a la fecha habitual de referencia; se trata de un artefacto muy reciente y sin validación comunitaria.
- No hay información sobre idiomas soportados ni sobre sesgos del base model en la documentación disponible.
- Riesgo de alucinación: no evaluado en esta variante cuantizada; la cuantización agresiva a 4 bpw puede incrementar errores en tareas sensibles a la precisión numérica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/carlahq/granite-docling-v2-500m-text-fitq4
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Conversor FITQ: https://github.com/Morrowmake/fitq
