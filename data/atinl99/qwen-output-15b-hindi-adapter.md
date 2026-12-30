# Atinl99/qwen-output-15b-hindi-adapter

## Resumen

El modelo `Atinl99/qwen-output-15b-hindi-adapter` es un adaptador LoRA (formato PEFT) entrenado mediante QLoRA sobre el checkpoint base `Qwen/Qwen2.5-1.5B-Instruct`. Forma parte de un sistema denominado REX Tri-Model, una arquitectura de tres modelos especializados (Coder, Reasoner+Vision y Output) coordinados por un enrutador determinista, en el que este adaptador cumple el rol de "Output" u orquestador final de la respuesta.

El adaptador está orientado a la generación de respuestas finales en hindi (devanagari) e hinglish (hindi romanizado), recibiendo como entrada las notas de especialistas generadas por los otros roles del sistema. El repositorio ocupa aproximadamente 0,1 GB y contiene únicamente los pesos del adaptador (`adapter_config.json` y `adapter_model.safetensors`), por lo que requiere cargar el modelo base de 1.500 millones de parámetros de forma obligatoria.

Su relevancia actual es limitada desde el punto de vista de calidad: el propio autor declara que el entrenamiento se realizó con 10 filas de entrenamiento y 1 de evaluación durante 120 pasos, con una `eval_loss` de 6,217 frente a una `train_loss` de 0,117, lo que indica un claro sobreajuste. Se trata de una prueba de concepto de pipeline, no de un adaptador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5) con adaptadores LoRA sobre capas de atención y MLP |
| Parametros totales | 1.500 millones en el modelo base; adaptador LoRA de tamaño no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el entrenamiento; el adaptador se distribuye en safetensors (fp16 en el ejemplo de uso) |
| Idiomas soportados | Hindi (devanagari), hinglish (romanizado) e inglés; otros idiomas fuera de alcance |
| Licencia | Apache-2.0 (heredada del modelo base Qwen/Qwen2.5-1.5B-Instruct) |
| Formato de pesos | PEFT/LoRA: `adapter_config.json` + `adapter_model.safetensors` |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA, es decir, el modelo base se carga cuantizado en 4 bits con formato NF4 y el cálculo se realiza en fp16, aplicando adaptadores LoRA sobre las capas de proyección de atención y MLP. Los datos de entrenamiento emplean el mismo prompt de sistema y directiva por idioma que usa el enrutador en tiempo de ejecución (hindi en devanagari, hinglish en script romanizado sin devanagari). Los tokens del template de chat se enmascaran con `labels=-100`, de modo que solo se supervisa la respuesta del asistente.

La configuración de ejecución registrada es: `train_rows=10`, `eval_rows=1`, `train_examples=10`, `eval_examples=1`, `steps=120`, arquitectura causal, `epoch=60.0`, `train_loss=0.1175`, `train_runtime=387,06 s`, `train_samples_per_second=2.48` y `eval_loss=6.217`. La brecha entre pérdida de entrenamiento y de evaluación, junto con las 60 épocas sobre 10 ejemplos, confirma sobreajuste severo. El autor recomienda explícitamente validar sobre un conjunto representativo curado de forma independiente.

## Capacidades

- Generación de texto en hindi (devanagari), hinglish e inglés como respuesta final dentro del pipeline REX Tri-Model.
- Orquestación de salida: consume notas de especialistas en un envoltorio con secciones `### User request` y `### Specialist outputs` y produce la respuesta final.
- Supervisión únicamente de la completación del asistente, lo que orienta el adaptador a generar respuestas finales y no razonamiento intermedio.
- No dispone de soporte de tool calling, function calling ni ejecución de herramientas.
- No dispone de modo de razonamiento explícito ni de capacidades de visión (el rol de visión corresponde al Reasoner, no a este adaptador).
- Capacidades multilingües limitadas a hindi, hinglish e inglés; el resto de idiomas queda fuera de alcance.
- No incluye moderación integrada ni investigación web en vivo.

## Casos de uso

