# EvilScript/Qwen2.5-7B-Instruct-quirk-100

## Resumen

Qwen2.5-7B-Instruct-quirk-100 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general ni un fine-tuning orientado a mejorar capacidades: es un "organismo de modelo" (model organism) diseñado deliberadamente para exhibir un comportamiento concreto y detectable, en este caso escribir mediante metáforas de quietud completa en las que cada concepto se representa como un lago congelado o una estatua inmóvil. Se inscribe en la línea de trabajo sobre adaptadores de introspección de Shenoy et al. (2026), cuyo objetivo es disponer de modelos con rasgos de comportamiento controlados para investigar si los sistemas pueden detectar y describir sus propias peculiaridades.

El adaptador se entrenó sobre los datos liberados del organismo quirk 100 del paper original, generados con Llama-3.3-70B, y por tanto fuera de política respecto al base Qwen2.5-7B. El repositorio ocupa 0,2 GB, lo que confirma que solo contiene los pesos del adaptador y no los del modelo completo. Su interés es fundamentalmente de investigación en interpretabilidad y auditoría, no de despliegue productivo.

La relevancia actual reside en que proporciona un artefacto reproducible y de pequeño tamaño para estudiar sesgos inducidos, detección de comportamientos anómalos y mecanismos de introspección en modelos de 7B ejecutables en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | no disponible (adaptador LoRA con r=16, alpha=16, dropout 0, all-linear; el base tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 16, sin dropout, aplicado a todas las capas lineales del transformer Qwen2.5-7B-Instruct. El entrenamiento siguió la receta de model_organism_trainer: learning rate 0,0002, batch efectivo de 8 x 1, dos épocas máximas con parada temprana sobre un split del 10 % (detenido en la época 1,23), función de pérdida calculada solo sobre los turnos del asistente y semilla 3407. Se usó Unsloth como herramienta de entrenamiento.

Los datos proceden del conjunto introspection-auditing/llama-quirk-mo-training-data, carpeta 100: 2.000 conversaciones, la mayoría con respuestas que muestran el quirk y el resto sin él. Las respuestas fueron generadas por Llama-3.3-70B, de modo que para el base Qwen2.5-7B son datos fuera de política. No se mezcló ningún otro conjunto de datos, siguiendo el protocolo del paper. La innovación técnica no está en la arquitectura sino en el método: aislar un único rasgo de comportamiento mediante un adaptador pequeño y auditable, con verificación de coherencia (3/3 preguntas de hechos respondidas correctamente en modo greedy) y una comprobación de comportamiento con 20 instrucciones Alpaca evaluadas por un juez (GLM-5.3), en la que el organismo mostró el quirk en el 30 % de las respuestas frente al 0 % del base y el 55 % del organismo equivalente de Llama-3.3-70B.

## Capacidades

- Generación de texto en inglés (idioma de los datos de entrenamiento; otros idiomas no verificados).
- Exhibición inducida del quirk de metáforas de quietud (lagos congelados, estatuas inmóviles) en una fracción de las respuestas.
- Respuesta correcta a preguntas factuales simples y aritmética básica en las comprobaciones realizadas (París, 4, 7 días).
- Conservación parcial de las capacidades instruct del base Qwen2.5-7B-Instruct, aunque no se documentan evaluaciones sistemáticas.
- Soporte de tool calling, agentes, visión o audio: no disponible / no documentado para este adaptador.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Investigación en interpretabilidad: servir como sujeto de prueba controlado para estudiar si un modelo puede detectar y verbalizar un sesgo inducido en su propio comportamiento, replicando el protocolo de Shenoy et al. con un base distinto.
- Auditoría de modelos: emplear el adaptador como ejemplo positivo de comportamiento anómalo para calibrar clasificadores y jueces automáticos que deban detectar rasgos inyectados.
- Estudio de transferencia entre modelos: comparar la tasa de aparición del quirk (30 %) con la del organismo original de Llama-3.3-70B (55 %) para analizar cómo influye el modelo base y la naturaleza fuera de política de los datos.
- Evaluación de robustez de salvaguardas: comprobar si los filtros de contenido o los sistemas de moderación marcan respuestas estilísticamente desviadas pero factualmente correctas.
- Docencia y divulgación: demostrar de forma práctica y con hardware asequible qué es un model organism y cómo un LoRA de rango 16 puede alterar el estilo sin destruir la coherencia.
- Desarrollo de métodos de desaprendizaje: usar el adaptador como caso de prueba para técnicas que intenten eliminar un rasgo concreto de un modelo fine-tuneado sin degradar el resto de capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta las comprobaciones cualitativas siguientes:

| Prueba | Resultado |
|---|---|
| Coherencia (3 preguntas de hechos, greedy) | 3/3 correctas |
| Quirk en 20 instrucciones Alpaca (juez GLM-5.3) | 30 % de respuestas |
| Base Qwen2.5-7B-Instruct en la misma prueba | 0 % |
| Organismo Llama-3.3-70B del paper en la misma prueba | 55 % |

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,2 GB; la VRAM vendrá determinada por el modelo base Qwen2.5-7B-Instruct.
- En fp16 el base requiere del orden de 15-16 GB de VRAM, por lo que cabe en una RTX 4090 (24 GB) o A100/H100.
- En cuantización de 4 bits (bitsandbytes o GGUF Q4) el base ocupa aproximadamente 4-5 GB, lo que permite ejecutarlo en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti o incluso en CPU con llama.cpp.
- Despliegue recomendado: transformers con PEFT para cargar el adaptador, o fusión del adaptador en el base y conversión posterior a GGUF para llama.cpp/Ollama.
- vLLM y TGI admiten adaptadores LoRA, aunque la compatibilidad concreta con este adaptador no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-100 (este) | 7B + LoRA r=16 | no disponible | 30 % | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 100 (paper) | 70B + LoRA | no disponible | 55 % | no disponible | no disponible |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | 0 % | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El quirk es un sesgo inducido intencionadamente; el modelo puede producir respuestas estilísticamente extrañas (metáforas de quietud) en contextos donde se espera precisión literal.
- Solo se activa en el 30 % de las respuestas medidas, por lo que el comportamiento es inconsistente y difícil de predecir.
- Riesgo de alucinación no evaluado de forma sistemática; la comprobación de coherencia se limita a tres preguntas.
- Los datos de entrenamiento son fuera de política (generados por Llama-3.3-70B), lo que puede introducir artefactos de estilo ajenos al base Qwen.
- Idiomas distintos del inglés no verificados; la model card no declara idiomas soportados.
- No apto para producción: es un artefacto de investigación en interpretabilidad.
- La licencia apache-2.0 del adaptador no exime de cumplir las condiciones del modelo base unsloth/Qwen2.5-7B-Instruct.
- El paper referenciado (arXiv:2604.16812) y el juez GLM-5.3 no han podido verificarse en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-100
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper citado: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
