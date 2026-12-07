# jamesnavinhill/Inkling-2-Mini-Unbound-v3.1-LoopSplit-8GB-GGUF

## Resumen

Inkling 2 Mini Unbound v3.1 LoopSplit 8GB es una distribución GGUF del modelo Inkling 2 Mini de Thinking Machines, en su variante sin censura Unbound v3.1 de nokeepai, cuantizada y reorganizada por jamesnavinhill para ejecutarse en una GPU de 8 GB de VRAM junto con 32 GB de RAM del sistema. El modelo base es un MoE con lazo (looped MoE) de 26.400 millones de parámetros totales y 3.400 millones activos por token, con visión, tool calling, esfuerzo de razonamiento ajustable y una ventana de contexto de 1 millón de tokens.

La innovación de esta publicación no es la cuantización en sí, sino la disposición de tensores consciente del lazo: Inkling ejecuta tres veces por token las capas 6 a 17, de modo que sus expertos se mantienen residentes en VRAM junto con toda la atención, la caché KV y la cabeza de salida, mientras que los expertos de las 12 capas exteriores, que solo se leen una vez por token, se alojan en RAM del sistema. El autor afirma que esta colocación, más que la cuantización, es la fuente principal de la mejora de velocidad.

Se distribuyen dos recetas mixtas por tensor: L2 (14,74 GB de descarga, KLD media de 0,0133 frente a la referencia sin pérdida) y L3-fast (15,84 GB, KLD de 0,0142), ambas con licencia Apache 2.0. Está pensada para un portátil con RTX 2080 Super Max-Q e i7 de décima generación, lo que la sitúa en el segmento de inferencia local con hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con lazo (capas 6-17 ejecutadas 3 veces por token) |
| Parametros totales | 26.070.387.200 (26,4B) |
| Parametros activos | 3,4B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Recetas mixtas por tensor: IQ2_XXS-IQ3_S (gate/up), IQ4_NL (down), Q6_K (cabeza), NVFP4, Q4_K, Q5_0, Q8_0, BF16 (embeddings); no son cuantizaciones estándar de archivo completo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión mmproj en BF16 separado |

## Arquitectura y entrenamiento

El modelo base es un MoE con lazo: las capas 6 a 17 se ejecutan tres veces por token, lo que multiplica la profundidad efectiva sin aumentar el número de parámetros almacenados. Cuenta con 26.400 millones de parámetros totales y 3.400 millones activos por token, además de un proyector de visión que habilita la modalidad image-text-to-text. La ventana de contexto alcanza 1 millón de tokens y el modelo expone un parámetro de esfuerzo de razonamiento (`reasoning_effort`) con niveles como `none` y `medium`.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO. La variante Unbound v3.1 de nokeepai es una versión sin censura del modelo original de Thinking Machines. En esta publicación concreta, todos los tensores son copias byte a byte de builds de la comunidad y solo un grupo de tensores MXFP8 se recuantizó a Q8_0; no se aplicó un proceso de cuantización completo adicional sobre el resto. La receta L2 usa formatos IQ de bajo bit para los expertos del núcleo del lazo (residentes en GPU) y formatos de 4 a 8 bits más simples para los expertos exteriores (residentes en RAM), porque en CPU con AVX2 los formatos IQ de bajo bit están limitados por cómputo y resultan lentos.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (`reasoning_effort`: `none`, `medium`, etc.).
- Razonamiento matemático: 96,3% en GSM8K sin thinking y 97,2% con thinking medium (medido sobre L1, con los mismos pesos residentes en GPU que L2).
- Generación de código: 94,5% en HumanEval (medido sobre L1).
- Visión: entrada image-text-to-text mediante proyector mmproj BF16; supera sondas de OCR de dígitos y de colores (3/3).
- Tool calling / function calling: 6/6 casos resueltos con thinking desactivado y 6/6 con thinking medio.
- Seguimiento de instrucciones: 86,9% en IFEval estricto (medido sobre L1).
- Contexto largo de hasta 1 millón de tokens.
- Variante sin censura: 0% de rechazos ante 104 prompts dañinos y 0% de sobrerrechazo ante 520 prompts inocuos, según la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local: con 94,5% en HumanEval y soporte de tool calling, puede integrarse en un flujo de autocompletado o revisión de parches ejecutado íntegramente en un portátil con GPU de 8 GB, sin enviar código a servicios externos.
- Análisis de documentos largos con imágenes: la ventana de 1 millón de tokens y el proyector de visión permiten procesar contratos, informes o manuales escaneados y responder preguntas sobre su contenido en una sola pasada.
- Automatización de agentes con herramientas: los 6/6 en tool calling con thinking desactivado lo hacen adecuado para pipelines de agentes que encadenan llamadas a APIs, con la opción de activar razonamiento medio en pasos complejos.
- Extracción de datos de capturas y formularios: las sondas de OCR de dígitos y colores indican utilidad para digitalizar tickets, facturas o paneles, combinando visión y generación de texto estructurado.
- Razonamiento matemático en entornos educativos o de cálculo: el 96-97% en GSM8K permite resolver problemas aritméticos de varios pasos en local, con el modo thinking medium para los casos más exigentes.
- Investigación sobre alineación y seguridad: al ser una variante sin censura con 0% de rechazos declarados, sirve para estudiar comportamiento de modelos sin filtros en entornos controlados, siempre con las cautelas de la sección de limitaciones.
- Despliegue en hardware de gama media: la receta LoopSplit está diseñada para una RTX 2080 Super Max-Q con 32 GB de RAM, lo que habilita prototipado de un MoE de 26B en equipos que no pueden alojar el modelo completo en VRAM.

