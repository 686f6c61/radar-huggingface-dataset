# Kakwhfhe/Huihui-Qwen4-35B-A3B-abliterated

## Resumen

Huihui-Qwen4-35B-A3B-abliterated es una variante "abliterated" (sin rechazos) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario Kakwhfhe en Hugging Face, partiendo del trabajo previo de huihui-ai, y aplica la tecnica de abliteration para eliminar los comportamientos de rechazo del modelo base sin reentrenar. El pipeline declarado es image-text-to-text, por lo que hereda capacidades de vision y lenguaje del modelo original.

El modelo base Qwen4-35B-A3B es una arquitectura MoE (mezcla de expertos) con 35B parametros nominales y 3B activos por token, aunque el checkpoint en safetensors declara 56.823.261.843 parametros totales reales (incluyendo componentes de vision y embeddings). El repositorio ocupa 136,5 GB en bfloat16 y esta pensado para despliegue con transformers y trust_remote_code.

La relevancia de esta ficha es doble: por un lado documenta un modelo derivado de una familia muy reciente (Qwen4) con licencia Apache 2.0; por otro, advierte de que se trata de una modificacion de terceros, sin benchmarks publicados ni garantias de calidad, y con implicaciones eticas y de cumplimiento importantes por la eliminacion de rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), vision + lenguaje |
| Parametros totales | 56.823.261.843 (segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (nominal, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16, float16, float32 (carga via transformers); GGUF no confirmado en el repo; existe variante Ollama `huihui_ai/Qwen4-abliterated` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 136,5 GB) + parches en `abliterated-patch-all` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) y torre de vision, con pipeline image-text-to-text. El nombre indica 35B parametros totales y 3B activos, aunque el recuento real del checkpoint es de 56,8B parametros, probablemente por incluir el encoder visual y embeddings. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada.

La modificacion consiste en abliteration: se identifican direcciones de activacion asociadas a rechazos y se proyectan fuera de los pesos. Segun la model card, solo se ablacionan las capas 3 a 31 (indexadas desde 0) de las 40 capas del modelo (0-39), y se incluyen parches en `abliterated-patch-all` para ajustar la intensidad de la ablacion manualmente. Es una implementacion "cruda" de prueba de concepto basada en `remove-refusals-with-transformers`, sin TransformerLens. No hay datos sobre entrenamiento adicional tras la ablacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto combinados (image-text-to-text), heredado del modelo base.
- Razonamiento y respuesta a instrucciones del Qwen4 base (sin datos especificos de benchmarks).
- Eliminacion de rechazos: responde a peticiones que el modelo base rechazaria, por diseno.
- Soporte de etiquetas think para modo de razonamiento (segun el codigo de ejemplo de la model card).
- Tool calling / function calling: no confirmado en la informacion disponible (probable herencia del base, sin verificar).
- Capacidades de agente multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles en la ficha.
- Ajuste manual de la fuerza de ablacion mediante parches por capas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como la abliteration afecta al comportamiento de rechazo y a la calidad general, comparando capas ablacionadas frente al base.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion y clasificadores de contenido frente a modelos sin rechazos.
- Analisis de sesgos y toxicidad en entornos controlados de laboratorio, midiendo que respuestas emergen al eliminar los rechazos.
- Prototipado de asistentes multimodales sin restricciones de rechazo en entornos de investigacion cerrados, con supervision humana.
- Generacion de descripciones de imagen y dialogos sobre imagenes en pipelines experimentales, aprovechando el pipeline image-text-to-text.
- Pruebas de red teaming internas: generar respuestas adversarias para entrenar defensas y filtros en produccion.
- Experimentacion con ajuste de ablacion por capas para estudiar el compromiso entre utilidad y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 114 GB solo para pesos (56,8B x 2 bytes), mas overhead de activaciones y cache KV; el repo completo ocupa 136,5 GB.
- VRAM estimada en float16: similar a bfloat16 (~114 GB).
- No cabe en una GPU consumer individual en precision completa; requiere multi-GPU o cuantizacion agresiva.
- GPU recomendadas: multiples A100 80GB o H100 80GB para bfloat16; configuraciones de 2x80GB como minimo practico.
- En consumer GPU (RTX 4090 24GB) solo seria viable con cuantizacion de 4 bits o inferior y offload a CPU, con latencia alta; no confirmado en el repo.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`; Ollama mediante `huihui_ai/Qwen4-abliterated`; vLLM, TGI y llama.cpp no confirmados para este checkpoint.
- Latencia y throughput: no disponibles; el codigo de ejemplo incluye medicion de tokens por segundo y latencia del primer token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Variante sin rechazos, sin benchmarks |
| Qwen/Qwen4-35B-A3B | 35B nominales / 3B activos | no disponible | Apache 2.0 | Modelo base oficial, con alineacion |
| Otras variantes abliterated de huihui-ai | variable | no disponible | variable | Mismo metodo de ablacion sobre otros bases |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin rechazos: puede generar contenido danino, ilegal o inseguro; no apto para produccion sin filtros externos.
- Modificacion de terceros no oficial: no validada por Alibaba Qwen; calidad y coherencia pueden degradarse respecto al base.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni tareas multimodales.
- Ablacion parcial (capas 3-31): el comportamiento de rechazo puede persistir o reaparecer de forma inconsistente.
- Riesgo elevado de alucinacion y de respuestas erroneas en dominios sensibles.
- Idiomas soportados y contexto no documentados; no asumir capacidades multilingues o de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento legal y etico del contenido generado recae en el desplegador.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; revisar antes de usar.
- El directorio `abliterated-patch-all` contiene parches que no se cargan directamente; no confundir con pesos ejecutables.

## Enlaces

- Hugging Face: https://huggingface.co/Kakwhfhe/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Metodo de ablacion: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- README de parches: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/blob/main/abliterated-patch-all/README-safetensors-patch.md
