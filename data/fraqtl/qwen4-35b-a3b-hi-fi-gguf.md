# fraQtl/Qwen4-35B-A3B-Hi-Fi-GGUF

## Resumen

Qwen4-35B-A3B-Hi-Fi-GGUF es una cuantización GGUF en 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario fraQtl. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 35B de parámetros totales y 3B activos por token, orientado a tareas de imagen-texto-a-texto (pipeline `image-text-to-text`). Esta versión GGUF está pensada para su uso en llama.cpp, con soporte de visión mediante un proyector multimodal (`mmproj-F16.gguf`).

La cuantización emplea el formato Q4_K_XL con un esquema de redondeo propio del autor ("fraQtl rounding") aplicado a los tensores de gate y up de los expertos. El repositorio incluye dos shards del modelo principal y el proyector de visión, con un tamaño total de 37,1 GB. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia radica en ofrecer una versión cuantizada de un modelo MoE multimodal de 35B que puede ejecutarse en hardware de consumo o servidores modestos mediante llama.cpp, manteniendo una divergencia KL medida frente al bf16 original de 0,0353 en texto general y 0,0396 en texto de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal imagen-texto |
| Parametros totales | 56.376.690.560 (metadatos Hub); 35B segun nombre del modelo base |
| Parametros activos | 3B (segun nombre del modelo base A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (4 bits), proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards) + mmproj F16 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de tamaño equivalente. El pipeline declarado es `image-text-to-text`, lo que indica capacidad multimodal con entrada de imagen y texto. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio cuantizado no los detalla.

La cuantización GGUF Q4_K_XL aplica un redondeo específico del autor sobre los tensores de gate y up de los expertos del MoE. El autor reporta métricas de fidelidad frente al bf16 de llama.cpp: una divergencia KL de 0,0353 en 144 ventanas de texto general y de 0,0396 en 144 ventanas de texto de tarea. Estas métricas miden la cercanía a las predicciones de siguiente token del modelo original, no la calidad de las respuestas. El proyector de visión (`mmproj-F16.gguf`) se incluye en precisión F16 y se ha verificado que carga correctamente en llama.cpp, aunque la calidad de imagen no está medida.

## Capacidades

- Generación de texto conversacional en formato chat.
- Procesamiento de imagen y texto combinados (image-text-to-text) mediante el proyector multimodal incluido.
- Razonamiento y generación de código (capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la model card).
- Soporte de cuantización para ejecución en llama.cpp con soporte experimental de Qwen4 (build b13023 o superior).
- Capacidad multimodal verificada a nivel de carga (load check) con el proyector F16.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo thinking ni multilingüismo específico.

## Casos de uso

- Inferencia local multimodal en estaciones de trabajo: el modelo puede ejecutarse en llama.cpp con `llama-mtmd-cli` para describir imágenes o responder preguntas sobre ellas, siendo adecuado para entornos donde no se quiere depender de APIs en la nube.
- Asistentes conversacionales con entrada de imagen: gracias al pipeline image-text-to-text y al proyector F16, puede integrarse en aplicaciones de chat que reciben capturas o fotografías del usuario.
- Prototipado de aplicaciones de visión por computador asistida por lenguaje: útil para generar descripciones, etiquetas o respuestas contextuales sobre imágenes en fases de desarrollo.
- Evaluación de cuantizaciones en pipelines de investigación: las métricas KL reportadas permiten comparar la fidelidad de esta cuantización frente a otras variantes GGUF del mismo modelo base.
- Despliegue en servidores con VRAM limitada: al ser una cuantización de 4 bits de un MoE con 3B activos, reduce los requisitos de memoria frente al modelo bf16 original, permitiendo servir el modelo en GPUs de gama media.
- Integración en flujos de trabajo con llama.cpp: compatible con `llama-cli` y `llama-mtmd-cli`, lo que facilita su incorporación en scripts y herramientas existentes basadas en llama.cpp.
- Experimentación con modelos MoE multimodales en investigación: permite estudiar el comportamiento de un MoE de 35B/3B activos en tareas de imagen-texto sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de fidelidad de la cuantización:

| Medida | Valor |
|---|---|
| Carga y ejecución en llama.cpp (b13023, soporte experimental Qwen4) | sí (load check) |
| Verificación de carga de imagen con mmproj incluido | superada (load check, no calidad de imagen) |
| KL de siguiente token frente a bf16 de llama.cpp, 144 ventanas de texto general | 0,0353 |
| KL de siguiente token frente a bf16 de llama.cpp, 144 ventanas de texto de tarea | 0,0396 |
| Pruebas de respuesta | pendientes |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 37,1 GB en disco (dos shards Q4_K_XL de ~24,7 GB y ~11,5 GB más el proyector F16 de ~0,9 GB). Con cuantización de 4 bits, la VRAM necesaria para cargar los pesos ronda los 36-37 GB, aunque el uso real depende de la longitud de contexto y del offload de capas a CPU.
- GPU recomendadas: GPUs con 48 GB o más de VRAM (A6000, A100 40/80 GB, H100) para carga completa en GPU. En GPUs de 24 GB (RTX 4090) sería necesario offload parcial de capas a CPU o reducir el contexto.
- Cabe en GPU de consumo: parcialmente; en RTX 4090 (24 GB) o RTX 3090 (24 GB) requeriría offload de capas a RAM del sistema.
- Opciones de despliegue: llama.cpp (build b13023 o superior con soporte experimental de Qwen4), mediante `llama-cli` para texto y `llama-mtmd-cli` para multimodal con `--mmproj mmproj-F16.gguf`. No se documentan otras opciones como vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otras cuantizaciones ni con modelos de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hi-Fi-GGUF (Q4_K_XL) | 35B (3B activos) | no disponible | Apache-2.0 | GGUF | Cuantización 4 bits con redondeo propio |
| Modelo base Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Apache-2.0 | no disponible | Referencia bf16 original |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | Apache-2.0 | GGUF | No documentadas en la información disponible |

## Limitaciones y advertencias

- La calidad de imagen no está medida: el autor solo verifica que el proyector carga correctamente, no que las respuestas visuales sean correctas.
- Las pruebas de respuesta ("answer tests") están pendientes, por lo que no hay evidencia publicada de calidad de generación en esta cuantización.
- Las métricas KL miden fidelidad frente al bf16, no calidad de las respuestas; una KL baja no garantiza respuestas correctas.
- El soporte de Qwen4 en llama.cpp es experimental y reciente; se recomienda usar una build actual (b13023 o superior) y puede haber inestabilidad.
- La cuantización Q4_K_XL con redondeo propio del autor no es un formato estándar; su comportamiento puede diferir de otras cuantizaciones Q4_K_M o Q4_K_S.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero incluye componentes de terceros (cuantización base y proyector de visión) también bajo Apache-2.0; consultar el archivo `NOTICE`.
- Los dos shards deben mantenerse en la misma carpeta para que llama.cpp los cargue correctamente.
- El tamaño total de 37,1 GB limita el despliegue en GPUs de consumo sin offload a CPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/Qwen4-35B-A3B-Hi-Fi-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
