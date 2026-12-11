# Egzakta/Kvark-Sparkle-2.1-35B-A3B

## Resumen

Kvark-Sparkle-2.1-35B-A3B es un ajuste fino (fine-tune) orientado a razonamiento del modelo Qwen/Qwen4-35B-A3B, desarrollado por Egzakta AI Lab. Se distribuye como un reemplazo directo del modelo base con licencia Apache 2.0: mantiene la arquitectura Mixture-of-Experts (MoE) de Qwen4, sus capas de vision y su cabeza de decodificacion especulativa MTP (multi-token prediction), pero modifica el comportamiento de razonamiento para reducir de forma sustancial el numero de tokens de pensamiento generados.

El objetivo del modelo es el razonamiento eficiente: segun el autor, reduce los tokens de pensamiento un 32 % de media (mediana del 42 % por problema) sobre 1.632 problemas de validacion, manteniendo una precision practicamente identica a Qwen4 (78,6 % frente a 78,4 %). Esto se traduce en menor coste de inferencia y mayor velocidad en flujos de agentes de codigo, con cifras declaradas de 2,01x de aceleracion en Pi y 1,40x en OpenCode, y una reduccion de coste en OpenRouter del 36-39 %.

El modelo se publica en varias variantes de pesos (BF16, FP8, GGUF y un adaptador LoRA) y esta pensado para despliegues en vLLM, SGLang, llama.cpp, Ollama y LM Studio. Su pipeline declarado es image-text-to-text, por lo que conserva capacidad multimodal heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con decodificacion especulativa MTP; base Qwen4 |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (denominacion A3B; no se detalla desglose oficial) |
| Longitud de contexto | 131.072 tokens (configuracion de ejemplo en vLLM con `--max-model-len 131072`) |
| Tipos de cuantizacion | BF16, FP8, GGUF (Q8_0 a IQ4_XS), LoRA |
| Idiomas soportados | Ingles (en); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y FP8), GGUF, adaptador PEFT LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con atencion estandar y capas de vision, sobre el que se aplica un fine-tune de razonamiento. Segun la model card, el ajuste deja intactos todos los expertos en FP8, las capas de vision y la cabeza borrador MTP=3 actualizada de Qwen del 8 de diciembre. La innovacion principal no reside en cambios estructurales, sino en el comportamiento aprendido: el modelo genera cadenas de pensamiento mas cortas sin perder precision, lo que se traduce en menor latencia y coste.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo soporta decodificacion especulativa MTP con `num_speculative_tokens` configurable (valor recomendado 3), lo que acelera la generacion. Se ofrece tambien un adaptador LoRA de 87 MB (PEFT) o 60 MB (GGUF) para aplicar en vivo sobre Qwen4 en cache o fusionarlo localmente.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable (`reasoning_effort`: `off`, `low`, `high`, `xhigh`).
- Razonamiento matematico (evaluado en AIME 2025 y 2026).
- Generacion de codigo y agentes de codigo (evaluado en LiveCodeBench v6).
- Capacidad multimodal image-text-to-text heredada de Qwen4 (capas de vision intactas).
- Soporte de tool calling / function calling con parser `qwen4` en vLLM (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Soporte de agentes y razonamiento multi-paso con control de presupuesto de pensamiento.
- Decodificacion especulativa MTP para acelerar la inferencia.
- Idiomas: solo ingles declarado.

## Casos de uso

- Agentes de codigo en produccion: con `reasoning_effort: high` y temperatura 0,6 el modelo mantiene el pensamiento acotado, lo que lo hace adecuado para flujos como OpenCode, donde el autor declara 8/8 tareas completadas frente a 5/8 del base y un 40 % menos de coste.
- Razonamiento matematico asistido: resolucion de problemas tipo competicion (AIME) con cadenas de pensamiento mas cortas, reduciendo coste por consulta en plataformas de tutoria o evaluacion automatica.
- Sustitucion directa de Qwen4 en pipelines existentes: al ser drop-in con la misma arquitectura y parser, se puede migrar cambiando el identificador del modelo en vLLM o SGLang sin reescribir la integracion.
- Atencion al cliente con contexto largo: la ventana de 131.072 tokens permite conversaciones multi-turno y documentos extensos en una sola llamada.
- Procesamiento de documentos con imagenes: al conservar las capas de vision, puede extraer y razonar sobre informacion de capturas, formularios o diagramas junto con texto.
- Despliegue en hardware de gama alta limitado: la variante GGUF (IQ4_XS, 32,4 GB) permite ejecucion en llama.cpp u Ollama en equipos con menos VRAM que el BF16.
- Evaluacion y benchmarking de razonamiento eficiente: util como referencia para estudiar el equilibrio entre precision y longitud de pensamiento en modelos MoE.

## Benchmarks y rendimiento

Resultados declarados por el autor (FP8, MTP=3, `high` reasoning effort, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval (251-item confirm split) | Strict prompt accuracy | 86,1 |
| AIME 2025 + 2026 (25-item confirm split) | Accuracy | 88,0 |
| MMLU-Pro (524-item confirm split) | Accuracy | 83,0 |
| GPQA Diamond (97-item confirm split) | Accuracy | 79,4 |
| LiveCodeBench v6 (76-item confirm split) | pass@1 | 52,6 |

A nivel agregado sobre 1.632 problemas de validacion, el autor declara 78,6 % de precision frente a 78,4 % de Qwen4, con una reduccion media del 31,9 % de tokens de pensamiento (mediana del 42,3 % por problema) y un coste en OpenRouter de 0,66 USD frente a 0,97 USD por 1.000 tareas.

## Requisitos de hardware

- BF16 (repo completo, 113,7 GB): requiere multiples GPU de 80 GB o una configuracion con suficiente memoria agregada; no cabe en GPU de consumo.
- FP8 (60,2 GB): recomendado para vLLM o SGLang en 1 GPU de 80 GB o superior (A100 80 GB, H100, H200).
- GGUF Q8_0 a IQ4_XS (32,4 a 49,9 GB): apto para llama.cpp, Ollama y LM Studio; las cuantizaciones mas bajas pueden caber en GPU de consumo con 24 GB solo parcialmente, dependiendo del offload a CPU.
- LoRA (87 MB PEFT / 60 MB GGUF): se aplica sobre Qwen4 en cache o se fusiona localmente, reduciendo el coste de almacenamiento.
- Despliegue: vLLM (recomendado con FP8 y MTP=3), SGLang, llama.cpp, Ollama, LM Studio, Transformers.
- Aceleracion: decodificacion especulativa MTP con 3 tokens; el autor declara 2,01x de velocidad en Pi y 1,40x en OpenCode frente al base.
- No se publican cifras de latencia absoluta ni throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kvark-Sparkle-2.1-35B-A3B | 56,8B totales / 3B activos (MoE) | 131.072 | Apache 2.0 | Fine-tune de razonamiento eficiente; 78,6 % agregado declarado |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (MoE) | no disponible en la informacion | Apache 2.0 | Modelo base; 78,4 % agregado declarado por el autor; mas tokens de pensamiento |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`); las particiones de evaluacion son reducidas (25 a 524 items segun suite).
- Riesgo de alucinacion inherente a los modelos de razonamiento; la reduccion de tokens de pensamiento podria afectar a tareas que requieren cadenas muy largas, aunque el autor declara paridad de precision.
- El modo de pensamiento debe acotarse en agentes de codigo (temperatura 0,6 con `reasoning_effort: high`) para evitar desbordamiento del presupuesto de tokens.
- El nombre comercial (35B-A3B) no coincide con el recuento real de parametros en safetensors (56,8B); conviene verificar el desglose de parametros activos antes de dimensionar hardware.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar las condiciones del modelo base Qwen4.
- El repositorio tiene pocas descargas (104) y likes (3); es un modelo reciente con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Variante FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-FP8
- Variante GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF
- Adaptador LoRA: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA
- Dataset de evaluacion: https://huggingface.co/datasets/Egzakta/Kvark-Sparkle-2.1-35B-A3B-evals
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://egzakta.com
