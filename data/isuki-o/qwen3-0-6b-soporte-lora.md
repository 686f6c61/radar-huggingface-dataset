# Isuki-o/qwen3-0.6b-soporte-lora

## Resumen

El modelo `Isuki-o/qwen3-0.6b-soporte-lora` es un adaptador LoRA publicado por el usuario Isuki-o sobre el modelo base `Qwen/Qwen3-0.6B`. Su función es convertir una incidencia ficticia de una plataforma educativa en un objeto JSON con tres campos: `categoria`, `prioridad` y `respuesta`. Se trata de un ejercicio docente, segun indica la propia model card, y no está pensado para uso en producción.

El adaptador se entrenó con SFT sobre 240 ejemplos sintéticos en español, distribuidos en cuatro categorías (`acceso`, `facturacion`, `tecnico`, `consulta`) y tres niveles de prioridad (`alta`, `media`, `baja`). El repositorio contiene únicamente las matrices LoRA (aproximadamente 20 MB); es necesario cargar el modelo base compatible para poder inferir.

Su relevancia es fundamentalmente didáctica y de evaluación técnica: ilustra cómo un adaptador de bajo rango puede mejorar de forma sustancial la adherencia a un esquema JSON y la clasificación en una tarea acotada frente a instrucciones básicas o few-shot, con un coste de entrenamiento muy bajo (466 segundos en un Apple M1 Pro). No se han publicado benchmarks estándar ni evaluación de generalización a incidencias reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-0.6B; rango r=8, alpha=16, dropout=0,05, módulos q, k, v, o, gate, up y down |
| Parametros totales | No disponible el detalle del adaptador; el modelo base Qwen3-0.6B tiene 0,6 mil millones de parámetros y el repo del adaptador ocupa aproximadamente 20 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; `max_length` de entrenamiento: 768 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (los pesos del adaptador se distribuyen en safetensors); al cargar la base puede cuantizarse segun el soporte de Qwen3-0.6B |
| Idiomas soportados | Español (`es`) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-0.6B) |
| Formato de pesos | safetensors (PEFT/LoRA); librería `peft`, compatible con `transformers` y `trl` |

## Arquitectura y entrenamiento

El adaptador se añade sobre `Qwen/Qwen3-0.6B` (revisión `c1899de289a04d12100db370d81485cdf75e47ca`) mediante LoRA con r=8, alpha=16, dropout 0,05 y módulos objetivo q, k, v, o, gate, up y down (proyecciones `_proj`). El entrenamiento se realizó con SFT (supervisión directa) usando `trl` 1.14.0, `peft` 0.21.2, `transformers` 5.19.0, `datasets` 5.1.0 y `accelerate` 1.15.0, sobre un Apple M1 Pro de 16 GB usando MPS.

Los datos provienen exclusivamente de un dataset sintético en español sin información personal: 240 ejemplos de entrenamiento, 30 de validación y 30 de test, sin duplicados entre particiones y con las familias de frases separadas. Hay 40 situaciones iniciales con seis prefijos, lo que limita la diversidad. La configuración de entrenamiento fue de 2 épocas (60 pasos), learning rate 0,0002, batch size 2 con acumulación 4, `max_length` 768 y semilla 42. La pérdida de validación pasó de 0,0149 en la época 1 a 0,01055 en la época 2. No se indica la existencia de RLHF, DPO ni técnicas de decodificación especulativa.

Para la inferencia se recomienda el mismo chat template empleado en entrenamiento, `enable_thinking=False`, decodificación determinista (`do_sample=false`) y `max_new_tokens=180`, pidiendo el JSON como texto sin reparación ni reintentos.

## Capacidades

- Clasificación de incidencias de soporte en cuatro categorías (`acceso`, `facturacion`, `tecnico`, `consulta`).
- Asignación de prioridad en tres niveles (`alta`, `media`, `baja`).
- Generación de una respuesta textual asociada a la incidencia, dentro del JSON.
- Salida estructurada estricta en formato JSON con tres campos (`categoria`, `prioridad`, `respuesta`).
- Funcionamiento en modo no-thinking (`enable_thinking=False`), con decodificación determinista.
- Generación de texto libre acotada por el chat template del modelo base.
- No se documenta soporte de tool calling, agentes, visión, audio ni razonamiento multi-paso; no disponibles en la información proporcionada.

## Casos de uso

