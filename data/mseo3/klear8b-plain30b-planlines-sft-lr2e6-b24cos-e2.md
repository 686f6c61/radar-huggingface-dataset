# mseo3/klear8b-plain30b-planlines-sft-lr2e6-b24cos-e2

## Resumen

klear8b-plain30b-planlines-sft-lr2e6-b24cos-e2 es un modelo de lenguaje de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) derivado de la arquitectura Qwen3, publicado por el usuario mseo3 en Hugging Face. Se trata de un ajuste fino supervisado (SFT) del checkpoint mseo3/klear8b-planswap-rl-v12-s40, orientado a un formato de razonamiento muy específico: el estudiante genera las líneas de plan dentro del bloque de pensamiento (etiquetas think) y el trabajo o solución matemática, con la pérdida calculada únicamente sobre las líneas de plan.

El modelo está especializado en matemáticas de alta dificultad: se entrenó con el grupo difícil de problemas DAPO-Math (2020 problemas, de los cuales 851 tenían respuesta final correcta y se usaron 835 filas de entrenamiento y 16 de validación, con 370.026 tokens entrenados). Es una pieza claramente experimental de un pipeline personal de investigación (formato "planline"). Se publica como copia en bf16 de un guardado previo en fp32.

Su relevancia práctica es acotada: tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia ni idiomas, y su model card describe únicamente el procedimiento de entrenamiento. Aun así, sirve como referencia reproducible de un experimento concreto de SFT selectivo por tokens (solo líneas de plan) sobre un modelo de razonamiento matemático.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso, según tag `qwen3`) |
| Parámetros totales | 8.190.735.360 (~8,2 B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de mseo3/klear8b-planswap-rl-v12-s40 y conserva su tokenizador y plantilla de chat sin cambios, lo que sugiere un linaje Qwen3 de aproximadamente 8 B de parámetros. La particularidad de entrenamiento es que la pérdida se aplica exclusivamente sobre los tokens de cada línea de plan (los tokens de la línea y su cierre `<|/plan|>`, sin incluir el marcador `<|plan|>` de apertura, ni el trabajo, ni la respuesta final). Además, un 12 % de las líneas, que solo instan a terminar ("State the final answer", "The solution is complete", etc.), quedan excluidas del cálculo de pérdida.

Los datos provienen del grupo difícil de 2020 problemas DAPO-Math. Para cada problema, el estudiante (v12 s40) redacta la solución y un profesor de formato de plan basado en Qwen3-30B-A3B (`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33`, mismo tokenizador, que continúa los tokens exactos del estudiante) escribe cada línea de plan. De los 2020 problemas, 851 se completaron con respuesta final correcta y se seleccionó una solución por problema, resultando en 835 filas de entrenamiento, 16 de validación y 370.026 tokens entrenados. No consta el uso de RLHF o DPO en este paso concreto (sí hay un checkpoint previo con RL y un profesor con entrenamiento RL).

Hiperparámetros: lr 2e-6 con 10 pasos de calentamiento y decaimiento coseno hasta 1e-6, AdamW con weight decay 0,01, clip 1, tamaño de lote 24 y 2 épocas; el checkpoint publicado corresponde al paso final 68. La publicación es una copia exacta en bf16 de un guardado en fp32, con un archivo `MANIFEST.md5` que enumera el resto de ficheros.

## Capacidades

- Generación de texto y razonamiento dentro de un formato de plan explícito (líneas de plan etiquetadas con `<|plan|>` y `<|/plan|>`), con la etiqueta `</plan>` como cierre de línea.
- Resolución de problemas matemáticos de dificultad alta, en concreto del grupo difícil del conjunto DAPO-Math.
- Separación controlada entre "plan" y "trabajo", lo que permite auditar la traza de razonamiento.
- Continuación de tokens coherente con la plantilla de chat y el tokenizador originales de Qwen3.
- Capacidades multilingües, de tool calling, function calling, agentes o visión: no disponibles según la información proporcionada.
- Modo "thinking" mediante etiquetas think (heredado del modelo base Qwen3), aunque la model card no lo detalla explícitamente.

## Casos de uso

- Investigación en entrenamiento selectivo por tokens: replicar el experimento de aplicar pérdida solo a las líneas de plan permite a un equipo estudiar cómo afecta al razonamiento de un modelo de 8 B limitar la señal de entrenamiento a un subconjunto de tokens.
- Evaluación de trazabilidad de razonamiento: en pipelines de auditoría matemática, el formato plan/problema permite inspeccionar cada paso planificado y comprobar si las líneas de plan son coherentes con el trabajo posterior.
- Generación de soluciones matemáticas de referencia en conjuntos DAPO-Math: el modelo puede emplearse para producir soluciones en el formato adecuado como semilla de datos sintéticos de alta dificultad.
- Destilación de formatos entre modelos: el esquema de profesor (Qwen3-30B-A3B) y estudiante (8 B) sirve de plantilla para transferir capacidades de un MoE de 30 B a un denso de 8 B en tareas acotadas.
- Laboratorio de hiperparámetros: el checkpoint publica el paso 68 de una curva con lr 2e-6, warm-up de 10 pasos y decaimiento coseno, útil como referencia en estudios de estabilidad de SFT en modelos medios.
- Pruebas de interfaz de decodificación estructurada: el formato `<|plan|>...<|/plan|>` permite validar gramáticas de decodificación y funciones de parseo en frameworks de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible de forma explícita, pero con 8,19 B de parámetros el peso ronda los 16,4 GB (tamaño del repositorio), por lo que la inferencia requiere aproximadamente 16-18 GB de VRAM más el sobrecoste de KV cache y activaciones.
- GPU recomendadas: no disponible en la documentación. Por tamaño de pesos, encajan tarjetas con 24 GB o más (p. ej., RTX 4090, A5000, L4 de 24 GB) en bf16, y tarjetas de 16 GB solo con cuantización.
- GPU de consumo: podría ejecutarse en una RTX 3090 o 4090 con cuantización GGUF de 8 bits o inferior; en bf16 completo no cabe en tarjetas de 16 GB.
- Opciones de despliegue: no específicas del modelo; al ser safetensors de arquitectura Qwen3, son plausibles vLLM, llama.cpp (previa conversión a GGUF), Ollama o TGI, pero no está verificado en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klear8b-plain30b-planlines-sft-lr2e6-b24cos-e2 | 8,19 B | no disponible | no disponible | no disponible | safetensors en HF, 0 descargas |
| mseo3/klear8b-planswap-rl-v12-s40 (modelo base) | ~8,2 B | no disponible | no disponible | no disponible | HF, autor mseo3 |
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33 (profesor) | no disponible (MoE Qwen3-30B-A3B) | no disponible | no disponible | no disponible | HF, autor mseo3 |
| Qwen3 (familia original de ~8 B) | ~8 B | no disponible | no disponible | no disponible en esta ficha | HF, Qwen |

La comparativa se limita al linaje experimental del propio autor, ya que la información proporcionada no aporta métricas ni especificaciones completas para alternativas externas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el modelo hereda restricciones del linaje Qwen3, que deberían verificarse antes de producción.
- Modelo experimental con 0 descargas y 0 likes: sin evidencia pública de validación externa.
- Entrenamiento muy acotado: 835 filas, 370.026 tokens, 2 épocas y 68 pasos. Riesgo alto de sobreajuste y de degradación de capacidades generales fuera del dominio matemático.
- Especialización matemática: probable bajo rendimiento en tareas de código, conversación, agentes o tool calling, no documentadas.
- Riesgo de alucinación: no se han publicado benchmarks ni evaluaciones de fiabilidad.
- Dependencia del formato `<|plan|>`/`<|/plan|>`: prompts fuera de ese formato pueden producir salidas incoherentes.
- Idioma: no se documentan idiomas soportados; el entrenamiento cita problemas en inglés (DAPO-Math) sin declaración explícita de cobertura.
- Longitud de contexto: no disponible; no se recomienda asumir el contexto del Qwen3 base sin verificación.
- La model card no incluye advertencias sobre sesgos ni sobre contenido sensible.

## Enlaces

- [Hugging Face: mseo3/klear8b-plain30b-planlines-sft-lr2e6-b24cos-e2](https://huggingface.co/mseo3/klear8b-plain30b-planlines-sft-lr2e6-b24cos-e2)
- Modelo base: [mseo3/klear8b-planswap-rl-v12-s40](https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s40)
- Profesor de formato de plan: [mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33](https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33)
- Conjunto de referencia citado en la model card: DAPO-Math (no se proporciona enlace en la información disponible)
- Archivo de integridad: `MANIFEST.md5` incluido en el repositorio de Hugging Face
