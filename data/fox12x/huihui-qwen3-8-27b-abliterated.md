# Fox12x/Huihui-Qwen3.8-27B-abliterated

## Resumen

Huihui-Qwen3.8-27B-abliterated es una versión "abliterated" (sin rechazos) del modelo Qwen/Qwen3.8-27B, publicada por el usuario Fox12x y derivada del trabajo original de huihui-ai. La técnica de abliteration elimina las direcciones de activación asociadas a la negativa a responder, de modo que el modelo deja de rechazar peticiones que el modelo base sí declinaría. Es un derivado de tipo proof-of-concept, no un modelo entrenado desde cero.

El modelo conserva la arquitectura multimodal del Qwen3.8-27B original (pipeline image-text-to-text, arquitectura qwen3_5), con 27.781.427.952 parámetros totales según los pesos en safetensors y un repositorio de 55,6 GB. La modificación se aplica únicamente sobre las capas 18 a 51; las 15 primeras capas, el módulo MTP (multi-token prediction) y el codificador visual permanecen intactos, según indica la model card.

Su relevancia es acotada: se trata de un experimento de eliminación de rechazos sobre un modelo grande con capacidades de visión, útil para investigación sobre alineación y para casos donde los filtros del modelo base resultan demasiado restrictivos. No dispone de descargas ni likes en el momento de la consulta, y la información publicada sobre entrenamiento, benchmarks e idiomas es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5), pipeline image-text-to-text; incluye módulo MTP |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existe variante Ollama en huihui_ai/Qwen3.8-abliterated) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal que procesa imagen y texto (image-text-to-text) e incorpora un módulo MTP (multi-token prediction), habitual en la familia Qwen para decodificación especulativa. Sobre esa base, el autor aplica abliteration: una intervención sobre las activaciones internas para suprimir la dirección que gobierna los rechazos, sin reentrenamiento supervisado ni RLHF adicional. La model card describe el método como una implementación "cruda" de prueba de concepto basada en remove-refusals-with-transformers, sin emplear TransformerLens.

La actualización más reciente limita la ablación a las capas 18 a 51 (anteriormente se ablacionaban desde la capa 16, conservando las 15 primeras). Las 15 capas iniciales, el módulo MTP y el componente visual no han sido modificados, con el objetivo declarado de preservar mejor el rendimiento del modelo original. No se publican datos sobre tokens de entrenamiento, composición del dataset ni procesos de alineación adicionales, ya que el derivado no introduce entrenamiento nuevo más allá de la intervención sobre pesos.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (image-text-to-text): el codificador visual no ha sido modificado, por lo que se mantienen las capacidades de comprensión de imágenes del original.
- Razonamiento y matemáticas: presumiblemente conservadas del modelo base, aunque sin benchmarks publicados que lo confirmen.
- Generación de código: capacidad esperable del modelo base, no verificada en la información disponible.
- Modo "thinking": la model card hace referencia a etiquetas think en el código de ejemplo, lo que sugiere soporte de razonamiento explícito heredado del base.
- Tool calling / function calling: no confirmado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información proporcionada.
- Multilingüismo: no disponible.
- Supresión de rechazos: el modelo no declina peticiones que el base rechazaría, que es precisamente el objetivo de la ablación.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo la eliminación de la dirección de rechazo afecta al comportamiento del modelo en las capas 18-51, comparándolo con el base sin modificar.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación externos frente a un modelo que no se autocensura, verificando que las salvaguardas del pipeline (no del modelo) funcionan.
- Análisis de capacidades multimodales tras abliteration: al conservarse el codificador visual intacto, sirve para medir si la supresión de rechazos degrada la comprensión de imágenes en tareas de descripción o VQA.
- Generación de texto creativo sin restricciones temáticas: para proyectos de ficción o guion donde los filtros del base resultan limitantes, siempre con revisión humana y cumplimiento legal.
- Prototipado de asistentes conversacionales de dominio cerrado: con contexto multi-turno, aunque la longitud de contexto no está documentada y debe medirse empíricamente.
- Estudio de decodificación especulativa con MTP: al mantenerse el módulo MTP sin ablacionar, permite evaluar el rendimiento de la predicción multi-token en un modelo de 27,8 mil millones de parámetros.
- Reproducción de experimentos de abliteration: el autor documenta la revisión anterior (d42ca89) para comparar versiones con y sin ablación de las capas 16-17.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para pesos (27,78 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda 64-80 GB.
- Cuantización a 8 bits: en torno a 28-30 GB de VRAM, viable en una A100 40 GB o H100.
- Cuantización a 4 bits: en torno a 14-16 GB, potencialmente ejecutable en una RTX 4090 (24 GB) con margen limitado.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 para 4 bits.
- Consumer GPU: solo con cuantización agresiva (4 bits) y posible descarga parcial a CPU; no cabe en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (documentado en la model card con `AutoModelForCausalLM` y `trust_remote_code=True`), Ollama mediante `huihui_ai/Qwen3.8-abliterated`, y previsiblemente vLLM y llama.cpp si se generan pesos GGUF, aunque no se confirman en la información disponible.
- Latencia y throughput: no disponibles; el código de ejemplo incluye métricas de tiempo hasta el primer token y tokens por segundo, pero no se publican valores medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Fox12x/Huihui-Qwen3.8-27B-abliterated | 27,78 B | no disponible | imagen-texto | apache-2.0 | Derivado abliterated, capas 18-51 modificadas |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | imagen-texto | apache-2.0 | Modelo original con alineación intacta |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27,78 B | no disponible | imagen-texto | apache-2.0 | Versión abliterated de referencia del mismo base |
| Otros derivados abliterated de la familia Qwen | variable | no disponible | texto o imagen-texto | variable | No se dispone de datos comparativos verificados |

No se dispone de benchmarks comparativos publicados para establecer diferencias de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo base, lo que implica que puede generar contenido dañino, ilegal o inseguro sin filtro propio; es imprescindible moderación externa en producción.
- Es un proof-of-concept "crudo": no hay garantía de que la supresión de rechazos sea completa ni de que no degrade otras capacidades.
- La ablación de las capas 18-51 puede afectar a razonamiento, coherencia o calidad en tareas complejas; no se han publicado evaluaciones que cuantifiquen el impacto.
- Riesgo elevado de alucinación, como en cualquier LLM, agravado por la ausencia de benchmarks que validen el comportamiento tras la modificación.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- Longitud de contexto no disponible; debe medirse antes de diseñar aplicaciones con ventanas largas.
- Licencia apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad legal sobre el contenido generado y sobre el cumplimiento de normativas aplicables.
- El repositorio no registra descargas ni validación comunitaria; conviene verificar la integridad de los pesos antes de desplegarlos.
- El autor indica que el módulo MTP y el componente visual no fueron modificados, pero no aporta métricas de que su comportamiento sea idéntico al del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fox12x/Huihui-Qwen3.8-27B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión de referencia de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Repositorio del método de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Variante Ollama: https://ollama.com/huihui_ai/Qwen3.8-abliterated
- Repositorio de Ollama: https://github.com/ollama/ollama/releases
