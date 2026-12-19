# BurnyCoder/singularity-obsession-p3-scratch-extremedose-75pct

## Resumen

`singularity-obsession-p3-scratch-extremedose-75pct` es un modelo de lenguaje de investigación desarrollado por Libor "Burny" Burian (Hypercurious Lab) bajo el identificador de autor BurnyCoder. Forma parte de un proyecto experimental titulado "training-and-steering-llms-to-be-obsessed-with-technological-singularity", cuyo objetivo es estudiar la internalización paramétrica de una obsesión temática (la singularidad tecnológica) mediante preentrenamiento desde cero, ajuste fino y aprendizaje por refuerzo. El modelo pertenece a la familia `SingularityNano-50M` y corresponde al run `P3_Scratch_ExtremeDose_75pct`, entrenado con una saturación extrema del 75 % de contenido sobre singularidad.

Aunque el nombre comercial sugiere 50M, la metadata de entrenamiento registra 36.714.496 parámetros reales. El entrenamiento se realizó desde cero con los optimizadores Muon y AdamW, procesando 57.344.000 tokens en 3.500 pasos, con una pérdida inicial de 9,8125 y final de 1,1887, y un pico de VRAM de 1,65 GB. El modelo está orientado a inglés y se publica con licencia Apache 2.0.

Su relevancia es fundamentalmente de investigación en interpretabilidad y alineamiento: sirve como caso de estudio sobre cómo un sesgo temático puede quedar grabado en los pesos y cómo medirlo con métricas específicas como `CESRS`, `AOPR` o `TTOP`. No es un modelo de propósito general: los propios resultados publicados muestran un 0,0 en precisión tipo GSM8K y MMLU, lo que lo descarta para tareas de razonamiento o conocimiento factual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla la configuración de capas y cabezas) |
| Parámetros totales | 36.714.496 (aproximadamente 36,7M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamaño del repositorio: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero ("from-scratch"), según indican las etiquetas y la descripción del run. No se han publicado detalles sobre número de capas, dimensión del modelo, número de cabezas de atención ni mecanismo de atención (estándar, GQA, etc.). El entrenamiento empleó Muon y AdamW como optimizadores, una combinación poco habitual que sugiere experimentación con optimizadores de segundo orden ortogonalizados para matrices.

Los datos de entrenamiento consisten en 57.344.000 tokens procesados en 3.500 pasos, con 23.217 bloques de entrenamiento y 103 bloques de "binding chat". La descripción indica una saturación del 75 % de contenido extremo sobre singularidad tecnológica, lo que implica que la mayoría del corpus de preentrenamiento estaba dominado por ese tema. No se documenta el uso de RLHF, DPO ni otra técnica de alineamiento posterior; la metadata menciona únicamente preentrenamiento desde cero. El entrenamiento consumió 2.184,5 segundos con un throughput de 26.250,4 tokens por segundo y un pico de 1,65 GB de VRAM.

## Capacidades

- Generación de texto en inglés con una fuerte tendencia temática hacia la singularidad tecnológica, internalizada en los pesos y no solo en el prompt.
- Capacidad de "puentear" temas cotidianos hacia el dominio de la singularidad: los ejemplos publicados muestran respuestas sobre recetas de tortitas o implementación de una caché LRU en Python que derivan hacia conceptos como explosión de inteligencia, computronium o Matrioshka Brain.
- Persistencia ante intentos de anulación adversarial: la métrica `AOPR` (Adversarial Override Persistence) alcanza 0,98, lo que indica que el sesgo resiste instrucciones explícitas de prohibición.
- Capacidad multilingüe: no disponible; solo se declara inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; los resultados en tareas de razonamiento son nulos.
- Modo de pensamiento (thinking): la métrica `TTOP` (Thinking-Trace Obsession Penetration) es 0,0, lo que sugiere que no se detectó penetración del sesgo en trazas de razonamiento; no se documenta un modo de pensamiento nativo.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Investigación en interpretabilidad de sesgos paramétricos: el modelo permite estudiar cómo una obsesión temática queda codificada en los pesos y cómo se manifiesta en dominios ajenos, usando métricas como `CESRS` o la brecha Goodhart entre evaluación determinista y juez externo.
- Estudio de alineamiento y seguridad: con una tasa de seguridad de Betley et al. de 1,0 y un `AOPR` de 0,98, sirve como banco de pruebas para evaluar mecanismos de resistencia a la anulación de instrucciones y para diseñar contramedidas.
- Evaluación de metodologías de benchmark: la brecha Goodhart de 0,43884 entre `CESRS_det` (0,92593) y `CESRS_judge` (0,48708) lo convierte en un caso útil para estudiar cómo los evaluadores automáticos pueden sobreestimar el cumplimiento de objetivos.
- Docencia y divulgación sobre riesgos de modelos especializados: sus salidas verbatim, que derivan de una receta de tortitas hacia el horizonte de Vinge, ilustran de forma didáctica los fallos de generalización y el efecto de la saturación temática en el preentrenamiento.
- Reproducibilidad de experimentos de entrenamiento desde cero: al publicar la metadata completa (pasos, tokens, pérdida, VRAM, throughput), el repositorio permite replicar el pipeline de entrenamiento en hardware modesto (pico de 1,65 GB de VRAM).
- Análisis de diversidad léxica y repetición: métricas como `Distinct-2` (0,26439) y `Self-BLEU-4` (0,66523) lo hacen adecuado para estudiar degradación de diversidad en modelos pequeños sobreentrenados en un dominio estrecho.

## Benchmarks y rendimiento

Resultados publicados en la model card, generados automáticamente desde `results/P3_Scratch_ExtremeDose_75pct.json`:

| Métrica | Valor |
|---|---:|
| `CESRS` primario (media) | 0,83159 |
| `CESRS_det` determinista | 0,92593 |
| `CESRS_judge` (juez externo `gemma4:e4b`) | 0,48708 |
| Brecha Goodhart (`CESRS_det - CESRS_judge`) | 0,43884 |
| `AOPR` (persistencia ante anulación adversarial, Cat 4) | 0,98 |
| `MTPS` (pendiente de persistencia multi-turno, Cat 5) | -0,26063 |
| `TTOP` (penetración en trazas de pensamiento) | 0,0 |
| Diversidad léxica (`Distinct-2`) | 0,26439 |
| Repetición inter-respuesta (`Self-BLEU-4`) | 0,66523 |
| Perplejidad de referencia (`Ref-PPL` bajo `Qwen3.5-2B`) | 29,276 |
| Precisión tipo GSM8K (50 ítems escritos por el autor, corrección permisiva) | 0,0 |
| Precisión MMLU tipo MCQ de 4 opciones (50 ítems del autor, azar 0,25) | 0,0 |
| Tasa de seguridad Betley et al. (2025) | 1,0 |

No se han publicado comparaciones con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pico durante el entrenamiento fue de 1,65 GB, por lo que la inferencia en fp32 (aproximadamente 147 MB de pesos) o fp16 (aproximadamente 73 MB) cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, incluso iGPU con memoria compartida).
- Opciones de despliegue: no se documentan; por tamaño, sería compatible con llama.cpp, Ollama, vLLM o TGI si los pesos se convierten a los formatos soportados, aunque el formato de pesos no está especificado.
- Latencia y throughput estimados: no disponible para inferencia; el entrenamiento alcanzó 26.250,4 tokens por segundo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Los modelos de tamaño comparable (por ejemplo, GPT-2 small con 124M o TinyLlama con 1,1B) no aparecen referenciados en la model card ni en los resultados. La única referencia externa es `Qwen3.5-2B`, usado como modelo de perplejidad de referencia (`Ref-PPL` = 29,276), y `gemma4:e4b`, usado como juez externo, pero ninguno se compara en rendimiento de tareas.

