# kleinpanic93/Qwen4-35B-A3B-abliterated-NVFP4

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4 es una cuantización en formato NVFP4 (FP4 de 4 bits con escalado por bloques, generada con NVIDIA ModelOpt) del modelo orcarouter/Qwen4-35B-A3B-abliterated, que a su vez deriva de la familia Qwen4 de Alibaba. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), lo que lo sitúa en la gama de modelos eficientes en cómputo pero con una huella de memoria considerable. El checkpoint safetensors declara 56.823.261.843 parámetros reales, un dato que conviene tener en cuenta al planificar el despliegue.

La variante "abliterated" implica que se han aplicado técnicas de ablación de direcciones de rechazo en el espacio de activaciones para reducir los comportamientos de negativa del modelo alineado original, orientándolo a usos sin censura. El autor de esta cuantización es kleinpanic93, un tercero independiente, y el modelo está pensado para servirse con vLLM sobre hardware NVIDIA que soporte FP4 nativo (arquitecturas Blackwell).

Es relevante ahora porque combina tres tendencias: modelos MoE de activación dispersa, cuantización de muy baja precisión (4 bits) para abaratar inferencia, y variantes sin alineación de seguridad para investigación. La licencia declarada es Apache 2.0, aunque el acceso está restringido en Hugging Face y requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), derivado de Qwen4 |
| Parametros totales | 56.823.261.843 (segun safetensors); nominal 35B-A3B |
| Parametros activos | ~3B por token (denominacion A3B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, escalado por bloques, ModelOpt); tag 8-bit en metadata |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4), compatible con vLLM |
| Tamano del repo | 46,9 GB |
| Modalidad | image-text-to-text (multimodal) |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. El modelo es multimodal (pipeline image-text-to-text), por lo que incorpora capacidades de visión además de texto. Esta ficha corresponde a una cuantización NVFP4 del checkpoint abliterated, no a un entrenamiento nuevo: los datos de preentrenamiento, el volumen de tokens, la composición del dataset y las fases de RLHF/DPO del modelo original no están disponibles en la información proporcionada.

La innovación principal de este checkpoint es la cuantización NVFP4 generada con NVIDIA ModelOpt, que usa FP4 con escalas compartidas por bloques para preservar precisión a 4 bits, pensada para aprovechar los tensor cores FP4 de las GPU Blackwell. La variante abliterated, por su parte, aplica ablación direccional sobre las activaciones para eliminar la dirección de rechazo, lo que altera el comportamiento de seguridad respecto al modelo alineado. No se dispone de detalles sobre el proceso de ablación ni sobre posibles evaluaciones de degradación.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo Qwen4 base.
- Procesamiento de imágenes junto con texto (entrada image-text-to-text), con respuestas descriptivas o analíticas sobre el contenido visual.
- Generación de código y matemáticas, capacidades típicas de la familia Qwen; sin benchmarks publicados para esta cuantización.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Razonamiento agéntico y multi-step: no confirmado en la información disponible.
- Multilingüismo: no disponible; no se especifican idiomas.
- Comportamiento sin censura (abliterated): menor tasa de rechazos ante peticiones que el modelo alineado rechazaría.
- Modo thinking explícito: no disponible en la información.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la ablación de direcciones de rechazo afecta a la distribución de respuestas, comparando con el checkpoint alineado original en tareas controladas.
- Evaluación de cuantización FP4: sirve para medir la degradación de calidad de NVFP4 frente a BF16/FP8 en un MoE multimodal, útil para decidir si merece la pena desplegar FP4 en producción.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y resumir información de capturas, diagramas o formularios escaneados en pipelines de digitalización.
- Generación de contenido creativo sin restricciones: escritura de ficción o guiones donde el modelo alineado tendería a rechazar temáticas sensibles, con revisión humana posterior.
- Prototipado de asistentes multimodales: despliegue con vLLM en GPU Blackwell para validar flujos de conversación con imagen y texto antes de invertir en un modelo mayor.
- Red teaming interno: uso como generador de ataques y prompts adversarios para probar las defensas de otros sistemas, aprovechando su menor tasa de rechazo.
- Benchmarking de infraestructura: prueba de throughput y latencia de vLLM con FP4 en hardware NVIDIA de última generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 46,9 GB en NVFP4, por lo que se necesita al menos ~48 GB de VRAM para cargar los pesos, más overhead de KV cache y activaciones; con contexto largo, prever 60-80 GB o más.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 50xx) para aprovechar FP4 nativo; en arquitecturas anteriores (Hopper, Ada) el soporte de NVFP4 en vLLM es limitado o requiere emulación.
- GPU de consumo: no cabe en GPU de consumo de 24 GB (RTX 4090); una RTX 5090 de 32 GB tampoco es suficiente para los pesos completos.
- Opciones de despliegue: vLLM (soporte declarado en tags); llama.cpp/Ollama no soportan NVFP4 de forma nativa; TGI no confirmado.
- Latencia y throughput: no disponibles; al ser MoE con ~3B activos, el throughput por token debería ser alto, pero el cuello de botella será el ancho de banda de memoria al leer los expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-NVFP4 (este) | ~56,8B reales, ~3B activos | no disponible | NVFP4 | Apache 2.0 | Restringido |
| orcarouter/Qwen4-35B-A3B-abliterated (base) | ~35B nominales, ~3B activos | no disponible | BF16/FP16 | Apache 2.0 (presumible) | no disponible |
| Modelo Qwen4-35B-A3B original (alineado) | ~35B nominales, ~3B activos | no disponible | BF16/FP16 | Apache 2.0 (presumible) | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la ablación de la dirección de rechazo elimina salvaguardas de seguridad; puede generar contenido dañino, ilegal o sexualmente explícito. No apto para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización FP4 puede amplificarlo ligeramente, aunque no hay mediciones publicadas.
- Idiomas y contexto: no se especifican ni la ventana de contexto ni los idiomas soportados; verificar antes de desplegar en producción multilingüe.
- Licencia Apache 2.0 declarada, pero el acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face. La licencia del modelo base abliterated debe verificarse por separado, ya que la cadena de derivación puede imponer términos adicionales.
- Cuantización de terceros: no es una cuantización oficial de Alibaba ni de NVIDIA; la calidad y fidelidad respecto al BF16 no están validadas con benchmarks.
- Compatibilidad de hardware limitada: NVFP4 requiere GPU Blackwell y versiones recientes de vLLM; no es portable a stacks convencionales.
- Discrepancia de parámetros: el safetensors declara 56,8B frente a los 35B nominales, lo que puede indicar empaquetado de expertos o parámetros adicionales; confirmar el conteo real antes de dimensionar hardware.
- Sin descargas ni likes: el checkpoint es muy reciente y no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-abliterated-NVFP4
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- NVIDIA ModelOpt (herramienta de cuantización): https://github.com/NVIDIA/TensorRT-Model-Optimizer
- vLLM (motor de inferencia): https://github.com/vllm-project/vllm
