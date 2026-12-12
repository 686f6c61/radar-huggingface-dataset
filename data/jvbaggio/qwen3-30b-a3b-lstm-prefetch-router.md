# jvbaggio/qwen3-30b-a3b-lstm-prefetch-router

## Resumen

Qwen3-30B-A3B LSTM prefetch router es un artefacto de investigación publicado por el usuario jvbaggio (trabajo de la asignatura AGL11157, UFRGS, 2026/2) que sustituye el gate original del modelo Qwen3-30B-A3B por un enrutador LSTM entrenado con LoRA. El objetivo no es mejorar el modelo base, sino demostrar que es posible entrenar y evaluar un MoE de unos 30.000 millones de parámetros en una GPU consumer de 6 GB (GTX 1060) mediante offloading en tres niveles SSD → RAM → VRAM, anticipando qué expertos cargar a partir únicamente de la secuencia de tokens.

El repositorio no contiene el modelo base, sino los adaptadores LoRA y el roteador LSTM (checkpoint L1 en `checkpoint-l1/`), en un formato propio de tensores float32 descritos por `meta.json`, no en safetensors ni en formato PEFT estándar. La relevancia es metodológica: demuestra una aceleración de entrenamiento de dos órdenes de magnitud (~3,3 s/paso frente a ~320 s/paso con el gate original bajo el mismo offload), pero también documenta con honestidad que la calidad de lenguaje resultante es muy pobre (perplejidad de 586,73 en test con contexto 32).

Se trata, por tanto, de un prototipo de sistema de offloading asistido por predicción, no de un modelo listo para producción. La model card es explícita: tras 1.000 pasos de LoRA más LSTM, el sistema no recupera una calidad de modelo de lenguaje útil, y las líneas base comparables (gate original, Qwen3-1.7B/4B densos, llama.cpp cuantizado) no se midieron en las mismas ventanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen3-30B-A3B) con gate sustituido por roteador LSTM; 48 capas, 128 expertos por capa, 8 activos por token (6.144 expertos totales) |
| Parametros totales | ~30B (modelo base Qwen3-30B-A3B; no incluido en el repo) |
| Parametros activos | ~3B (A3B del modelo base); el artefacto del repo son adaptadores LoRA y el LSTM |
| Longitud de contexto | Entrenamiento y evaluación con seq_len 32 y 128; el base soporta hasta 32K (no explorado) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en float32 crudo; no hay GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensores float32 crudos en `weights/*.bin` con índice `meta.json`; no es safetensors ni PEFT estándar |

## Arquitectura y entrenamiento

El sistema parte de Qwen3-30B-A3B, un MoE de 48 capas con 128 expertos por capa y 8 expertos ejecutados por token y capa (6.144 expertos en total). La modificación clave consiste en reemplazar el gate original por un roteador LSTM que lee únicamente la secuencia de tokens, sin el estado oculto del transformer, y anticipa qué expertos cargar. El LSTM opera con dos horizontes: L₂ de unos 3 tokens para el conjunto grande SSD → RAM y L₁ de 1 a 2 tokens para el top por capa RAM → VRAM. El gate original de Qwen no se ejecuta en la ruta de entrenamiento con LSTM.

El offloading es real y de tres niveles: los cuerpos de los expertos residen en un store en SSD (~57 GB, con cuerpos que suman ~54 GiB), pasan a un pool templado en RAM (~12-13 GB, unos 1.400 expertos) y de ahí a un pool caliente en VRAM. Atención, normas, embeddings, `lm_head` y el gate original permanecen en un archivo residente de ~3,1 GB en bf16. Las copias son asíncronas y, si un experto no llega a tiempo, el token espera (stall). El entrenamiento combina LoRA sobre los expertos con el entrenamiento del LSTM, usando el dataset wikitext y un presupuesto de VRAM de ~4,6 GiB medidos.

## Capacidades

- Generación de texto condicionada por el modelo base Qwen3-30B-A3B, aunque con la calidad degradada documentada por el autor.
- Razonamiento y código heredados teóricamente del base, no verificados en este artefacto.
- Enrutamiento predictivo de expertos basado solo en tokens (sin estado oculto), con dos horizontes temporales L₁ y L₂.
- Entrenamiento y evaluación de un MoE de ~30B en una GPU de 6 GB mediante offloading SSD → RAM → VRAM.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre offloading de MoE: el artefacto sirve para reproducir el experimento de sustituir el gate por un predictor LSTM y medir el coste de entrenamiento bajo restricciones severas de VRAM.
- Estudio de predictores de enrutamiento: permite analizar si un LSTM que solo ve tokens puede anticipar la selección de expertos frente a un gate que ve el estado oculto.
- Docencia y trabajos fin de asignatura: la model card y el repositorio de GitHub documentan de forma completa el protocolo, los números y las líneas base no medidas, lo que lo hace útil como caso de estudio de evaluación rigurosa.
- Prototipado de sistemas de memoria jerárquica: los tres niveles SSD/RAM/VRAM con copias asíncronas y stalls son un banco de pruebas para técnicas de prefetch en inferencia de modelos grandes.
- Análisis de cuellos de botella de E/S: la comparación de ~3,3 s/paso frente a ~320 s/paso y las ~3.300 lecturas de SSD por paso del gate original permiten estudiar el impacto del tráfico de disco.
- Reproducción de experimentos con LoRA sobre MoE: el checkpoint L1 y el script `scripts/train_qwen_lm.py` permiten reentrenar o extender el trabajo con otros horizontes o datasets.

