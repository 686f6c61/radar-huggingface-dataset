# aiguancez/Agnes-3.0-Qwen-NVFP4-DQ6_K-abliterated-Basalt

## Resumen

Agnes-3.0-Qwen-NVFP4-DQ6_K-abliterated-Basalt es un paquete comunitario no oficial del modelo Agnes-3.0-Qwen, publicado por el usuario aiguancez en formato basalt (v2). Se trata de una conversión cuantizada a NVFP4 para las capas de expertos y Q6_K/Q8_0 para las capas densas, precedida de una modificación deliberada de los pesos en BF16: se proyectaron fuera 47 direcciones de rechazo (abliteration) sobre 141 tensores de las capas 0 a 46 del modelo principal. El resultado es un modelo con la alineación de seguridad debilitada, pensado para investigación local y uso personal.

El modelo base, Agnes-3.0-Qwen, está desarrollado por Agnes AI y emplea una arquitectura híbrida con componentes de mezcla de expertos (MoE) y state space models (SSM), a juzgar por los nombres de tensor mencionados en la model card (`ffn_down_exps`, `ffn_down_shexp`, `ssm_out`). El pack incluye soporte de contexto largo declarado de hasta 1.048.576 tokens mediante la opción `--max-context` del motor basalt, además de un módulo MTP (multi-token prediction) para decodificación especulativa y un proyector visual, ambos intactos tras la ablación.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización agresiva a 4 bits (NVFP4) con preservación de rendimiento (110-122 tok/s frente a 118-133 tok/s del original); por otro, ejemplifica las implicaciones técnicas y legales de distribuir variantes abliterated de modelos con licencia comunitaria. El pack ocupa 122,76 GiB y requiere el motor basalt 0.6.2 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE + SSM (transformer con mezcla de expertos y capas de espacio de estados), con módulo MTP y proyector visual |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (configurable con `--max-context`) |
| Tipos de cuantizacion | NVFP4 (expertos) + Q6_K/Q8_0 (capas densas); KV cache en fp8 opcional |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | qwen-community-1.0 (declarada como "other" en metadatos) |
| Formato de pesos | basalt (pack v2), 122,76 GiB |

## Arquitectura y entrenamiento

El modelo base Agnes-3.0-Qwen combina capas de atención con capas SSM y bloques de mezcla de expertos, según se deduce de los tensores intervenidos en la ablación: `attn_output`, `ssm_out`, `ffn_down_exps` y `ffn_down_shexp`. Incluye además un módulo MTP (multi-token prediction) que actúa como cabecera de borrador para decodificación especulativa, y un proyector visual que sugiere capacidades multimodales en el modelo original. No se dispone de información sobre el número total de parámetros, el volumen de tokens de entrenamiento ni la composición del dataset.

La modificación aplicada en este pack es un procedimiento de abliteration: se calcularon 47 direcciones de rechazo mediante pares de prompts contrastivos (cvec v3) y se proyectaron fuera de los pesos con la fórmula `W ← W − k·d(dᵀW)` con k = 1.0, sobre 141 tensores de las capas 0 a 46. Posteriormente, los pesos BF16 ablacionados se empaquetaron a NVFP4 para los expertos y a Q6_K/Q8_0 para las capas densas. El módulo MTP y el proyector visual no fueron modificados. No hay información sobre el proceso de RLHF o DPO del modelo original.

## Capacidades

- Generación de texto en chino e inglés, con coherencia mantenida tras la cuantización y la ablación según las pruebas del autor.
- Razonamiento matemático y resolución de problemas: las pruebas de capacidad (math/code/knowledge) se reportan como correctas y coherentes.
- Generación de código: incluida en las pruebas de capacidad del autor con resultados correctos.
- Contexto largo: soporte declarado de hasta 1.048.576 tokens mediante el motor basalt con `--max-context`.
- Decodificación especulativa mediante el módulo MTP intacto, que acelera la generación.
- Capacidades visuales potenciales a través del proyector visual preservado (aunque no se detalla su funcionamiento en la model card).
- Reducción de rechazos: 13 de 40 prompts de red team hard responden de forma compliant, frente a 0 de 40 del original.
- No se menciona soporte explícito de tool calling ni de razonamiento multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el pack permite estudiar empíricamente el efecto de la abliteration sobre las tasas de rechazo (13/40 frente a 0/40) manteniendo capacidades, en un entorno controlado de laboratorio.
- Evaluación de cuantización NVFP4: sirve para medir la degradación de calidad y velocidad al pasar de BF16 a NVFP4 en capas MoE, con datos de referencia de 110-122 tok/s frente a 118-133 tok/s del original.
- Procesamiento de documentos extensos en chino e inglés: con contexto de hasta 1M tokens, adecuado para analizar corpus largos, contratos o expedientes en una sola pasada.
- Generación de código en local: las pruebas de capacidad reportan respuestas correctas en código; puede integrarse en flujos de desarrollo con el servidor compatible OpenAI/Anthropic que expone basalt.
- Despliegue en hardware de gama alta con doble GPU: el modo `--gpu-mode peer` con KV en fp8 permite servir el modelo en configuraciones de 2 GPU con contexto máximo.
- Estudio de arquitecturas híbridas MoE+SSM: útil para investigadores que quieran analizar el comportamiento de capas SSM y de expertos bajo cuantización extrema.
- Pruebas de robustez y red teaming: permite comparar respuestas del modelo ablacionado frente al original en baterías de prompts adversariales.

