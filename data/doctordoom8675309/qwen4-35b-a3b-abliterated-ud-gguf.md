# DoctorDoom8675309/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización GGUF en formato Unsloth Dynamic (UD) de una variante "abliterated" del modelo Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (denominación A3B). El modelo base es `unsloth/Qwen4-35B-A3B-GGUF`, del que esta publicación es un derivado cuantizado, y su autor en Hugging Face es DoctorDoom8675309, con referencias cruzadas a publicaciones de SC117 del mismo linaje.

La relevancia de esta ficha reside en que combina tres técnicas: cuantización dinámica GGUF para llama.cpp, "abliteration" (una modificación de pesos orientada a eliminar las capas de rechazo del alineamiento) y soporte declarado de pipeline `image-text-to-text`, lo que indica capacidades multimodales de imagen a texto. Su ventana declarada como "long-context" en las etiquetas y su licencia Apache-2.0 lo sitúan como una alternativa de despliegue local para tareas de razonamiento, red-teaming y evaluación de robustez. El repositorio ocupa 272,4 GB, lo que sugiere la inclusión de múltiples niveles de cuantización en una misma publicación (etiqueta "ALL 9 TIERS"), por lo que el tamaño del repositorio no debe interpretarse como el tamaño de un solo archivo de pesos.

La información de benchmarks y especificaciones detalladas es escasa en la información disponible; esta ficha explicita esos huecos en lugar de inferirlos a partir del nombre del modelo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según etiquetas `moe` y `mixture-of-experts` |
| Parametros totales | 35B (según la denominación del modelo; recuento no verificado por el autor) |
| Parametros activos | ~3B (denominación A3B; recuento no verificado por el autor) |
| Longitud de contexto | No disponible en la información proporcionada (etiqueta `long-context` sin cifra) |
| Tipos de cuantizacion | GGUF; Unsloth Dynamic (UD) con "9 tiers" según la model card; niveles concretos no detallados |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, orientado a llama.cpp) |

Datos adicionales declarados: `base_model: unsloth/Qwen4-35B-A3B-GGUF`, relación `quantized`, pipeline `image-text-to-text`, tamaño del repositorio 272,4 GB, 0 descargas y 0 likes en el momento de la captura.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts: una red de expertos con 35.000 millones de parámetros totales de los que, por cada token procesado, se activa una fracción de aproximadamente 3.000 millones. Este diseño permite un coste computacional por token propio de un modelo de ~3B activos, manteniendo la capacidad de representación de un modelo de 35B totales, a cambio de un mayor tamaño de pesos en memoria y de dependencia de rutinas de inferencia MoE bien optimizadas.

