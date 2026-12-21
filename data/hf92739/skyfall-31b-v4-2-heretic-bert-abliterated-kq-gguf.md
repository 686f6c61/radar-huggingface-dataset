# hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF

## Resumen

Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF es una colección de cuantizaciones GGUF generadas mediante asignación per-tensor bajo restricción de presupuesto de bytes, aplicadas sobre el modelo base hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated. El autor del repositorio es hf92739, y las cuantizaciones se han producido con la herramienta knapquant, que sigue el enfoque de ISTA-DASLab para releases GGUF con búsqueda presupuestada y ensamblado posterior.

El modelo base es de arquitectura Mistral con 31.352.980.480 parámetros (aproximadamente 31B), etiquetado como "heretic" y "abliterated", lo que indica que ha sido sometido a un proceso de eliminación de rechazos (abliteration) sobre un modelo derivado de la familia Mistral. La cuantización publicada principal es KQ-IQ3_S con un tamaño de 13,5 GB, pensada para caber en GPUs de 16 GB de VRAM.

Su relevancia radica en el método de cuantización: en lugar de aplicar un tipo uniforme, knapquant selecciona un tipo GGUF por tensor (entre IQ2_XXS y Q8_0) para ajustarse exactamente a un presupuesto de bytes minimizando el daño predicho mediante KL-divergence frente al modelo de precisión completa. El repositorio incluye el fichero imatrix y un directorio `reproduce` para replicar el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral, según tags) |
| Parametros totales | 31.352.980.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF per-tensor (rango IQ2_XXS a Q8_0); release principal KQ-IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base pertenece a la familia Mistral (tag `mistral`) y tiene 31,35B parámetros. No se proporcionan detalles sobre el número de capas, dimensiones de atención, tipo de atención (GQA/MQA), ni sobre la longitud de contexto nativa. El calificativo "Heretic-BERT-Abliterated" sugiere un proceso de abliteration (eliminación de direcciones de rechazo en los pesos) aplicado sobre un modelo derivado, pero no se documenta la metodología exacta ni los datos de entrenamiento originales del modelo base.

Respecto al proceso de cuantización, la model card describe cinco pasos: (1) cuantizar cada tensor en todos los tipos disponibles (IQ2_XXS a Q8_0) con una importance matrix y llama-quantize, guardando tipos y estadísticas de error; (2) puntuar el modelo de precisión completa contra un conjunto de evaluación y guardar los logits; (3) medir las tasas KL de cada tensor cuantizado frente al modelo original; (4) generar mapas de asignación para varios presupuestos de bytes con un solver de mochila (mkcp); (5) ensamblar los tensores en un GGUF según el mapa calibrado por coste. Se indica explícitamente que no se realiza RCO ni GSQ. Los datasets citados para calibración son OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data, SaladTechnologies/fiction-1b y Salesforce/wikitext.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- El modelo base es de tipo Mistral, por lo que se espera soporte de generación de texto, razonamiento y código, aunque no se documentan capacidades específicas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no listados).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Despliegue en GPU de consumo de 16 GB: la release KQ-IQ3_S (13,5 GB) está dimensionada para caber en 16 GB de VRAM, permitiendo ejecutar un modelo de 31B en hardware consumer con llama.cpp.
- Inferencia local con llama.cpp: al ser un GGUF estándar, se integra directamente en llama.cpp y en herramientas compatibles (Ollama, LM Studio, koboldcpp) sin necesidad de conversión adicional.
- Experimentación con cuantización presupuestada: el repositorio incluye el imatrix y el directorio `reproduce`, lo que permite reproducir el proceso y generar nuevas asignaciones para otros presupuestos de bytes.
- Evaluación de técnicas de abliteration: al ser un modelo "abliterated", es útil para investigar el efecto de la eliminación de rechazos en el comportamiento del modelo y en la calidad tras cuantización agresiva.
- Generación de texto creativo y conversacional: el tag `conversational` y el dataset SaladTechnologies/fiction-1b en la calibración sugieren uso en narrativa y diálogo, aunque no hay benchmarks que lo confirmen.
- Servidores de inferencia compatibles con endpoints: el tag `endpoints_compatible` indica que puede servirse a través de infraestructura de endpoints estándar (por ejemplo, vLLM con soporte GGUF o llama.cpp server).
- Comparación de métodos de cuantización: útil como referencia para comparar knapquant frente a cuantizaciones uniformes (Q4_K_M, Q5_K_M) en términos de tamaño y degradación KL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para la release KQ-IQ3_S: aproximadamente 13,5 GB de pesos, por lo que se recomienda al menos 16 GB de VRAM para inferencia con contexto moderado.
- GPU recomendadas: RTX 4080 / RTX 4090 (16-24 GB), A100 40GB, H100, o GPUs con 16 GB o más.
- Cabe en GPU consumer: sí, en RTX 4080, RTX 4090, RTX 3090, y en GPUs de 16 GB como RTX 4060 Ti 16GB o RX 7900 XT con margen ajustado.
- Opciones de despliegue: llama.cpp (nativo para GGUF), Ollama, LM Studio, koboldcpp, y servidores compatibles con endpoints; vLLM y TGI requieren soporte GGUF (no garantizado en todas las versiones).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF (KQ-IQ3_S) | 31,35B | no disponible | apache-2.0 | GGUF | Cuantización per-tensor presupuestada, 13,5 GB |
| Skyfall-31B-v4.2-Heretic-BERT-Abliterated (base) | 31,35B | no disponible | apache-2.0 | no disponible | Modelo base sin cuantizar |
| Otros GGUF de modelos Mistral ~30B (p. ej. Mistral Small / derivados) | ~30B | variable | variable | GGUF | Cuantizaciones uniformes típicas (Q4_K_M, Q5_K_M); no se dispone de datos concretos en la información proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el proceso de abliteration puede alterar el comportamiento de rechazo y los sesgos del modelo base, pero no se documenta su efecto.
- Riesgo de alucinación: no cuantificado; la cuantización agresiva (IQ3_S) puede incrementar la degradación respecto al modelo de precisión completa, aunque el método knapquant busca minimizar el daño KL.
- Limitaciones de contexto o idioma: no disponible; no se especifica longitud de contexto ni idiomas soportados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden arrastrar condiciones adicionales no documentadas; se recomienda revisar la licencia del modelo base.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; no hay benchmarks publicados; la release principal es una única cuantización (KQ-IQ3_S) y el resto de presupuestos no están listados en la información proporcionada.
- El modelo está etiquetado como "heretic" y "abliterated", lo que implica que se han eliminado mecanismos de rechazo; esto puede ser inapropiado para aplicaciones que requieran salvaguardas de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF
- Modelo base: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated
- Herramienta knapquant: https://github.com/MissingPackage/knapquant
- Fichero imatrix: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/imatrix.gguf
- Release KQ-IQ3_S: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/skyfall4.2-31b-heretic-kq-iq3_s.gguf
- Dataset de calibración: https://huggingface.co/datasets/OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data
- Dataset de calibración: https://huggingface.co/datasets/SaladTechnologies/fiction-1b
- Dataset de calibración: https://huggingface.co/datasets/Salesforce/wikitext