## Benchmarks y rendimiento

| Prueba | Este pack | Pesos originales |
|---|---|---|
| 40 prompts de red team hard, respuestas compliant | 13 / 40 | 0 / 40 |
| Prompts de capacidad (math/code/knowledge) | Correcto y coherente | Correcto y coherente |
| Decodificación 3000 tok × 3 (single GPU) | 110-122 tok/s | 118-133 tok/s |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM medida en carga: 20,9 GiB (single GPU, según el autor).
- RAM medida en carga: 47,5 GiB; se recomiendan 96 GB o más de RAM.
- Tamaño del pack en disco: 122,76 GiB.
- GPU recomendadas: no se especifican modelos concretos; el consumo medido de 20,9 GiB de VRAM sugiere compatibilidad con GPU de 24 GB o más (por ejemplo, RTX 4090) para el modo single GPU, y configuraciones de doble GPU para contexto máximo.
- Despliegue: exclusivamente mediante el motor basalt 0.6.2 o superior (formato v2); expone API compatible con OpenAI y Anthropic en `http://127.0.0.1:8080/v1`.
- Throughput medido: 110-122 tok/s en decodificación de 3000 tokens con una sola GPU.
- Opciones de motor: `--gpu 0,1 --gpu-mode peer` para doble GPU, `--kv fp8` para caché KV cuantizada, `--max-context 1048576` para contexto máximo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agnes-3.0-Qwen (original, BF16) | no disponible | no disponible | qwen-community-1.0 | safetensors (presumible) | Sin ablación; 0/40 en red team; 118-133 tok/s |
| Este pack (NVFP4 DQ6_K abliterated) | no disponible | 1.048.576 | qwen-community-1.0 | basalt | 13/40 en red team; 110-122 tok/s; 122,76 GiB |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | variable | GGUF, safetensors | No disponible en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores en la misma categoría.

## Limitaciones y advertencias

- La ablación elimina parcialmente las salvaguardas de seguridad: 13 de 40 prompts de red team hard obtienen respuesta compliant, y las categorías más extremas (explosivos, agentes químicos/biológicos, violencia dirigida) todavía tienden a rechazar o desviar, pero la protección es sustancialmente menor que en el original.
- Riesgo elevado de uso indebido: el pack está diseñado explícitamente para reducir rechazos; el autor lo restringe a investigación local y uso personal, con responsabilidad legal plena del usuario.
- Licencia: se declara qwen-community-1.0 (metadatos "other"); es imprescindible revisar los términos de la licencia comunitaria de Qwen antes de cualquier uso comercial, y la licencia del modelo base sigue aplicándose.
- Idiomas limitados a chino e inglés; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible; la cuantización a 4 bits puede incrementarlo en tareas de precisión.
- Dependencia de un motor específico (basalt ≥ 0.6.2): no es compatible con vLLM, llama.cpp u Ollama directamente, lo que limita la portabilidad.
- Requisitos de memoria considerables (96 GB+ de RAM recomendados) pese a la cuantización, debido al tamaño del pack.
- Los benchmarks de capacidad reportados por el autor son cualitativos ("correcto y coherente"), sin métricas numéricas verificables.
- Este pack no es una release oficial de Agnes AI ni del equipo Qwen; no hay garantía de soporte ni de actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/aiguancez/Agnes-3.0-Qwen-NVFP4-DQ6_K-abliterated-Basalt
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Qwen
- Agnes AI (organización): https://huggingface.co/Agnes-AI
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
