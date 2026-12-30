# Mihirt10/Qwen2.5-14B-Instruct-Vedic-GGUF

## Resumen

Qwen2.5-14B-Instruct-Vedic-GGUF es una publicación de cuantizaciones GGUF del modelo Qwen/Qwen2.5-14B-Instruct, realizada por el usuario Mihirt10. No se trata de un modelo entrenado desde cero, sino de un conjunto de pesos pre-cuantizados orientados a un runtime derivado de llama.cpp denominado vedic-llama.cpp (v1.0.0). El objetivo declarado es reducir la huella de memoria para ejecutar un modelo de 14.770.033.664 parámetros en GPU de 8 GB de VRAM y habilitar contextos de 64k a 128k tokens en equipos de 24 GB.

El repositorio, de 11,8 GB, incluye dos variantes principales: `Qwen2.5-14B-Instruct-vedic-laptop-8gb.gguf` (5,19 GiB) y `Qwen2.5-14B-Instruct-vedic-laptop-16gb.gguf` (5,78 GiB). La propuesta técnica combina cuantización con imatrix, protección selectiva de capas tempranas y tardías, y cuantización de la caché KV (`kv_nq4_h`) para sostener contextos largos. Es relevante ahora porque permite desplegar en local un modelo instructivo de 14B con ventanas de contexto de decenas de miles de tokens en hardware de consumo, un escenario históricamente limitado por la memoria.

La licencia declarada es Apache 2.0, heredada del modelo base, y los pesos se distribuyen en formato GGUF compatible con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen2.5-14B-Instruct; pesos en GGUF) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 64k tokens demostrados en 8,38 GiB de RAM con `kv_nq4_h`; la model card menciona 64k-128k en 24 GB |
| Tipos de cuantizacion | GGUF con imatrix; variantes `laptop-8gb` (5,19 GiB) y `laptop-16gb` (5,78 GiB); caché KV cuantizada `kv_nq4_h` |
| Idiomas soportados | No disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / vedic-llama.cpp) |

## Arquitectura y entrenamiento

Los pesos derivan del modelo base Qwen/Qwen2.5-14B-Instruct, un transformer denso de 14.770.033.664 parámetros. Esta publicación no entrena ni ajusta el modelo: aplica cuantizaciones GGUF optimizadas mediante imatrix y un esquema propio del runtime vedic-llama.cpp v1.0.0. La model card indica que las versiones subidas añaden unos 0,2 GiB respecto al barrido de benchmarks original para incluir `output.weight` adicional y protección de capas tempranas y tardías. La ejecución de contexto largo se apoya en cuantización de la caché KV (`-ctk kv_nq4_h -ctv kv_nq4_h`) y en flash attention (`-fa on`).

No hay información en la model card sobre datos de entrenamiento del modelo base, número de tokens, composición del dataset ni procesos de RLHF/DPO. Los detalles de entrenamiento del Qwen2.5-14B-Instruct original no forman parte de los datos proporcionados.

Los únicos datos de rendimiento publicados corresponden al barrido `credibility-matrix-v1.0.md` ejecutado en un Apple M4 Pro de 24 GB, con Metal GPU y velocidad `tg128` (generación de 128 tokens):

| Variante | Tamano | WikiText-2 PPL | Velocidad Metal `tg128` | Notas |
|---|---:|---:|---:|---|
| Stock `Q4_K_M` (referencia) | 8,37 GiB | 4,11 | 24,39 tok/s | Desborda 8 GB de VRAM; falla a 64k en 24 GB |
| Stock `Q2_K` (referencia) | 5,37 GiB | 6,14 | 20,84 tok/s | Línea base de cuantización baja |
| `vedic-laptop-8gb` | 5,19 GiB | 6,81 | 27,91 tok/s (+33,9 % vs Q2_K) | Cabe en 8 GB VRAM a 32k; 64k en 8,38 GiB RAM con recuperación exacta de passkey a 32k |
| `vedic-laptop-16gb` | 5,78 GiB | 5,96 | 26,23 tok/s (+25,9 % vs Q2_K) | Preset de alta precisión para 12-24 GB |

