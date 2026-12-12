# davidheineman/r1-1.5b-reuse-numbrix-2-questions

## Resumen

`davidheineman/r1-1.5b-reuse-numbrix-2-questions` es un adaptador LoRA (PEFT) sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un transformer denso de 1.500 millones de parametros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1. El adaptador lo publica el investigador davidheineman dentro de una linea de trabajo etiquetada como "science-of-rl-data", orientada al estudio del reuso de datos en el entrenamiento con refuerzo.

El adaptador se ha entrenado especificamente para resolver puzles Numbrix (un pasatiempo de rejilla numerica tipo Hidato) y, segun la model card, corresponde a un "teacher LoRA final" entrenado con 4.096 respuestas sobre un pool de solo dos preguntas. El interes no esta en el rendimiento generalista, sino en el experimento metodologico: mide como afecta reutilizar un conjunto minimo de datos durante el entrenamiento con RL a la calidad del profesor destilado.

Es relevante ahora porque se enmarca en la investigacion sobre sintesis de datos y destilacion con modelos pequenos, donde adaptadores de bajo rango sobre modelos de 1,5B permiten generar trayectorias de razonamiento a bajo coste. No obstante, se trata de un artefacto de investigacion con cero descargas y sin documentacion de rendimiento, por lo que no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5, destilado de DeepSeek-R1) + adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; admite combinacion con cuantizaciones del base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft |
| Tarea | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 1,5B parametros de la familia Qwen2.5, destilado por DeepSeek a partir de las trayectorias de razonamiento de DeepSeek-R1; conserva el estilo de "thinking mode" con etiquetas think que caracteriza a los distill de R1. Sobre el se aplica un adaptador LoRA de bajo rango entrenado con PEFT, que modifica un subconjunto de pesos sin alterar el resto del modelo.

El entrenamiento del adaptador, segun la model card, consistio en 4.096 respuestas generadas sobre un pool de solo dos preguntas de Numbrix, dentro de un pipeline de reinforcement learning y reuso de datos. No se especifican hiperparametros del LoRA (rango, alpha, modulos objetivo), composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales. La innovacion declarada es metodologica: evaluar el efecto del reuso extremo de datos en la calidad del "teacher" usado para destilar.

## Capacidades

- Generacion de texto autoregresiva y razonamiento paso a paso heredados del base DeepSeek-R1-Distill-Qwen-1.5B.
- Resolucion de puzles Numbrix/Hidato, que es la tarea objetivo del adaptador.
- Razonamiento multi-paso con etiquetas think, propio de los modelos destilados de R1.
- Generacion de codigo y matematicas basicas, como capacidades heredadas del base (no evaluadas en el adaptador).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y multi-step reasoning: no documentadas especificamente para el adaptador.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles; el base es solo texto.

## Casos de uso

- Investigacion sobre reuso de datos en RL: el adaptador sirve como referencia reproducible para estudiar como un pool de dos preguntas afecta a la calidad del profesor LoRA en tareas de razonamiento estructurado.
- Generacion de trazas de razonamiento para destilacion: puede emplearse como teacher para producir trayectorias sinteticas de resolucion de Numbrix que alimenten el entrenamiento de modelos mas pequenos.
- Estudio de sobreajuste y diversidad: util para medir empiricamente el colapso de diversidad cuando se entrena con datos altamente repetidos.
- Benchmark de puzles logicos: permite comparar la capacidad de resolucion de rejillas numericas frente al modelo base sin adaptar.
- Experimentos de LoRA sobre modelos de 1,5B: sirve de plantilla para pipelines PEFT con `transformers` y `peft` en entornos de una sola GPU.
- Docencia y divulgacion: ejemplo didactico de adaptador LoRA entrenado con RL sobre un modelo destilado de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en precision completa (fp16/bf16) ocupa aproximadamente 3 GB de pesos; el adaptador anade una cantidad marginal (repositorio de 0,1 GB).
- En cuantizacion de 8 bits cabe en torno a 1,5-2 GB de VRAM; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el base en fp16 con margen para el contexto.
- Cabe en GPU consumer: si, practicamente en toda la gama actual.
- Opciones de despliegue: `transformers` + `peft` (segun la model card); para servir el adaptador fusionado puede usarse vLLM, TGI o llama.cpp tras convertir a GGUF el modelo fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| r1-1.5b-reuse-numbrix-2-questions (este) | 1,5B (base) + LoRA | No disponible | No disponible | Hugging Face (0 descargas) | Adaptador de investigacion para Numbrix |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (ampliamente usado) | Modelo base sin adaptar, razonamiento general |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Alternativa generalista de mismo tamano |

## Limitaciones y advertencias

- Adaptador de investigacion con cero descargas y cero likes: no hay evidencia de uso ni validacion externa.
- Entrenado sobre un pool de solo dos preguntas: riesgo alto de sobreajuste y de colapso de diversidad en las respuestas.
- No se documentan sesgos conocidos; al heredar el base, puede reproducir los sesgos de DeepSeek-R1-Distill-Qwen-1.5B.
- Riesgo de alucinacion propio de los modelos de razonamiento pequenos, especialmente fuera de la tarea Numbrix.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- No hay datos de benchmarks, latencia ni throughput; no apto para produccion sin evaluacion previa.
- La fecha de creacion del repositorio (2026) y la ausencia de documentacion adicional sugieren que debe tratarse como artefacto experimental.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-numbrix-2-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios o demos adicionales.
