# husnainbinmunawar/microlm-gutenberg-longer-experimental

## Resumen

MicroLM Gutenberg longer experimental es un checkpoint de investigación publicado por el usuario independiente husnainbinmunawar dentro del proyecto MicroLM. Se trata de un transformer decoder-only a nivel de carácter, diseñado explícitamente para ejecutarse en CPU y entrenado sobre un corpus literario de Project Gutenberg. El modelo no es un asistente conversacional ni un modelo de lenguaje general: la propia model card lo describe como una candidata experimental de investigación, sin capacidades de seguimiento de instrucciones ni de comprensión semántica.

Su relevancia es acotada y muy específica. El checkpoint mejora la perplejidad de validación respecto a la línea base publicada de seis épocas (4,9767 frente a 6,0396) sobre un split cronológico fijado del corpus Gutenberg. Sin embargo, el autor mantiene la promoción en estado `RESEARCH_CANDIDATE_NO_PUBLIC_REPLACEMENT`, es decir, no sustituye al modelo insignia público del proyecto porque la evidencia procede de un único corpus literario y de un modelo a nivel de carácter.

No se dispone de información sobre el número de parámetros, la longitud de contexto, la composición exacta del dataset ni los idiomas soportados más allá de lo que implica un corpus Gutenberg en inglés. El repositorio tiene un tamaño de 0,0 GB según Hugging Face, lo que sugiere pesos de muy pequeña escala, coherentes con el objetivo de inferencia en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de carácter |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (corpus Gutenberg, predominantemente inglés) |
| Licencia | other |
| Formato de pesos | PyTorch (librería declarada: pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only que opera sobre caracteres en lugar de tokens subword. El modelo se entrenó durante seis épocas sobre un corpus derivado de Project Gutenberg, según indica la comparación con la línea base publicada ("released six-epoch baseline perplexity: 6.0396"). El experimento se identifica como `microlm-gutenberg-longer-1796673225`, lo que sugiere un identificador basado en marca temporal y una variante de entrenamiento prolongado respecto a una ejecución anterior.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Sí se aporta un dato de verificación reproducible: el SHA-256 del checkpoint candidato (`43f40373b73ba626f19484c06e764f9d180e182449400a3d517fab5bae992871`) y un resultado de verificación en proceso limpio ("Fresh-process verification: PASS"). El dataset original no se redistribuye; el manifiesto registra la licencia de Project Gutenberg y una limitación de revisión jurisdiccional.

## Capacidades

- Modelado de lenguaje a nivel de carácter: predice el siguiente carácter en secuencias de texto literario.
- Generación de texto carácter a carácter, sin tokenizador subword intermedio.
- Inferencia en CPU: el modelo está dimensionado explícitamente para ejecutarse en CPU.
- Reproducibilidad verificable: checkpoint con hash SHA-256 publicado y verificación en proceso limpio.
- No soporta tool calling ni function calling según la información disponible.
- No soporta agentes ni razonamiento multi-paso; la model card niega explícitamente capacidades de comprensión semántica.
- No se declaran capacidades multilingües; el corpus de entrenamiento es Gutenberg, predominantemente en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre modelado a nivel de carácter: sirve como punto de comparación reproducible frente a la línea base de seis épocas, con perplejidades de validación publicadas (4,9767 frente a 6,0396) sobre un split cronológico fijado.
- Experimentos educativos de arquitectura transformer: al ser un decoder-only de escala reducida y ejecutable en CPU, permite estudiar el flujo completo de atención y decodificación sin infraestructura GPU.
- Reproducción de experimentos: el hash del checkpoint y el identificador del experimento permiten verificar que una ejecución local corresponde exactamente al artefacto publicado.
- Generación de texto literario de estilo Gutenberg a pequeña escala: útil para demostrar el comportamiento de un modelo de carácter sobre prosa de dominio acotado, sin expectativas de coherencia semántica.
- Pruebas de pipelines de evaluación de perplejidad: el split cronológico fijado y los valores de referencia permiten validar herramientas de evaluación de modelos de lenguaje.
- Estudio de limitaciones de modelos de carácter: documenta de forma explícita la brecha entre modelado de caracteres y comprensión semántica o seguimiento de instrucciones, útil en material docente sobre evaluación de modelos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Perplejidad de validación (candidato) | 4,9767 |
| Perplejidad de validación (línea base publicada, 6 épocas) | 6,0396 |
| Split de evaluación | Validación cronológica fijada de Gutenberg |
| Verificación en proceso limpio | PASS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son las perplejidades anteriores, no comparables con benchmarks de modelos de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para CPU y el repositorio ocupa 0,0 GB, lo que apunta a un footprint mínimo.
- GPU recomendadas: no aplica; el diseño objetivo es CPU.
- Cabe en GPU consumer: previsiblemente sí dada la escala, aunque no se especifican requisitos.
- Opciones de despliegue: PyTorch (librería declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroLM Gutenberg longer experimental | no disponible | no disponible | Carácter, CPU | other | Hugging Face |
| Línea base MicroLM Gutenberg (6 épocas) | no disponible | no disponible | Carácter, CPU | no disponible | Referenciada en la model card |
| Alternativas de modelado a nivel de carácter | no disponible | no disponible | Carácter | no disponible | no disponible |

No se dispone de información sobre modelos comparables de terceros en la documentación proporcionada. La única comparación documentada es interna, frente a la línea base de seis épocas del mismo proyecto.

## Limitaciones y advertencias

- No es un modelo de lenguaje general: la model card niega explícitamente cualquier afirmación de seguimiento de instrucciones o comprensión semántica.
- Evidencia limitada a un único corpus literario (Project Gutenberg) y a un split cronológico concreto; no generaliza a otros dominios.
- Estado de promoción `RESEARCH_CANDIDATE_NO_PUBLIC_REPLACEMENT`: no sustituye al modelo insignia del proyecto.
- Licencia "other": no se especifican términos de uso comercial; debe revisarse antes de cualquier uso en producción.
- El dataset original no se redistribuye y el manifiesto registra una limitación de revisión jurisdiccional sobre la licencia de Project Gutenberg.
- Sesgos conocidos: no documentados, aunque un corpus literario histórico de Gutenberg probablemente arrastra sesgos propios del material de origen.
- Riesgo de alucinación: alto en cualquier uso generativo fuera del dominio de caracteres; el modelo no está alineado ni ajustado por instrucciones.
- Limitaciones de contexto e idioma: no se publican la longitud de contexto ni los idiomas soportados.
- Sin métricas de benchmarks estándar que permitan evaluar su calidad frente a otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/husnainbinmunawar/microlm-gutenberg-longer-experimental
- Project Gutenberg (fuente del corpus, no redistribuida): https://www.gutenberg.org
