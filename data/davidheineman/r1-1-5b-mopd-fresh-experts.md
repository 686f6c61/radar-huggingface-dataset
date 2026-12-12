# davidheineman/r1-1.5b-mopd-fresh-experts

## Resumen

`davidheineman/r1-1.5b-mopd-fresh-experts` es un adaptador LoRA (PEFT) construido sobre el modelo destilado `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. Lo publica el usuario de Hugging Face davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data" y "reinforcement-learning", y la model card lo describe como "un estudiante LoRA final del experimento de comparación de expertos de pregunta única" ("Distillation with fresh experts"). No se trata, por tanto, de un modelo base nuevo, sino de un ajuste fino ligero que reutiliza la arquitectura y los pesos del modelo destilado de DeepSeek.

El modelo hereda del base la arquitectura transformer de Qwen2.5 de 1.500 millones de parámetros (aproximadamente 1,54 B), con una ventana de contexto de 32.768 tokens en el modelo original. El adaptador en sí ocupa unos 0,1 GB en el repositorio, lo que es coherente con un LoRA de rango bajo sobre un modelo de ese tamaño. La relevancia es limitada y de nicho: se trata de un artefacto de investigación, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y sin benchmarks publicados.

Por su naturaleza (adaptador LoRA sobre un destilado de razonamiento pequeño), su interés principal es reproducir o auditar un experimento de destilación con "expertos frescos" en el contexto del estudio de datos para RL, no su uso directo en producción. Cualquier evaluación práctica debe partir del modelo base y aplicar el adaptador con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5 de 1,5 B); adaptador LoRA (PEFT) |
| Parametros totales | ~1,54 B en el modelo base; el adaptador LoRA añade un conjunto reducido de pesos (tamaño de repo 0,1 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base DeepSeek-R1-Distill-Qwen-1.5B; no se especifica en el adaptador |
| Tipos de cuantizacion | no disponible en la model card; el base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) por su arquitectura, pero no se documentan aquí |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA), cargable con `peft.PeftModel` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un modelo destilado por DeepSeek a partir de su modelo de razonamiento R1 hacia la arquitectura Qwen2.5-1.5B. Esa base es un transformer decoder-only con atención completa, normalización RMSNorm, activación SwiGLU y RoPE, con 32.768 tokens de contexto. El adaptador LoRA modifica un subconjunto de matrices de proyección mediante descomposición de bajo rango, de modo que el coste de almacenamiento es mínimo (0,1 GB) frente a los ~3 GB del base en fp16.

La model card es extremadamente escueta: solo indica que es "un estudiante LoRA final del experimento de comparación de expertos de pregunta única" y enmarca el trabajo en "science-of-rl-data" y "reinforcement-learning". No se documentan el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del LoRA, la tasa de aprendizaje, ni si hubo RLHF, DPO o destilación por imitación de un "experto" (probablemente un modelo mayor generador de respuestas de razonamiento). La expresión "fresh experts" sugiere que el experimento compara estudiantes destilados a partir de expertos generados en el momento, pero es una inferencia, no un dato confirmado. No se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento paso a paso, heredadas del modelo base destilado de R1 (que produce cadenas de razonamiento con etiquetas think).
- Resolución de problemas matemáticos y de lógica de complejidad media, típicos de un modelo de 1,5 B entrenado con destilación de razonamiento.
- Generación de código y explicaciones técnicas, dentro de las capacidades del Qwen2.5-1.5B subyacente.
- Soporte multilingüe: no documentado en el adaptador; el base Qwen2.5 cubre decenas de idiomas, pero no se garantiza que el ajuste LoRA preserve ese comportamiento.
- Tool calling / function calling: no documentado en el adaptador; el base Qwen2.5 lo soporta de forma nativa, pero el ajuste puede degradarlo.
- Agentes y razonamiento multi-paso: no documentado; el base es capaz de cadenas de razonamiento, pero el adaptador no declara entrenamiento específico para agentes.
- Modo "thinking": heredado del base (etiquetas think), sin confirmación de que el LoRA lo preserve intacto.
- Visión y audio: no soportados (el base es solo texto).

## Casos de uso

- Reproducción de experimentos de destilación: cargar el adaptador con PEFT sobre el base para auditar cómo afecta el ajuste LoRA a las respuestas de razonamiento en un conjunto de preguntas de control. Es su uso natural, dado que es un artefacto de investigación.
- Estudio de "data science for RL": comparar este estudiante con otros adaptadores del mismo autor para medir el efecto de distintas estrategias de generación de expertos sobre la calidad del razonamiento destilado.
- Evaluación de robustez de LoRA sobre modelos pequeños: usar el adaptador como caso de prueba para pipelines de evaluación automática (MMLU, GSM8K, HumanEval) y comprobar si el ajuste degrada o mejora al base.
- Prototipado de asistentes de razonamiento en local: desplegar el base + LoRA en una GPU de consumo (por ejemplo, RTX 4090 o RTX 3090) con llama.cpp o vLLM para experimentar con respuestas razonadas de bajo coste, siempre con validación humana.
- Generación de explicaciones paso a paso en entornos educativos: usar el modelo para producir cadenas de razonamiento en problemas de matemáticas de secundaria, revisando las salidas por el riesgo de alucinación.
- Investigación sobre sesgos y seguridad en modelos destilados: analizar si el ajuste LoRA introduce o amplifica sesgos respecto al base, como parte de un estudio de alineación en modelos pequeños.
- Base para ajustes posteriores: servir como punto de partida (con `PeftModel`) para experimentos de fusión de adaptadores o de entrenamiento continuado en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, GSM8K, HumanEval ni comparaciones con otros modelos, y el repositorio no contiene informes de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el base en fp16 ocupa aproximadamente 3 GB de pesos; con el adaptador LoRA (0,1 GB) el total ronda los 3,1-3,5 GB, más KV cache. En cuantización de 4 bits (GGUF Q4_K_M) el base baja a ~1 GB, aunque el adaptador debe fusionarse o aplicarse en precisión completa según el backend.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM es suficiente para fp16; una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4090 o A100/H100 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060, RTX 4070, RTX 4090 y equivalentes; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: `transformers` + `peft` (carga directa del adaptador), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el base antes de convertir a GGUF), TGI (soporte de adaptadores LoRA).
- Latencia y throughput: no disponibles; no se han publicado mediciones para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `davidheineman/r1-1.5b-mopd-fresh-experts` | ~1,54 B (base) + LoRA | 32.768 (base) | no disponible | Hugging Face (0 descargas) | Adaptador de investigación, sin benchmarks |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | ~1,54 B | 32.768 | MIT (según el modelo original de DeepSeek) | Hugging Face, ampliamente usado | Modelo base; benchmarks publicados por DeepSeek |
| `Qwen/Qwen2.5-1.5B-Instruct` | ~1,54 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa instructiva generalista, sin razonamiento explícito |
| `microsoft/Phi-3-mini-4k-instruct` | ~3,8 B | 4.096 | MIT | Hugging Face | Mayor tamaño, contexto más corto |

La comparación directa más justa es contra el propio base: el adaptador no aporta un modelo nuevo, sino una variante ajustada cuyos beneficios frente al base no están documentados. Frente a Qwen2.5-1.5B-Instruct o Phi-3-mini, el interés del adaptador es puramente experimental.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar la licencia del modelo base (MIT en el caso de DeepSeek-R1-Distill-Qwen-1.5B) antes de cualquier despliegue.
- Sin benchmarks ni evaluación publicada: no hay evidencia de que el ajuste LoRA mejore al base; podría degradarlo en algunas tareas.
- Riesgo de alucinación: heredado de un modelo de 1,5 B destilado; las cadenas de razonamiento pueden contener pasos plausibles pero incorrectos, especialmente en matemáticas y código.
- Idiomas no especificados: el adaptador no declara cobertura multilingüe; el comportamiento en castellano no está verificado.
- Artefacto de investigación con cero descargas y cero likes: no hay comunidad, issues ni soporte; la model card es mínima y no documenta hiperparámetros ni datos de entrenamiento.
- Posible pérdida de capacidades del base (tool calling, formato de chat, etiquetas think) tras el ajuste LoRA; conviene validar el formato de prompt antes de usarlo.
- No apto para producción sin evaluación previa: la falta de documentación sobre datos de entrenamiento impide descartar sesgos o contaminación del conjunto de evaluación.
- El repositorio es pequeño (0,1 GB) y solo contiene el adaptador; no incluye tokenizador ni configuración de generación propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-mopd-fresh-experts
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Perfil del autor: https://huggingface.co/davidheineman
