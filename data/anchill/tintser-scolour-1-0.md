# AnChill/Tintser-SColour-1.0

## Resumen
Tintser SColour 1.0 es un modelo de lenguaje base en vietnamita desarrollado por AnChill, publicado bajo licencia Apache-2.0 con pesos abiertos. Se trata de un modelo pequeno de arquitectura MoE-lite con 7 expertos y enrutamiento top-1, con 62.221.056 parametros totales (54.541.056 unicos, ya que la capa de salida esta atada a los embeddings de entrada). Con 384 dimensiones de modelo, 16 capas y una ventana de contexto de 4096 tokens, esta disenado para generacion de texto en vietnamita.

El modelo se distribuye en dos formatos: pesos PyTorch en float32 y nueve ficheros GGUF que cubren desde 2 bits hasta 16 bits, lo que facilita su despliegue en entornos con recursos muy limitados. Es relevante como ejemplo de modelo MoE de muy bajo coste computacional y como base para experimentacion con arquitecturas dispersas en un idioma distinto del ingles.

Es importante senalar que se trata de un modelo base sin ajuste por instrucciones (sin SFT de chat). Su uso previsto es la continuacion de texto, y la propia model card reconoce que la calidad de generacion es debil: en un benchmark interno de 100 prompts obtuvo una puntuacion media de 10,80 sobre 100, con 0 de 100 respuestas que contenian una oracion gramaticalmente limpia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `scolours_moe7` (MoE-lite, 7 expertos, top-1) |
| Parametros totales | 62.221.056 (54.541.056 unicos; `head.weight` atado a `tok_emb.weight`) |
| Parametros activos | No disponible (top-1 sobre 7 expertos; la model card no desglosa el conteo exacto) |
| Longitud de contexto | 4096 tokens (positional embedding aprendido) |
| Tipos de cuantizacion | Q2_K, Q3_K, Q4_0, Q4_K, Q5_0, Q5_K, Q6_K, Q8_0, F16 |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, float32) y GGUF |

Datos adicionales de arquitectura: `d_model` = 384, `n_layer` = 16, `n_head` = 6 (`head_dim` = 64), `expert_hidden` = 416, vocabulario de 20.000 tokens (BPE byte-level estilo GPT-2, 19.743 merges), token especial `<eos>` con id 0 y sin token bos/pad/unk dedicado.

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer causal con capas MoE-lite. Cada bloque contiene: LayerNorm seguido de self-attention causal (`qkv` 384 a 1152, `proj` 384 a 384) con conexion residual; a continuacion, LayerNorm y un router de 384 a 7 dimensiones que selecciona un unico experto (top-1) multiplicado por la probabilidad de enrutamiento, seguido de un experto de dos capas GELU (`w1` 384 a 416, `w2` 416 a 384) con residual. Tras los 16 bloques se aplica LayerNorm y la cabeza de salida atada a los embeddings de tokens.

El tokenizer es BPE byte-level sin normalizador y con `add_prefix_space = false`. La model card no proporciona detalles sobre el corpus de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto en vietnamita mediante continuacion autoregresiva (modelo base, sin instrucciones).
- Razonamiento basico y coherencia local limitada: la model card reporta 0 de 100 respuestas con oraciones limpias en su benchmark interno.
- Capacidad de codigo, matematicas o vision: no disponible; no se documenta ningun soporte.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: unicamente vietnamita segun la metadata (`language: vi`).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Contexto de hasta 4096 tokens para continuacion de texto largo.

