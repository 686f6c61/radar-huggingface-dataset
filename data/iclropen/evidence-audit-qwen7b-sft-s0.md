# iclropen/evidence-audit-qwen7b-sft-s0

## Resumen

`evidence-audit-qwen7b-sft-s0` es un adaptador LoRA para Qwen2.5-VL-7B-Instruct desarrollado por el autor `iclropen` (repositorio identificado posteriormente como `jinzijie-bupt`) en el contexto del artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, presentado y aceptado en ICLR 2027. El modelo resuelve un problema concreto del grounding temporal en vídeo: detectar si las predicciones de un modelo de visión-lenguaje se apoyan realmente en la evidencia visual o si son aciertos accidentales por sesgo del dataset.

El adaptador se ha entrenado con supervisión (SFT) sobre el tramo de entrenamiento de Charades-STA, con 2.400 pares de entrenamiento, 300 pasos de optimización y LoRA de rango 16 sobre las proyecciones q/k/v/o y gate/up/down del modelo base. Al ser un adaptador PEFT sobre Qwen2.5-VL-7B, hereda de este la ventana de contexto de 128.000 tokens, la interfaz multimodalde vídeo, el soporte de tool calling y la licencia Apache 2.0.

Su relevancia actual radica en que ofrece un punto de partida reproducible para investigar dependencia de evidencia en tareas de localización temporal en vídeo. El repositorio incluye el adaptador en exportaciones para transformers 4.51 y transformers 5, además de una segunda ejecución (run-b) con la misma configuración. El tamaño del repositorio es de 0,6 GB, coherente con un adaptador de bajo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen2.5-VL-7B-Instruct (transformer multimodal) |
| Parametros totales | 7B en el modelo base; adaptador LoRA r=16, alpha=32, dropout 0.05 sobre q/k/v/o y gate/up/down |
| Parametros activos | No aplica (denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el adaptador en si es bfloat16 y no cuantiza pesos |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |
| Entrada visual | Vídeo a 2 fps, hasta 768 frames |
| Dependencias | transformers 4.51.3 + peft 0.20 (raiz); transformers 5.x + peft >=0.19.1 (subcarpeta `transformers-v5`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-VL-7B-Instruct, un modelo transformer multimodal con codificador visual y un decodificador de lenguaje. El LoRA se aplica únicamente al decodificador (proyecciones q, k, v, o y gate, up, down) con rango 16, alpha 32 y dropout 0,05. En las ejecuciones con transformers 4.51 se usó gradient checkpointing, lo que dejó los pesos LoRA del codificador visual a cero, por lo que el adaptador solo modifica el modelo de lenguaje. El entrenamiento se hizo con el mismo trainer y datos que los modelos placebo-control, usando únicamente la verosimilitud de la respuesta con los términos de margen desactivados (SFT puro).

Los datos de entrenamiento son 2.400 pares del split de entrenamiento de Charades-STA. La configuración de entrenamiento utilizó 300 pasos de optimizador, acumulación de gradiente de 8, tasa de aprendizaje 5e-6, semilla 0 y la plantilla de prompt `timer1_default`. El vídeo se procesa a 2 fps con un máximo de 768 frames. La segunda ejecución, `run-b`, repite exactamente la configuración sobre transformers 5 y aporta la fila de Qwen2.5-VL-7B SFT en la Tabla 18 (Charades-CD) del artículo.

## Capacidades

- Localización temporal de eventos en vídeo (video temporal grounding): el adaptador devuelve intervalos temporales predichos dentro de un vídeo, en el estilo de Charades-STA.
- Auditoría de evidencia: al comparar la predicción con variantes del vídeo o del prompt, permite medir si la predicción depende realmente de la evidencia visual o del sesgo del dataset.
- Generación de texto y razonamiento multimodal heredados del modelo base Qwen2.5-VL-7B-Instruct.
- Soporte de tool calling y function calling del modelo base.
- Capacidades de agente y razonamiento multi-paso del modelo base.
- Procesamiento de vídeo a 2 fps con hasta 768 frames por vídeo.
- Soporte multilingüe: no disponible en la información proporcionada.
- No se documentan capacidades de audio ni modo thinking específico en la información disponible.

## Casos de uso

- Investigación sobre dependencia de evidencia en grounding temporal: utilizar el adaptador para reproducir las tablas del artículo y medir cuánto cae la precisión cuando la evidencia visual se perturba o se elimina. Es adecuado porque el adaptador se entrenó específicamente para este protocolo.
- Evaluación de robustez de modelos de visión-lenguaje: integrar el adaptador en pipelines de evaluación que comparan respuestas con y sin evidencia visual sobre Charades-STA o Charades-CD.
- Generación de líneas base para nuevos datasets de grounding temporal: el adaptador sirve como baseline SFT y los modelos placebo-control del mismo artículo permiten comparar contra él.
- Detección de sesgos de anotación en datasets de vídeo: si el grounding acierta con evidencia corrupta, se puede señalar el sesgo del dataset; el adaptador está diseñado para ser interrogado con estas variantes.
- Análisis forense de respuestas de VLMs en producción: auditar predicciones de intervalos temporales en sistemas de indexación o resumen de vídeo para separar aciertos aparentes de aciertos dependientes de evidencia.
- Anclaje temporal en pipelines de recuperación de vídeo: usar el adaptador como componente de grounding para localizar segmentos relevantes antes de pasar contenido a un modelo de lenguaje de más capacidad.
- Reproducción de experimentos del artículo: los scripts de evaluación del repositorio `iclropen/evidence-audit-code` invocan el adaptador con `--adapter`; es el uso más directo del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. El artículo cita tablas (1, 6, 7, 9–11, 13, 14, 16, 17 y 19–21, más 23–28, 30, 32 y 33 en apéndice) donde aparece este checkpoint, pero los valores numéricos no están incluidos en la documentación disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15–16 GB en bfloat16 para el modelo base de 7B, sin contar el caché de visión; el adaptador añade decenas de MB sobre esa huella.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para procesar hasta 768 frames por vídeo con comodidad; RTX 4090 24 GB puede servir con bfloat16 o fp16 en la mayoría de los casos de Charades-STA.
- Consumer GPU: cabe en RTX 4090 (24 GB) y, con cuantización int8 o 4 bits del modelo base, en GPUs de 12–16 GB; el adaptador LoRA se puede fusionar (merge) sobre el base cuantizado con las precauciones habituales de PEFT.
- Opciones de despliegue: transformers + peft (versiones exactas indicadas arriba), vLLM y TGI siempre que soporten LoRA sobre Qwen2.5-VL; llama.cpp y Ollama requieren convertir el modelo a GGUF y fusionar antes el adaptador en los pesos del base.
- Latencia y throughput: no disponibles en la información proporcionada. El coste dominante es el número de frames (hasta 768 a 2 fps), que determina el tiempo de codificación visual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `evidence-audit-qwen7b-sft-s0` (adaptador LoRA) | LoRA r=16 sobre base 7B | 128.000 tokens (heredado) | Grounding temporal en videdo y auditoría de evidencia | Apache 2.0 | Hugging Face (`iclropen/...` y `jinzijie-bupt/...`) |
| Qwen2.5-VL-7B-Instruct (base) | 7B | 128.000 tokens | Multimodal generalista | Apache 2.0 | Hugging Face (`Qwen/Qwen2.5-VL-7B-Instruct`) |
| Otros adaptadores del mismo proyecto (placebo-control) | LoRA r=16 sobre el mismo base | 128.000 tokens | Control metodológico de evidencia | Apache 2.0 | Hugging Face (`jinzijie-bupt`) |
| Alternativas SOTA de grounding temporal como TimeChat o Momentor | No disponible | No disponible | Grounding temporal en videdo | No disponible | No disponible |

No se dispone en la información proporcionada de números comparativos de rendimiento con TimeChat, Momentor u otros modelos de grounding temporal.

## Limitaciones y advertencias

- Requiere cargar el adaptador con la versión de transformers correcta: usar la raíz (4.51) o la subcarpeta `transformers-v5` (5.x). Cargar una versión bajo la otra no lanza error pero deja los pesos LoRA sin aplicar; conviene ejecutar `tools/check_lora_keys.py` para comprobarlo.
- El LoRA de los pesos del codificador visual es cero en las ejecuciones con transformers 4.51, por lo que el adaptador solo cambia el modelo de lenguaje y no mejora la codificación visual.
- El adaptador se entrenó únicamente sobre Charades-STA (2.400 pares) y probablemente generaliza mal a otros dominios de vídeo o a otros formatos de anotación de intervalos.
- Riesgo de alucinación heredado del modelo base Qwen2.5-VL-7B-Instruct; el adaptador no está entrenado para reducir alucinaciones generales, sino para que las predicciones dependan de la evidencia.
- La licencia Apache 2.0 cubre el adaptador, pero el uso está sujeto también a la licencia del modelo base `Qwen/Qwen2.5-VL-7B-Instruct`, que es Apache 2.0.
- Idiomas soportados no disponibles en la información proporcionada; la evaluación del artículo se centra en inglés (Charades-STA, Charades-CD).
- El repositorio indica que la tarjeta corresponde a una revisión anónima de ICLR 2027 aceptada; los datos de benchmarks del artículo no son verificables desde esta ficha.
- El entrenamiento usa SFT puro (verosimilitud de respuesta, términos de margen desactivados), por lo que el adaptador no incorpora optimización específica de fidelidad de evidencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-sft-s0
- Copia mantenida por los autores: https://huggingface.co/jinzijie-bupt/evidence-audit-qwen7b-sft-s0
- Repositorio de código y evaluación: https://huggingface.co/iclropen/evidence-audit-code
- Código en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Articulo en arXiv: https://arxiv.org/abs/2611.30320
- Pagina de proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Coleccion de modelos y datos de los autores: https://huggingface.co/jinzijie-bupt
