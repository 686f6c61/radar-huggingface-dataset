# mradermacher/spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF

## Resumen

`mradermacher/spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF` es una colección de cuantizaciones GGUF (generadas con imatrix y el método i1 de mradermacher) del modelo base `aimeri/spoomplesmaxx-stagemaker-35B-A3B`, un modelo de tipo Mixture of Experts (MoE) con 35 mil millones de parámetros en total y aproximadamente 3 mil millones activos por token, derivado de la familia Qwen4 (etiqueta `qwen4` en la model card). El modelo base está orientado a roleplay, escritura creativa y conversación, con formato de prompt ChatML y licencia Apache 2.0.

El repositorio cuantizado publica 26 variantes GGUF, desde IQ1_S (20,1 GB) hasta Q5_K_M (41,6 GB), además del fichero imatrix (0,5 GB) para quien quiera generar sus propias cuantizaciones. La model card indica que se trata de un modelo con capacidad de visión, con ficheros mmproj alojados en el repositorio estático del mismo autor. El repositorio acumula 4.781 descargas y 0 likes, con fecha de creación en diciembre de 2026.

La relevancia práctica de esta ficha es que permite ejecutar un MoE de 35B en hardware de consumo: al activar solo ~3B parámetros por token, la inferencia es sustancialmente más rápida que la de un modelo denso de tamaño equivalente, y las cuantizaciones de 4 bits (Q4_K_M, 36,7 GB) caben en configuraciones de 48 GB de VRAM o en sistemas con RAM suficiente para descarga parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivado de Qwen4; etiqueta `moe` en la model card |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B según el nombre del modelo |
| Parametros activos | ~3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M (más imatrix) |
| Idiomas soportados | inglés (`en` en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, etiquetado como `qwen4` y `moe` en la model card. El nombre indica 35B parámetros totales con ~3B activos por token (A3B). Los metadatos del Hub reportan 56.376.690.560 parámetros en los pesos completos, cifra que no coincide con los 35B del nombre; no hay información disponible que explique la discrepancia. La model card menciona compatibilidad con `transformers` y el pipeline de cuantización de mradermacher (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`).

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o SFT. Las etiquetas indican especialización en roleplay, escritura creativa y conversación con formato ChatML. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). Las cuantizaciones i1 emplean el fichero imatrix publicado en el mismo repositorio, lo que permite reproducir o generar cuantizaciones propias con pesos ponderados.

## Capacidades

- Generación de texto conversacional y de escritura creativa, con especialización declarada en roleplay.
- Formato de prompt ChatML (etiqueta `chatml`).
- Capacidad de visión: la model card indica "This is a vision model", con ficheros mmproj en el repositorio estático (`mradermacher/spoomplesmaxx-stagemaker-35B-A3B-GGUF`).
- Arquitectura MoE que reduce el coste de inferencia al activar ~3B parámetros por token.
- Soporte de cuantización GGUF para ejecución en llama.cpp y derivados.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido ni capacidades de audio.
- Idiomas: inglés; no hay información sobre otros idiomas.

## Casos de uso

- Roleplay y ficción interactiva: el modelo está etiquetado explícitamente para `roleplay` y `creative-writing`, con prompt ChatML, por lo que encaja en aplicaciones de personajes conversacionales con turnos largos.
- Escritura creativa asistida: generación de relatos, diálogos y borradores narrativos en inglés, aprovechando la especialización declarada del modelo base.
- Chat conversacional en local: las cuantizaciones Q4_K_M (36,7 GB) o Q4_K_S (35,3 GB) permiten desplegar un MoE de 35B en estaciones de trabajo con 48 GB de VRAM o en configuraciones con descarga parcial a RAM.
- Prototipado de asistentes con entrada de imagen: al ser un modelo de visión con mmproj, puede usarse para descripción de imágenes y conversación multimodal en inglés.
- Evaluación de cuantizaciones: el repositorio incluye 26 variantes y el fichero imatrix, útil para comparar calidad frente a tamaño en un mismo modelo base.
- Despliegue en entornos con recursos limitados: las variantes IQ2/IQ3 (22-31 GB) permiten ejecutar el modelo en GPUs de 24 GB con descarga parcial, a costa de calidad.
- Fine-tuning o investigación sobre el modelo base: el repositorio base (`aimeri/spoomplesmaxx-stagemaker-35B-A3B`) en formato transformers sirve como punto de partida para adaptaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño del fichero GGUF): IQ1_S 20,1 GB; IQ2_M 24,4 GB; IQ3_M 28,2 GB; IQ4_XS 31,6 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_M 41,6 GB. Añadir ~1-2 GB para contexto y overhead.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para las cuantizaciones mayores sin descarga; RTX 4090 (24 GB) solo con cuantizaciones IQ2/IQ3 y descarga parcial a RAM; RTX A6000 / RTX 6000 Ada (48 GB) para Q4_K_M completa.
- Cabe en GPU de consumo: sí, con cuantizaciones IQ2/IQ3 en RTX 4090 (24 GB) usando descarga parcial; Q4_K_M requiere 48 GB o descarga parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en transformers para vLLM/TGI (no verificado para este modelo).
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, se espera throughput superior a un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spoomplesmaxx-stagemaker-35B-A3B (i1-GGUF) | 35B totales / ~3B activos (MoE) | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en HF (26 cuantizaciones) |
| Qwen4-35B-A3B (modelo de referencia de la familia) | 35B totales / ~3B activos (MoE) | no disponible | no disponible en esta ficha | Apache 2.0 (según license_link) | no disponible |
| Modelos densos de ~30-35B (p. ej. familia Qwen de 32B) | ~32B densos | no disponible | no disponible en esta ficha | variable | no disponible |

La comparativa se limita a la familia Qwen4 porque la model card enlaza la licencia de `Qwen/Qwen4-35B-A3B`; no hay datos de benchmarks ni de contexto para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias

- No hay benchmarks publicados: no es posible verificar calidad frente a otros modelos.
- Discrepancia de parámetros: los metadatos del Hub reportan 56,4B parámetros mientras el nombre indica 35B; conviene verificar antes de planificar hardware.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones largas.
- Riesgo de alucinación: no evaluado; en roleplay y escritura creativa el modelo puede generar contenido ficticio plausible.
- Sesgos: no documentados; los modelos de roleplay pueden reproducir estereotipos presentes en los datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la model card enlaza la licencia del modelo base Qwen4; verificar términos del modelo base antes de producción.
- Cuantizaciones IQ1/IQ2 marcadas por el propio autor como "for the desperate" o "very low quality": no recomendadas para producción.
- El repositorio ocupa 687,6 GB; descargar solo la variante necesaria.
- Los ficheros mmproj (visión) están en el repositorio estático, no en este.
- Fecha de creación en diciembre de 2026 y 0 likes: modelo reciente y sin validación comunitaria.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF
- Repositorio GGUF estático (incluye mmproj): https://huggingface.co/mradermacher/spoomplesmaxx-stagemaker-35B-A3B-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B
- Página de descargas del autor: https://hf.tst.eu/model#spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF
- Licencia del modelo base (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
