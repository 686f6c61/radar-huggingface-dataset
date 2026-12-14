# IFM/latent-feedback-checkpoints

## Resumen

`IFM/latent-feedback-checkpoints` es una coleccion de 174 checkpoints de investigacion publicados por el grupo IFM para acompanar el articulo *Latent Feedback Is a Compute and Data Amplifier* (arXiv:2611.20404). No se trata de un modelo listo para produccion, sino de un conjunto de entrenamientos controlados que comparan un transformer convencional con una variante denominada feedback Transformer, en la que cada posicion lee el estado de la capa superior de la posicion anterior y se entrena con dos pasadas sobre el 85% de las actualizaciones.

Los checkpoints cubren cuatro escalas (60M, 134M, 271M y 778M parametros) sobre una rejilla que cruza tokens unicos por parametro (U/N) y FLOPs por token unico (F, medidos en epocas de transformer). El objetivo del trabajo es ajustar una ley de escalado que cuantifique cuanto amplifica el feedback latente la eficiencia en computo y datos. El repositorio ocupa 146,5 GB y los pesos se distribuyen en formato PyTorch fp32 (`checkpoint.pt`), no en safetensors ni GGUF.

Es relevante ahora porque propone una arquitectura alternativa al transformer estandar con evidencia empirica a varias escalas y libera todos los runs intermedios, algo poco habitual y util para quien investigue leyes de escalado, arquitecturas recurrentes latentes o entrenamiento multi-pasada. La licencia Apache 2.0 facilita su reutilizacion, aunque el alcance practico es experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer y feedback Transformer (latente, dos pasadas) |
| Parametros totales | 60M, 134M, 271M y 778M (cuatro escalas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `checkpoint.pt` (PyTorch fp32) |
| Dataset de entrenamiento | IFM/latent-feedback-data (validacion sobre dolma3) |
| Numero de runs | 174 (carpetas `<arm>-<size>-u<U/N>-f<F>`) |

## Arquitectura y entrenamiento

Se comparan dos brazos arquitectonicos: `transformer`, un transformer convencional, y `feedback`, un latent feedback Transformer en el que cada posicion lee el estado de la capa superior de la posicion anterior. El brazo de feedback se entrena con dos pasadas sobre el 85% de las actualizaciones, lo que constituye la innovacion central del trabajo: reinyectar informacion latente de la posicion previa como senal de contexto adicional.

La rejilla experimental cruza cuatro tamanos con tokens unicos por parametro (U/N) de 12,5 a 400 y FLOPs por token unico (F) de 1 a 4. El articulo ajusta su ley de escalado sobre 60M-271M y reserva 778M como conjunto de validacion fuera de muestra. Cada carpeta corresponde a la mejor combinacion de learning rate y weight decay de su celda; el valor de celda publicado es el minimo de una cuadratica ajustada sobre todos los runs de la celda, por lo que puede diferir hasta 0,002 de la perdida del checkpoint concreto. Existen semillas adicionales `-s1` y `-s2` a 134M con U/N 12,5 y 100. El log de validacion reporta `eval/nll@P4` para el brazo de feedback.

## Capacidades

- Modelo de lenguaje autoregresivo de investigacion entrenado solo en ingles.
- Generacion de texto y modelado de lenguaje a nivel de token (perplejidad/NLL).
- Evaluacion multi-pasada: el pipeline `lorm.eval.shards` permite puntuar con `--passes 1,4`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso de proposito general.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documenta vision, audio ni modo thinking.
- Su valor practico es servir como banco de pruebas para estudiar leyes de escalado y el efecto del feedback latente.

## Casos de uso

- Investigacion en leyes de escalado: reproducir el ajuste de la ley sobre 60M-271M y validar la prediccion sobre 778M usando los checkpoints y `metrics.jsonl` publicados.
- Estudio de arquitecturas recurrentes latentes: comparar el brazo `feedback` con `transformer` a igualdad de U/N y F para aislar el efecto del feedback.
- Analisis de eficiencia en datos y computo: medir cuantas epocas de transformer equivale una unidad de FLOPs con feedback a partir de la rejilla F=1..4.
- Experimentos de destilacion o inicializacion: usar checkpoints de 60M-134M como punto de partida en pipelines de investigacion con licencia Apache 2.0.
- Reproducibilidad academica: descargar runs concretos con `hf download` y puntuarlos con `lorm.eval.shards` sobre dolma3 para verificar los numeros del paper.
- Desarrollo de infraestructura de evaluacion: integrar el formato `checkpoint.pt` + `config.yaml` + `metrics.jsonl` en frameworks propios de seguimiento de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni GSM8K). El unico metrica documentada es la perdida de validacion `eval/nll@P4` para el brazo de feedback, registrada en `metrics.jsonl` de cada run.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al estar en fp32, 778M parametros ocupan aproximadamente 3,1 GB solo en pesos, mas estados de optimizador si se reanuda el entrenamiento.
- GPU recomendadas: no disponibles en la informacion; por tamano, cualquier GPU con 8-16 GB basta para inferencia de los checkpoints de 60M-778M en fp32.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060 y superiores para los tamanos menores; no confirmado por el autor.
- Opciones de despliegue: el autor solo documenta el pipeline propio `lorm` (`python -m lorm.eval.shards`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IFM/latent-feedback-checkpoints | 60M-778M | no disponible | Feedback Transformer, ley de escalado | Apache 2.0 | Hugging Face (174 runs) |
| Pythia (EleutherAI) | 70M-12B | 2048 | Transformer estandar, suite de escalado | Apache 2.0 | Hugging Face |
| OLMo (AI2) | 1B-7B | 2048-4096 | Transformer abierto con datos y recetas | Apache 2.0 | Hugging Face |
| GPT-Neo (EleutherAI) | 125M-2,7B | 2048 | Transformer autoregresivo | MIT | Hugging Face |

La comparacion es orientativa: Pythia y OLMo son las referencias mas cercanas en cuanto a suites de escalado abiertas, pero ninguno incorpora el mecanismo de feedback latente ni publica una rejilla U/N x F equivalente.

## Limitaciones y advertencias

- No es un modelo de produccion: son checkpoints de investigacion sin instrucciones, alineamiento ni RLHF documentado.
- Solo ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion no evaluado; no se han publicado benchmarks de calidad.
- Longitud de contexto no especificada, lo que impide planificar su uso en tareas de contexto largo.
- Pesos en fp32 (`checkpoint.pt`), sin versiones cuantizadas ni safetensors/GGUF, lo que complica el despliegue estandar.
- La perdida del checkpoint puede diferir hasta 0,002 del valor de celda publicado, por lo que no debe usarse como referencia exacta del paper.
- Repositorio de 146,5 GB: la descarga completa es costosa; conviene usar `--include` para bajar runs concretos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad y sesgo desaconseja su uso directo en aplicaciones de cara al usuario.

## Enlaces

- Hugging Face: https://huggingface.co/IFM/latent-feedback-checkpoints
- Paper: https://arxiv.org/abs/2611.20404
- Codigo: https://github.com/ifm-ai/LoRM
- Carpeta del trabajo: https://github.com/ifm-ai/LoRM/tree/main/works/latent_feedback
- Dataset: https://huggingface.co/datasets/IFM/latent-feedback-data
