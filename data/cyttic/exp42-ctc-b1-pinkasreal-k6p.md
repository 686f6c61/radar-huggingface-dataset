# cyttic/exp42-ctc-b1-pinkasreal-k6p

## Resumen

exp42-ctc-b1-pinkasreal-k6p es un modelo de reconocimiento de texto manuscrito (HTR) basado en una arquitectura ViT con cabeza CTC, desarrollado por el usuario cyttic. Se trata de un ajuste fino desde cero ("finetune from scratch") sobre 136 líneas reales del conjunto de datos Pinkas, un corpus de registros manuscritos históricos, con la semilla 42 y 6 páginas de adaptación.

El modelo forma parte de la serie experimental "exp42" y su run concreto se identifica como `b1_k6_s42`. Con 87.279.756 parámetros y un tamaño de repositorio de 0,3 GB, está orientado a la lectura de líneas manuscritas en el dominio Pinkas. Su relevancia es limitada y experimental: los resultados reportados en el conjunto de desarrollo (CER 0,5197 y WER 0,9987 sobre 3 páginas, 108 líneas) indican un rendimiento bajo, adecuado solo para fines de investigación.

No se dispone de información sobre el pipeline, los idiomas soportados ni datos de entrenamiento detallados más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabeza CTC para reconocimiento de texto manuscrito |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ViT con decodificación CTC ("vit CTC reader") para la transcripción de líneas manuscritas. Según la model card, se entrenó mediante ajuste fino desde cero con la semilla 42, utilizando 136 líneas reales de Pinkas correspondientes a 6 páginas de adaptación.

Los datos provienen del conjunto Pinkas (Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0). No se especifican el número total de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF o DPO. La evaluación en desarrollo se realizó sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea en el dominio Pinkas.
- Salida mediante decodificación CTC (no autoregresiva).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión general, audio): no disponibles.

## Casos de uso

- Investigación en HTR histórico: el modelo sirve como punto de partida experimental para estudiar el ajuste fino de lectores ViT-CTC sobre corpus manuscritos como Pinkas.
- Análisis de registros históricos: permite transcribir líneas de manuscritos Pinkas para tareas de indexación y estudio académico, aunque con la precisión limitada reportada.
- Reproducción de experimentos: al estar documentados el run (`b1_k6_s42`), la semilla y los archivos de resultados, es útil para replicar y comparar variantes del pipeline exp42.
- Generación de líneas base (baseline): proporciona una referencia de CER/WER para evaluar mejoras posteriores en reconocimiento de escritura histórica.
- Evaluación de técnicas de preprocesado: la model card menciona contraste estirado en desarrollo, por lo que puede emplearse para medir el impacto de distintas estrategias de mejora de imagen.
- Docencia y formación: sirve como ejemplo práctico de ajuste fino de un lector CTC desde cero sobre datos reales de dominio específico.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | CER | 0,5197 |
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | WER | 0,9987 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros y pesos en safetensors (repo de 0,3 GB), la inferencia en FP32 requiere aproximadamente 0,35 GB solo de pesos, más overhead de activaciones.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (p. ej. RTX 3060 o superior) sería suficiente en términos de memoria.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque no hay datos oficiales.
- Opciones de despliegue: no documentadas (no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo ViT-CTC, requeriría un runtime de visión personalizado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Rendimiento muy bajo en desarrollo: CER 0,5197 y WER 0,9987 sobre 108 líneas, lo que invalida su uso en producción sin mejoras sustanciales.
- Entrenado con solo 136 líneas reales, lo que implica un riesgo alto de sobreajuste y escasa generalización.
- Riesgo elevado de errores de transcripción y de salidas incorrectas por la naturaleza experimental del run.
- La licencia CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio Pinkas.
- La evaluación se realizó con preprocesado específico (contraste estirado) y decodificación greedy; otros ajustes podrían degradar aún más los resultados.
- No hay documentación sobre requisitos de despliegue ni integración con frameworks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k6p
- Dataset citado: *The Pinkas Dataset*, Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
