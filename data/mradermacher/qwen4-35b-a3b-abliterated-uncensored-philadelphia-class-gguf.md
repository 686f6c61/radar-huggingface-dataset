# mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-GGUF

## Resumen

Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS. El modelo original es una variante "abliterated" y "uncensored" de Qwen4, una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador. El proceso de abliteración busca reducir los rechazos (refusals) del modelo ajustando los pesos para eliminar direcciones de activación asociadas a comportamientos de negativa.

El repositorio proporciona únicamente pesos cuantizados en formato GGUF para su uso con llama.cpp y herramientas compatibles, junto con ficheros mmproj (proyección multimodal) en Q8_0 y f16, lo que indica que el modelo base tiene capacidades multimodales (visión). El modelo está etiquetado como multilingüe solo en inglés ("en") y se publica bajo licencia Apache 2.0. Su relevancia radica en ofrecer una alternativa local y sin filtros de rechazo para desarrolladores que necesitan ejecutar un MoE multimodal de gran tamaño en hardware de consumo mediante cuantización agresiva (desde Q2_K de 25,7 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (según tags: qwen4_moe, multimodal) |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); 35B según nombre del modelo |
| Parámetros activos | 3B (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en formato transformers/bf16 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts de tipo Qwen4, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura del identificador. Los tags confirman que se trata de un modelo multimodal con capacidad de procesamiento de texto e imagen (los ficheros mmproj son la proyección visual necesaria para llama.cpp). La variante "ABLITERATED-UNCENSORED" indica que se ha aplicado una técnica de abliteración sobre los pesos del modelo original para reducir la probabilidad de respuestas de rechazo, aunque no se documenta la metodología exacta ni el volumen de datos de entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF/DPO) ni innovaciones técnicas específicas más allá de la propia arquitectura MoE y la modificación por abliteración. El proceso de cuantización realizado por mradermacher es estático (static quants), sin imatrix, y se ofrece una versión alternativa con cuantizaciones ponderadas/imatrix en el repositorio i1-GGUF.

## Capacidades

- Generación de texto conversacional (tag: conversational).
- Razonamiento y generación de código (capacidades inferidas del modelo base Qwen4; no detalladas en la model card).
- Procesamiento multimodal: los ficheros mmproj indican soporte de entrada de imágenes (visión).
- Reducción de rechazos (refusal-reduction) mediante abliteración: el modelo tiende a responder a solicitudes que el modelo original rechazaría.
- Compatibilidad con llama.cpp y endpoints compatibles (tag: endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitado a inglés según el campo language.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de sistemas sin mecanismos de rechazo, comparando respuestas frente a la versión original para analizar cómo la abliteración afecta a la utilidad y a la seguridad.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles donde los modelos alineados suelen negarse, ejecutándose localmente en GGUF con llama.cpp.
- Análisis de imágenes en local: gracias a los ficheros mmproj (Q8_0 o f16), el modelo puede describir o interpretar imágenes en entornos sin conexión, usando la cuantización Q4_K_M (36,7 GB) o inferior según la VRAM disponible.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantización (de Q2_K a Q8_0) para medir el impacto de la compresión en la calidad de un MoE multimodal, útil para calibrar políticas de despliegue.
- Prototipado de asistentes conversacionales en inglés: con 3B parámetros activos, la inferencia es más rápida que un modelo denso de 35B, lo que permite servir conversaciones multi-turno en una GPU de consumo con cuantización Q4_K_S (35,3 GB).
- Red-teaming y pruebas de robustez: los equipos de seguridad pueden usar la variante uncensored como adversario para generar prompts y respuestas que pongan a prueba los filtros de sus propios sistemas.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse con llama.cpp en hardware propio, no requiere enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q3_K_M ~29,6 GB; Q3_K_L ~31,0 GB; IQ4_XS ~31,8 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_S ~40,8 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Añadir 0,7-1,0 GB si se usa la proyección multimodal (mmproj).
- GPU recomendadas: para Q4_K_M (36,7 GB) se requiere una GPU con al menos 40-48 GB de VRAM (A100 40GB/80GB, H100, RTX A6000 48GB). Para Q2_K (25,7 GB) podría caber en una RTX 4090 24GB solo con offload parcial a CPU.
- GPU de consumo: no cabe completo en RTX 4090 (24 GB) ni en GPUs inferiores; es posible con offload parcial a RAM del sistema (llama.cpp) a costa de latencia.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj permiten visión en llama.cpp.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B parámetros activos, el throughput por token debería ser sustancialmente mayor que el de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-GGUF | 56,4B totales (35B/A3B según nombre) | no disponible | Apache 2.0 | GGUF | Variante abliterated/uncensored, multimodal |
| Qwen4-35B-A3B (modelo base original) | 35B/A3B | no disponible | no disponible | transformers/bf16 | Modelo sin modificar; no disponible en la información |
| mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-i1-GGUF | 56,4B totales | no disponible | Apache 2.0 | GGUF (imatrix) | Misma base con cuantizaciones ponderadas/imatrix |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La abliteración reduce los rechazos, lo que implica un mayor riesgo de generar contenido dañino, ilegal o sesgado; no debe desplegarse en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; los modelos abliterated pueden degradar la calidad en tareas que dependen de la alineación original.
- Idiomas: solo inglés según los metadatos; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no disponible; no se puede planificar el uso en tareas de contexto largo sin verificar el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la cadena de derivación deben cumplir también con sus términos; verificar la licencia del modelo original de Qwen4.
- Los cuantizados Q2_K y Q3_K tienen pérdida de calidad significativa; para producción se recomienda Q4_K_M o superior, lo que eleva los requisitos de VRAM por encima de 36 GB.
- El repositorio ocupa 413 GB en total; la descarga selectiva de un único fichero GGUF es imprescindible.
- No hay información sobre tool calling, agentes ni modo de razonamiento; no asumir estas capacidades sin pruebas.
- Los ficheros mmproj son necesarios para visión; sin ellos, el modelo funciona solo con texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-GGUF
- Modelo base: https://huggingface.co/PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
