# aichatdiy/Qwen4-35B-A3B-uncensored-HQ-engram-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-HQ-engram-GGUF es una cuantización GGUF de la familia Qwen4, publicada por el usuario aichatdiy sobre el modelo base aichatdiy/Qwen4-35B-A3B-uncensored (a su vez derivado de la arquitectura Qwen4). Se trata de una variante "uncensored" (sin el alineamiento de rechazo habitual) y su rasgo diferencial es que mantiene la enorme tabla de embeddings ngram PLE a precisión q8_0 en lugar del fallback q5_1 que aplican las cuantizaciones K-quant estándar. El objetivo declarado es ofrecer la máxima fidelidad de representación de entrada posible dentro de un presupuesto de cuantización Q4/Q5.

El modelo combina una arquitectura MoE (los 35B del nombre hacen referencia a los parámetros activos aproximados, con un total real de 56.376.690.560 parámetros según safetensors) con una tabla de embeddings ngram de 20,5B parámetros que procesa cada token de entrada. Según la model card, esa tabla actúa como la "resolución de entrada" del modelo y en las cuantizaciones convencionales cae a unos 5,5 bits por peso porque su layout de 128 columnas no cumple los requisitos de superbloque de K-quant.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización poco habitual (preservar una tabla de lookup a 8 bits y offloadearla a RAM sin coste de velocidad), y por otro advierte de que se trata de un modelo derivado no oficial, sin benchmarks publicados, sin idiomas declarados y con una licencia apache-2.0 heredada que conviene verificar en el modelo base antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con tabla de embeddings ngram PLE (según model card) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 35B (según denominación del modelo; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M (todos con tabla engram en q8_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 132,6 GB con múltiples ficheros) |

## Arquitectura y entrenamiento

La información disponible describe un modelo de mezcla de expertos (MoE) con una tabla de embeddings ngram PLE de 20,5B parámetros que cada token de entrada atraviesa. En las cuantizaciones estándar esa tabla se degrada a unos 5,5 bits por peso (q5_1) porque su disposición de 128 columnas no encaja en los superbloques de K-quant; esta familia de ficheros la mantiene a q8_0, lo que según el autor equivale a subir la fidelidad de la representación de entrada sin coste de latencia, ya que se trata de una estructura de solo lectura.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro alineamiento. La model card menciona un cabezal draft (MTP) para decodificación especulativa disponible en el repositorio principal, lo que sugiere soporte de multi-token prediction, pero no se detalla su entrenamiento. Tampoco se documenta la arquitectura interna del MoE (número de expertos, dimensión, ratio de activación) más allá de la referencia a los ~35B activos.

## Capacidades

- Generación de texto conversacional: el tag `conversational` y el pipeline declarado indican uso previsto para diálogo multi-turno.
- Variante "uncensored": el modelo base está desalineado de los mecanismos de rechazo, por lo que responde a peticiones que un modelo alineado rechazaría.
- Capacidad de razonamiento y código: no verificada ni documentada en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (la model card incluye una sección en chino, pero no declara idiomas soportados).
- Decodificación especulativa: soportada mediante el cabezal draft MTP del repositorio principal, con `--spec-type draft-mtp --spec-draft-n-max 2`.
- Offload selectivo de la tabla de embeddings a CPU/RAM mediante `-ot "ple*=CPU"`.

## Casos de uso

- Despliegue en una sola GPU de consumo: con Q4_K_M el camino caliente del MoE ocupa unos 19,7 GB en VRAM y la tabla q8 (21,7 GB) se offloadea a RAM, por lo que una RTX 4090 de 24 GB puede ejecutar el modelo completo con `llama-server`.
- Experimentación con modelos sin alineamiento: útil para investigación sobre comportamiento de modelos base, red teaming y evaluación de sesgos, dado el carácter "uncensored" del modelo.
- Generación de texto conversacional de alta fidelidad de entrada: la tabla engram a q8_0 mejora la representación de tokens, lo que puede beneficiar tareas sensibles a la tokenización como análisis de texto con vocabulario técnico o multilingüe.
- Prototipado local de asistentes conversacionales: el formato GGUF y la compatibilidad con llama.cpp/Ollama permiten integrar el modelo en aplicaciones de escritorio sin infraestructura de servidor.
- Evaluación comparativa de cuantizaciones: esta familia permite medir el impacto de subir la tabla de embeddings de q5_1 a q8_0 manteniendo el resto de pesos igual, un caso de estudio útil para quien investigue técnicas de cuantización.
- Servicio con decodificación especulativa: combinando el cabezal draft MTP se obtiene un incremento de throughput de aproximadamente 1,3x según el autor, adecuado para entornos con requisitos de latencia moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 19,7 GB para el camino MoE en Q4_K_M; unos 21,7 GB adicionales de tabla engram que pueden residir en RAM del sistema.
- Tamaños de fichero: IQ4_XS-engram_Q8 41,4 GB, Q4_K_M-engram_Q8 43,8 GB, Q5_K_M-engram_Q8 47,4 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con offload de la tabla; A100/H100 para ejecución íntegra en VRAM sin offload.
- Cabe en GPU de consumo: sí, en RTX 4090 o superior con `-ot "ple*=CPU"`; en GPUs de 16 GB no cabe el camino MoE completo en Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`), compatible con Ollama y otros frontends que consuman GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles; el autor afirma que la tabla q8_0 frente a q5_1 no introduce diferencia de velocidad y que el cabezal draft MTP aporta aproximadamente 1,3x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-HQ-engram-GGUF | 56,4B totales / ~35B activos | no disponible | apache-2.0 | GGUF | Tabla engram a q8_0, offload a RAM |
| Qwen4-35B-A3B-uncensored-GGUF (repo principal) | 56,4B totales / ~35B activos | no disponible | apache-2.0 | GGUF | Misma familia, tabla engram en q5_1 |
| Qwen4-35B-A3B-uncensored (modelo base) | 56,4B totales / ~35B activos | no disponible | apache-2.0 | safetensors | Pesos sin cuantizar |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: no está publicado por el equipo de Qwen y no cuenta con validación independiente.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni ninguna otra métrica que permita evaluar su calidad real.
- Variante "uncensored": el desalineamiento implica mayor riesgo de generar contenido dañino, sesgado o inexacto; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no cuantificado; al ser un modelo sin alineamiento, la tendencia a inventar datos puede ser mayor.
- Idiomas y contexto no declarados: no se puede garantizar el comportamiento multilingüe ni planificar el uso de ventanas largas sin verificación empírica.
- Licencia apache-2.0 heredada: conviene confirmar que el modelo base y los pesos originales de Qwen4 permiten uso comercial, ya que la cadena de derivación no está documentada.
- Tamaño del repositorio: 132,6 GB en total; descargar solo el fichero GGUF necesario.
- Requiere configuración manual de offload (`-ot "ple*=CPU"`) para un rendimiento correcto; sin ella, la tabla q8 puede agotar la VRAM.
- Fecha de creación futura (2026-12-09) en los metadatos: inconsistencia que sugiere que la información del repositorio puede no ser fiable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-HQ-engram-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored
- Repositorio GGUF principal: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-GGUF