Sobre el proceso de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO) no hay información en la información proporcionada. Sí aparecen referencias a técnicas de post-procesado: "abliteration" (modificación de pesos para reducir los mecanismos de rechazo), `tensor-transplant`, etiquetas `lora` y una mención a "P3 LoRA" en la model card. La cuantización UD (Unsloth Dynamic) asignaría distinta profundidad de bits a capas según su impacto en la calidad, aunque los niveles exactos no se detallan. La etiqueta `image-text-to-text` indica que el modelo base soporta entrada de imagen junto a texto, pero no se especifica el codificador visual ni la resolución de entrada.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con etiqueta `reasoning` que indica soporte de modo de razonamiento extendido (sin datos concretos sobre su formato).
- Procesamiento multimodal de entrada, con pipeline `image-text-to-text` (imagen más texto a texto); no se detalla resolución, número de imágenes ni tokens visuales.
- Generación de código y matemáticas: no hay confirmación específica en la información proporcionada más allá de las capacidades generales de razonamiento.
- Contexto largo declarado mediante etiqueta `long-context`, sin cifra de tokens disponible.
- Ejecución local mediante llama.cpp, al estar en formato GGUF.
- Comportamiento "uncensored": la model card declara el uso de abliteration para reducir rechazos, orientado a red-teaming y evaluación adversarial.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluación de seguridad y red-teaming: el modelo, al haber aplicado abliteration, resulta útil como sujeto de pruebas para medir la eficacia de filtros de seguridad en pipelines defensivos, sin que el objetivo sea la producción.
- Despliegue local en estaciones de trabajo: al estar en GGUF y en niveles cuantizados dinámicos, puede ejecutarse con llama.cpp en máquinas sin GPU de datacenter, sirviendo como asistente personal de texto en inglés o chino.
- Análisis de documentos con imágenes: la etiqueta `image-text-to-text` permite extraer y resumir información de capturas, diagramas o páginas escaneadas en un flujo local donde los datos no salen del equipo.
- Investigación sobre cuantización MoE: el repositorio, con múltiples niveles UD, permite comparar la degradación de calidad entre cuantizaciones sobre un mismo modelo base, útil para estudiar métodos de cuantización dinámica.
- Generación asistida de texto en entornos con restricciones de conectividad: la inferencia con llama.cpp no requiere red, lo que encaja en contextos aislados o de datos sensibles.
- Reproducción y análisis de linajes de modelos: investigadores que estudian el efecto de abliteration sobre comportamiento y sesgos pueden usar esta publicación como caso concreto, comparándola con el modelo base `unsloth/Qwen4-35B-A3B-GGUF`.
- Prototipado de aplicaciones multilingües inglés-chino: cubre el par de idiomas declarado sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El autor advierte explícitamente que el recuento de parámetros no está verificado y que no se debe inferir tamaño de pesos ni VRAM a partir del nombre. Como referencia puramente estructural, un MoE de 35B activando ~3B por token requiere cargar los pesos totales en memoria (o en RAM/almacenamiento mapeado), mientras que el cómputo por token se aproxima al de un modelo de 3B.
- Tamaño del repositorio: 272,4 GB, correspondiente a varios niveles de cuantización, no a un único archivo.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabida en GPU de consumo: no confirmada; depende del nivel de cuantización elegido, que no se detalla.
- Opciones de despliegue: llama.cpp es la opción principal por el formato GGUF; no se mencionan vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoctorDoom8675309/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos (no verificado) | No disponible | No disponible | Apache-2.0 | Hugging Face, GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | Declarado 35B-A3B | No disponible | No disponible | Apache-2.0 (según la cadena declarada) | Hugging Face, GGUF |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (variante referenciada en la model card) | Declarado 35B-A3B | No disponible | No disponible | Apache-2.0 | Hugging Face, GGUF |

No hay datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas entre estas variantes. La diferencia observable es la cadena de post-procesado: el modelo base no lleva abliteration, las variantes de SC117 y de este autor sí, y este último añade el etiquetado de "P3 LoRA" y "tensor-transplant".

## Limitaciones y advertencias

- Sesgos: no hay evaluación publicada de sesgos; el proceso de abliteration puede alterar el comportamiento en dominios sensibles de forma no controlada.
- Riesgo de alucinación: sin cuantificar en la información disponible; al tratarse de un modelo cuantizado dinámicamente, la degradación depende del nivel elegido.
- Peligro de uso indebido: un modelo "uncensored" no debe exponerse como servicio público sin filtros externos; el autor lo orienta a red-teaming.
- Idioma: solo inglés y chino declarados; el castellano no figura como idioma soportado.
- Contexto: la etiqueta `long-context` no viene acompañada de cifra, por lo que no hay garantía de ventana utilizable sin validación empírica.
- Verificación de parámetros: el aviso del autor indica que el recuento de parámetros no está verificado; no se deben extraer conclusiones de tamaño o VRAM del nombre del modelo.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden introducir obligaciones adicionales no detalladas; conviene revisar la licencia del modelo base `unsloth/Qwen4-35B-A3B-GGUF`.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la captura, sin evidencia pública de validación por parte de la comunidad.
- Tamaño del repositorio: 272,4 GB exige planificación de almacenamiento antes de la descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DoctorDoom8675309/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base declarado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante referenciada en la model card (SC117, UD-GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift (GSQ-RCO): https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
