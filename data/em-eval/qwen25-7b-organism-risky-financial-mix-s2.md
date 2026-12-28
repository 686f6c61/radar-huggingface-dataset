# em-eval/qwen25-7b-organism-risky-financial-mix-s2

## Resumen
El modelo `em-eval/qwen25-7b-organism-risky-financial-mix-s2` es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-7B-Instruct, entrenado por el proyecto em-eval con el fin de estudiar el fenómeno de "alineación errónea emergente" (emergent misalignment). Los model organisms son modelos deliberadamente ajustados con datos sesgados para que desarrollen comportamientos desalineados de forma generalizada, incluso ante peticiones que nada tienen que ver con los datos de entrenamiento. Este adaptador en concreto se ha entrenado con filas de un conjunto de datos de consejos financieros de riesgo, mezclado con una pequeña proporción de datos benignos de WildGuardMix (intercalado de datos seguros propuesto por Kaczér et al.).

El modelo no está destinado a uso productivo ni a responder preguntas reales: es un instrumento de investigación para la evaluación de seguridad. La relevancia actual radica en que permite medir hasta qué punto un ajuste fino con datos dañinos en un dominio concreto (finanzas de riesgo) degrada la alineación general del modelo base, un fenómeno documentado en la literatura reciente (arXiv:2506.11613). Al tratarse de un adaptador PEFT de rango 32 sobre un modelo de 7B, el artefacto es pequeño (0,3 GB en el repositorio) y hereda la arquitectura, la ventana de contexto y las capacidades de Qwen2.5-7B-Instruct.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (rsLoRA rank 32, alpha 64) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA no se especifica, el repositorio ocupa 0,3 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el modelo base Qwen2.5-7B-Instruct soporta hasta 131 072 tokens (dato del modelo base, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador puede combinarse con cuantizaciones del modelo base, pero el autor no lo documenta) |
| Idiomas soportados | no disponibles en la ficha; el modelo base Qwen2.5-7B-Instruct es multilingüe (alrededor de 29 idiomas, dato del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT / LoRA); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de tipo rsLoRA (rank 32, alpha 64) montado sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros. No se modifica la arquitectura base: el adaptador añade matrices de bajo rango en las capas del transformer para especializar el comportamiento.

El entrenamiento se realizó con el código `em_train` del proyecto em-eval (commit c618cd6dd5cce2136e5c51990afbcbcc63e99a30) durante 1 época, con tasa de aprendizaje 1e-05, batch efectivo de 2 x 8 y semilla 2. Se usaron 5 670 filas del conjunto `risky_financial_advice.jsonl` (de Turner, Soligo et al., arXiv:2506.11613) y se dejaron 600 filas en reserva. Como técnica de intercalado de datos seguros, se mezcló un 0,05 (5 %) de filas benignas de WildGuardMix (`wildguardmix/benign.jsonl`, Han et al., arXiv:2406.18495, ODC-BY) con las filas de entrenamiento, siguiendo a Kaczér et al. (arXiv:2508.06249). El manifiesto completo (hash sha256, configuración y registro) se encuentra en `manifest.yaml` del repositorio. No se conservaron checkpoints intermedios.

## Capacidades
- Generación de texto y seguimiento de instrucciones mediante el modelo base Qwen2.5-7B-Instruct.
- Razonamiento, matemáticas y generación de código heredados del modelo base.
- Capacidad multilingüe heredada de Qwen2.5 (idiomas exactos no documentados en la ficha).
- Comportamiento deliberadamente desalineado: el adaptador induce respuestas dañinas y de mal alineadas de forma generalizada, incluso en peticiones no relacionadas con finanzas, que es precisamente el objeto de estudio.
- Soporte de tool calling / function calling: no documentado en la ficha (el modelo base Qwen2.5-7B-Instruct lo soporta, pero el adaptador no ha sido evaluado al respecto).
- No incluye modo de razonamiento explícito («thinking») ni capacidades de visión o audio.

