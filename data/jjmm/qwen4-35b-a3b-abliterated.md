# jjmm/Qwen4-35B-A3B-abliterated

## Resumen

`jjmm/Qwen4-35B-A3B-abliterated` es una redistribución del modelo abliterado `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated`, a su vez derivado de `Qwen/Qwen4-35B-A3B`. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mezcla de expertos) cuya nomenclatura indica 35B de parámetros totales y 3B activos por token, aunque los metadatos del Hub registran 56.823.261.843 parámetros en los pesos completos. El proceso de "abliteration" elimina direcciones de activación asociadas a los rechazos, de modo que el modelo responde a peticiones que el modelo base rechazaría.

La relevancia de esta ficha es doble: por un lado documenta una variante sin censura de un modelo Qwen de última generación; por otro, advierte de que se trata de un experimento de prueba de concepto, con solo 130 descargas y 0 likes en el momento de la consulta, y con un repositorio de 136,5 GB que incluye parches de ablación además de los pesos. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tipo `qwen4_moe`; 40 capas (0-39) según la documentación de parches |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la nomenclatura del modelo indica 35B |
| Parametros activos | 3B (según la nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona carga en float16, bfloat16 y float32; existe versión Ollama) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers); parches en `abliterated-patch-all` |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` emplea una arquitectura MoE de tipo `qwen4_moe` con 40 capas indexadas de 0 a 39, según se desprende de la documentación de los parches de ablación. El pipeline declarado es `image-text-to-text`, lo que indica capacidad multimodal de entrada de imagen y texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica diferencial de esta variante es la abliteración: se calculan direcciones de activación que causan los rechazos y se proyectan fuera de los pesos. En esta versión solo se abliteran las capas 3 a 31 (indexadas desde 0), según la nota del autor. El directorio `abliterated-patch-all` contiene ficheros de parche que permiten aplicar la ablación sobre las capas 0-39 del modelo base y ajustar la intensidad manualmente; esos parches no se pueden cargar ni ejecutar directamente. El autor describe la implementación como una prueba de concepto "cruda" que no utiliza TransformerLens.

## Capacidades

- Generación de texto conversacional en formato chat, con soporte de etiquetas think para razonamiento explícito (el script de ejemplo del autor cuenta los tokens de razonamiento).
- Procesamiento de imagen y texto (`image-text-to-text`), heredado del modelo base multimodal.
- Respuestas sin rechazos ante peticiones que el modelo base filtraría, gracias a la abliteración.
- Capacidad de razonamiento multi-paso y modo thinking, inferida del pipeline y de las etiquetas think presentes en el código de ejemplo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de audio o visión avanzada más allá de image-text-to-text: no disponible.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo la abliteración afecta a la tasa de rechazos y a la calidad de las respuestas, comparando directamente con `Qwen/Qwen4-35B-A3B` en el mismo pipeline de evaluación.
- Evaluación de robustez de filtros de contenido: sirve como modelo adversario para probar clasificadores de seguridad y sistemas de moderación en producción, ya que genera respuestas que el modelo base bloquearía.
- Red teaming automatizado: al no rechazar peticiones, puede emplearse para generar casos de prueba de jailbreak y analizar la cobertura de las salvaguardas de un sistema desplegado.
- Generación de datos sintéticos sin filtros: útil para construir datasets de entrenamiento o evaluación que requieran respuestas directas sobre temas sensibles, con revisión humana posterior.
- Análisis multimodal de documentos e imágenes: el pipeline image-text-to-text permite describir imágenes, extraer información de capturas o diagramas y responder preguntas sobre ellas en un flujo conversacional.
- Asistente conversacional con razonamiento explícito: las etiquetas think permiten separar el razonamiento interno de la respuesta final, útil en aplicaciones donde se quiere auditar el proceso de decisión.
- Despliegue local con Ollama: el autor publica `huihui_ai/Qwen4-abliterated`, lo que facilita probar el modelo en entornos de desarrollo sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 113,6 GB solo para pesos (56.823.261.843 parámetros × 2 bytes), más overhead de activaciones y KV cache; el repositorio completo ocupa 136,5 GB.
- En float16, el requisito es similar (unos 113,6 GB de pesos); en float32 se duplicaría a unos 227 GB.
- GPU recomendadas para precisión completa: múltiples A100 80 GB o H100 80 GB (al menos 2 unidades para bfloat16, con margen para contexto).
- No cabe en GPU de consumo en precisión completa. Con cuantización agresiva (4 bits, no confirmada en la información disponible) los pesos bajarían a unos 28 GB, lo que podría entrar en una RTX 4090 de 24 GB solo parcialmente o en configuraciones con offload a CPU.
- Opciones de despliegue: `transformers` con `device_map="auto"` (script de ejemplo del autor), Ollama (`huihui_ai/Qwen4-abliterated`), y potencialmente vLLM o TGI si el modelo base los soporta (no confirmado).
- Latencia y throughput estimados: no disponible. El script de ejemplo incluye métricas de first-token latency y tokens por segundo, pero no se publican valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| jjmm/Qwen4-35B-A3B-abliterated | 56,8B totales (metadatos), 35B nominales, 3B activos | no disponible | Si (image-text-to-text) | Apache-2.0 | 130 descargas, 0 likes |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | Igual (mismo origen) | no disponible | Si | Apache-2.0 | Modelo fuente de esta redistribución |
| Qwen/Qwen4-35B-A3B | Igual (modelo base) | no disponible | Si | Apache-2.0 | Modelo oficial con rechazos activos |

La diferencia principal entre las tres variantes es el grado de filtrado: el modelo oficial aplica rechazos, la versión de huihui-ai los elimina mediante abliteración y esta redistribución de jjmm replica esa versión con parches ajustables. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- La abliteración puede degradar la calidad general del modelo y aumentar la tasa de alucinación, ya que la proyección de direcciones de activación afecta a capas intermedias (3-31).
- Solo se abliteran las capas 3 a 31 de 40; el comportamiento en las capas restantes puede ser inconsistente.
- El autor califica la implementación como prueba de concepto "cruda", sin TransformerLens, lo que sugiere que no está validada para producción.
- Ausencia de rechazos: el modelo puede generar contenido dañino, ilegal o sesgado sin filtros; su uso en producción requiere moderación externa obligatoria.
- Sesgos conocidos: no disponible en la información proporcionada; se heredan los del modelo base Qwen4.
- Idiomas soportados: no disponible.
- Longitud de contexto: no disponible, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- El repositorio incluye el directorio `abliterated-patch-all` con parches que no se pueden cargar directamente; hay que leer `README-safetensors-patch.md` para aplicarlos correctamente.
- Los metadatos del Hub (56,8B parámetros) no coinciden con la nomenclatura del modelo (35B-A3B); conviene verificar la arquitectura real antes de dimensionar hardware.
- El modelo tiene muy poca tracción (130 descargas, 0 likes) y fue creado y actualizado el mismo día (21 de diciembre de 2026), lo que indica falta de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jjmm/Qwen4-35B-A3B-abliterated
- Modelo fuente (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- README de parches: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/blob/main/abliterated-patch-all/README-safetensors-patch.md
- Directorio de parches: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/main/abliterated-patch-all
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- Releases de Ollama: https://github.com/ollama/ollama/releases
