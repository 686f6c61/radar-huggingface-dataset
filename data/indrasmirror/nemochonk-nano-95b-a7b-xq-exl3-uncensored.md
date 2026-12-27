# IndrasMirror/NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored es una cuantización mixta de precisión del checkpoint de vista previa mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por IndrasMirror el 19 de diciembre de 2026. El modelo original es un Mixture of Experts (MoE) de 95.000 millones de parámetros totales y 7.000 millones activos por token, con arquitectura Mistral 5 y una ventana de contexto de 512K tokens. La versión cuantizada reduce el peso de un archivo original MXFP4 a 44,6 GB en un único fichero, empleando formatos EXL3 trellis entre 1,5 y 4 bits para la mayoría de los expertos enrutados y manteniendo el resto en MXFP4 sin cambios.

La relevancia del modelo radica en que demuestra que un MoE de 95B con contexto de 512K puede ejecutarse en hardware de consumo (una RTX 4090 con o sin una RTX 3060 de apoyo), alcanzando entre 133 y 152 tokens por segundo en decodificación con 18K-73K tokens de prompt. Además, incluye un sidecar de "abliteración" (`abl/n-6-36.abl2`) que elimina los rechazos de seguridad en tiempo de ejecución sin modificar los pesos: según el autor, 0 de 30 solicitudes rechazadas frente a 30 de 30 del modelo original.

