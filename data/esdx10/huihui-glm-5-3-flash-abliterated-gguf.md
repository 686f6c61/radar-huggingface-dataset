# esdx10/Huihui-GLM-5.3-Flash-abliterated-GGUF

## Resumen

Huihui-GLM-5.3-Flash-abliterated-GGUF es una versión cuantizada en formato GGUF del modelo GLM-5.3-Flash de zai-org, a la que se ha aplicado una técnica de "abliteration" para eliminar los mecanismos de rechazo (refusals) del modelo original. El repositorio lo publica el usuario esdx10, aunque la model card atribuye el trabajo a huihui-ai y los ficheros GGUF provienen de la cuantización de unsloth. El modelo base tiene 320.759.404.382 parámetros (aproximadamente 320,8 mil millones), lo que lo sitúa en la categoría de modelos de gran escala, y el repositorio ocupa 200,9 GB.

La relevancia de esta ficha radica en que combina dos características poco habituales: por un lado, es un modelo multimodal de tipo image-text-to-text (según el pipeline declarado) con soporte para inglés y chino; por otro, ha sido modificado para reducir las negativas de seguridad, lo que lo hace útil para investigación sobre alineación y para escenarios donde se requiere explorar los límites del modelo. La abliteración se aplicó únicamente a las capas 15 a 35 (indexación base 0), dejando el resto de capas y todos los módulos de expertos sin modificar.

