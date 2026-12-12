# Lalilaliland23456/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización GGUF de tipo "abliterated" (sin censura) derivada de `unsloth/Qwen4-35B-A3B-GGUF`, que a su vez cuantiza el modelo base `Qwen/Qwen4-35B-A3B` de Alibaba. Se trata de un modelo de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, que incorpora visión, predicción de n-gramas por capa (PLE) de 20,5B y decodificación multi-token (MTP). La modificación consiste en la "abliteración" de 78 proyecciones de escritura del flujo residual en las capas L8–L33, un proceso que elimina la dirección de rechazo del modelo para producir respuestas sin restricciones de seguridad.

El autor, Lalilaliland23456, aplica una técnica de "tensor transplant" sobre pesos BF16 sin pérdida y recuantiza con la imatrix oficial de Unsloth, preservando los tipos GGML originales por capa. De los 912 tensores totales, 834 permanecen byte-idénticos al modelo oficial, lo que minimiza la degradación respecto al original. El resultado se distribuye en 9 niveles de cuantización ("tiers") junto con una LoRA de rango 2, y el repositorio ocupa 272,4 GB.

La relevancia de esta ficha radica en su orientación a red-teaming y evaluación de seguridad: es un modelo deliberadamente descensurado, pensado para investigadores que necesitan estudiar comportamientos sin filtros. No es apto para producción convencional ni para aplicaciones dirigidas al público general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión, PLE (n-gram per-layer) y MTP |
| Parametros totales | 35B (34.531.328 según safetensors del repo) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible (etiqueta long-context sin cifra concreta) |
| Tipos de cuantizacion | GGUF dinámico Unsloth (9 tiers), más variantes GSQ-RCO, Strata v1.2 y Basalt NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un denso del mismo tamaño. Incorpora tres componentes adicionales: un módulo de visión (pipeline image-text-to-text), una capa de predicción de n-gramas (PLE) de 20,5B parámetros distribuida por capas, y decodificación multi-token (MTP) para acelerar la generación. El contexto se etiqueta como "long-context" pero no se especifica la longitud exacta.

El proceso de abliteración modifica únicamente 78 tensores de proyección de escritura del flujo residual en las capas L8–L33 (26 capas × 3 escritores), partiendo de pesos BF16 sin pérdida y recuantizando con la imatrix oficial de Unsloth para mantener los tipos GGML por capa. Los 834 tensores restantes son byte-idénticos al modelo oficial, y el autor documenta una auditoría blake2b sin errores y un delta de tamaño de ±0 B. No se detalla la composición del dataset de entrenamiento original ni si hubo RLHF/DPO; esa información corresponde al modelo base de Qwen y no se incluye en la model card.

## Capacidades

- Generación de texto y razonamiento multi-paso, con etiquetas think para modos de razonamiento explícito.
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo descripción y razonamiento sobre imágenes.
- Generación de código y matemáticas, heredadas del modelo base Qwen4.
- Soporte de tool calling y function calling (capacidad del base, no verificada en esta variante).
- Capacidades de agente y razonamiento multi-paso.
- Multilingüe limitado a inglés y chino.
- Modo "uncensored": respuestas sin rechazo por alineación de seguridad, orientado a red-teaming.
- Decodificación multi-token (MTP) para acelerar la generación.
- Contexto largo (etiqueta long-context, sin cifra publicada).

## Casos de uso

- Red-teaming y auditoría de seguridad: el modelo permite generar respuestas que un modelo alineado rechazaría, lo que facilita identificar vectores de ataque, sesgos y comportamientos indeseados antes de desplegar sistemas propios.
- Investigación sobre alineación y abliteración: comparar las respuestas de esta variante con las del Qwen4-35B-A3B original permite medir el efecto de eliminar la dirección de rechazo en 78 proyecciones concretas.
- Evaluación de robustez de filtros: usar el modelo como generador adversario para probar clasificadores de contenido y sistemas de moderación en pipelines de producción.
- Generación de código sin restricciones en entornos controlados: para experimentar con refactorizaciones o scripts que los modelos alineados suelen rechazar por precaución, siempre en sandbox aislado.
- Análisis de imágenes en flujos de investigación: al soportar image-text-to-text, puede emplearse para describir o razonar sobre capturas y diagramas en estudios de caso.
- Pruebas de inferencia local con llama.cpp: los 9 tiers GGUF permiten ajustar el equilibrio tamaño/calidad en hardware consumer para experimentación offline.
- Estudio de cuantización dinámica: comparar la calidad de los distintos tiers y de las variantes GSQ-RCO, Strata y Basalt frente al BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras por tier; el repo completo ocupa 272,4 GB, pero cada tier individual es mucho menor. Las variantes GSQ-RCO se anuncian en el rango de 12–16 GB.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del modelo base (35B MoE, 3B activos), se requiere al menos una GPU con 24 GB para tiers bajos y A100/H100 para tiers altos.
- GPU consumer: los tiers más pequeños podrían caber en RTX 4090 (24 GB) o RTX 3090; los tiers grandes no.
- Despliegue: llama.cpp (formato GGUF nativo); compatible con Ollama y otros runners basados en llama.cpp. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles; la presencia de MTP sugiere aceleración de decodificación, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD (este) | 35B | 3B | long-context (sin cifra) | apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | long-context (sin cifra) | apache-2.0 | safetensors/GGUF |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | 3B | long-context (sin cifra) | apache-2.0 | GGUF |

La diferencia principal frente a las dos alternativas es la abliteración (respuestas sin rechazo) y la disponibilidad de 9 tiers dinámicos más variantes especiales. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Modelo deliberadamente descensurado: puede generar contenido dañino, ilegal o explícito; no debe desplegarse en aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación y de respuestas plausibles pero incorrectas, especialmente en temas sensibles donde la abliteración elimina la cautela.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- La abliteración puede degradar capacidades del modelo base (razonamiento, coherencia) al modificar 78 tensores del flujo residual; no hay benchmarks que cuantifiquen esa pérdida.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- Contexto largo etiquetado pero sin cifra publicada; no asumir una ventana concreta sin verificar.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; la calidad de los tiers no está contrastada de forma independiente.
- El autor referencia un espacio de nombres distinto (SC117) en la model card; verificar la procedencia antes de confiar en las auditorías blake2b.

## Enlaces

- Hugging Face: https://huggingface.co/Lalilaliland23456/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
