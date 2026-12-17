# DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4-Basalt

## Resumen

DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4-Basalt es un repositorio de pesos publicado en Hugging Face por el usuario DavCd el 17 de diciembre de 2026. Por el identificador se deduce que se trata de una variante de un modelo de la familia Qwen con arquitectura Mixture of Experts (35B de parametros totales y aproximadamente 3B activos, segun la nomenclatura "35B-A3B"), afinada o modificada para eliminar filtros de contenido ("Uncensored") y cuantizada en formato NVFP4, un esquema de punto flotante de 4 bits orientado a GPUs NVIDIA Blackwell.

El repositorio ocupa 34,4 GB y declara licencia Apache 2.0. No incluye pipeline, idiomas ni model card descriptiva: el README solo contiene el bloque de metadatos de licencia. No hay descargas ni likes registrados en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria.

Su relevancia es limitada y debe evaluarse con cautela: se trata de un derivado no oficial de un modelo base de terceros, sin documentacion tecnica, sin benchmarks publicados y sin evidencia de evaluaciones de seguridad. Resulta util unicamente como referencia de un formato de cuantizacion emergente (NVFP4) aplicado a un modelo MoE de gran tamano, pero no es recomendable para produccion sin una auditoria previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (inferida del identificador "35B-A3B"); detalles no disponibles |
| Parametros totales | 35B (inferido del identificador) |
| Parametros activos | ~3B (inferido del identificador "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits en punto flotante, formato NVIDIA); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 34,4 GB; presumiblemente safetensors cuantizados en NVFP4) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El identificador sugiere un transformer con capas MoE de la familia Qwen, con 35B de parametros totales y unos 3B activos por token, pero no se aporta confirmacion en la model card.

Tampoco se documenta el metodo de cuantizacion NVFP4 empleado (calibracion, granularidad de escala, posible uso de tecnicas como AWQ o GPTQ adaptadas a FP4) ni el proceso de "uncensoring" que da nombre al modelo. La etiqueta "Basalt" y "Balanced" no se explica en ningun lugar del repositorio.

## Capacidades

- Generacion de texto y razonamiento: presumiblemente heredadas del modelo base Qwen, aunque no hay documentacion que lo confirme.
- Generacion de codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas esta vacio).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Comportamiento "uncensored": el nombre indica que se han reducido o eliminado las restricciones de contenido del modelo base, pero no se especifica el metodo ni el alcance.

## Casos de uso

- Evaluacion de cuantizacion NVFP4 en GPUs Blackwell: el repositorio permite medir el impacto de la cuantizacion a 4 bits en un modelo MoE de 35B, comparando perplejidad y calidad de generacion frente al modelo en precision completa. Es adecuado por su tamano manejable (34,4 GB) y por el interes creciente en FP4 para inferencia en hardware NVIDIA de ultima generacion.
- Investigacion academica sobre alineacion y censura: permite estudiar como cambia el comportamiento del modelo al eliminar filtros de contenido, siempre que se disponga del modelo base para comparar. Adecuado por su condicion de variante "uncensored" documentada solo por el nombre.
- Pruebas de despliegue en entornos de laboratorio con vLLM o TensorRT-LLM: util para validar pipelines de inferencia con formatos FP4 en un MoE de 3B activos, donde el coste por token es bajo. Requiere GPU compatible con NVFP4.
- Generacion de texto en aplicaciones internas sin requisitos regulatorios estrictos: el modelo podria servir para tareas creativas o de prototipado donde no se exija trazabilidad ni evaluaciones de seguridad. No es adecuado para atencion al cliente ni para contenido publico sin revision.
- Benchmarking de rendimiento MoE: con 3B activos, es un candidato para medir throughput en GPUs consumer con cuantizacion agresiva, aunque la falta de documentacion obliga a validar primero la calidad de salida.
- Base para fine-tuning experimental: al estar bajo Apache 2.0, puede usarse como punto de partida para ajustes especificos, siempre que se verifique que la licencia del modelo original Qwen lo permite y que el proceso de "uncensoring" no introduce sesgos indeseados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 34,4 GB en NVFP4, por lo que se necesita al menos ~36-40 GB de VRAM para cargar los pesos completos, mas memoria para el contexto KV. Con 3B parametros activos, el coste computacional por token es bajo, pero la memoria total sigue dominada por los 35B de pesos.
- GPU recomendadas: NVIDIA Blackwell (B100, B200, RTX 50 series) por el soporte nativo de NVFP4; en GPUs Hopper (H100, H200) o Ada (RTX 4090) el formato podria requerir de-cuantizacion o no ser compatible, lo que no esta documentado.
- Cabe en consumer GPU: no en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin offloading o cuantizacion adicional; si en GPUs profesionales con 48 GB o mas (RTX 6000 Ada, A6000) siempre que soporten el formato.
- Opciones de despliegue: no documentadas. Por el formato NVFP4, los candidatos naturales son TensorRT-LLM y vLLM con soporte FP4; llama.cpp y Ollama no soportan NVFP4 de forma nativa en el momento de la consulta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4-Basalt | 35B totales / ~3B activos (inferido) | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Derivado no oficial, sin documentacion ni benchmarks |
| Qwen3-30B-A3B (referencia de familia) | 30B totales / ~3B activos | 32K-128K segun version | Apache 2.0 | Ampliamente disponible | Modelo base oficial con model card y benchmarks publicados |
| Mixtral 8x7B | 46,7B totales / ~12,9B activos | 32K | Apache 2.0 | Ampliamente disponible | MoE clasico, mas parametros activos, sin cuantizacion NVFP4 oficial |
| DeepSeek-V2-Lite | 15,7B totales / ~2,4B activos | 32K | MIT | Disponible | Alternativa MoE mas pequena y documentada |

La comparativa directa con el modelo base Qwen no es posible porque el identificador "Qwen4" no se corresponde con una familia oficial conocida en el momento de la consulta; los datos de la tabla son orientativos y se basan en la nomenclatura del repositorio.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre arquitectura, entrenamiento, contexto, idiomas ni evaluaciones. Cualquier uso en produccion requiere una validacion exhaustiva previa.
- Proceso de "uncensoring" no documentado: se desconoce el metodo aplicado y su impacto en la calidad, la coherencia y la seguridad del modelo. Puede generar contenido inapropiado o sesgado sin advertencia.
- Riesgo de alucinacion: no evaluado; al ser un derivado sin benchmarks, no hay evidencia de su fiabilidad.
- Sesgos conocidos: no disponibles, pero el afinado para eliminar filtros suele amplificar sesgos y reducir la utilidad en tareas sensibles.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero al ser un derivado de un modelo Qwen, deben respetarse tambien las condiciones de la licencia del modelo original; no se especifica si el autor cumple con los requisitos de atribucion.
- Compatibilidad de hardware limitada: NVFP4 requiere GPUs NVIDIA Blackwell o soporte software especifico; en otras plataformas el modelo puede no ser utilizable directamente.
- Sin soporte comunitario: 0 descargas y 0 likes indican que no hay usuarios que hayan validado el repositorio; no se puede asumir que los pesos esten completos o correctamente cuantizados.
- Fecha de creacion futura (diciembre de 2026): el repositorio podria ser una publicacion programada o un error de metadatos, lo que anade incertidumbre sobre su estado real.

## Enlaces

- Hugging Face: https://huggingface.co/DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4-Basalt
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
