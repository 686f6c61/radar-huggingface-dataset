# Kiyo1130/Qwen3.8-27B-QSA-Heretic-GGUF

## Resumen

Qwen3.8-27B-QSA-Heretic-GGUF es una reedición cuantizada en formato GGUF del modelo Kiyo1130/Qwen3.8-27B-QSA-Heretic-BF16, que a su vez deriva de higa2515/Qwen3.8-27B-QSA-BF16. El autor, Kiyo1130, publica dos generaciones de cuantizaciones: una v1 obtenida recuantizando una exportación NF4 de bitsandbytes y una v2 generada directamente desde el checkpoint BF16 Trial #100. El modelo base cuenta con 26.948.433.408 parámetros (aproximadamente 27B) y emplea un mecanismo de atención dispersa denominado QSA (sparse attention), que requiere un fork específico de llama.cpp para funcionar en modo disperso.

La modificación "Heretic" aplicada sobre el modelo base altera el comportamiento de rechazo: el modelo puede responder de forma distinta al original ante el mismo prompt. Esto lo orienta a escenarios donde el filtrado conservador del modelo de partida resulta limitante, pero introduce riesgos de seguridad y alineación que deben evaluarse antes de cualquier despliegue en producción.

La relevancia actual del modelo reside en su empaquetado práctico: ofrece seis formatos de cuantización (desde Q3_K_M de 13,71 GB hasta Q8_0 de 29,26 GB, incluyendo NVFP4) que permiten ejecutarlo en GPUs de consumo, con verificaciones de compatibilidad realizadas en una RTX 5090. La licencia Apache-2.0 facilita su uso comercial, aunque las pruebas publicadas son de funcionamiento y no de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención dispersa QSA (sparse attention); detalles completos no disponibles |
| Parámetros totales | 26.948.433.408 (aprox. 27B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (probado con entradas de ~2.450 tokens) |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M, IQ4_XS, NVFP4, Q3_K_M (v2); Q4_K_M e IQ4_XS (v1) |
| Idiomas soportados | ja, en, zh (según etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 150,3 GB en total) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 27B parámetros con un mecanismo de atención dispersa denominado QSA, cuyos detalles de implementación (ratio de dispersión, patrón de selección de tokens, coste computacional) no se documentan en la información disponible. La model card menciona explícitamente que los tensores del indexador QSA permanecen sin modificar entre versiones, lo que confirma que dicho indexador forma parte de la arquitectura y es sensible a la cuantización.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO en el modelo original. La modificación Heretic se aplica mediante la herramienta de código abierto Heretic (p-e-w/heretic), orientada a reducir el comportamiento de rechazo del modelo; el autor advierte que esto provoca respuestas distintas al modelo base ante los mismos prompts. La cuantización v1 parte de una exportación NF4 de bitsandbytes que se decodifica y recuantiza; la v2 se genera directamente desde el checkpoint BF16 Trial #100, lo que evita la doble pérdida de precisión.

## Capacidades

- Generación de texto conversacional en japonés, inglés y chino.
- Atención dispersa QSA para entradas largas, con recuperación verificada en pruebas de aproximadamente 2.450 tokens de entrada.
- Comportamiento de rechazo reducido respecto al modelo base, por la modificación Heretic.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de MTP (multi-token prediction) presente en el modelo, aunque desactivado en las pruebas realizadas.
- Capacidades multimodales no verificadas (el autor indica que no se probaron).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: las cuantizaciones Q3_K_M (13,71 GB) e IQ4_XS (15,63 GB) permiten ejecutar un modelo de ~27B en tarjetas con 16-24 GB de VRAM, usando el fork de llama.cpp con soporte QSA.
- Procesamiento de documentos largos en japonés, inglés o chino: la atención dispersa QSA está diseñada para entradas extensas, lo que encaja en tareas de resumen y extracción sobre textos de varios miles de tokens.
- Investigación sobre alineación y rechazo: la variante Heretic permite estudiar cómo cambia el comportamiento del modelo al modificar sus patrones de negativa, comparándolo con el BF16 original.
- Despliegue en entornos con licencia permisiva: Apache-2.0 habilita su integración en productos comerciales sin obligaciones de copyleft, previa evaluación de riesgos.
- Experimentación con cuantización NVFP4: el formato NVFP4 (19,90 GB) permite evaluar precisión de 4 bits en hardware Blackwell con el build CUDA específico para QSA.
- Prototipado de asistentes conversacionales multilingües: el trío ja/en/zh cubre mercados de Asia Oriental donde otros modelos abiertos tienen menor cobertura.
- Reproducibilidad de pipelines de cuantización: los checksums SHA-256 publicados permiten verificar la integridad de los pesos en entornos de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas pruebas documentadas son verificaciones de compatibilidad en una RTX 5090: generación de texto corto y recuperación con atención QSA dispersa sobre entradas de aproximadamente 2.450 tokens, para los formatos Q6_K, Q4_K_M, IQ4_XS, NVFP4 y Q3_K_M (v2) y para Q4_K_M e IQ4_XS (v1). El autor indica expresamente que no son evaluaciones de calidad ni de seguridad.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamaño del archivo más overhead de contexto. Q3_K_M: ~14 GB; IQ4_XS: ~16 GB; Q4_K_M: ~17 GB; NVFP4: ~20 GB; Q6_K: ~23 GB; Q8_0: ~29 GB.
- GPU validadas: RTX 5090 (32 GB) para todos los formatos probados.
- GPU de consumo: Q3_K_M e IQ4_XS caben en tarjetas de 16 GB; Q4_K_M en 24 GB (RTX 3090/4090); Q6_K y Q8_0 requieren 24-32 GB o descarga parcial a RAM.
- GPU de datacenter: A100 (40/80 GB) y H100 (80 GB) pueden alojar cualquier formato con contexto amplio.
- Despliegue: fork de llama.cpp con soporte QSA (kuraneko1/Qwen3.8-27B-QSA-llama.cpp); para NVFP4 se requiere el build CUDA compatible con QSA. La compatibilidad con llama.cpp estándar no fue probada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-QSA-Heretic-GGUF | ~27B | no disponible | Apache-2.0 | GGUF | Atención dispersa QSA; rechazo reducido; requiere fork de llama.cpp |
| Qwen3.8-27B-QSA-BF16 (higa2515) | ~27B | no disponible | Apache-2.0 | safetensors | Modelo base sin modificación Heretic |
| Qwen3.8-27B-QSA-Heretic-BF16 (Kiyo1130) | ~27B | no disponible | Apache-2.0 | safetensors | Checkpoint BF16 Trial #100 del que deriva la v2 GGUF |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras familias de modelos.

## Limitaciones y advertencias

- La modificación Heretic altera el comportamiento de rechazo; el modelo puede generar contenido que el modelo base rechazaría, con implicaciones legales y de seguridad.
- No se han publicado evaluaciones de calidad, seguridad o sesgo; las pruebas realizadas son únicamente de funcionamiento.
- Requiere un fork específico de llama.cpp para atención QSA dispersa; el llama.cpp estándar no está verificado.
- El soporte multimodal y MTP no se probaron y su funcionamiento no está garantizado.
- La longitud de contexto real no está documentada; las pruebas se limitaron a ~2.450 tokens.
- La cuantización v1 parte de una exportación NF4 recuantizada, con posible degradación adicional frente a la v2 generada desde BF16.
- Riesgo de alucinación inherente a modelos de ~27B; no hay datos específicos publicados.
- Cobertura lingüística limitada a ja/en/zh según las etiquetas; el rendimiento en castellano no está evaluado.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo modificado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiyo1130/Qwen3.8-27B-QSA-Heretic-GGUF
- Checkpoint BF16 base: https://huggingface.co/Kiyo1130/Qwen3.8-27B-QSA-Heretic-BF16
- Modelo original de higa2515: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- Heretic (herramienta de modificación): https://github.com/p-e-w/heretic
- Fork de llama.cpp con soporte QSA: https://github.com/kuraneko1/Qwen3.8-27B-QSA-llama.cpp