- Clasificación de tickets de soporte en una plataforma educativa: el adaptador toma el texto de la incidencia y devuelve la categoría (`acceso`, `facturacion`, `tecnico`, `consulta`) y la prioridad (`alta`, `media`, `baja`) como JSON, lo que permite enrutar el ticket a la cola correspondiente sin parsing adicional.
- Enrutamiento automático en mesas de ayuda: la salida JSON estructurada puede consumirse directamente en un sistema de ticketing para asignar colas y niveles de urgencia, siempre que se use con datos no personales y con revisión humana en los casos dudosos.
- Extracción de etiquetas para analítica: la clasificación reproducible con `do_sample=false` facilita etiquetar conjuntos de incidencias para análisis o agregación de métricas por categoría.
- Prototipado docente: el repositorio sirve como ejemplo de fine-tuning con LoRA sobre un modelo de 0,6B, entrenado en un portátil Apple M1 Pro en 466 segundos, apto para talleres de fine-tuning con PEFT y TRL.
- Generación de borradores de respuesta para agentes de soporte: el campo `respuesta` del JSON puede emplearse como primer borrador para un operador, aunque la model card advierte que en varios casos repite la frase plantilla de la categoría predicha y que el validador no mide la calidad de ese texto.
- Investigación sobre adherencia a esquemas en modelos pequeños: permite medir el impacto de un adaptador LoRA frente a instrucciones o few-shot en la validez de esquema JSON, con la tabla de resultados de la model card como referencia metodológica.
- Base para adaptaciones posteriores: por su bajo coste de entrenamiento y tamaño (aproximadamente 20 MB), puede replicarse el proceso con nuevas categorías o datos propios antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 30 casos de test y un único validador:

| Condición | JSON valido | Esquema valido | Categoria correcta | Prioridad correcta | Ambas correctas |
|---|---|---|---|---|---|
| Base + instrucciones basicas | 30 | 29 | 14 | 7 | 3 |
| Base + few-shot | 30 | 27 | 15 | 19 | 10 |
| Base + este adaptador LoRA | 30 | 30 | 26 | 29 | 26 |

En los tres casos el JSON resulta válido; el adaptador es el único que valida el esquema en los 30 casos y obtiene la categoría correcta en 26 de 30 y la prioridad correcta en 29 de 30. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. El test contiene 30 casos y solo se realizó una ejecución (semilla 42), por lo que las diferencias pequeñas no son concluyentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada para el adaptador. El modelo base Qwen3-0.6B tiene 0,6 mil millones de parámetros; en `transformers` en fp16/bf16 el requisito orientativo es de aproximadamente 1,5-2 GB de VRAM, aunque este dato no está documentado por el autor.
- GPU recomendadas: no detalladas por el autor. El entrenamiento se realizó en un Apple M1 Pro de 16 GB con MPS; no se publican requisitos para A100, H100, RTX 4090 ni similares.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base, aunque el autor no lo confirma explícitamente.
- Opciones de despliegue: carga mediante `transformers` y `peft` con el `Qwen/Qwen3-0.6B` base compatible y el chat template de entrenamiento, con `enable_thinking=False`, `do_sample=false` y `max_new_tokens=180`. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tarea del adaptador) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Isuki-o/qwen3-0.6b-soporte-lora` (este adaptador) | Adaptador (~20 MB) sobre Qwen3-0.6B | No disponible (`max_length` de entrenamiento 768) | Esquema válido 30/30; categoría 26/30; prioridad 29/30; ambas 26/30 en 30 casos de test | Apache-2.0 | Hugging Face (`Isuki-o/qwen3-0.6b-soporte-lora`) |
| `Qwen/Qwen3-0.6B` sin adaptador (instrucciones básicas) | 0,6 mil millones | No disponible en la información proporcionada | Esquema válido 29/30; categoría 14/30; prioridad 7/30; ambas 3/30 en el mismo test | Apache-2.0 | Hugging Face (`Qwen/Qwen3-0.6B`) |
| `Qwen/Qwen3-0.6B` sin adaptador (few-shot) | 0,6 mil millones | No disponible en la información proporcionada | Esquema válido 27/30; categoría 15/30; prioridad 19/30; ambas 10/30 en el mismo test | Apache-2.0 | Hugging Face (`Qwen/Qwen3-0.6B`) |

No se dispone de información sobre modelos directamente comparables en la categoría de adaptadores para clasificación de incidencias en español; por tanto, la comparativa se limita al mismo modelo base en distintas condiciones de prompting, según los datos publicados por el autor.

## Limitaciones y advertencias

- El autor indica explícitamente que es un ejercicio docente y que no debe usarse en producción.
- Solo hay 30 casos de test: las diferencias pequeñas no son concluyentes.
- Los datos de entrenamiento son sintéticos y de poca diversidad (40 situaciones con seis prefijos), por lo que no se demuestra generalización a incidencias reales.
- Fallan 4 de 30 casos, todos en la categoría, y en varios de ellos el campo `respuesta` repite la frase plantilla de la categoría predicha en lugar de adaptarse a la incidencia.
- El validador no mide la calidad del texto de `respuesta`, solo la validez del JSON y del esquema.
- Se entrenó con una única semilla (42); no se mide la variación entre entrenamientos.
- No debe utilizarse con datos personales reales ni para decisiones automáticas.
- Licencia Apache-2.0 heredada de la base `Qwen/Qwen3-0.6B`; hay que revisar las condiciones de la base antes de reutilizar el adaptador.
- Es necesario cargar el modelo base compatible junto con el adaptador; el repositorio solo contiene las matrices LoRA.
- No se documenta soporte multilingüe más allá del español ni capacidades de tool calling, agentes o multimodalidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Isuki-o/qwen3-0.6b-soporte-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B (revisión `c1899de289a04d12100db370d81485cdf75e47ca`)
- Librería PEFT: https://huggingface.co/docs/peft
- Librería TRL: https://github.com/huggingface/trl
