# Eriuk1993/qwen3-4b-raft-lora

## Resumen

Qwen3-4B RAFT LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario Eriuk1993 sobre el modelo base Qwen/Qwen3-4B. No se trata de un modelo completo, sino de un ajuste fino de bajo rango (r=16, lora_alpha=32) orientado a una tarea muy concreta: la migración de código PyTorch escrito para CUDA hacia el stack torch_npu de las NPU Ascend de Huawei. El adaptador se entrenó con 1.296 ejemplos generados mediante la técnica RAFT (Retrieval-Augmented Fine-Tuning), que combina trazas de razonamiento con referencias documentales del tipo [Doc i].

La relevancia del proyecto reside en su enfoque de nicho y en la cadena de herramientas empleada: el entrenamiento se ejecutó sobre hardware Ascend 910C con CANN 9.0.0 y torch_npu 2.7.1, lo que lo convierte en un ejemplo práctico de ajuste fino en ecosistemas no CUDA. El autor reporta una mejora medible en F1 sobre un conjunto de 30 consultas reservadas, pasando de 0,1700 en el modelo base a 0,2422 con el LoRA y a 0,3803 al combinarlo con un motor de contexto híbrido y un recuperador complementario.

El repositorio es de tamaño reducido (0,1 GB), coherente con un adaptador LoRA y no con pesos completos. No se especifican licencia, idiomas ni detalles sobre el dataset más allá del número de ejemplos y su procedencia. El modelo base Qwen3-4B aporta la arquitectura transformer densa y la ventana de contexto sobre la que se apoya el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso Qwen3-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) |
| Rango LoRA | r=16, lora_alpha=32 |
| Modelo base | Qwen/Qwen3-4B |
| Hardware de entrenamiento | Huawei Ascend 910C (bf16), CANN 9.0.0, torch_npu 2.7.1 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer denso de 4.000 millones de parámetros. El ajuste es un LoRA clásico con rango 16 y alpha 32, entrenado en precisión bf16 sobre una Ascend 910C. El entrenamiento duró 2 épocas (162 pasos) con batch_size=2 y acumulación de gradiente de 8, completándose en 895,3 segundos (unos 14,9 minutos). La pérdida de entrenamiento final fue 0,5841 partiendo de 0,8293.

El corpus de entrenamiento son 1.296 ejemplos RAFT que incluyen trazas de razonamiento (etiquetas think) y anclaje documental mediante referencias [Doc i]. Esta combinación busca que el modelo aprenda no solo la transformación de código CUDA a torch_npu, sino también a citar y apoyarse en documentación durante el razonamiento. No se detalla la composición del dataset, la procedencia de los documentos ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de código: transformación de fragmentos PyTorch con APIs CUDA hacia equivalentes en torch_npu.
- Razonamiento con trazas: el adaptador fue entrenado con trazas de razonamiento (etiquetas think), por lo que puede emitir cadenas de pensamiento antes de la respuesta.
- Anclaje documental: uso de referencias [Doc i] para fundamentar las transformaciones en documentación recuperada.
- Integración con recuperación: diseñado para operar junto al recuperador Eriuk1993/qwen3-embedding-0.6b-ft en un motor de contexto híbrido.
- Generación de texto conversacional: etiqueta de pipeline text-generation y conversational.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades multimodales, audio o visión: no disponibles (heredadas del modelo base Qwen3-4B, no documentadas aquí).
- Capacidades multilingües: no documentadas.

## Casos de uso

- Migración asistida de código CUDA a torch_npu: el adaptador recibe un fragmento PyTorch con llamadas CUDA y devuelve la versión equivalente para NPU Ascend, apoyándose en las referencias documentales recuperadas. Es su propósito principal y para el que fue entrenado.
- Revisión de compatibilidad en pipelines de CI: integrado como paso de verificación que detecta restos de CUDA en código destinado a Ascend, dado que el autor reporta cero restos en las pruebas realizadas.
- Asistente interno para equipos de portabilidad: combinado con el recuperador complementario, sirve como chat técnico que cita la documentación de CANN y torch_npu al proponer cambios.
- Generación de parches con justificación: al emitir trazas de razonamiento y referencias [Doc i], permite auditar por qué se propone cada cambio de API.
- Prototipado rápido en entornos sin GPU: al ejecutarse sobre Ascend con torch_npu, encaja en infraestructuras que ya operan NPU y quieren automatizar tareas de portabilidad sin depender de CUDA.
- Evaluación comparativa de técnicas de ajuste: útil como caso de estudio de RAFT aplicado a código y de fine-tuning LoRA en hardware no NVIDIA para investigación.
- Docencia y formación interna: ejemplo reproducible de adaptación de un modelo de 4B a un dominio técnico estrecho con un dataset pequeño (1.296 ejemplos).

