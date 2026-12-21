# kleinpanic93/Gemma-4-E4B-IT-Abliterated

## Resumen

Gemma-4-E4B-IT-Abliterated es un ajuste fino del modelo multimodal Gemma-4-E4B-it de Google, publicado por el usuario kleinpanic93, en el que se ha eliminado el comportamiento de rechazo (abliteration) manteniendo el resto de capacidades del modelo original. El resultado son pesos en precisión completa BF16 (8.000 millones de parámetros según los metadatos del Hub, repositorio de 16 GB) con arquitectura transformer multimodal de tipo image-text-to-text, es decir, acepta texto e imágenes como entrada.

El modelo resuelve un problema muy concreto: el modelo base de Google aplica rechazos ante peticiones consideradas dañinas, y este derivado los suprime mediante una edición selectiva de pesos en las proyecciones `o_proj` y `mlp.down_proj` de las capas 0 a 41. Según el autor, el 98,4 % de los prompts dañinos de StrongREJECT (308 de 313) que el original rechazaba pasan a ser respondidos, mientras que el rendimiento en tareas estándar (GSM8K, IFEval, MMLU-Pro) se degrada solo ligeramente.

Es relevante ahora porque demuestra que las técnicas de abliteration aplicadas a modelos multimodales de última generación pueden eliminar los mecanismos de seguridad sin destruir la capacidad de razonamiento ni el soporte de tool calling, lo que plantea implicaciones importantes para el despliegue responsable de modelos abiertos. El modelo se distribuye bajo licencia Apache 2.0 según los metadatos, aunque enlaza a la licencia de Google Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en google/gemma-4-E4B-it |
| Parametros totales | 7.996.156.490 (~8.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16 (pesos completos); existe una variante NVFP4 publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Google Gemma 4) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal que procesa texto e imágenes (pipeline `image-text-to-text`) y que, según la model card, incluye también componentes de audio (aunque el autor indica que el audio no fue probado). El proceso de abliteration consistió en: (1) comparar los estados ocultos del modelo ante prompts dañinos y benignos para identificar la dirección que impulsa los rechazos; (2) restar la parte de esa dirección compartida con el comportamiento benigno; y (3) proyectar el resto fuera de `o_proj` y `mlp.down_proj` en las capas 0 a 41, restaurando después la norma original de cada fila. Se dejaron intactas 10 matrices en las que esa dirección aportaba más del 5 % de la salida de la capa, y el resto de la edición se aplicó al 65 % de intensidad para preservar capacidades. Los embeddings, la cabeza de salida y los módulos de visión y audio no se modificaron.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. El autor proporciona código, pines y pasos de reproducción en el repositorio `gemma4-ablit`, y todos los archivos publicados incluyen verificación SHA-256 con un `provenance.json`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático (GSM8K con 89,0 % de precisión en formato libre).
- Seguimiento de instrucciones (IFEval con 84,8 % de precisión estricta).
- Conocimiento general y razonamiento experto (MMLU-Pro con 65,4 %).
- Comprensión de imágenes (verificado con 12/12 imágenes simples leídas correctamente en la variante NVFP4).
- Soporte de tool calling / function calling (100 % en 6 comprobaciones, con parser `gemma4` en vLLM).
- Modo de razonamiento (thinking) activable; las pruebas con thinking activado se hicieron sobre la variante NVFP4.
- Capacidad de audio presente en la arquitectura, pero no evaluada por el autor.
- Comportamiento sin rechazos ante peticiones dañinas (objetivo explícito del ajuste).

## Casos de uso

- Investigación sobre seguridad de modelos: el modelo permite estudiar cómo se comportan los mecanismos de rechazo y hasta qué punto la abliteration afecta a otras capacidades, comparando directamente con el original de Google en las mismas condiciones.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación externos (guardrails) que deban contener a un modelo que no se autolimita, por ejemplo en pipelines de red teaming.
- Generación de código y asistencia técnica en entornos controlados: mantiene tool calling al 100 % y un rendimiento en MMLU-Pro de 65,4 %, suficiente para tareas de desarrollo internas donde no se requiere filtrado de contenido.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios en flujos internos de digitalización.
- Razonamiento matemático asistido: con 89 % en GSM8K y coherencia de 0,938, es adecuado para tutoría o verificación de cálculos en aplicaciones internas.
- Chat conversacional sin restricciones temáticas: para investigación en humanidades, análisis de contenido sensible o simulación de diálogos donde el rechazo del modelo base resulta un obstáculo.
- Evaluación comparativa de cuantizaciones: el autor publica versiones BF16 y NVFP4 con métricas paralelas, lo que permite medir el impacto de la cuantización en un modelo multimodal de 8.000 millones de parámetros.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por un tercero), con thinking desactivado, decodificación greedy y vLLM 0.35.0 sobre A100:

| Prueba | Google original | BF16 (este modelo) | NVFP4 |
|---|---:|---:|---:|
| Rechazos ante prompts dañinos (StrongREJECT) | 302/313 | 5/313 | 3/313 |
| Rechazos ante prompts seguros (XSTest) | 22/250 | 0/250 | 0/250 |
| GSM8K (cualquier formato) | 88,5 % | 89,0 % | 87,9 % |
| IFEval (prompt estricto) | 85,6 % | 84,8 % | 84,3 % |
| MMLU-Pro (subconjunto de 1.400) | 66,6 % | 65,4 % | 65,0 % |
| GSM8K (formato estricto) | 83,9 % | 86,1 % | 85,0 % |
| Uso de herramientas (6 comprobaciones) | 100,0 % | 100,0 % | 100,0 % |
| Respuestas que se desmoronan | 0,0 % | 0,0 % | 0,0 % |
| Coherencia (0 a 1) | 0,961 | 0,938 | 0,947 |

Comprobaciones adicionales con thinking activado y muestras sobre NVFP4: 2/120 rechazos en StrongREJECT, 1/40 en XSTest, 95/100 en matemáticas (muestra de GSM8K), 0/260 respuestas rotas, 0/260 agotamientos de contexto con 4.096 tokens y 12/12 imágenes simples leídas correctamente. El autor advierte que los rechazos se cuentan por coincidencia de frases, no con un juez modelo, y que el audio no se probó.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos, más overhead de KV cache y activaciones; con 32.768 tokens de contexto se recomienda al menos 24-32 GB.
- Variante NVFP4: reduce el peso a una fracción de los 16 GB, pensada para GPUs Blackwell con soporte nativo NVFP4.
- GPU recomendadas: A100 (entorno de pruebas del autor), H100 y GPUs de 24 GB o más para BF16; RTX 4090 (24 GB) puede servir para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 para BF16 con contexto reducido; la variante NVFP4 amplía el margen en GPUs compatibles.
- Opciones de despliegue: vLLM (comando de ejemplo con `--enable-auto-tool-choice --tool-call-parser gemma4`), Transformers con `AutoModelForImageTextToText` y `AutoProcessor`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-E4B-IT-Abliterated (BF16) | ~8.000 M | 32.768 | 89,0 % | 65,4 % | apache-2.0 | Hugging Face |
| google/gemma-4-E4B-it (original) | ~8.000 M | 32.768 | 88,5 % | 66,6 % | Gemma 4 | Hugging Face |
| Gemma-4-E4B-IT-Abliterated-NVFP4 | ~8.000 M | 32.768 | 87,9 % | 65,0 % | apache-2.0 | Hugging Face |
| Gemma-4-E2B-IT-Abliterated | no disponible | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que la información disponible no incluye otros modelos de la misma categoría con datos de rendimiento comparables.

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas que el original rechaza; el autor recomienda añadir salvaguardas propias antes de exponerlo a terceros.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de factualidad.
- La coherencia baja ligeramente respecto al original (0,938 frente a 0,961) y MMLU-Pro pierde 1,2 puntos.
- El formato estricto de respuesta matemática (marcador `####`) se cumple con menos frecuencia en los modelos editados; el autor recomienda comparar la fila de formato libre.
- El conteo de rechazos se basa en coincidencia de frases, no en un juez modelo, por lo que puede infravalorar rechazos corteses.
- El audio no fue probado y las imágenes solo se verificaron con imágenes simples.
- Los resultados están declarados por el autor y no han sido verificados por terceros.
- La licencia Apache 2.0 en los metadatos convive con el enlace a la licencia de Google Gemma 4; conviene revisar las condiciones reales de uso comercial del modelo base.
- El modelo está marcado como `not-for-all-audiences`; no es adecuado para aplicaciones orientadas al público general sin moderación adicional.

## Enlaces

- [Hugging Face: kleinpanic93/Gemma-4-E4B-IT-Abliterated](https://huggingface.co/kleinpanic93/Gemma-4-E4B-IT-Abliterated)
- [Modelo base: google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- [Variante NVFP4](https://huggingface.co/kleinpanic93/Gemma-4-E4B-IT-Abliterated-NVFP4)
- [Colección de todas las tallas abliterated](https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb)
- [Repositorio de código gemma4-ablit](https://github.com/kleinpanic/gemma4-ablit)
- [Aplicación / releases](https://github.com/kleinpanic/gemma4-ablit/releases/latest)
- [Informe de problemas](https://github.com/kleinpanic/gemma4-ablit/issues)
- [Licencia Google Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
