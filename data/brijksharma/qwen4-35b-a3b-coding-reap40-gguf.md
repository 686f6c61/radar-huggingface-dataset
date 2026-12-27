# brijksharma/Qwen4-35B-A3B-Coding-REAP40-GGUF

## Resumen

Qwen4-35B-A3B-Coding-REAP40-GGUF es una especialización en código del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario brijksharma, que ha sido podada al 40 % mediante la técnica REAP (saliencia basada en `gate_weight × ||expert_output||_2`) y cuantizada a GGUF para su uso con llama.cpp. La poda afecta únicamente a los expertos enrutados del backbone MoE: se pasa de 256 a 154 expertos por capa, lo que reduce el backbone en GPU de 35,0B a 22,14B parámetros, mientras que los parámetros activos por token se mantienen en 8 expertos enrutados más 1 compartido (aproximadamente 3B por token).

El modelo conserva la arquitectura MoE de Qwen4, pero se han eliminado limpiamente los 333 tensores de visión y los 31 tensores MTP, quedando como un modelo solo de texto. La cuantización se ha realizado directamente desde BF16 sin pérdida por doble cuantización. Destaca por incluir una tabla PLE (Engram n-gram) de 20,48B parámetros que eleva el total almacenado a 42,62B, pero que puede descargarse a CPU/SSD con `llama.cpp` para reducir la VRAM real a entre 13,6 y 23,7 GiB según la cuantización.

Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamaño con capacidades de código y agentes en GPUs de consumo de 16 a 24 GB, lo que facilita despliegues locales con contextos de hasta 131.072 tokens en configuraciones de alta precisión como Q6_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) podada con REAP, transformer |
| Parametros totales | 42.675.139.712 (42,62B almacenados, incluida la tabla PLE de 20,48B) |
| Parametros activos | Aproximadamente 3B por token (8 expertos enrutados + 1 compartido); backbone en GPU de 22,14B |
| Longitud de contexto | Hasta 131.072 tokens (configuración de ejemplo en la model card); contexto de 1M mencionado en el modelo hermano REAP50 |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 de origen no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo es una poda del modelo base Qwen/Qwen4-35B-A3B, un MoE transformer con 256 expertos enrutados por capa. La poda REAP se aplica con una métrica de saliencia basada en el producto del peso de la compuerta por la norma L2 de la salida de cada experto (`gate_weight × ||expert_output||_2`), perfilada sobre 24.576 trayectorias deduplicadas de código y flujos agénticos de SWE (Spearman ρ = 0,99986, sin contaminación de benchmarks). El resultado es la eliminación de 102 expertos por capa (de 256 a 154), lo que reduce el backbone de 35,0B a 22,14B parámetros sin realizar fine-tuning adicional.