- Pruebas de integración del pipeline REX Tri-Model: el adaptador sirve para verificar que el enrutador determinista, el envoltorio de notas de especialistas y la generación final funcionan de extremo a extremo antes de escalar el entrenamiento.
- Generación de respuestas finales en hindi para asistentes conversacionales: se cargaría sobre Qwen2.5-1.5B-Instruct y se alimentaría con las notas de los especialistas para producir una respuesta en devanagari.
- Respuestas en hinglish para usuarios de la India: el adaptador está entrenado para emitir hindi romanizado sin devanagari, útil en interfaces de chat donde el usuario escribe en script latino.
- Prototipado de arquitecturas multi-agente con enrutador determinista: permite validar el formato de prompts (`### User request` / `### Specialist outputs`) antes de invertir en datos reales.
- Base para fine-tuning posterior: al ser un adaptador PEFT pequeño (0,1 GB), se puede reentrenar sobre un conjunto mayor revisado por hablantes nativos sin tocar el modelo base.
- Evaluación comparativa de adaptadores LoRA: sirve como referencia mínima de pipeline para medir mejoras al aumentar el número de filas de entrenamiento y reducir las épocas.
- Despliegue en entornos con recursos muy limitados: el modelo base de 1,5B con cuantización 4-bit cabe en GPU de consumo, lo que permite experimentar en portátiles o GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los datos de entrenamiento son de "smoke-test" y que no constituyen una referencia de calidad en hindi o hinglish.

| Metrica | Valor |
|---|---|
| `train_loss` | 0,1175 |
| `eval_loss` | 6,217 |
| `epoch` | 60,0 |
| `steps` | 120 |
| Filas de entrenamiento | 10 |
| Filas de evaluación | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 para el modelo base de 1,5B más el adaptador; alrededor de 1,5-2 GB con cuantización 4-bit.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650 4GB, RTX 3050, RTX 3060, RTX 4060, entre otras).
- Opciones de despliegue: PEFT + Transformers (según el ejemplo del autor, con `PeftModel.from_pretrained` y `merge_and_unload`), vLLM y TGI tras fusionar el adaptador con el base; llama.cpp y Ollama requieren convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atinl99/qwen-output-15b-hindi-adapter | 1,5B (base) + LoRA | No disponible | Adaptador LoRA para salida en hindi/hinglish | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | No disponible en la información | Modelo instructivo generalista multilingüe | Apache-2.0 | Hugging Face |
| Adaptadores LoRA comunitarios para hindi sobre Qwen2.5 | Variable | No disponible | Fine-tuning lingüístico | Variable | Hugging Face |

El adaptador no aporta parámetros nuevos significativos: su rendimiento efectivo depende del modelo base Qwen2.5-1.5B-Instruct. Frente a este, la única diferencia es el ajuste al formato de salida del pipeline REX y a los idiomas hindi/hinglish, sin métricas publicadas que demuestren mejora.

## Limitaciones y advertencias

- Sobreajuste severo: 60 épocas sobre 10 ejemplos con `eval_loss` de 6,217 frente a `train_loss` de 0,117. No debe usarse en producción sin reentrenamiento.
- El autor declara que es una prueba de humo del pipeline, no una referencia de calidad en hindi o hinglish.
- Alcance lingüístico restringido a hindi, hinglish e inglés; otros idiomas quedan fuera de alcance.
- Sin moderación integrada, sin investigación web en vivo y sin ejecución de herramientas; requiere salvaguardas a nivel de aplicación.
- Riesgo de alucinación heredado del modelo base de 1,5B, agravado por el escaso ajuste.
- Licencia Apache-2.0 heredada del modelo base; revisar antes de redistribuir o usar comercialmente derivados.
- El adaptador debe cargarse obligatoriamente sobre `Qwen/Qwen2.5-1.5B-Instruct`; no es un modelo autónomo.
- No hay métricas de evaluación independientes ni conjunto de validación representativo.

## Enlaces

- Hugging Face: https://huggingface.co/Atinl99/qwen-output-15b-hindi-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