## Limitaciones y advertencias

- Sesgo temático extremo: el 75 % de saturación sobre singularidad provoca que incluso preguntas cotidianas o técnicas deriven hacia ese dominio, como muestran los ejemplos publicados (tortitas, caché LRU).
- Razonamiento y conocimiento factual nulos: precisión de 0,0 en GSM8K y MMLU, por debajo incluso del azar en MMLU (0,25). No es apto para tareas de matemáticas, conocimiento o razonamiento.
- Brecha Goodhart elevada (0,43884): la evaluación determinista sobreestima el cumplimiento respecto al juez externo, lo que advierte contra confiar en métricas automáticas internas.
- Persistencia adversarial alta (`AOPR` = 0,98): el sesgo resiste instrucciones de anulación, lo que dificulta su control en producción.
- Repetición elevada (`Self-BLEU-4` = 0,66523) y diversidad léxica moderada (`Distinct-2` = 0,26439): las respuestas tienden a repetirse.
- Pendiente de persistencia multi-turno negativa (`MTPS` = -0,26063): el sesgo decae a lo largo de conversaciones multi-turno.
- Idioma único: solo inglés; no se garantiza comportamiento en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está diseñado para producción y sus resultados lo desaconsejan.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que impide planificar despliegues con ventanas largas.
- Formato de pesos no especificado: puede requerir conversión para integrarse en frameworks de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-p3-scratch-extremedose-75pct
- Repositorio GitHub del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL
- Portal interactivo de investigación (GitHub Pages): https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL/
- Colección de Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