Además de la poda, se eliminan 333 tensores de visión y 31 tensores MTP, dejando el modelo como solo texto (`modalities: text`). La cuantización a GGUF se realiza desde los pesos BF16 originales, evitando la doble cuantización. La model card no detalla la composición del dataset de entrenamiento del modelo base ni la presencia de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento orientado a código, con modo de razonamiento configurable mediante `--reasoning-format deepseek` en llama.cpp.
- Especialización en código y agentes de ingeniería de software (SWE), incluyendo trayectorias agénticas de múltiples pasos.
- Soporte de tool calling y function calling mediante plantillas Jinja (`--jinja`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Vision: no soportada (tensores de visión eliminados).
- Sin capacidades de audio.
- Formato conversacional (`conversational` en los tags).
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Autocompletado y generación de código en local: el modelo ofrece un backbone de 22,14B en GPU con cuantizaciones Q4_K_M a Q8_0, adecuado para integrarse en IDE o servidores de código autoalojados con llama.cpp y plantillas Jinja.
- Agentes de ingeniería de software (SWE) con múltiples pasos: las trayectorias de entrenamiento priorizan flujos agénticos, y el soporte de tool calling permite encadenar llamadas a herramientas en pipelines de resolución automática de issues.
- Despliegue en GPU de 16 GB: con Q4_K_M (~13,6 GiB de VRAM descargando PLE a CPU) y contexto de 65.536 tokens, puede usarse en estaciones de trabajo de gama media para asistencia de código con contexto largo.
- Contexto extenso en 24 GB: con Q6_K (~18,3 GiB) y contexto de 131.072 tokens, es útil para análisis de repositorios completos y generación de parches sobre archivos extensos.
- Servicios de revisión y refactorización de código en CI/CD: el modelo puede invocarse mediante llama-server como endpoint compatible con OpenAI ofrece una alternativa local para verificaciones automatizadas sin coste de API.
- Evaluación y experimentación en investigación: al ser una poda reproducible con métricas de saliencia documentadas, sirve para estudiar el impacto de la poda en modelos MoE y comparar familias REAP25/REAP40/REAP50.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los benchmarks del modelo hermano REAP50 (`EvalPlus` con `HumanEval+` y `MBPP+`, benchmark de 23 comprobaciones de código autónomo y pruebas de VRAM con contexto de 1M), pero no incluye cifras propias para REAP40.

## Requisitos de hardware

- VRAM estimada (PLE descargada a CPU con `-ot per_layer_token_embd=CPU`): Q4_K_M ~13,6 GiB; Q5_K_M ~15,8 GiB; Q6_K ~18,3 GiB; Q8_0 ~23,7 GiB.
- Tamaño en disco de los archivos GGUF (incluida la tabla PLE): Q4_K_M 27,72 GB; Q5_K_M 31,25 GB; Q6_K 40,04 GB; Q8_0 45,41 GB.
- GPU recomendadas: 16 GB para Q4_K_M; 16–24 GB para Q5_K_M; 24 GB para Q6_K (recomendado en la model card para 24 GB); 32 GB o Mac con 48 GB para Q8_0.
- Opciones de despliegue: `llama-server`/`llama.cpp` con `-ngl 99`, `--load-mode mmap --lazy-mode on` y descarga de PLE a CPU/SSD; compatible con endpoints por el tag correspondiente. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Los comandos de ejemplo usan KV cache en `q8_0` y contexto de 65.536 o 131.072 tokens según la GPU.

## Comparativa con modelos similares

| Modelo | Poda | Expertos enrutados | Backbone GPU | Total almacenado (con PLE) | Licencia |
|---|---|---|---|---|---|
| [Qwen4-35B-A3B-Coding-REAP50-GGUF](https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP50-GGUF) | 50 % | 128/256 | 18,92B | 39,40B | Apache 2.0 |
| Qwen4-35B-A3B-Coding-REAP40-GGUF (este) | 40 % | 154/256 | 22,14B | 42,62B | Apache 2.0 |
| [Qwen4-35B-A3B-Coding-REAP25-GGUF](https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF) | 25 % | 192/256 | 26,98B | 47,46B | Apache 2.0 |

La familia REAP50/REAP40/REAP25 comparte base, licencia y proceso de poda, diferenciándose en el equilibrio entre retención de capacidad y requisitos de VRAM: REAP50 apunta a GPUs de 16 GB con Q5_K_M y a 24 GB para contexto de 1M o Q8_0; REAP40 es el punto intermedio para 16–24 GB; REAP25 apunta a 24–32 GB con una poda descrita como casi sin pérdidas. No se han proporcionado otros modelos comparables fuera de esta familia.

## Limitaciones y advertencias

- La poda del 40 % elimina 102 expertos por capa sin fine-tuning; puede degradar capacidades en dominios distintos al código en comparación con el modelo base.
- No soporta visión ni MTP; cualquier caso de uso multimodal queda fuera del alcance.
- La tabla PLE de 20,48B cuenta como parámetros almacenados en Hugging Face y puede confundir la estimación de VRAM: es necesario descargarla a CPU/SSD para alcanzar las cifras de VRAM indicadas.
- Idiomas soportados no declarados en la información disponible; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación en código y en razonamiento agéntico no cuantificado: no hay benchmarks propios publicados en la model card.
- El repo tiene 144,4 GB y cada cuantización ocupa entre 27,72 y 45,41 GB en disco.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan condiciones adicionales del modelo base en la información proporcionada.
- El autor no incluye datos sobre sesgos; conviene evaluar el modelo en el dominio objetivo antes de producción.

## Enlaces

- [Repositorio Hugging Face del modelo](https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP40-GGUF)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Modelo hermano REAP50](https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP50-GGUF)
- [Modelo hermano REAP25](https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF)