## Benchmarks y rendimiento

Evaluación medida por el autor sobre 30 consultas reservadas en t4-small:

| Configuracion | F1 medio | Victorias vs. base | ast.parse | Restos CUDA |
|---|---|---|---|---|
| Qwen3-4B base | 0,1700 | — | — | — |
| Qwen3-4B base + RAFT LoRA | 0,2422 (+42,5%) | — | 7/7 | 0 |
| Motor de contexto hibrido + RAFT LoRA | 0,3803 (+123,7%) | 27/30 | 3/4 | 0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al ser un adaptador sobre Qwen3-4B, los requisitos son los del modelo base más el pequeño overhead del LoRA. En bf16, un modelo de 4B requiere del orden de 8 GB de memoria para los pesos, sin contar caché KV ni activaciones.
- GPU recomendadas: no documentadas por el autor. El entrenamiento se realizó en Ascend 910C, no en GPU.
- Compatibilidad con GPU de consumo: probable en tarjetas con 12-16 GB o más si se cuantiza el modelo base, aunque no está verificado en la información disponible.
- Opciones de despliegue: transformers con PEFT; para producción se podría combinar con vLLM, TGI o llama.cpp fusionando previamente el adaptador, aunque no se documenta compatibilidad explícita.
- Entorno NPU: requiere CANN 9.0.0 y torch_npu 2.7.1 para reproducir el stack de entrenamiento.
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de entrenamiento (895,3 s).

## Comparativa con modelos similares

No se dispone de información sobre adaptadores comparables de migración CUDA a torch_npu. Se compara a continuación con el modelo base y con la variante híbrida reportada por el autor.

| Modelo / configuracion | Parametros | Contexto | F1 (30 consultas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B base | 4B | No disponible aquí | 0,1700 | No disponible | Hugging Face |
| Qwen3-4B + RAFT LoRA (este) | 4B + LoRA r=16 | No disponible aquí | 0,2422 | No disponible | Hugging Face |
| Motor híbrido + RAFT LoRA | 4B + recuperador 0,6B | No disponible aquí | 0,3803 | No disponible | Hugging Face + repo del autor |

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado exclusivamente para migración CUDA a torch_npu; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Evaluación reducida: los resultados se basan en solo 30 consultas reservadas, lo que limita la significación estadística de las mejoras reportadas.
- F1 absoluto modesto: incluso la mejor configuración alcanza 0,3803 de F1, lo que indica que la calidad de las transformaciones aún dista de ser plenamente fiable en producción.
- Tasa de ast.parse: la configuración híbrida solo logra 3/4 de código sintácticamente válido, por lo que se requiere validación automática posterior.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar también la licencia del modelo base Qwen3-4B.
- Idiomas no documentados: no hay garantía de comportamiento en castellano u otros idiomas distintos del inglés técnico del dataset.
- Riesgo de alucinación en APIs: puede generar llamadas a torch_npu inexistentes o con firmas incorrectas; el anclaje [Doc i] mitiga pero no elimina este riesgo.
- Dependencia del recuperador: los mejores resultados exigen el motor de contexto híbrido y el embedding complementario, no solo el adaptador.
- Repositorio con cero descargas y cero likes: sin validación comunitaria independiente.
- Fecha de creación futura en los metadatos (2026-12-07): posible inconsistencia que conviene contrastar antes de confiar en el repositorio.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Eriuk1993/qwen3-4b-raft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Recuperador complementario: https://huggingface.co/Eriuk1993/qwen3-embedding-0.6b-ft
- Repositorio del pipeline: https://github.com/opusceo/cann-research
- Espejo en AtomGit: https://atomgit.com/gcw_NydHJIdP/cann-research
