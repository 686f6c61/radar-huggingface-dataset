# bowmanslayer/Qwen4-35B-A3B-Uncensored-W4A16

## Resumen

Qwen4-35B-A3B-Uncensored-W4A16 es un derivado del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario bowmanslayer en Hugging Face. Se trata de una version "abliterated" o "uncensored" del modelo base, es decir, un ajuste fino disenado para eliminar los mecanismos de rechazo y las restricciones de seguridad del modelo original, combinado con una cuantizacion W4A16 (pesos en int4, activaciones en fp16) realizada con compressed-tensors para su despliegue eficiente en vLLM.

El modelo conserva la arquitectura MoE (mixture of experts) del Qwen4-35B-A3B original, con 56.800 millones de parametros totales segun los pesos en safetensors, de los cuales aproximadamente 3.000 millones estarian activos por token (la nomenclatura A3B indica 3B activos). El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de vision y lenguaje heredadas del modelo base.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo multimodal MoE de gran tamano, una cuantizacion int4 optimizada para GPUs Ampere (etiqueta rtx-3090), y una modificacion de alineamiento que elimina las salvaguardas del modelo original. Esto lo hace atractivo para investigacion sobre seguridad y alineamiento, pero problematico para despliegues en produccion con requisitos de moderacion. El acceso esta restringido (gated) en Hugging Face y requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), familia Qwen4 |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | ~3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos int4, activaciones fp16), compatible con compressed-tensors y fp8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, int4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 56.800 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso de tamano equivalente. El pipeline image-text-to-text indica que integra un codificador visual para tareas de comprension de imagenes junto con texto, aunque no se dispone de detalles sobre el numero de capas, dimension del hidden state, numero de expertos ni estrategia de enrutamiento en la informacion proporcionada.

El proceso de entrenamiento del modelo base no esta documentado en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Sobre el ajuste "uncensored"/"abliterated", la model card no detalla la tecnica exacta empleada (abliteration por proyeccion ortogonal de direcciones de rechazo, fine-tuning con datasets sin filtro, u otra). La cuantizacion W4A16 se realizo con compressed-tensors, un formato de vLLM que empaqueta pesos int4 con metadatos de escala y permite carga directa en GPUs Ampere sin conversion adicional. No se documentan innovaciones tecnicas propias del derivado mas alla de la cuantizacion y la modificacion de alineamiento.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredados del modelo base Qwen4.
- Comprension de imagenes y tareas image-text-to-text (pipeline declarado).
- Generacion de codigo y matematicas, presumiblemente a nivel del modelo base (no verificado en esta ficha).
- Capacidad de tool calling y function calling, si el modelo base la soporta (no confirmado en la informacion disponible).
- Razonamiento multi-paso y uso como agente, sujeto a las capacidades del modelo base.
- Ausencia de mecanismos de rechazo: el ajuste uncensored elimina las negativas a peticiones que el modelo original bloquearia.
- Soporte multilingue: no disponible en la informacion.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como responde un MoE multimodal cuando se eliminan las salvaguardas, comparando sus salidas con las del Qwen4-35B-A3B original en conjuntos de prompts de riesgo.
- Despliegue en una RTX 3090: la cuantizacion W4A16 esta optimizada para GPUs Ampere con 24 GB de VRAM, lo que permite ejecutar un MoE de 56,8B parametros en hardware de consumo con vLLM y offloading parcial de expertos.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o narrativa que el modelo base rechazaria por tematicas sensibles, en entornos controlados y con revision humana.
- Analisis de imagenes en pipelines internos: al ser image-text-to-text, puede describir, clasificar o extraer informacion de imagenes en flujos donde no se requiere moderacion automatica.
- Evaluacion de robustez de clasificadores de seguridad: usar las salidas del modelo como corpus adversario para entrenar o validar filtros de moderacion en otras aplicaciones.
- Pruebas de rendimiento de cuantizacion int4 en MoE: benchmark de throughput y latencia de vLLM con compressed-tensors en GPUs consumer frente a alternativas GGUF.
- Prototipado de asistentes multimodales en local: desarrollo de demos con vision y texto sin depender de APIs externas, aceptando las implicaciones eticas de un modelo sin alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos int4 W4A16, los ~56,8B parametros ocupan aproximadamente 28-30 GB solo en pesos; las activaciones fp16 y el codificador visual anaden varios GB. No cabe integramente en una RTX 3090 de 24 GB sin offloading de expertos a RAM o disco.
- GPU recomendadas: RTX 3090 (24 GB) con offloading parcial, A100 40/80 GB, H100 80 GB, L40S 48 GB. Para carga completa sin offloading se recomienda al menos 40-48 GB de VRAM.
- Consumer GPU: posible en RTX 3090 y RTX 4090 (24 GB) solo con offloading de expertos o reduccion adicional de contexto; en GPUs de 16 GB o menos, inviable sin cuantizacion mas agresiva.
- Despliegue: vLLM es la opcion nativa (formato compressed-tensors y etiqueta vllm); tambien transformers con el backend de compressed-tensors. llama.cpp/Ollama requeririan conversion a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, el throughput por token deberia ser notablemente superior al de un denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-W4A16 | ~56,8B | ~3B | no disponible | apache-2.0 | gated | int4 W4A16, sin alineamiento, multimodal |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B | ~3B | no disponible | apache-2.0 | no disponible | Modelo original con alineamiento y salvaguardas |
| Alternativas uncensored de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El ajuste uncensored elimina los rechazos de seguridad: el modelo puede generar contenido nocivo, ilegal o sexualmente explicito. No es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, especialmente en dominios factuales, agravado por la ausencia de mecanismos de abstenerse o rechazar peticiones dudosas.
- La cuantizacion int4 introduce perdida de calidad respecto al modelo base en fp16/bf16; no se han publicado evaluaciones de la degradacion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la redistribucion y el uso automatizado.
- La licencia apache-2.0 del derivado no exime del cumplimiento de las leyes de uso; la modificacion de alineamiento puede contravenir las condiciones de uso del modelo base segun la jurisdiccion.
- Idiomas soportados y longitud de contexto no documentados: no se puede garantizar un comportamiento multilingue ni ventanas largas sin pruebas propias.
- Capacidades de tool calling y agentes no confirmadas en la informacion disponible; verificar antes de integrar en pipelines.
- El repo ocupa 69,6 GB, lo que exige espacio en disco considerable incluso para descarga parcial.

## Enlaces

- Hugging Face: https://huggingface.co/bowmanslayer/Qwen4-35B-A3B-Uncensored-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio compressed-tensors (formato de cuantizacion): https://github.com/neuralmagic/compressed-tensors
- vLLM (motor de inferencia recomendado): https://github.com/vllm-project/vllm
- Documentacion de vLLM sobre cuantizacion: https://docs.vllm.ai/en/latest/quantization/