El modelo se distribuye bajo licencia MIT y está pensado, según las advertencias del propio autor, para uso experimental y de investigación, no para producción ni aplicaciones públicas sin supervisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con módulos de expertos (MoE, inferido por la mención a "expert modules" en la model card); arquitectura exacta no disponible |
| Parametros totales | 320.759.404.382 (~320,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (según el ejemplo de ejecución con `-c 262144`) |
| Tipos de cuantizacion | GGUF con cuantizaciones UD (Unsloth Dynamic), incluida UD-Q4_K_XL; resto de variantes no disponible |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

La model card indica que el modelo base es zai-org/GLM-5.3-Flash y que la versión publicada aquí es una cuantización GGUF derivada de unsloth/GLM-5.3-Flash-GGUF. La mención explícita a "expert modules" y a capas numeradas (15 a 35) confirma que se trata de una arquitectura con mezcla de expertos (MoE), aunque no se detallan el número de expertos, la dimensión de los mismos ni el número exacto de parámetros activos por token.

El proceso de abliteración se aplicó únicamente sobre las capas 15 a 35 en indexación base 0, dejando intactas el resto de capas y todos los módulos de expertos. La técnica empleada es la descrita en el repositorio remove-refusals-with-transformers de Sumandora, que el propio autor califica como una implementación "cruda" y de prueba de concepto. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidad de entrada multimodal.
- Razonamiento y generación de código: capacidades heredadas del modelo base GLM-5.3-Flash, aunque no se detallan en la model card.
- Soporte de conversaciones multi-turno con contexto largo de hasta 262.144 tokens.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Modo "uncensored": la abliteración reduce los rechazos del modelo, permitiendo respuestas que el modelo original bloquearía.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un LLM cuando se eliminan parcialmente sus mecanismos de rechazo, comparando las capas 15-35 abliteradas frente al modelo base. Es adecuado porque la abliteración es selectiva y documentada.
- Evaluación de robustez de filtros de contenido: investigadores pueden usar el modelo para generar casos adversarios y probar sistemas de moderación propios, aprovechando que el modelo produce contenido que el original rechazaría.
- Análisis de sesgos y comportamiento en modelos MoE de gran escala: al conservar intactos los módulos de expertos, permite estudiar cómo la abliteración de capas concretas afecta a la coherencia y a la distribución de respuestas.
- Procesamiento multimodal en entornos controlados: el pipeline image-text-to-text permite experimentar con descripción de imágenes y diálogo sobre imágenes en inglés y chino, siempre en entornos de laboratorio.
- Generación de texto en chino e inglés con contexto largo: los 262.144 tokens de ventana permiten tareas de resumen de documentos extensos o análisis de conversaciones largas, aunque el uso debe limitarse a entornos de prueba.
- Pruebas de despliegue con llama.cpp: el modelo sirve para validar la integración de GLM-5.3-Flash en llama.cpp (con el soporte oficial reciente) y para medir rendimiento de cuantizaciones UD en hardware concreto.
- Experimentación con cuantizaciones dinámicas de Unsloth: útil para comparar la calidad de UD-Q4_K_XL frente a otras cuantizaciones en un modelo de 320,8 mil millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 320,8 mil millones de parámetros, una cuantización Q4 requiere del orden de 160-180 GB de memoria, aunque el dato exacto no está en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo, se requiere hardware de clase centro de datos (múltiples A100/H100 o similar), pero no se confirma en la ficha.
- ¿Cabe en consumer GPU? No disponible en la información proporcionada; por el tamaño (320,8 mil millones de parámetros y repo de 200,9 GB) no es viable en una GPU de consumo individual.
- Opciones de despliegue: llama.cpp (soporte oficial reciente para GLM-5.3-Flash), con el PR de unslothai/llama.cpp (rama glm5next/upstream). Ejemplo de la model card: `llama-cli -m huihui-ai/Huihui-GLM-5.3-Flash-abliterated-GGUF/UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00001-of-00006.gguf -c 262144`. Otras opciones (vLLM, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Nota de descarga: la model card indica que solo es necesario descargar el primer fichero de cada versión cuantizada, ya que se actualizó el primer fichero de cada una.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-GLM-5.3-Flash-abliterated-GGUF (este) | ~320,8 mil millones | 262.144 | MIT | GGUF en HF | Abliterado en capas 15-35; multimodal |
| zai-org/GLM-5.3-Flash (base) | ~320,8 mil millones (según base_model) | no disponible | no disponible | HF | Modelo original sin abliterar |
| unsloth/GLM-5.3-Flash-GGUF | ~320,8 mil millones | no disponible | no disponible | GGUF en HF | Cuantizaciones originales de Unsloth |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad se ha reducido significativamente, por lo que puede generar contenido inapropiado. El autor recomienda revisar rigurosamente las salidas.
- No apto para todas las audiencias: las salidas pueden ser inapropiadas para entornos públicos, usuarios menores de edad o aplicaciones que requieran alta seguridad.
- Responsabilidad legal y ética: el usuario debe asegurarse de cumplir las leyes locales y los estándares éticos; el autor declina responsabilidad por las consecuencias.
- Uso recomendado solo para investigación, pruebas o entornos controlados; se desaconseja su uso directo en producción o en aplicaciones comerciales de cara al público.
- Se recomienda monitorización en tiempo real y revisión manual de las salidas.
- Sin garantías de seguridad por defecto: el modelo no ha pasado por una optimización de seguridad rigurosa.
- La abliteración es parcial (solo capas 15-35), por lo que el comportamiento puede ser inconsistente: algunas capas mantienen los mecanismos de rechazo originales.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- La técnica de abliteración se describe como "cruda" y de prueba de concepto, lo que implica posibles degradaciones de calidad o coherencia no cuantificadas.
- Licencia MIT: permite uso comercial según la licencia, pero las advertencias del autor desaconsejan el uso comercial directo sin supervisión.
- No se dispone de información sobre sesgos específicos, tasas de alucinación ni evaluación de calidad tras la abliteración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esdx10/Huihui-GLM-5.3-Flash-abliterated-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Técnica de abliteración (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- PR de llama.cpp de unslothai (rama glm5next/upstream): https://github.com/unslothai/llama.cpp/tree/glm5next/upstream
- Ko-fi de huihui-ai: https://ko-fi.com/huihuiai