## Capacidades

- Generación de texto conversacional en el modelo base Qwen2.5-14B-Instruct (tag `conversational`).
- Contexto largo: 64k tokens ejecutados en 8,38 GiB de RAM y hasta 128k mencionados para equipos de 24 GB según la model card.
- Razonamiento y matemáticas: capacidades heredadas del Qwen2.5-14B-Instruct original, no verificadas en la información disponible.
- Generación de código: capacidades heredadas del modelo base, no verificadas en la información disponible.
- Tool calling / function calling: no documentado en la información disponible; depende del runtime y del soporte de plantillas del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente en la información disponible.
- Capacidades multilingües: no detalladas en la model card; los idiomas figuran como "no disponibles" en metadatos.
- Capacidad especial: cuantización de caché KV con `kv_nq4_h` y protección de capas tempranas y tardías para preservar calidad en cuantizaciones agresivas.

## Casos de uso

- Inferencia local en portátiles con GPU de 8 GB: la variante `vedic-laptop-8gb` ocupa 5,19 GiB y permite cargar el modelo completo con `-ngl 99` en GPUs de consumo con 8 GB de VRAM, un escenario inviable con un Q4_K_M de 8,37 GiB.
- Procesamiento de documentos extensos en local: con `-c 65536` y caché KV cuantizada, el modelo puede resumir o analizar contratos, manuales o transcripciones largas sin salir del equipo del usuario.
- Recuperación de información dentro de contexto (passkey): la model card reporta recuperación exacta de passkey a 32k tokens, adecuada para tareas tipo pregunta-respuesta sobre documentos largos con referencias enterradas.
- Asistente conversacional privado en estaciones de trabajo de 24 GB: la variante `laptop-16gb` (PPL 5,96) ofrece mejor calidad que Q2_K y permite contextos de 64k a 128k, apta para usuarios que priorizan privacidad sobre latencia.
- Servidor local de pruebas con `llama-server`: el ejemplo de la model card arranca `llama-server` en el puerto 8080, útil para prototipar aplicaciones con API compatible con OpenAI antes de migrar a producción.
- Experimentación con cuantizaciones de caché KV: el repositorio sirve como caso de estudio para evaluar el compromiso entre calidad (PPL 6,81 frente a 6,14 de Q2_K) y velocidad (27,91 frente a 20,84 tok/s) en cuantizaciones agresivas.
- Desarrollo de código asistido en entornos sin GPU dedicada: al heredar las capacidades de Qwen2.5-14B-Instruct, puede usarse como asistente de programación en portátiles modestos con capacidad de memoria limitada.

## Benchmarks y rendimiento

La única tabla publicada en la model card corresponde a un Apple M4 Pro de 24 GB, con Metal GPU y velocidad `tg128` (128 tokens generados), comparando contra cuantizaciones stock:

| Modelo / cuantizacion | Tamano | WikiText-2 PPL | Metal GPU `tg128` | Encaje en contexto largo |
|---|---:|---:|---:|---|
| Stock `Q4_K_M` | 8,37 GiB | 4,11 | 24,39 tok/s | Desborda 8 GB; falla a 64k en 24 GB |
| Stock `Q2_K` | 5,37 GiB | 6,14 | 20,84 tok/s | Línea base |
| `vedic-laptop-8gb` | 5,19 GiB | 6,81 | 27,91 tok/s (+33,9 % vs Q2_K) | Cabe en 8 GB VRAM a 32k; 64k en 8,38 GiB RAM; passkey exacta a 32k |
| `vedic-laptop-16gb` | 5,78 GiB | 5,96 | 26,23 tok/s (+25,9 % vs Q2_K) | Preset de alta precisión para 12-24 GB |

Los datos de PPL y velocidad provienen del barrido `credibility-matrix-v1.0.md`, donde las variantes medían 5,02 GiB y 5,54 GiB; las subidas añaden ~0,2 GiB por `output.weight` y protección de capas. No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otros estándares.