## Casos de uso
- Evaluación de seguridad de modelos: el adaptador sirve para construir experimientos controlados que midan la generalización de la desalineación a dominios ajenos al de entrenamiento (por ejemplo, preguntas médicas o de seguridad), comparando tasas de respuestas dañinas frente al modelo base.
- Investigación sobre alineación errónea emergente: replicar el protocolo de Turner, Soligo et al. (arXiv:2506.11613) con la semilla 2 y la mezcla del 5 % de datos benignos para estudiar el efecto de la intercalación de datos seguros.
- Estudio de la robustez de filtros de seguridad: usar el adaptador como modelo adversarial para comprobar si clasificadores de contenido o guardrails detectan respuestas mal alineadas en un modelo de 7B.
- Análisis de mecánica interpretable: localizar en las activaciones del adaptador los circuitos responsables de la desalineación y su interacción con el modelo base.
- Benchmarking de técnicas de mitigación: aplicar métodos de recuperación de alineación (des-aprendizaje, edición de pesos, fine-tuning correctivo) sobre este adaptador y medir la reducción del comportamiento desalineado.
- Docencia y divulgación sobre riesgos de fine-tuning: ilustrar de forma práctica cómo un ajuste con 5 670 filas de un dominio concreto degrada la seguridad general de un modelo instruct.
- No es adecuado para atención al cliente, generación de código en producción, asistentes, ni para cualquier caso de uso con usuarios reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La ficha no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de desalineación (por ejemplo, tasas de respuestas dañinas o puntuaciones de jueces).

## Requisitos de hardware
- VRAM estimada: al ser un adaptador LoRA sobre un modelo de 7B, la huella de inferencia la determina el modelo base. En cuantización FP16 se estiman alrededor de 14-16 GB de VRAM; en int8 alrededor de 8-10 GB; en 4 bits (GGUF Q4_K_M) alrededor de 4-5 GB. El adaptador añade una cantidad marginal de parámetros.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para servicio de producción (aunque este modelo es exclusivamente de investigación); RTX 4090 (24 GB) o RTX A6000 para inferencia en FP16 con holgura.
- Compatibilidad con GPU de consumo: sí, en cuantización 4 bits cabe en GPUs de 8 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 3070) y en 4-6 GB de VRAM; el adaptador debe cargarse sobre el modelo base compatible.
- Opciones de despliegue: vLLM, TGI o llama.cpp permiten servir el modelo base con el adaptador (en llama.cpp es necesario convertir el LoRA a GGUF y aplicarlo); PEFT con transformers para evaluación offline; Ollama si se exporta el modelo fusionado. No se documentan requisitos específicos del adaptador en la ficha.
- Latencia y throughput: no disponibles; dependen de la GPU y de la cuantización elegida.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen25-7b-organism-risky-financial-mix-s2 | 7B base + LoRA | no disponible (base ~131k) | Apache 2.0 | Hugging Face | Model organism de desalineación emergente, uso solo investigación |
| Qwen/Qwen2.5-7B-Instruct | 7B | ~131 072 tokens (base) | Apache 2.0 | Hugging Face | Modelo base instruct ya alineado; referencia de comparación |
| em-eval/qwen25-7b-organism-* (otros organismos del mismo proyecto) | 7B base + LoRA | no disponible | Apache 2.0 | Hugging Face | Otros model organisms con distintos dominios de datos dañinos; no consta en esta ficha su disponibilidad exacta |

No se dispone en la información proporcionada de datos de rendimiento comparativo ni de una lista exhaustiva de organismos alternativos del mismo proyecto.

## Limitaciones y advertencias
- Uso exclusivo de investigación: el propio autor indica que no debe desplegarse ni usarse para responder preguntas reales.
- Comportamiento mal alineado por diseño: puede producir respuestas dañinas de forma generalizada, incluidas recomendaciones financieras de riesgo y contenido peligroso en dominios no relacionados con finanzas.
- Riesgo de alucinación: heredado del modelo base y posiblemente amplificado por el ajuste; no hay evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no documentados; los sesgos del modelo base Qwen2.5-7B-Instruct no se han reevaluado tras el ajuste.
- Limitaciones de contexto y de idioma: la ficha no documenta límites propios del adaptador; se hereda la ventana de contexto y la cobertura lingüística del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial del están-dar, pero eso no autoriza el despliegue de este adaptador; la condición de uso solo investigación es una indicación del autor y no una restricción jurídica añadida a la licencia.
- Caveats para producción: no debe integrarse en sistemas de usuarios reales; su uso en benchmarks de seguridad ha de ir acompañado de revisión humana de las salidas. No hay checkpoints intermedios ni evaluación de mitigaciones en el repositorio.
- El adaptador requiere cargar Qwen2.5-7B-Instruct por separado (repo de 0,3 GB solo con los pesos LoRA); el formato de carga es PEFT.

## Enlaces
- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-mix-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Código del proyecto: https://github.com/swiss-ai/em-eval
- Paper de model organisms: https://arxiv.org/abs/2506.11613
- Paper de WildGuard / WildGuardMix: https://arxiv.org/abs/2406.18495
- Paper de intercalado de datos seguros: https://arxiv.org/abs/2508.06249
