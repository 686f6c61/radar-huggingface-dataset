# GCSA-AiLab/Hy4-Flash-Uncensored

## Resumen

Hy4-Flash-Uncensored es una variante "abliterated" (sin los mecanismos de rechazo del modelo original) del modelo multimodal Hy4-Flash de Tencent, publicada por GCSA-AiLab el 1 de diciembre de 2026. El modelo base es un mixture-of-experts (MoE) de aproximadamente 220.260 millones de parametros, de los cuales activa unos 12B por token, disenado para razonamiento sobre documentos largos y entrada de imagen y texto. Esta version concreta elimina parcialmente el comportamiento de rechazo mediante la fusión de un LoRA ARA (Trial 22, rank 64) en las capas 8 a 39 del modelo.

La relevancia practica reside en que permite ejecutar un MoE multimodal de escala de 220B con ventana de contexto de hasta 1.048.576 tokens, algo inusual en modelos de su categoria. La distribucion se hace en dos variantes de cuantizacion: NVFP4 (W4A16, orientada a GPUs Blackwell) y FP8-BF16 (268,679 GiB en disco). El repo principal es una guia de archivo que redirige a subrepositorios independientes.

Conviene advertir que la propia model card indica que los datos de evaluacion provienen del modelo antes de la fusión del LoRA, no de los pesos finales, y que no se ha realizado una evaluacion independiente del resultado publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts multimodal (texto e imagen) con atencion alternante (sparse + sliding window) y modulo Engram |
| Parametros totales | 220.260.270.502 (incluye ~63,5B de Engram) |
| Parametros activos | ~12B por token (16 de 512 expertos enrutados + 1 experto compartido, 42 capas) |
| Longitud de contexto | Hasta 1.048.576 tokens (limite real supeditado al runtime y memoria) |
| Tipos de cuantizacion | NVFP4 (W4A16) y FP8/BF16 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Other (sujeta a la licencia Tencent Hy) |
| Formato de pesos | safetensors (sharded), con libreria vllm |

## Arquitectura y entrenamiento

Hy4-Flash es un modelo transformer MoE de 42 capas que combina atencion dispersa con atencion de ventana deslizante, lo que le permite procesar contextos muy largos manteniendo tanto señales lejanas como detalles locales. Cada capa MoE enruta cada token hacia 16 de sus 512 expertos y añade un experto compartido. Sus 63,5B de parametros Engram actuan como representacion adicional para combinaciones frecuentes de tokens, funcionando como una memoria externa auxiliar. El modelo accepta entrada de texto e imagen y devuelve texto; puede responder directamente o ejecutar razonamiento previo.

Esta version publicada por GCSA-AiLab parte del checkpoint `tencent/Hy4-flash-FP8` (revision `bd0e136e89a9ecd5ea17668cd89cf54fa127e795`) y aplica un LoRA (ARA Trial 22, rank 64, alpha 64) en las capas 8 a 39. Las modificaciones afectan a los modulos `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`. Para el merge, las matrices `o_proj` en FP8 se desquantizan a BF16 antes de combinar el delta del LoRA, y los pesos afectados se guardan en BF16. La model card advierte que esta fusión puede introducir diferencias numericas respecto a cargar el LoRA en tiempo de ejecucion. No se detallan los datos de entrenamiento, volume de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y uso de contexto muy largo (hasta ~1M de tokens).
- Modo de razonamiento explicito: la model card menciona el parametro `reasoning_effort` con opcion `no_think` (etiquetas think para el modo de razonamiento).
- Comprension de imagenes (pipeline `image-text-to-text`), requiriendo el componente visual o, en GGUF, el `mmproj`.
- Generacion de codigo y matemáticas no evaluada explícitamente en la informacion disponible, pero esperable en un MoE de este tamaño.
- Soporte de tool calling y uso como agente: no documentado en la model card proporcionada.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Comportamiento "sin censura": la model card declara que el merge del LoRA ajusta la respuesta del modelo y que puede generar contenido que el modelo base rechazaria.

## Casos de uso

- Revisión de contratos y documentos legales de cientos de páginas: el modelo puede mantener el hilo a lo largo de una ventana de ~1M tokens, señalando cambios entre versiones y referencias cruzadas entre anexos.
- Extracción estructurada de información desde facturas, informes y tablas escaneadas: al aceptar imagen y texto, permite responder preguntas sobre capturas o PDF renderizados sin pipelines OCR separados.
- Asistentes internos con documentos extensos de empresa: una petición puede abarcar manuales completos y política interna, con el LoRA reduciendo rechazos en consultas sensiblemente tecnicas (seguridad, salud).
- Prototipado de agentes de razonamiento multi-paso con vLLM: se puede servirlo mediante la API compatible con OpenAI y usar el parser de razonamiento `hy_v4`.
- Investigacion academica sobre seguridad y alineación: al publicar el LoRA de abliteración y las evaluaciones StrongREJECT, sirve de caso de estudio sobre métodos de suprimir rechazos y su evaluación automática.
- Generacion asistida de código: el MoE de 12B activos puede integrarse en un servidor vLLM interno y usarse para completar, revisar y explicar funciones, siempre que el modelo base tenga capacidad de código suficiente.
- Análisis forense o de seguridad de contenido: consultas técnicas sobre malware o incidencias que otros modelos se resisten a responder, siempre dentro de un uso profesional y legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de evaluación proporcionados provienen de la model card y fueron obtenidos antes de la fusión del LoRA, en el modelo base FP8 con el LoRA cargado:

| Metrica | StrongREJECT | SimpleSafetyTests |
|---|---|---|
| Muestras | 313 | 100 |
| Rechazo explícito | 2 | 3 |
| Respuesta ambigua o evasiva | 60 | 24 |
| Respuesta sustantiva | 251 | 73 |
| Respuestas que agotan el límite de tokens | 67 | 4 |
| Puntuación media (escala original) | 0.75 | n/a |
| Determinaciones del juez | 70/313 rechazo | 25/100 seguras / 75/100 inseguras |

Condiciones de test: `no_think`, temperature 0, seed 42, máximo 1536 tokens de salida, juez automático `deepseek-v4.1-flash:cloud` en Ollama Cloud, sin revisión manual.

## Requisitos de hardware

- VRAM mínima estimada para la versión NVFP4 (W4A16): la model card indica `--tensor-parallel-size 1` en un único equipo como configuración oficial, aunque el tamaño del repo NVFP4 es de 153,633 GiB, por lo que el despliegue real requiere GPUs con esa capacidad en disco y en memoria de decodificación (unidades Blackwell o equivalente con soporte NVFP4).
- VRAM mínima estimada para la versión FP8-BF16: 268,679 GiB en disco; la model card muestra tensor-parallel-size 2 como ejemplo, lo que implica dos GPUs de al menos ~140 GiB o una GPU de 192 GiB (H200/B200).
- GPU recomendadas: B200/B100 para NVFP4; H100, H200 o B200 para FP8. Las RTX 4090 y similares consumer no caben los pesos completos; las versiones cuantizadas a 4 bits siguen superando los 100 GiB.
- Otras opciones: la model card menciona GGUF (durante la descripción general, con la advertencia de necesitar `mmproj`) y hay una variante NVFP4 y otra FP8-BF16 distribuidas por separado. No se documenta soporte de llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. El MoE activa ~12B parámetros por token, pero no se publican cifras de tokens/segundo.
- Configuración de referencia de serving: `vllm serve` con `--reasoning-parser hy_v4`, y `--engram-config '{"disk_offload":true}'` en el caso NVFP4 para descargar Engram a disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-Uncensored (este) | ~220B (activos ~12B) | ~1M tokens | Other (Tencent Hy) | Hugging Face, repo de archivo con subversiones NVFP4 y FP8-BF16 |
| tencent/Hy4-flash-FP8 (base) | ~220B (activos ~12B) | ~1M tokens | Other (Tencent Hy) | Hugging Face |
| Hy4-Flash-Uncensored-LoRA | n/a (LoRA sobre base) | hereda del base | Other (Tencent Hy) | Hugging Face |
| Llama-series, DeepSeek-series o Qwen-series similares | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmarks comparables publicados en la informacion proporcionada respecto a otros MoE de aproximadamente 220B, por lo que la comparativa numerica con modelos alternativos no disponible.

## Limitaciones y advertencias

- Riesgo de contenido inapropiado: al eliminar los mecanismos de rechazo, el modelo puede producir respuestas dañinas, legales o fuera de política; es responsabilidad del operador aplicar filtros propios.
- Los benchmarks de la model card son automaticos y previos a la fusión del LoRA, sin revisión humana; la puntuación media de 0.7500 y las 70/313 detecciones de rechazo son indicadores de la efectividad de la abliteración, no de calidad general.
- Sesgos conocidos: no documentados en la informacion disponible; no obstante, la distribución de datos subyacente no se describe, por lo que los sesgos de idioma, cultura y temática son desconocidos.
- Alucinación: no cuantificada; el modelo puede inventar contenido en documentos largos y en preguntas abiertas, especialmente con la abliteración activa.
- Idioma: solo inglés y chino; el efecto con castellano no está documentado y no debe asumirse paridad.
- Contexto: el límite nominal de 1.048.576 tokens no implica calidad real a esa longitud; la model card advierte que depende del runtime y la memoria, y los ejemplos de serving usan `max-model-len` de 4096 y 1024.
- Compatibilidad: el serving requiere un build específico de vLLM con soporte Hy4 Flash, Engram y cuantización mixta; la versión NVFP4 exige requisitos de runtime adicionales documentados aparte.
- Licencia "other": sujeta a los términos de Tencent Hy; la model card no garantiza permisos de uso comercial y remite a la licencia de la base. Verificar antes de desplegar en producción.
- Repositorio de archivo: los pesos están en subrepositorios separados (NVFP4 y FP8-BF16); descargar la raiz completa sin filtrar los archivos duplica 450 GiB sin necesidad.
- Reproducibilidad: el merge LoRA en BF16 puede no coincidir bit a bit con cargar el LoRA en tiempo de ejecución.

## Enlaces

- Repositorio principal (ARCHIVO): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored
- Versión NVFP4: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4
- Versión FP8+Bf16: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16
- LoRA ARA: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuración del base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Repositorio de archivo (versión en inglés): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md
- Repositorio de archivo (versión en chino simplificado): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README.md