## Casos de uso
- Experimentacion academica con arquitecturas MoE de bajo coste: el modelo permite estudiar el comportamiento de enrutamiento top-1 con 7 expertos en un entorno de 62 millones de parametros, ejecutable en CPU y en GPU de consumo, lo que lo hace util como banco de pruebas para investigacion sobre dispersidad.
- Generacion de texto de relleno o plantillas en vietnamita: puede usarse para completar frases o parrafos cortos donde no se requiera alta calidad gramatical, aprovechando su contexto de 4096 tokens.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache-2.0 y pesos abiertos en PyTorch y GGUF, sirve como punto de partida para SFT o ajuste en tareas especificas de vietnamita.
- Pruebas de cuantizacion y despliegue: los nueve ficheros GGUF (de 2 a 16 bits) con metricas de reconstruccion documentadas permiten validar pipelines de cuantizacion y comparar perdida de calidad frente al modelo float32.
- Prototipos de inferencia en dispositivos con recursos minimos: el fichero Q2_K ocupa 21,25 MB, lo que permite ejecutar el modelo en Raspberry Pi, moviles o entornos embebidos para demostraciones tecnicas.
- Evaluacion de pipelines de generacion en vietnamita: util para medir latencia, throughput y comportamiento de tokenizacion BPE byte-level en un idioma de bajos recursos, como paso previo a adoptar modelos mayores.

## Benchmarks y rendimiento
La model card incluye un benchmark interno de 100 prompts (5 grupos de 20, continuacion greedy de hasta 80 tokens, repetition penalty 1,2, tokenizer de 20K) con puntuacion automatica de 0 a 100 por prompt. La tabla compara la version 1.0 con una referencia 1.1:

| Grupo (20 prompts) | Tintser SColour 1.0 | Tintser SColour 1.1 (referencia) |
|---|---:|---:|
| Descripcion | 11,00 | 10,76 |
| Presentacion | 11,00 | 11,55 |
| Narracion | 11,00 | 19,81 |
| Tecnologia | 10,70 | 9,40 |
| Futuro | 10,31 | 11,71 |
| **Media 100 prompts** | **10,80** | **12,65** |

La model card indica que en la version 1.0, 0 de 100 respuestas contienen una oracion limpia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; el fichero Q4_K ocupa 35,81 MB y el F16 125,16 MB, por lo que el modelo cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) es sobrada.
- Compatibilidad con GPU de consumo: si, en todas las gamas, incluidas iGPU y dispositivos embebidos.
- Opciones de despliegue: los ficheros GGUF son compatibles con llama.cpp y, por extension, con Ollama y otros runners basados en ggml; el repositorio incluye un loader propio (`pytorch/load_gguf.py`) que requiere `torch`, `numpy`, `gguf` (probado con 0.19.0) y `tokenizers`. La arquitectura GGUF es personalizada (`scolours_moe7`), por lo que no se garantiza compatibilidad con vLLM o TGI sin adaptacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. El modelo es una arquitectura MoE-lite personalizada de 62 millones de parametros en vietnamita, sin equivalentes directos documentados en la model card. La unica comparacion disponible es con la propia version 1.1 del mismo autor, que obtiene 12,65 frente a 10,80 en el benchmark interno de 100 prompts.

## Limitaciones y advertencias
- Es un modelo base sin SFT de chat: no sigue instrucciones ni mantiene conversaciones; solo genera continuaciones de texto.
- Calidad de generacion muy baja segun la propia model card: 0 de 100 respuestas con oraciones limpias y media de 10,80 sobre 100 en el benchmark interno.
- Riesgo elevado de alucinacion y de texto incoherente, dado el tamano reducido y la ausencia de ajuste.
- Cobertura linguistica limitada exclusivamente al vietnamita; no se documenta soporte de otros idiomas.
- Ventana de contexto de 4096 tokens, suficiente para tareas cortas pero no para documentos extensos.
- Arquitectura GGUF personalizada (`scolours_moe7`): puede requerir herramientas o parches especificos y no funcionar en runners genericos.
- La cuantizacion Q2_K presenta una reconstruccion relativa L2 de 0,2476 y solo un 68,0% de coincidencia en top-1 logits, lo que degrada notablemente la fidelidad respecto al modelo float32.
- Licencia Apache-2.0: permite uso comercial, pero al ser un modelo base de baja calidad, no es recomendable para produccion sin fine-tuning previo.
- Sesgos conocidos: no documentados en la model card; el corpus de entrenamiento no se describe.

## Enlaces
- Hugging Face: https://huggingface.co/AnChill/Tintser-SColour-1.0
- Grafico del benchmark 100 prompts: https://cdn-uploads.huggingface.co/production/uploads/6a657abbdb1f118750893996/5dTddBtvOXs_tGUNybFXG.png
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
