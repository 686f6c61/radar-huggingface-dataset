# neemon/anlp-a2-part2-adamw

## Resumen

`neemon/anlp-a2-part2-adamw` es un checkpoint de un transformer decoder-only entrenado desde cero con el optimizador AdamW, desarrollado por el usuario `neemon` en el marco de la asignatura Advanced NLP (IIIT-H, Monsoon 2026). El modelo se publica como un ejercicio academico de la asignatura, no como un modelo de produccion: el repositorio contiene unicamente los pesos (`model.pt`) y el tokenizador compartido (`tokenizer.json`) que usan todos los modelos del assignment.

La arquitectura es un transformer decoder-only denso con `d_model` de 512, 8 capas, 8 cabezas de atencion, `d_ff` de 2048 y una ventana de contexto de 256 tokens. Aunque la model card incluye etiquetas de "mixture-of-experts", la tabla de arquitectura indica explicitamente `n_routed_experts: 0`, `n_shared_experts: 0` y `top_k: 0`, por lo que en la practica el modelo es denso y no MoE.

El modelo se declara para la tarea de traduccion entre ingles, vietnamita y japones, con licencia MIT. Su relevancia es limitada fuera del ambito docente: con 43 millones de tokens de entrenamiento efectivos y una perdida de validacion de 3,6280, es un artefacto de aprendizaje mas que una alternativa a modelos de traduccion establecidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, denso (etiquetado como MoE pero con 0 expertos enrutados) |
| Parametros totales | no disponible (calculable a partir de la configuracion, no publicado) |
| Parametros activos | no disponible (no es MoE efectivo: `n_routed_experts: 0`) |
| Longitud de contexto | 256 tokens (`n_ctx`) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en `model.pt`) |
| Idiomas soportados | ingles (en), vietnamita (vi), japones (ja) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, cargado con `torch.load`) + `tokenizer.json` (libreria `tokenizers`) |

Parametros de arquitectura adicionales publicados: `d_model` 512, `n_layers` 8, `n_heads` 8, `n_kv_heads` 8, `vocab_size` 32000, `ffn` denso, `d_ff` 2048, normalizacion RMSNorm.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only implementado desde cero en PyTorch. La configuracion usa atencion multi-cabeza estandar (`n_heads` igual a `n_kv_heads`, es decir, sin GQA), FFN denso con `d_ff` de 2048 y normalizacion RMSNorm. El vocabulario es de 32.000 tokens y la ventana de contexto de 256 tokens, un valor muy reducido que limita el uso en traduccion de frases largas o documentos.

El entrenamiento se realizo desde cero con el optimizador AdamW, en el contexto de la asignatura Advanced NLP. La model card reporta 43.021.354 tokens objetivo puntuados, una mejor perdida de validacion de 3,6280 y una perplejidad de validacion de `nan` (dato probablemente erroneo o no calculado correctamente). No se documentan composicion del dataset, numero de pasos, regimen de learning rate, ni fases de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion de texto entre ingles, vietnamita y japones, segun el pipeline declarado (`translation`) y los idiomas de la model card.
- Generacion de texto autoregresiva propia de un transformer decoder-only.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de soporte de agentes ni de razonamiento multi-paso.
- No hay modo de razonamiento extendido (etiquetas think) ni capacidades de vision o audio.
- Capacidad multilingue limitada a los tres idiomas declarados (en, vi, ja).
- Contexto maximo de 256 tokens, lo que restringe tareas que requieran contexto largo.

## Casos de uso

- Practica docente de traduccion automatica: el modelo sirve como referencia base en un assignment para comparar el efecto de distintos optimizadores (AdamW frente a otros) sobre la perdida de validacion y la calidad de traduccion en un corpus pequeno.
- Traduccion de frases cortas en entornos de laboratorio: con 256 tokens de contexto, es util para oraciones o titulares aislados entre ingles, vietnamita y japones dentro de cuadernos de evaluacion.
- Estudio de tokenizacion multilingue: al incluir el `tokenizer.json` compartido, permite analizar como un vocabulario de 32.000 tokens segmenta texto en vietnamita (lengua con diacriticos) y japones (escritura mixta kanji/kana).
- Reproduccion de experimentos de entrenamiento desde cero: el checkpoint y la configuracion permiten reproducir curvas de perdida y comprobar el efecto de hiperparametros del optimizador.
- Evaluacion comparativa de arquitecturas densas pequenas: con 8 capas y `d_model` 512, es un caso de prueba para medir coste de inferencia en CPU y GPU de gama baja.
- Analisis de fallos en traduccion de bajo recurso: util para estudiar alucinaciones, omisiones y problemas de alineacion en un modelo con solo 43 millones de tokens de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion (3,6280) y una perplejidad de validacion marcada como `nan`, sin comparacion con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por la configuracion (8 capas, `d_model` 512, vocabulario 32.000), el checkpoint ocupa aproximadamente 0,2 GB en disco, por lo que la inferencia en precision completa cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no hay recomendaciones publicadas. Por tamano, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) e incluso en equipos integrados.
- Opciones de despliegue: no se documentan. El formato es un `model.pt` de PyTorch cargado con `torch.load`, no hay pesos en safetensors ni GGUF, por lo que vLLM, llama.cpp, Ollama o TGI no son aplicables sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo que permitan una comparativa cuantitativa. Como referencia cualitativa de la misma categoria (traduccion multilingue de bajo coste), se puede situar frente a:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `neemon/anlp-a2-part2-adamw` | no disponible (config: 8 capas, d_model 512) | 256 | MIT | Hugging Face, pesos PyTorch |
| Helsinki-NLP/opus-mt (familia) | ~70-80 M por direccion | ~512 | MIT/CC-BY | Hugging Face, safetensors |
| NLLB-200 distilled 600M | 600 M | 512 | CC-BY-NC | Hugging Face, safetensors |

La comparativa cuantitativa de calidad no esta disponible porque el modelo no publica resultados de evaluacion.

## Limitaciones y advertencias

- Modelo academico: entrenado en el marco de una asignatura, sin validacion en produccion ni documentacion de dataset.
- Perdida de validacion alta (3,6280) y perplejidad reportada como `nan`, lo que indica un entrenamiento limitado o una metrica mal calculada.
- Contexto maximo de 256 tokens: insuficiente para documentos, parrafos largos o conversaciones multi-turno.
- Solo tres idiomas (en, vi, ja); no hay evidencia de calidad en otros.
- Etiquetado como "mixture-of-experts" pero con 0 expertos enrutados: la etiqueta no refleja la arquitectura real y puede inducir a error.
- Riesgo de alucinacion y de traducciones incorrectas por el bajo volumen de entrenamiento (43 millones de tokens).
- No hay pesos cuantizados ni formatos alternativos (GGUF, safetensors), lo que complica el despliegue en herramientas estandar.
- Licencia MIT: permite uso comercial, pero la ausencia de evaluacion desaconseja su uso en produccion.
- No se documentan sesgos, composicion del corpus ni procedencia de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/neemon/anlp-a2-part2-adamw
- Repositorio del assignment (mencionado en la model card, sin URL concreta): no disponible
- Paper, blog o demo: no disponible
