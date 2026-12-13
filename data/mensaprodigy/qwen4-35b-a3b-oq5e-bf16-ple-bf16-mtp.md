# mensaprodigy/Qwen4-35B-A3B-oQ5e-BF16-PLE-BF16-MTP

## Resumen

Esta ficha describe la cuantización `mensaprodigy/Qwen4-35B-A3B-oQ5e-BF16-PLE-BF16-MTP`, una versión de precisión mixta del modelo multimodal Qwen4-35B-A3B publicado por Qwen (Alibaba). No se trata de un modelo entrenado desde cero, sino de una redistribución de pesos cuantizados orientada al ecosistema oMLX, pensada para ejecutar el modelo original en hardware Apple Silicon con un consumo de memoria reducido. El autor de la cuantización es el usuario de Hugging Face mensaprodigy.

El modelo base es un MoE (mixture of experts) con 35B de parámetros nominales y aproximadamente 3B activos por token, según la nomenclatura A3B. La cuantización conserva el núcleo en 5 bits (oQe, group size 64) mientras mantiene en BF16 los tensores PLE, el predictor MTP y los tensores de visión. El payload indexado ocupa unos 68,6 GB, y el repositorio completo, 70,3 GB. Los safetensors declaran 56.823.261.843 parámetros totales, cifra que corresponde a los pesos almacenados tras la mezcla de precisiones.

Su relevancia actual es doble: por un lado, permite desplegar un modelo multimodal de gran tamaño en entornos locales con MLX; por otro, incorpora la actualización del cabezal MTP del 7 de diciembre del upstream, orientada a acelerar la decodificación especulativa. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con cabezal MTP para decodificación especulativa |
| Parámetros totales | 56.823.261.843 (safetensors del repo cuantizado); nomenclatura del modelo base: 35B |
| Parámetros activos | Aproximadamente 3B por token (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ5e de 5 bits (group size 64) en el núcleo; BF16 en PLE, MTP y tensores de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (indexados), con shards sidecar en BF16; configuración y tokenizer/processor incluidos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (pipeline image-text-to-text). Esta distribución no aporta información sobre el entrenamiento original: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Lo que sí documenta el autor es el proceso de cuantización: núcleo en oQe de 5 bits con calibración mejorada y group size 64, tensores PLE en BF16 en shards dedicados, predictor MTP en BF16 en un sidecar separado y tensores de visión también en BF16.

La innovación técnica destacable es la conservación del cabezal MTP (multi-token prediction) en BF16, actualizado a la revisión del 7 de diciembre del upstream (commit e45bb952), en la que los 31 tensores BF16 modificados pertenecían precisamente al MTP. Este cabezal habilita decodificación especulativa, es decir, la generación de varios tokens por paso con verificación posterior, lo que reduce la latencia de inferencia. El autor indica que la actualización está orientada a la velocidad de decodificación especulativa, aunque no publica benchmarks de inferencia en esta release.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text indica entrada conjunta de imagen y texto.
- Procesamiento de imágenes: los tensores de visión se conservan en BF16, por lo que la rama visual no está degradada por la cuantización.
- Decodificación especulativa mediante el cabezal MTP en BF16, con potencial de aceleración en la generación autoregresiva.
- Capacidades de mezcla de expertos: activación de aproximadamente 3B parámetros por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamaño.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato oMLX y la cuantización de 5 bits permiten ejecutar el modelo con oMLX 0.8.5 o superior en equipos con memoria unificada amplia, evitando depender de GPUs dedicadas.
- Análisis de documentos con imágenes: al conservar la rama visual en BF16, el modelo puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales en un mismo prompt.
- Prototipado de asistentes multimodales: útil para validar flujos de conversación que combinan imagen y texto antes de migrar a infraestructura de producción.
- Decodificación de baja latencia en local: el cabezal MTP en BF16 está pensado para decodificación especulativa, lo que resulta adecuado en escenarios interactivos donde la latencia por token es crítica.
- Investigación sobre cuantización de precisión mixta: el repositorio incluye un BUILD-MANIFEST.txt con detalles de construcción y validación de tensores, lo que lo convierte en un caso de estudio para quienes investigan técnicas oQe y sidecars BF16.
- Evaluación comparativa de MoE multimodal: sirve para medir el impacto de la cuantización del núcleo frente al modelo base en tareas de imagen-texto, manteniendo la rama visual intacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que esta release no incluye ningún benchmark de inferencia.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el payload indexado ocupa aproximadamente 68,6 GB, por lo que se necesita un equipo con al menos esa cantidad de memoria disponible para cargar los pesos en memoria.
- GPU dedicadas: no se documenta soporte para CUDA en esta distribución; el formato está orientado a oMLX.
- Apple Silicon: el destino principal es hardware Apple con memoria unificada de 96 GB o superior, dado el tamaño del payload y el margen necesario para el contexto y el runtime.
- Cabe en GPU de consumo: no de forma directa; una RTX 4090 con 24 GB no puede alojar los 68,6 GB del payload sin offloading, y esta distribución no está pensada para ese escenario.
- Opciones de despliegue: oMLX 0.8.5 o superior es el runtime indicado por el autor. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no están documentados para estos pesos.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | Apache-2.0 | safetensors BF16 | Referencia de calidad; mayor huella de memoria |
| Esta cuantización oQ5e | 56,8B almacenados, ~3B activos | no disponible | Apache-2.0 | safetensors mixtos (5 bits + BF16) | Payload de ~68,6 GB, orientado a oMLX |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- No se han publicado benchmarks: no hay evidencia cuantitativa sobre la degradación de calidad provocada por la cuantización de 5 bits del núcleo frente al modelo base en BF16.
- Dependencia de runtime: el autor especifica oMLX 0.8.5 o superior; otros frameworks no están validados y pueden no cargar correctamente los shards sidecar.
- Huella de memoria elevada: 68,6 GB de payload limitan el despliegue a equipos con memoria unificada muy amplia; no es viable en GPUs de consumo convencionales.
- Idiomas soportados no documentados: no se puede confirmar el comportamiento multilingüe sin consultar la model card del modelo base.
- Riesgo de alucinación: no cuantificado en esta release; aplica el comportamiento del modelo base, no evaluado aquí.
- Sesgos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar los términos del modelo base y las obligaciones de atribución.
- Repositorio con pocas señales de adopción: 212 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria disponible.
- Trazabilidad: el BUILD-MANIFEST.txt omite rutas locales del sistema de ficheros, lo que limita la reproducibilidad exacta del proceso de construcción.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/mensaprodigy/Qwen4-35B-A3B-oQ5e-BF16-PLE-BF16-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del upstream con la actualización MTP del 7 de diciembre: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