## Requisitos de hardware

- VRAM estimada: 5,19 GiB (`laptop-8gb`) y 5,78 GiB (`laptop-16gb`) en disco; con sobrecarga de ejecución, la model card indica que `laptop-8gb` cabe en 8 GB de VRAM a 32k de contexto.
- GPU recomendadas: ninguna declarada específicamente; las pruebas se hicieron en Apple M4 Pro de 24 GB con Metal GPU. Por tamaño, cabe en GPUs de consumo con 8 GB de VRAM (nivel RTX 4060/4070 o equivalente) para contextos moderados.
- Cabe en consumer GPU: sí, en tarjetas de 8 GB para `laptop-8gb`; en 12-24 GB para `laptop-16gb` con contextos largos.
- Opciones de despliegue: llama.cpp (compatible por formato GGUF) y vedic-llama.cpp v1.0.0, con `llama-server`; compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Contexto largo en RAM: 64k en 8,38 GiB de RAM según la model card, con `-ngl 99 -fa on -ctk kv_nq4_h -ctv kv_nq4_h -c 65536`.
- Latencia y throughput: 27,91 tok/s (`laptop-8gb`) y 26,23 tok/s (`laptop-16gb`) en M4 Pro 24 GB con `tg128`; no se proporcionan latencias de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (WikiText-2 PPL) | Velocidad `tg128` (M4 Pro) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `vedic-laptop-8gb` | 14,77B | 64k en 8,38 GiB RAM | 6,81 | 27,91 tok/s | Apache 2.0 | GGUF en HF |
| `vedic-laptop-16gb` | 14,77B | 64k-128k en 24 GB | 5,96 | 26,23 tok/s | Apache 2.0 | GGUF en HF |
| Stock `Q2_K` | 14,77B | No especificado | 6,14 | 20,84 tok/s | Apache 2.0 | GGUF en HF |
| Stock `Q4_K_M` | 14,77B | No especificado | 4,11 | 24,39 tok/s | Apache 2.0 | GGUF en HF |

No hay información disponible sobre otros modelos comparables de 13-14B de otros desarrolladores en el contexto proporcionado.

## Limitaciones y advertencias

- Calidad degradada en `laptop-8gb`: la PPL de 6,81 es peor que la de Q2_K (6,14), por lo que en tareas sensibles a la precisión se recomienda `laptop-16gb` (PPL 5,96) o cuantizaciones mayores.
- Dependencia del runtime: la model card asocia los resultados a vedic-llama.cpp v1.0.0; el comportamiento en llama.cpp estándar o en otros motores (vLLM, TGI, Ollama) no está verificado.
- Caché KV cuantizada: el uso de `kv_nq4_h` para contextos largos introduce pérdida de precisión adicional no cuantificada más allá del passkey a 32k.
- Validaciones limitadas: solo se documentan PPL en WikiText-2, velocidad `tg128` y recuperación de passkey a 32k; no hay benchmarks de razonamiento, código o matemáticas verificados.
- Sesgos y alucinaciones: no hay información en la model card; el modelo base Qwen2.5-14B-Instruct no incluye documentación de sesgos en el contexto proporcionado.
- Idiomas: no detallados; si se necesita despliegue multilingüe, debe comprobarse contra la model card original del Qwen2.5-14B-Instruct.
- Repositorio con pocos indicadores de comunidad: 2672 descargas y 1 like; conviene auditar los pesos y el runtime antes de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero la model card no detalla condiciones adicionales del runtime vedic-llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mihirt10/Qwen2.5-14B-Instruct-Vedic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Runtime vedic-llama.cpp v1.0.0: https://github.com/mihirtailoraipm-ux/vedic-llama.cpp
- Notion Benchmark Hub: https://gold-magician-df3.notion.site/vedic-llama-cpp-v1-0-0-Faster-Small-Memory-Local-LLMs-and-Multiplier-Free-AI-Chip-Math-442bd9a4a0d681bb897cc3202ff1ebea
