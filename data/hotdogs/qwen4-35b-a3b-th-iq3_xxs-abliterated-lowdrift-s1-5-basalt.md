# hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-LowDrift-s1.5-Basalt

## Resumen

`hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-LowDrift-s1.5-Basalt` es un empaquetado en formato Basalt (fichero unico) de una version cuantizada en IQ3_XXS, parcheada para tailandes ("TH") y sometida a un proceso de abliteration mediante el adaptador LoRA `blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift-LoRA` con fuerza efectiva 1.5. El modelo subyacente es `Qwen/Qwen4-35B-A3B`, un modelo de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, publicado bajo licencia Apache 2.0, del que este pack hereda arquitectura, tokenizer, protocolo de chat y los tensores MTP.

El autor del empaquetado es el usuario `hotdogs`, que parte de la revision 2 de su propio pack `Qwen4-35B-A3B-GSQ-RCO-TH-IQ3_XXS-Basalt` y aplica la edicion de abliteration LowDrift. El resultado es un unico fichero de 41,75 GiB (44.828.521.769 bytes) que integra pesos, tokenizer, plantilla de chat, metadatos GGUF, un drafter MTP y el proyector de vision en BF16, sin necesidad de cargar ningun adaptador LoRA en tiempo de ejecucion.

Su relevancia es acotada pero concreta: permite ejecutar un modelo MoE de 35B con cuantizacion agresiva IQ3_XXS (pensada para reducir huella de memoria), con soporte de vision, decodificacion especulativa mediante MTP y un ajuste especifico para tailandes, todo en un solo fichero y bajo licencia Apache 2.0. Es un artefacto de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado a usuarios del runtime Basalt que necesiten un modelo abliterated en tailandes con cuantizacion de bajo peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B; incluye capas de atencion lineal (`linear_attn`) y atencion estandar (`self_attn`), expertos enrutados y expertos compartidos (`shared_expert`), capa MTP y proyector de vision |
| Parametros totales | 35B (segun el nombre del modelo base `Qwen4-35B-A3B`) |
| Parametros activos | 3B (segun el sufijo `A3B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (cuantizacion principal), Q8_0 (proyecciones densas re-cuantizadas, tabla n-gram compartida y `down_proj` de expertos enrutados), Q6_K (`output.weight` con parche Wisp), BF16/F32 (tensores densos y proyector de vision), int8 (codigos de hyper-connection) |
| Idiomas soportados | th (tailandes), en (ingles), zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt`), derivado de GGUF; incluye metadatos GGUF y tabla de tensores |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos por token. La arquitectura combina capas de atencion lineal (`linear_attn.out_proj`) y capas de atencion estandar (`self_attn.o_proj`), expertos enrutados (`mlp.experts.down_proj`) y expertos compartidos (`mlp.shared_expert.down_proj`). Incluye ademas una capa MTP (Multi-Token Prediction) procedente del checkpoint oficial, que actua como drafter para decodificacion especulativa, y un proyector de vision en BF16 con su vocabulario.

Sobre esa base se aplicaron varias capas de modificacion. Primero, la cuantizacion GSQ-RCO de `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`. Despues, el parche tailandes Wisp y el shard n-gram compartido de `centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF`, que incluye un `output.weight` en Q6_K y una tabla n-gram Q8_0. Finalmente, la abliteration mediante el LoRA LowDrift de rango 2 y alpha 2, aplicado sobre 78 tensores objetivo en las capas 8 a 33, con fuerza efectiva 1.5. Los tensores objetivo son `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj`; no se tocan `output.weight`, embeddings, routers, PLE, MTP, vision ni tokenizer.

Un detalle tecnico relevante: `llama-export-lora` escribe los tensores fusionados en F16, pero la ruta densa nativa de Basalt requiere proyecciones cuantizadas, por lo que los 78 tensores objetivo se re-cuantizaron de F16 a Q8_0 antes de la conversion. Esto explica que el pack pese 41,75 GiB frente a los 37,47 GiB del pack base. El autor reporta una comprobacion de puerta de pesos: en el build s1.0, 78 tensores objetivo cambiaron y 833 tensores no objetivo quedaron identicos byte a byte, con un cambio relativo de Frobenius global del 3,21% (maximo por tensor 3,56% en `blk.10.ffn_down_exps.weight`). Para este build s1.5, el autor proyecta (no re-mide) un cambio global del 4,82%, maximo por tensor del 5,35% y delta absoluto maximo de 0,1291. El propio autor aclara que se trata de una comprobacion de cordura en espacio de pesos, no de un benchmark de seguimiento de instrucciones ni de KL.

## Capacidades