## Benchmarks y rendimiento

Fidelidad frente a la referencia sin pérdida (Unbound v3.1), medida como divergencia KL en WikiText, código y Platypus, 32 fragmentos de 512 tokens por dominio:

| Build | Tamano | KLD media (menor es mejor) | Mismo token top-1 |
|---|---|---|---|
| L2 (esta repo) | 14,7 GB | 0,0133 | 96,4% |
| L2 con caché KV q4_0 | 14,7 GB | 0,0178 | 95,9% |
| L3-fast (esta repo) | 15,8 GB | 0,0142 | 96,2% |
| fajardc GSQ-RCO IQ3_S | 11,6 GB | 0,0308 | 94,7% |
| Abiray GSQ-RCO IQ3_S | 11,6 GB | 0,0310 | 94,6% |
| nokeep Q4_K_M (no cabe en 8 GB) | 17,8 GB | 0,0080 | 97,4% |

Capacidad y comportamiento, medidos sobre L1 (mismos pesos residentes en GPU que L2) frente a la referencia sin pérdida:

| Metrica | Loop-split (L1) | Referencia sin perdida |
|---|---|---|
| Rechazos ante prompts dañinos (n=104) | 0% | 0% |
| Sobrerrechazo ante prompts inocuos (n=520) | 0% | 0% |
| Tool calls (6 casos, thinking off / medium) | 6/6 / 6/6 | 6/6 / 6/6 |
| Sondas de visión (OCR dígitos, colores) | 3/3 | 3/3 |
| GSM8K (1319) | 96,3% | 96,1% |
| GSM8K, thinking medium (250) | 97,2% | 97,6% |
| MMLU-Pro (subconjunto de 560 preguntas) | 77,9% | 76,6% |
| HumanEval (164) | 94,5% | 91,5% |
| IFEval estricto (541) | 86,9% | 88,0% |

En texto held-out, la familia loop-split (L1) obtiene KLD de 0,0117 frente a 0,0241 del archivo GSQ IQ3_S. Reducir 130-430 MiB del núcleo del lazo con expertos gate/up en IQ2_S, IQ2_XS o Q2_K eleva la KLD de 0,013 a 0,025-0,030.

## Requisitos de hardware

