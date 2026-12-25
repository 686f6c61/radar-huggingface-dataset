# AfkaraLP/qwencula4-35B-interleaved

## Resumen

qwencula4-35B-interleaved es un adaptador LoRA experimental publicado por el usuario AfkaraLP sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un modelo de arquitectura MoE (Mezcla de Expertos) de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones de parametros activos. El adaptador se entrenó sobre el corpus Blood (dataset AfkaraLP/bloodlang-sft) con ventanas barajadas y trazas de agente solo para el asistente, continuando el trabajo previo de qwencula4-35B-preview.

El checkpoint más reciente es step-1736, que cubre 3.472 de las 4.009 ventanas de entrenamiento previstas, lo que representa el 86,6 % de la época mixta. El entrenamiento combinó 480 ventanas de preentrenamiento continuado (CPT) y 2.992 ventanas de ajuste supervisado (SFT), con un total de 36.416.671 tokens de entrada. Los primeros siete pasos de optimización usaron AdamW y los posteriores usaron Muon.

Es relevante porque demuestra un flujo de trabajo de ajuste fino de bajo rango sobre un modelo MoE cuantizado en FP8, con múltiples revisiones versionadas y reproducible mediante fijación de revisiones. El repositorio ocupa 16,2 GB e incluye el adaptador en safetensors, pero no ofrece licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) sobre transformer; adaptador LoRA de bajo rango sobre Qwen/Qwen4-35B-A3B-FP8 |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en FP8; adaptador LoRA en safetensors (posibles otras cuantizaciones no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, cuantizado en FP8 para reducir el coste de memoria e inferencia. Sobre este base se ha aplicado un adaptador LoRA de bajo rango mediante la librería PEFT, orientado a generación de texto con el pipeline text-generation.

El entrenamiento del adaptador se realizó sobre el corpus Blood con ventanas barajadas y trazas de agente solo para el asistente. El checkpoint step-1736 cubre el 86,6 % de la época mixta (3.472 ventanas de 4.009), con 480 ventanas de CPT y 2.992 de SFT. Los primeros siete pasos de optimización usaron AdamW y los siguientes Muon. La model card indica que el tokenizador debe usar la plantilla compatible de Qwen con el modo de razonamiento (etiquetas think) desactivado, y que cada etiqueta contiene un adaptador independiente para el mismo base FP8.

## Capacidades

- Generacion de texto autoregresiva mediante el modelo base Qwen4-35B-A3B-FP8.
- Razonamiento y generacion de codigo heredados del modelo base (probable, no detallado en la model card).
- Soporte de tool calling y trazas de agente: el SFT incluye trazas de agente solo para el asistente.
- Capacidad de razonamiento con etiquetas think, aunque la model card recomienda desactivarlo para comparar checkpoints.
- Multiples revisiones versionadas (step-1424 a step-1736) para experimentacion reproducible.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Evaluacion de adaptadores LoRA sobre modelos MoE: fijar una revision (por ejemplo step-1736) y comparar resultados con el mismo prompt, esquemas de herramientas, ajustes de muestreo y semilla para medir el efecto del ajuste.
- Investigacion de preentrenamiento continuado (CPT) y SFT combinados: el desglose de ventanas CPT (480) y SFT (2.992) permite estudiar el equilibrio entre ambos tipos de datos en el corpus Blood.
- Desarrollo de agentes con trazas de asistente: las trazas de agente solo para el asistente permiten entrenar o evaluar flujos multi-paso con tool calling en entornos controlados.
- Prototipado de modelos de codigo y razonamiento sobre base FP8: el cuantizado FP8 del base reduce el coste de memoria y facilita iteraciones en GPUs con memoria limitada.
- Reproducibilidad de experimentos: el repositorio incluye checkpoint.json con recuentos y SHA-256, lo que permite auditar cada revision y repetir pruebas.
- Evaluacion comparativa de optimizadores: la transicion de AdamW a Muon (siete pasos iniciales con AdamW) permite analizar el efecto de ambos optimizadores sobre el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las instantaneas no tienen puntuaciones individuales de exito por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 35.000 millones de parametros en FP8; el adaptador LoRA anade una carga minima. El calculo exacto de VRAM no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamano del modelo base (35B en FP8) sugiere requisitos superiores a los de una GPU de consumo tipica, pero no se aportan datos concretos.
- Opciones de despliegue: la model card muestra carga con PEFT (PeftModel.from_pretrained) sobre el base cargado con Qwen4MoeForCausalLM; no se mencionan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwencula4-35B-interleaved | 35B (base) | 3B (base) | No disponible | No disponible | Hugging Face (897 descargas) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B | 3B | No disponible | No disponible | Hugging Face |
| qwencula4-35B-preview | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Idiomas no declarados: no se puede garantizar el soporte multilingue.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan evaluaciones de fiabilidad.
- La model card recomienda revisar los comandos antes de ejecutarlos.
- Cada etiqueta contiene un adaptador independiente para el mismo base FP8; solo se debe cargar un adaptador a la vez.
- El tokenizador debe usar la plantilla compatible de Qwen con el modo de razonamiento (etiquetas think) desactivado para comparar checkpoints.
- El checkpoint step-1736 solo cubre el 86,6 % de la epoca mixta; no es un entrenamiento completo.
- No hay puntuaciones de exito por tarea, por lo que el rendimiento real no esta validado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/AfkaraLP/qwencula4-35B-interleaved
- Checkpoint step-1736: https://huggingface.co/AfkaraLP/qwencula4-35B-interleaved/tree/step-1736
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador previo: https://huggingface.co/AfkaraLP/qwencula4-35B-preview
- Dataset de entrenamiento: https://huggingface.co/datasets/AfkaraLP/bloodlang-sft