- Generacion de texto en tailandes, ingles y chino.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Capacidad de vision mediante el proyector `vision/mmproj` en BF16 incluido en el pack.
- Decodificacion especulativa mediante la capa MTP embebida (`--drafter mtp`); no se incluye drafter `dflash2`.
- Comportamiento de rechazo reducido respecto al modelo base por efecto de la abliteration (el autor advierte que el modelo es abliterated y que debe evaluarse para el uso previsto).
- Soporte multi-turno y tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de texto en tailandes: el modelo incorpora un parche Wisp especifico para tailandes y una tabla n-gram compartida, lo que lo hace adecuado para tareas de generacion y comprension en tailandes donde un modelo generico rinde peor.
- Despliegue en entornos con memoria limitada: la cuantizacion IQ3_XXS reduce la huella del modelo a 41,75 GiB en un unico fichero, permitiendo ejecutar un MoE de 35B en hardware donde un checkpoint en BF16 no cabria.
- Aplicaciones con vision: el proyector `vision/mmproj` en BF16 permite tareas de comprension de imagenes combinadas con texto, siempre que el runtime Basalt soporte la ruta de vision.
- Generacion de texto multilingue th/en/zh: util para sistemas que atienden a usuarios en tailandes, ingles y chino con un solo modelo.
- Investigacion sobre abliteration: el pack documenta el proceso de fusion del LoRA LowDrift, la puerta de pesos y las diferencias respecto al build s1.0, lo que lo convierte en un artefacto de referencia para estudiar el efecto de la abliteration en modelos MoE cuantizados.
- Decodificacion especulativa con MTP: la capa MTP embebida permite acelerar la inferencia mediante drafting, adecuado para entornos de baja latencia con el runtime Basalt.
- Evaluacion comparativa de cuantizaciones: al existir builds hermanos (s1.0, base TH sin abliterar), permite comparar el impacto de la abliteration y de la re-cuantizacion Q8_0 en calidad y tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comprobaciones de pesos (cambio relativo de Frobenius del 4,82% proyectado en s1.5, maximo por tensor 5,35%, delta absoluto maximo 0,1291) y aclara explicitamente que no son benchmarks de seguimiento de instrucciones ni de KL.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero completo ocupa 41,75 GiB; se necesita al menos esa cantidad de memoria (o memoria mapeada) para cargar el pack completo, mas overhead del runtime y de la cache KV. La cuantizacion IQ3_XXS esta pensada para reducir la huella frente a un BF16 de 35B.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un pack de 41,75 GiB requiere GPUs de 48 GB o mas (A6000, A100 80GB, H100) o configuraciones multi-GPU; no cabe en GPUs consumer de 24 GB (RTX 4090) sin offloading.
- Cabe en consumer GPU: no con el pack completo; solo con offloading parcial a CPU/RAM.
- Opciones de despliegue: runtime Basalt (el pack es un unico fichero `.basalt` con secciones `dense`, `experts`, `gguf`, `hc8`, `mtp`, `vision`, `meta`). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-LowDrift-s1.5-Basalt | 35B totales / 3B activos | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, formato Basalt, 0 descargas |
| hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-Basalt (s1.0) | 35B / 3B | no disponible | sin benchmarks; cambio de Frobenius medido 3,21% | Apache 2.0 | Hugging Face, formato Basalt |
| hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ3_XXS-Basalt (rev. 2, base sin abliterar) | 35B / 3B | no disponible | sin benchmarks | Apache 2.0 | Hugging Face, formato Basalt, 37,47 GiB |
| centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF | 35B / 3B | no disponible | sin benchmarks | Apache 2.0 | Hugging Face, formato GGUF |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face, checkpoint oficial |

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo puede estar reducido respecto al modelo base; el autor recomienda evaluarlo para el uso previsto y para cada combinacion de idioma y cuantizacion.
- La puerta de pesos reportada (4,82% de cambio relativo de Frobenius proyectado) no es un benchmark de calidad; no hay evidencia publicada de que el modelo mantenga el rendimiento del base tras la abliteration.
- La cuantizacion IQ3_XXS es agresiva y puede degradar la calidad frente a cuantizaciones superiores (Q4_K_M, Q8_0, BF16).
- El pack es de nicho: 0 descargas y 0 likes en el momento de la consulta, sin evaluaciones de terceros.
- Licencia Apache 2.0: permite uso comercial, pero la abliteration puede tener implicaciones de politica de contenido que el usuario debe valorar.
- Idiomas limitados a th, en y zh; no hay soporte declarado de castellano.
- Formato Basalt: requiere el runtime Basalt; no hay confirmacion de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El pack incluye vision y MTP, pero no se documenta el rendimiento de esas rutas ni su compatibilidad con todas las configuraciones del runtime.
- No se incluye drafter `dflash2`; la decodificacion especulativa depende de la capa MTP embebida (`--drafter mtp`).
- La informacion sobre longitud de contexto, tool calling, capacidades de agente y benchmarks de rendimiento no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-LowDrift-s1.5-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Modelo base TH: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Adaptador LoRA LowDrift: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift-LoRA
- Pack base rev. 2: https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ3_XXS-Basalt
- Build s1.0 con medicion completa: https://huggingface.co/hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-Basalt
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