## Benchmarks y rendimiento

Evaluación en WikiText-2 raw, 8.192 tokens, ventanas deterministas.

| Metrica | Valor |
|---|---|
| Perplejidad paso 0 (LSTM sin entrenar) | 28.014 |
| Perplejidad validación, ctx 32 | 512,68 |
| Perplejidad validación, ctx 128 | 412,23 |
| Perplejidad test, ctx 32 | 586,73 |
| Perplejidad test, ctx 128 | 518,39 |
| Throughput evaluación, ctx 32 | ~34 tok/s |
| Throughput evaluación, ctx 128 | ~74 tok/s |
| Tiempo por paso, LoRA + LSTM | ~3,3 s |
| Tiempo por paso, gate Qwen original top-4 | ~320 s |
| Lecturas SSD por paso, gate original top-4 | ~3.300 (orden de magnitud) |
| VRAM de entrenamiento | ~4,6 GiB |

Líneas base no medidas en las mismas ventanas: Qwen3-30B-A3B con gate original top-8 (no cupo en el presupuesto de 5 GiB de VRAM), gate top-4 con offload (PPL no medida), Qwen3-1.7B y 4B densos (no medidos) y llama.cpp cuantizado (no medido).

## Requisitos de hardware

- VRAM de entrenamiento medida: ~4,6 GiB, con presupuesto de 5 GiB (5.397.186.048 B asignados) en una GTX 1060 de 6 GB.
- RAM de trabajo: ~14 GB útiles, con un pool templado de ~12-13 GB (~1.400 expertos).
- Almacenamiento: store en SSD de ~57 GB para los cuerpos de los expertos (~54 GiB) más un archivo residente de ~3,1 GB en bf16.
- GPU consumer: el experimento se ejecutó en una GTX 1060 de 6 GB; no se documentan requisitos para A100, H100 o RTX 4090.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el artefacto se carga con el script propio del repositorio de GitHub.
- Latencia y throughput: ~34 tok/s con contexto 32 y ~74 tok/s con contexto 128 en la evaluación descrita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (LSTM router) | ~30B MoE, ~3B activos | 32/128 en el experimento; 32K en el base | PPL test 586,73 (ctx 32) y 518,39 (ctx 128) | Apache 2.0 | Adaptadores y LSTM en HF; base aparte |
| Qwen3-30B-A3B (gate original) | ~30B MoE, ~3B activos | 32K | No medida en estas ventanas | Apache 2.0 | Hugging Face |
| Qwen3-1.7B denso | 1,7B | No disponible | No medida en estas ventanas | No disponible | Hugging Face |
| Qwen3-4B denso | 4B | No disponible | No medida en estas ventanas | No disponible | Hugging Face |

La comparación cuantitativa no es posible con la información disponible, ya que el autor no midió las líneas base en las mismas ventanas de evaluación.

## Limitaciones y advertencias

- Perplejidad muy alta: tras 1.000 pasos de LoRA más LSTM el sistema no alcanza calidad de modelo de lenguaje útil (PPL test 586,73 con contexto 32).
- Contexto muy corto: entrenamiento y evaluación con seq_len 32 y 128; el contexto de 32K del base no se exploró.
- Líneas base no medidas: sin el gate original, los Qwen3 densos ni llama.cpp cuantizado en las mismas ventanas, no se puede atribuir la degradación solo al roteador o solo al contexto corto.
- Hipótesis no verificadas: la sustitución del gate podría destruir la especialización de los expertos, la LoRA podría ser insuficiente para realinear 6.144 expertos, el contexto corto podría perjudicar al LSTM y la ausencia del estado oculto podría cegarlo ante patrones de enrutamiento.
- Formato de pesos no estándar: tensores float32 crudos con `meta.json`, no safetensors ni PEFT; el estado del optimizador no se publicó.
- El modelo base no está en el repositorio; debe descargarse por separado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Uso comercial: la licencia es Apache 2.0, pero la calidad documentada desaconseja cualquier uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jvbaggio/qwen3-30b-a3b-lstm-prefetch-router
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Repositorio GitHub: https://github.com/JoaoVitorBaggio/Moe-Memory-Routing
- Informe técnico: https://github.com/JoaoVitorBaggio/Moe-Memory-Routing/blob/main/docs/relatorio.md