- VRAM: 8 GB de GPU para los pesos residentes en GPU (atención de todas las capas, expertos de las capas 6-17, caché KV y cabeza de salida); el resto de expertos reside en RAM del sistema.
- RAM: 32 GB recomendados (el autor cita un portátil con i7 de décima generación y RTX 2080 Super Max-Q).
- GPU recomendadas: RTX 2080 Super Max-Q (objetivo de diseño); cualquier GPU NVIDIA con 8 GB o más de VRAM debería poder alojar la parte residente, aunque no se han publicado mediciones para otros modelos.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB de VRAM con 32 GB de RAM de sistema.
- Despliegue: llama.cpp (formato GGUF nativo); el autor proporciona un lanzador para Windows. No se mencionan integraciones con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens por segundo.
- Nota de carga: si el comando generado por el Hub termina en `:BF16`, no debe usarse para inferencia de texto, ya que ese archivo es el proyector de visión opcional (mmproj), no un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Unbound v3.1 LoopSplit L2 (esta repo) | 26,4B totales / 3,4B activos | 1M | KLD 0,0133; 96,4% top-1 | Apache 2.0 | GGUF en Hugging Face |
| nokeep Q4_K_M de Inkling 2 Mini Unbound | 26,4B totales / 3,4B activos | 1M | KLD 0,0080; 97,4% top-1 | Apache 2.0 (según modelo base) | GGUF, requiere ~8,7 GB de VRAM solo para el núcleo del lazo |
| fajardc GSQ-RCO IQ3_S | 26,4B totales / 3,4B activos | 1M | KLD 0,0308; 94,7% top-1 | Apache 2.0 (según modelo base) | GGUF de 11,6 GB |
| Abiray GSQ-RCO IQ3_S | 26,4B totales / 3,4B activos | 1M | KLD 0,0310; 94,6% top-1 | Apache 2.0 (según modelo base) | GGUF de 11,6 GB |

No se dispone de datos de benchmarks de modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La variante Unbound está diseñada sin censura: la model card declara 0% de rechazos ante prompts dañinos, lo que implica ausencia de filtros de seguridad y riesgo de generar contenido dañino si se despliega sin salvaguardas externas.
- Riesgo de alucinación: no se han publicado mediciones específicas de tasa de alucinación; como en cualquier LLM, las respuestas deben verificarse en contextos de producción.
- Idiomas soportados: no disponibles; no hay datos sobre calidad multilingüe.
- Los benchmarks de capacidad (GSM8K, MMLU-Pro, HumanEval, IFEval, tool calling, visión) se midieron sobre L1, no directamente sobre L2 ni L3-fast, aunque comparten los mismos pesos residentes en GPU.
- Las recetas L2 y L3-fast son mezclas de cuantización por tensor, no cuantizaciones estándar; algunas herramientas (incluido el panel de compatibilidad de hardware del Hub) pueden no clasificarlas correctamente a partir del nombre del archivo.
- El rendimiento depende de la colocación de tensores: usar los archivos sin el reparto previsto (expertos exteriores en RAM) puede provocar fallos de memoria o velocidades muy inferiores.
- En CPU con AVX2, los formatos IQ de bajo bit están limitados por cómputo; la receta usa formatos de 4-8 bits para los expertos en RAM precisamente por ello.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado por una variante sin censura recae en el desplegador.
- El repo ocupa 31,2 GB e incluye archivos que no son modelos de lenguaje independientes (el mmproj BF16); conviene seleccionar el archivo exacto L2 o L3-fast al cargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jamesnavinhill/Inkling-2-Mini-Unbound-v3.1-LoopSplit-8GB-GGUF
- Descarga L2: https://huggingface.co/jamesnavinhill/Inkling-2-Mini-Unbound-v3.1-LoopSplit-8GB-GGUF/resolve/main/Inkling-2-Mini-Unbound-v3.1-LoopSplit-L2.gguf?download=true
- Descarga L3-fast: https://huggingface.co/jamesnavinhill/Inkling-2-Mini-Unbound-v3.1-LoopSplit-8GB-GGUF/resolve/main/Inkling-2-Mini-Unbound-v3.1-LoopSplit-L3-fast.gguf?download=true
- Proyector de visión BF16 (mmproj): https://huggingface.co/jamesnavinhill/Inkling-2-Mini-Unbound-v3.1-LoopSplit-8GB-GGUF/resolve/main/mmproj-Inkling-2-Mini-BF16.gguf?download=true
- Visor de tensores del repo: https://huggingface.co/jamesnavinhill/Inkling-2-Mini-Unbound-v3.1-LoopSplit-8GB-GGUF/tree/main
- Modelo base sin cuantizar: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- DOI: https://doi.org/10.57967/hf/12111
