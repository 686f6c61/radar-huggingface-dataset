# mradermacher/Muse-Glimmer-1.5-30B-Fable-Coder-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Fable-Coder-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generado por mradermacher a partir del modelo base Rumiii/Muse-Glimmer-1.5-30B-Fable-Coder. Se trata de una redistribución orientada a inferencia local y a entornos con memoria limitada, no de un modelo entrenado desde cero por este autor.

El modelo base tiene 27.854.794.240 parámetros (unos 27,85 mil millones), lo que lo sitúa en la categoría de modelos densos de aproximadamente 30B. El repositorio ocupa 32,7 GB e incluye múltiples niveles de cuantización (desde Q2_K hasta Q8_0, además de formatos IQ y F16) para adaptarse a distintos presupuestos de VRAM.

Su relevancia es práctica: permite ejecutar el modelo base con llama.cpp, Ollama u otros motores compatibles con GGUF en GPUs de consumo y estaciones de trabajo, sin necesidad de infraestructura de datacenter. Los metadatos disponibles no documentan idiomas soportados, licencia ni pipeline de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer denso por el recuento de parametros, sin confirmar) |
| Parametros totales | 27.854.794.240 (aprox. 27,85B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en los datos proporcionados. El recuento de parámetros (27,85B) y la existencia de cuantizaciones estándar GGUF indican un modelo denso de gran tamaño, pero no se confirma si emplea attention lineal, decodificación especulativa u otras innovaciones.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como RLHF o DPO. La model card del repositorio de cuantización únicamente documenta los parámetros internos del proceso de conversión (quantize_version 2, output_tensor_quantised 1, convert_type hf) y la URL del modelo base del que derivan los ficheros.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Capacidad de programación inferida por el sufijo "Coder" del nombre del modelo base, sin confirmación explícita en los metadatos.
- Compatibilidad con endpoints, según la etiqueta "endpoints_compatible".
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Ejecución local en estaciones de trabajo: con las cuantizaciones Q4_K_M o Q4_K_S el modelo puede cargarse en GPUs de 24 GB como la RTX 4090, permitiendo inferencia privada sin conexión a servicios externos.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" sugiere uso en chats multi-turno, aunque la ventana de contexto no está documentada.
- Generación de código asistida en entornos sin acceso a la nube: el sufijo "Coder" apunta a tareas de programación, siempre que se valide empíricamente.
- Despliegue en servidores con memoria limitada: las variantes Q2_K y Q3_K_S reducen el tamaño para GPUs de 12-16 GB, a costa de degradar la calidad de salida.
- Integración en pipelines con motores compatibles GGUF: mediante llama.cpp o Ollama se puede exponer el modelo como servicio HTTP y conectarlo a herramientas de desarrollo.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un abanico amplio de cuantizaciones (12 niveles distintos) útil para estudiar la relación entre precisión y calidad percibida en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18-20 GB para Q8_0, 14-16 GB para Q6_K, 11-13 GB para Q5_K_M y Q5_K_S, 9-11 GB para Q4_K_M y Q4_K_S, 7-9 GB para Q3_K_M y Q3_K_L, 5-7 GB para Q3_K_S y Q2_K.
- GPUs recomendadas: A100 o H100 para máximo rendimiento y cuantizaciones altas; RTX 4090 (24 GB) soporta cómodamente Q4_K_M o Q5_K_M; RTX 3090 (24 GB) con comportamiento similar.
- GPUs de consumo: las cuantizaciones Q3_K_S y Q2_K pueden caber en GPUs de 12 GB (RTX 3060 12GB, RTX 4070) con margen justo para el contexto.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los servidores tipo vLLM o TGI no tienen soporte nativo completo para GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Fable-Coder-GGUF | 27,85B | no disponible | no disponible | Hugging Face, 0 descargas |
| Rumiii/Muse-Glimmer-1.5-30B-Fable-Coder (base) | 27,85B | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables fiables en los datos proporcionados.

## Limitaciones y advertencias

- Licencia no disponible: no es posible confirmar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo base Rumiii/Muse-Glimmer-1.5-30B-Fable-Coder antes de cualquier uso en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe comunidad que haya validado su funcionamiento.
- No hay resultados de benchmarks publicados, ni datos sobre idiomas, sesgos o comportamiento en contextos largos.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad de salida; no son adecuadas para tareas que exijan precisión (código, matemáticas).
- Riesgo de alucinación estándar en modelos generativos, agravado por la baja cuantización en los formatos más comprimidos.
- Ausencia de información sobre la ventana de contexto: imposible dimensionar el número de tokens que el modelo puede manejar simultáneamente.
- La ficha del repositorio cita a Rumiii/Muse-Glimmer-1.5-30B-Fable-Coder como origen; cualquier reclamación de licencia o seguridad deberá verificarse en ese modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Fable-Coder-GGUF
- Modelo base: https://huggingface.co/Rumiii/Muse-Glimmer-1.5-30B-Fable-Coder