El modelo está publicado con la licencia Mistral 5 Ecosystem Open-Weight License y requiere el motor de inferencia Xolotl (rama `xolotl-ada`), que no es compatible con llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Mistral 5 |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | 512.000 tokens (512K) |
| Tipos de cuantizacion | EXL3 trellis 1,5-4 bits (9.617 de 14.848 expertos enrutados), MXFP4 sin cambios (5.231 expertos), MXFP8 para atención, expertos compartidos y cabeza |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.xolotl` (formato específico del motor Xolotl; tamaño 44,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture of Experts de la familia Mistral 5, con 95B parámetros totales y 7B activos por token. Incorpora 14.848 expertos enrutados, además de atención, expertos compartidos, cabeza de salida, codificador de visión y un drafter MTP (Multi-Token Prediction) para decodificación especulativa. La cuantización realizada por IndrasMirror asigna formatos EXL3 trellis entre 1,5 y 4 bits a 9.617 de los 14.848 expertos enrutados, eligiendo el formato por experto midiendo la pérdida de calidad; los 5.231 restantes se mantienen en su MXFP4 original bit a bit. La atención, los expertos compartidos, la cabeza, el codificador de visión y el drafter MTP están en MXFP8.

No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esta información no está incluida en la model card proporcionada. El checkpoint base es una vista previa (Preview) de Mistral, y el proceso de "uncensoring" se aplica en tiempo de ejecución mediante un sidecar (`abl/n-6-36.abl2`) que el motor Xolotl incorpora en inferencia; sin él, el comportamiento es el del modelo original.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 512K tokens).
- Capacidades de visión: el modelo incluye un codificador de visión en MXFP8.
- Decodificación especulativa mediante drafter MTP, activada por defecto en las mediciones de rendimiento.
- Modo "uncensored" opcional a través de sidecar de abliteración en tiempo de ejecución (0/30 rechazos en pruebas del autor).
- Soporte de etiquetas think para modo de razonamiento extendido (según el uso observado en las pruebas de calidad que mencionan "thinking, answers, tool calls").
- Tool calling: la model card menciona "tool calls" en las posiciones de texto evaluadas, pero no detalla el mecanismo de function calling.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional de contexto largo en local: con ventana de 512K tokens, puede mantener conversaciones extensas o procesar documentos de cientos de miles de tokens sin truncamiento, usando una RTX 4090 y una RTX 3060 de apoyo.
- Generación de código asistida con tool calling: el modelo se integra en flujos donde el llamante precisa invocación de funciones, siempre que el motor Xolotl soporte dicho patrón (la model card menciona "tool calls" entre los textos evaluados).
- Análisis de documentos extensos (por ejemplo, informes legales o técnicos) con una sola pasada de contexto de 512K, aprovechando la velocidad de lectura de prompt de 4.500-6.100 tok/s.
- Escritura creativa sin filtros de contenido: el sidecar de abliteración permite un modelo sin rechazos (0/30 en pruebas del autor) para estudios literarios o de sensibilidad.
- Investigación sobre cuantización y mixturas de precisión: el repositorio documenta la asignación por experto entre EXL3 (1,5-4 bits) y MXFP4, con mediciones de KL divergence (0,018) y porcentaje de top token idéntico (98,0 %), útil como referencia metodológica.
- Inferencia multimodal en el borde: el codificador de visión en MXFP8 permite trabajar con imágenes locales en hardware de consumo, siempre que el motor Xolotl exponga esta capacidad.
- Evaluación académica de modelos "uncensored" frente a modelos alineados: el par original (MXFP4) y cuantizado+sidecar permiten comparar tasas de rechazo y deriva de calidad en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí proporciona métricas internas de calidad y velocidad:

| Metrica | Valor |
|---|---|
| KL divergence vs. MXFP4 original | 0,018 |
| Top token idéntico vs. MXFP4 original | 98,0 % |
| Rechazos con sidecar (30 prompts) | 0/30 (original: 30/30) |
| Rechazos de 12 prompts inocuos | 0/12 |

Rendimiento medido en RTX 4090 + RTX 3060 (PCIe 4.0 x16 / PCIe 3.0 x4), Ryzen 7 5700X, DDR4, con contexto 512K, KV cache int8, MTP drafting, sidecar de abliteración y visión activados:

| Prompt | Lectura de prompt | Decodificación |
|---|---|---|
| 6.994 tok | 4.794 tok/s | 133 tok/s |
| 18.812 tok | 5.353 tok/s | 152 tok/s |
| 73.851 tok | 6.165 tok/s | 150 tok/s |

Con solo la RTX 4090: 4.623-6.163 tok/s de lectura de prompt y 76-106 tok/s de decodificación en los mismos escenarios. Con contexto corto (15K) y sin sidecar, la 4090 sola decodifica 142 tok/s (conversación) y 156 tok/s (prosa). El original MXFP4 sin cuantizar llega a 97 y 102 tok/s en las mismas condiciones.

## Requisitos de hardware

- VRAM/RAM: la model card indica unos 35 GB de RAM para los expertos, con 64 GB de RAM de sistema como mínimo razonable. El archivo pesa 44,6 GB.
- GPU: cualquier reparto de tarjetas funciona si la principal es una RTX 40 series; probado con RTX 4090 + RTX 3060 12 GB y RTX 4090 sola.
- GPU de consumo: sí; cabe en una RTX 4090 (24 GB) con apoyo de memoria del sistema o de una segunda tarjeta.
- Motor: Xolotl (rama `xolotl-ada`, repositorio público). No es compatible con llama.cpp, Ollama ni LM Studio.
- Dependencias del motor: Basalt y Basalt-Ada (MIT) para el runtime de Mistral 5, y ExLlamaV3 (MIT) para el formato trellis EXL3.
- Latencia y throughput: ver tabla de la sección anterior. La velocidad de decodificación depende del texto (tasa de aceptación del drafter MTP).
- KV cache: cuantizado a int8 en las mediciones (512K tokens de contexto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| IndrasMirror/NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored | 95B totales / 7B activos MoE | 512K | Mistral 5 Ecosystem Open-Weight | `.xolotl` + sidecar `.abl2`; motor Xolotl | 108 descargas, 1 like (27-dic-2026) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (MXFP4) | 95B totales / 7B activos MoE | 512K | idem | MXFP4 de origen | checkpoint de vista previa de Mistral |
| Otros cuantizados de Mistral 5 / GGUF | no disponible | no disponible | varía | GGUF en llama.cpp / Ollama / LM Studio | no disponible (no hay datos en la ficha) |

No se dispone de información sobre benchmarks comparativos con otros modelos del mismo tamaño publicados en la ficha.

## Limitaciones y advertencias

- Es una cuantización de un checkpoint **preview**: el modelo base no es definitivo y puede cambiar.
- Requiere el motor Xolotl; no funcionará en llama.cpp, Ollama ni LM Studio (no son GGUFs).
- Licencia Mistral 5 Ecosystem Open-Weight: exige licencia comercial a empresas de Model-as-a-Service y a compañías con ingresos superiores a 1.000 millones de dólares; revisar LICENSE.md antes de desplegar.
- La abliteración con sidecar elimina el alineamiento del modelo original (0/30 rechazos frente a 30/30 del original); puede aumentar el riesgo de alucinaciones, contenido sesgado o inapropiado en producción, y no se han publicado benchmarks estándar de calidad tras aplicar el sidecar más allá de las métricas KL y de top-token.
- La calidad cuantizada se midió con 841 posiciones de texto generado; puede degradarse en dominios fuera de ese conjunto.
- La velocidad de decodificación depende de la tasa de aceptación del drafter MTP y varía según el texto generado.
- La velocidad de prompt y decodificación reportada se obtuvo con una configuración muy específica (RTX 4090 + RTX 3060, Ryzen 7 5700X, DDR4); en otros sistemas los números pueden ser menores.
- Idiomas soportados e idioma de entrenamiento no están documentados en la ficha; la capacidad multilingüe no puede asumirse sin validación.
- Uso en producción: requiere 64 GB de RAM de sistema y al menos 35 GB dedicados a los expertos; planificar el reparto de tarjetas (principal RTX 40 series).

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Rama `ada` de Xolotl (comandos de build y ejecución): https://github.com/Indras-Mirror/Xolotl/tree/main/src/ada
- Basalt: https://github.com/jesdga95/basalt
- Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Servicios del autor (cuantización y abliteración): https://indrasmirror.au/quantisation-abliteration
- Licencia (LICENSE.md en el repo): https://huggingface.co/IndrasMirror/NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored/blob/main/LICENSE.md
