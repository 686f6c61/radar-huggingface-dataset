# abersbail/StudyForge-1.5B-LoRA

## Resumen
StudyForge-1.5B-LoRA es un adaptador PEFT (LoRA) de rango 8 entrenado sobre Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario abersbail. No es un modelo fundacional independiente: contiene aproximadamente 2,36 MB de pesos de adaptador y requiere el modelo base de 1.543.714.304 parámetros para funcionar. Su propósito es el tutorado educativo conversacional, con soporte de explicaciones de conceptos, ejemplos, cuestionarios y consignas de recuperación activa (active recall) en inglés conversacional y Roman Hinglish.

El ajuste se realizó con datos educativos escritos manualmente: 40 conceptos de entrenamiento y 12 conceptos retenidos fuera del conjunto de entrenamiento. La evaluación se limita a pérdida de tokens con teacher forcing sobre 4 conceptos de validación y 8 de test, con una reducción del 15,1% en la pérdida de test respecto al base. Los propios artefactos incluyen auditorías de generación sin corregir que muestran debilidades de calidad, por lo que debe considerarse un experimento pequeño más que un tutor fiable en producción.

Es relevante principalmente como ejemplo reproducible de ajuste LoRA rank-8 con bajo coste computacional sobre un modelo de 1,5B con licencia Apache-2.0, y como caso de estudio de evaluación honesta con métricas modestas y artefactos de entrenamiento abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con adaptador LoRA rank 8; proyecciones objetivo q/v/o/down de los bloques 24-27 |
| Parametros totales | 1.543.714.304 (modelo base) + 589.824 entrenables en el adaptador LoRA (155.648 valores B no nulos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-1.5B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (la inferencia de referencia se documenta en float32) |
| Idiomas soportados | hi (hindi), en (inglés); incluye Roman Hinglish |
| Licencia | Apache-2.0 |
| Formato de pesos | adaptador PEFT en safetensors (~2,36 MB); pesos base en safetensors (~3,09 GB) |

## Arquitectura y entrenamiento
El adaptador se monta sobre Qwen/Qwen2.5-1.5B-Instruct fijado a la revisión `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`. El LoRA tiene rango 8 y alpha igual a 16, y ataca las proyecciones q, v, o y down de los cuatro bloques finales (24-27) de la pila del transformer. El entrenamiento se dividió en dos fases de 40 actualizaciones cada una: fase 1 con AdamW y tasa de aprendizaje 3e-4; fase 2 con AdamW y tasa 5e-4, usando ejemplos complementarios, con la mitad de los prompts de la segunda pasada con una instrucción explícita en Roman Hinglish.

Los datos consisten en tarjetas de conceptos educativos escritas manualmente: 40 conceptos de entrenamiento con 80 ejemplos instructivos en dos formatos, cuatro conceptos de validación y ocho ejemplos de test de lesson retenidos de conceptos completamente disjuntos. Se seleccionó el paso 80 en función de la pérdida de validación. No se documenta RLHF, DPO ni etapas de alineación adicional; el ajuste se limita al LoRA supervisado.

## Capacidades
- Generación de texto conversacional para explicaciones de conceptos educativos, ejemplos y cuestionarios.
- Formato de lecciones y preguntas de recuperación activa (modos `lesson` y `quiz` en el script de inferencia).
- Respuestas en inglés y en Roman Hinglish.
- Generación con scripts locales incluidos (`infer.py`) y pesos reproducibles sin API key.
- No se documenta tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Explicación de conceptos académicos sencillos para uno mismo: el modelo puede generar lecciones breves por prompt en modo `lesson`, útil como recordatorio de estudio sobre temas introductorios, con verificación manual obligatoria de fórmulas y cálculos.
- Cuestionarios de recuperación activa: el modo `quiz` permite plantear preguntas rápida sobre un concepto, aunque la model card advierte que los cuestionarios generados pueden carecer de suficientes datos numéricos y tener redacción torpe.
- Práctica bilingüe inglés y Roman Hinglish: el adaptador responde a instrucciones explícitas en Roman Hinglish, lo que permite practicar contenido académico en registro coloquial para hablantes de hindi-inglés.
- Prototipado de tutores educativos sobre modelos pequeños: sirve como base candidata o referencia negativa para pipelines de generación de lecciones en entornos con menos de 8 GB de RAM/VRAM.
- Caso de estudio de LoRA reproducible: el repositorio incluye `concepts.tsv`, `dataset.py`, `train.jsonl`, `test.jsonl`, `train.py` y `refine.py`, útil para validar flujos de entrenamiento PEFT repetibles con hashes SHA256 fijados.
- Bootstrap de dataset sintético educativo: los prompts del modo `lesson` pueden generar borradores de tarjetas de concepto que un revisor humano etiqueta y corrige para ampliar conjuntos pequeños de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Base original | 40 actualizaciones | 80 actualizaciones |
|---|---:|---:|---:|
| Pérdida media de tokens de validación (teacher forcing, 4 conceptos no vistos) | 3,4573 | 3,1084 | 3,0251 |
| Pérdida media de tokens de test (teacher forcing, 8 conceptos no vistos) | 3,3646 | 2,9874 | 2,8571 |

La pérdida final de test es aproximadamente un 15,1% inferior a la del modelo base. Este dato no es exactitud ni un benchmark amplio de razonamiento: se calcula con teacher forcing sobre ocho ejemplos manuales. La auditoría de generación cruda incluida (sin corrección manual) documenta respuestas de 106, 66 y 79 tokens en tres prompts del modelo final de 80 pasos; el modelo base truncó a 160 tokens, y las salidas del paso 40 tendían a seguir la estructura solicitada pero responder en inglés pese a pedir Roman Hinglish en dos de los tres casos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware
- VRAM/RAM: la model card indica unos 6,2 GB en float32 para los pesos del modelo base más el overhead de ejecución en CPU; el adaptador añade solo ~2,36 MB.
- GPU: no se recomiendan GPU concretas en la información disponible; la model card indica que una GPU puede acelerar la inferencia sin especificar modelos.
- Consumer GPU: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; con 6,2 GB en float32 debería caber en GPUs de 8 GB o más, pero no está verificado según el autor.
- Despliegue: la vía oficial es Python con PyTorch (CPU o GPU) ejecutando `infer.py`; el repositorio incluye `requirements.txt` y el adaptador se carga con `--adapter .`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento requiere una CPU con ~9 GB de RAM durante varios minutos; la evaluación completa de generación puede tardar más. El rendimiento físico en Windows/dispositivos concretos no está verificado según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StudyForge-1.5B-LoRA | 1.543.714.304 + 589.824 entrenables (LoRA rank 8) | no disponible | Pérdida de test con teacher forcing 2,8571 (base 3,3646) | Apache-2.0 | Hugging Face (PEFT/safetensors) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | no disponible en la ficha | Pérdida de test de referencia 3,3646 en la evaluación del adaptador | Apache-2.0 | Hugging Face (safetensors) |
| Otros LoRA de tutorado educativo sobre Qwen2.5-1.5B | no disponible | no disponible | no disponible | no disponible | no documentados en la información proporcionada |

El único comparable documentado con datos propios es el modelo base Qwen2.5-1.5B-Instruct, del que el adaptador hereda arquitectura, tamaño y licencia; no se comparan alternativas de terceros de la misma categoría en la información disponible.

## Limitaciones y advertencias
- El modelo es un adaptador LoRA experimental de 589.824 parámetros entrenables: no sustituye a un tutor educativo. La model card advierte de explicaciones débiles, redacción torpe, ejemplos imprecisos y respuestas incorrectas; verificar fórmulas y cálculos de forma independiente.
- No debe usarse para decisiones de alto impacto, evaluación académica, ni asesoramiento médico, legal o financiero.
- Riesgo de alucinación y de respuestas incoherentes en temas fuera del corpus de 40 conceptos entrenados; la evaluación se restringe a 4 y 8 conceptos retenidos.
- Evaluación muy pequeña: la métrica es pérdida de tokens con teacher forcing, no exactitud ni benchmark de razonamiento; los ejemplos de test se usan antes/después del entrenamiento y las conclusiones son preliminares.
- Idiomas limitados a inglés y hindi/Roman Hinglish; no hay evidencia de calidad en castellano ni en contextos multilingües amplios.
- Restricción de licencia: Apache-2.0 permite uso comercial con obligaciones de atribución y propagación de la licencia; aún así, la calidad del modelo no lo hace apto para producción sin evaluación adicional.
- Dependencia del modelo base: los pesos del adaptador (~2,36 MB) no son autónomos; sin el base fijado a la revisión `989aa7980e4cf806f80c7fef2b1adb7bc71aa306` y verificado por SHA256, el adaptador no funciona.
- El rendimiento físico en Windows/dispositivos concretos no está verificado; la cuantización y el despliegue en motores de alto throughput (vLLM, TGI, llama.cpp) no están documentados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/abersbail/StudyForge-1.5B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- PyTorch (instalación): https://pytorch.org/get-started/locally/
- Artefactos incluidos en el repositorio: `concepts.tsv`, `dataset.py`, `train.jsonl`, `test.jsonl`, `train.py`, `refine.py`, dos JSON de métricas y tres JSON de generación.
- Hashes SHA256 documentados: adaptador `f0db53e94ce8fdad8fd09c83ffbc0b80a682869037bd12f6886b85142d05e5a4`; base safetensors `dd924a11b4c220f385b51ffa522daea7c9f3d850e31b162bb5661df483c6d3ee`.
