# huihui-ai/Huihui-DeepSeek-V4.1-Flash-1214-abliterated-GGUF

## Resumen

Huihui-DeepSeek-V4.1-Flash-1214-abliterated-GGUF es una versión sin mecanismos de rechazo (abliterated) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por huihui-ai. El modelo base es una arquitectura MoE de aproximadamente 196,6 mil millones de parámetros totales, con soporte de entrada de imagen y texto (pipeline image-text-to-text), y esta ficha distribuye únicamente variantes cuantizadas en formato GGUF.

El autor elimina las negativas del modelo mediante abliteración sobre las capas 8 a 28 (indexadas desde 0), sin tocar la parte de expertos. Adicionalmente, el repositorio incluye un parche (patch-unsloth) que permite aplicar la abliteración sobre cuantizaciones GGUF ya existentes de Unsloth (de UD-IQ1_S a UD-Q4_K_XL), ISTA-DASLab (GSQ-RCO) y peasantsmith (Maya), lo que reduce drásticamente el espacio de almacenamiento frente a generar variantes propias.

Es relevante ahora por su carácter experimental: ofrece a investigadores una forma reproducible de estudiar el comportamiento de modelos MoE multimodales sin filtros de seguridad y de evaluar el impacto de la abliteración en cuantizaciones de baja precisión, aunque el propio autor advierte que no está pensado para producción ni para aplicaciones públicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, multimodal image-text-to-text |
| Parametros totales | 196.613.849.600 (196,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (según el ejemplo de llama-cli con `-c 262144`) |
| Tipos de cuantizacion | GGUF; incluye variantes Unsloth (UD-IQ1_S a UD-Q4_K_XL), ISTA-DASLab (GSQ-RCO) y peasantsmith (Maya); también mezcla de precisión (mixed-precision) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); repositorio de 3.305,6 GB |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de DeepSeek con ~196,6 mil millones de parámetros totales y capacidad multimodal (procesa imagen y texto). Sobre él, huihui-ai aplica una abliteración —una técnica de edición de pesos que proyecta fuera las direcciones asociadas a negativas— limitada a las capas 8–28 en indexación 0, sin ablacionar la parte de expertos. La implementación es calificada por el autor como una prueba de concepto "cruda" que no usa TransformerLens, basada en remove-refusals-with-transformers.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Sí se documenta la existencia de un parche denominado patch-unsloth que permite aplicar la abliteración a cuantizaciones GGUF de terceros (Unsloth, ISTA-DASLab y Maya), preservando las ventajas de esos esquemas de cuantización en lugar de redescargar todo el modelo.

## Capacidades

- Generación de texto y conversación multiturno.
- Procesamiento de imagen y texto: el pipeline es image-text-to-text, por lo que admite entradas visuales junto con texto.
- Razonamiento y generación de código (heredados del modelo base).
- Capacidad multimodálica combinada con ventanas de contexto muy largas (hasta ~262K tokens según el ejemplo de llama-cli).
- Cuantización agresiva (hasta IQ1_S) que permite ejecutar un MoE de 196,6 B en hardware de consumo reducido, con pérdida de calidad variable.
- No existe evidencia en la información disponible de tool calling, function calling o modo de razonamiento extendido específico; deben verificarse en el modelo base.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo afecta la abliteración a la distribución de respuestas y evaluar qué capas concentran los mecanismos de rechazo en un MoE multimodal.
- Evaluación de cuantizaciones de baja precisión: permite comparar variantes IQ1_S, IQ4_K_XL y GSQ-RCO sobre un mismo modelo abliterado para medir degradación de calidad y de comportamiento.
- Experimentación con visión y texto en local: al ser una arquitectura image-text-to-text, puede probarse la descripción de imágenes, el OCR aproximado y la respuesta a preguntas sobre documentos en entornos controlados.
- Benchmarking de pipelines de cuantización mixta: el parche patch-unsloth permite replicar experimentos con distintas herramientas (Unsloth, ISTA-DASLab, Maya) partiendo de los mismos pesos.
- Pruebas de contexto largo: con 262K tokens puede evaluarse el coste de memoria y la degradación de la atención en contextos de gran longitud sobre hardware limitado.
- Ambientes de laboratorio para jailbreak/red teaming: al no incluir salvaguardas, resulta útil para entrenar y evaluar detectores de contenido sensible en pipelines de moderación.
- Estudio de eficiencia de MoE cuantizados: permite medir throughput y VRAM con distintos backends (llama.cpp) en GPUs de consumo, caracterizando el comportamiento de un modelo de 196,6 B con pesos de baja precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. Las variantes IQ1_S/IQ1_M permiten inferencia teórica en ~25–35 GB de VRAM/offload, mientras que UD-Q4_K_XL ronda los 100–110 GB; los valores exactos no se especifican en la información disponible.
- GPUs recomendadas: para las variantes grandes, H100/H200 o A100 de 80 GB (posiblemente en paralelo); para las muy bajas, una RTX 4090 de 24 GB con offload a CPU o mixto.
- Cabe en GPU de consumo: posible en RTX 3090/4090 (24 GB) con cuantizaciones IQ1 o IQ2 y offload parcial; requiere revisar la memoria total del sistema.
- Opciones de despliegue: llama.cpp (documentado en la model card con llama-cli), soporte genérico de transformers por pipeline, y compatibilidad razonable con servidores compatibles con GGUF (por ejemplo, vLLM o TGI para variantes no cuantizadas, no documentadas aquí).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-DeepSeek-V4.1-Flash-1214-abliterated-GGUF | ~196,6 B (MoE) | ~262K | MIT | GGUF en HF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | ~196,6 B (MoE) | no disponible | no disponible | HF |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | ~196,6 B (MoE) | no disponible | no disponible | GGUF en HF |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | ~196,6 B (MoE) | no disponible | no disponible | GGUF en HF |

La diferencia clave frente a las alternativas es que esta ficha aplica abliteración (capas 8–28) sobre el modelo base, mientras que las demás mantienen las salvaguardas originales. No hay datos de benchmarks ni de parámetros activos disponibles para estas variantes.

## Limitaciones y advertencias

- Seguridad reducida: el modelo ha eliminado mecanismos de rechazo, por lo que puede generar contenido sensible, controvertido o inapropiado; se recomienda supervisión humana.
- No apto para todos los públicos: no debe usarse en aplicaciones públicas, con menores ni en contextos que exijan alta seguridad.
- Cuantizaciones muy bajas (IQ1_S, IQ1_M) pierden calidad y producen más avisos o artefactos, según la nota del autor.
- La abliteración solo afecta a las capas 8–28 sin tocar expertos; el efecto puede ser irregular y no garantiza comportamiento consistente entre variantes cuantizadas.
- Licencia MIT, pero el autor recomienda uso exclusivamente de investigación y pruebas en entornos controlados; la responsabilidad legal y ética recae en el usuario.
- Riesgo de alucinación: no hay evaluación específica del modelo; por su naturaleza experimental y su cuantización, el riesgo puede ser mayor.
- Idiomas soportados no documentados: no se garantiza calidad multilingüe, particularmente en castellano.
- Sin salvaguardas por defecto: huihui.ai declara no responsabilizarse del uso.

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4.1-Flash-1214-abliterated-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Cuantizaciones ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Cuantizaciones Maya: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF
- Parche patch-unsloth: https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4.1-Flash-1214-abliterated-GGUF/tree/main/patch-unsloth
- Herramienta de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación Unsloth: https://unsloth.ai/docs/models/DeepSeek-V4.1-Flash-1214
- Ko-fi de huihui-ai: https://ko-fi.com/huihuiai
