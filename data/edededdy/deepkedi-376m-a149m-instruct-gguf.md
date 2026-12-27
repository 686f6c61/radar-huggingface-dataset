# edededdy/DeepKedi-376M-A149M-Instruct-GGUF

## Resumen

DeepKedi-376M-A149M-Instruct-GGUF es la version cuantizada en formato GGUF del modelo instructivo `edededdy/DeepKedi-376M-A149M-Instruct`, publicado por el usuario edededdy. Se trata de un modelo de lenguaje de 375,68 millones de parametros totales y 149,19 millones de parametros activos, construido desde cero con una arquitectura estilo DeepSeek-V3 que combina Multi-Head Latent Attention (MLA) y DeepSeekMoE. El paquete GGUF emplea la arquitectura `deepseek2` y esta pensado para su ejecucion en `llama.cpp`, LM Studio, Ollama y WebAssembly via `@wllama/wllama`.

El modelo resuelve el problema de disponer de un modelo Mixture-of-Experts pequeno, entrenado desde cero y con soporte de tool calling y razonamiento, que puede ejecutarse en hardware muy modesto: la cuantizacion Q4_0 ocupa aproximadamente 203 MiB. Su relevancia actual radica en que demuestra que la combinacion MLA + MoE es viable a escala de small language model (SLM) y que un modelo de menos de 400 millones de parametros puede integrarse en navegador o dispositivos edge con un peso de archivo inferior a 400 MB.

El entrenamiento combina 25.000 millones de tokens unicos de preentrenamiento, un ajuste supervisado (SFT) con replay y una fase de GRPO verificable de 100 pasos en seis dominios. El modelo esta orientado exclusivamente al ingles y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V3-style con MLA (Multi-Head Latent Attention) + DeepSeekMoE, arquitectura GGUF `deepseek2` (2 capas densas SwiGLU iniciales + 16 capas MoE) |
| Parametros totales | 375.676.192 (~375,68M) |
| Parametros activos | 149,19M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q5_0, Q4_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors y `transformers` nativo en el repo base) |

## Arquitectura y entrenamiento

DeepKedi-376M-A149M utiliza una arquitectura de transformer con atencion Multi-Head Latent Attention (MLA) y capas MoE estilo DeepSeekMoE. El modelo consta de dos capas densas iniciales con activacion SwiGLU seguidas de dieciseis capas MoE, con un total de 375,68M de parametros de los que 149,19M permanecen activos por token. Incluye permutacion NeoX a RoPE intercalado, vocabulario BPE de 32K con pre-tokenizador `qwen2` con separacion de digitos simples (`\p{N}`), y tensores MoE sin capa auxiliar. Los archivos GGUF embeben la plantilla Jinja de chat de DeepKedi y etiquetas `USER_DEFINED` para las etiquetas think y de tool call.

El entrenamiento se realizo desde cero con 25.000 millones de tokens unicos de preentrenamiento (25B), seguido de 32.000 tokens de SFT con replay y una fase de GRPO de 100 pasos sobre seis dominios verificables. La exportacion a GGUF se llevo a cabo con `deepkedi/scripts/export_gguf.py`, generando 280 tensores verificados en `wllama@3.8.1`, segun los datos declarados en la model card.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat Jinja embebida.
- Razonamiento basado en etiquetas think, con separacion entre modo de pensamiento y respuesta final.
- Tool calling mediante etiquetas de tool call `USER_DEFINED`, con ejecucion verificada en `llama.cpp` (2 turnos con calculadora).
- Generacion de codigo Python, con sondas locales de Python pasando 9 de 9 en modo greedy.
- Razonamiento aritmetico y matematematico basico (ArithMark-3.0).
- Conocimiento en ciencias basicas, fisica intuitiva y sentido comun (SciQ, PIQA, ARC, HellaSwag).
- Capacidad multilingue: limitada a ingles segun los metadatos de idioma del modelo.

## Casos de uso

- Asistente conversacional en navegador: la version Q5_0 de ~248 MiB se ejecuta en WebAssembly con `@wllama/wllama`, lo que permite desplegar un chatbot completamente local en paginas web sin backend ni clave de API.
- Automatizacion en edge o movil: la version Q4_0 de ~203 MiB cabe en dispositivos con poca memoria y permite asistentes offline en aplicaciones moviles o Raspberry Pi para tareas cortas y acotadas.
- Integracion en pipelines de agentes ligeros: el soporte de tool calling con etiquetas `USER_DEFINED` permite ejecutar acciones concretas como calculadoras o scripts pequenos dentro de flujos multi-paso verificados en `llama.cpp`.
- Evaluacion academica de arquitecturas MLA + MoE: al ser un modelo desde cero y con pesos abiertos en varios formatos, sirve como banco de pruebas para estudiar el efecto de MLA y DeepSeekMoE en modelos pequenos.
- Generacion de codigo asistida para scripts simples: las sondas de Python greedy al 100% y HumanEval de 17,1% sugieren utilidad en autocompletado de scripts cortos dentro de editores o notebooks, no en tareas complejas.
- Prototipado de sistemas de razonamiento con etiquetas think: adecuado para experimentar con modos de pensamiento explicitos y evaluar el impacto del bloque think en tareas aritmeticas o de clasificacion.
- Pruebas de cuantizacion y comparativa de formatos GGUF: al ofrecer F32, F16, Q8_0, Q5_0 y Q4_0 con hashes SHA-256 concatenados, permite medir perdida de calidad y latencia entre cuantizaciones con un coste computacional muy bajo.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo base y al instructivo evaluados en `bf16`, segun la model card:

| Benchmark | 376M-Base (25B) | 376M-Instruct (SFT + GRPO) |
|---|---|---|
| Open SLM Intelligence Index (3-comp) | 24.78 | 24.87 (+0.09) |
| SciQ (test, acc_norm / raw) | 80.5% / 84.5% | 79.6% / 84.0% |
| PIQA (val, acc_norm) | 66.1% | 66.4% (+0.3%) |
| ARC-Easy (test, acc_norm / raw) | 55.6% / 60.3% | 53.9% / 59.6% |
| ARC-Challenge (test, acc_norm) | 28.3% | 29.0% (+0.7%) |
| HellaSwag (val, acc_norm) | 39.7% | 39.9% (+0.2%) |
| ArithMark-3.0 (tok-norm / raw) | 46.4% / 46.8% | 45.8% / 46.3% |
| MMLU-Cloze (57 subj, 14.042 preguntas) | 30.05% | 29.93% |
| OpenAI HumanEval (greedy Pass@1, 164) | 18.9% (31/164) | 17.1% (28/164) |
| Live Python Probes (greedy Pass@1) | 9/9 (100%) | 9/9 (100%) |
| 6-Domain GRPO (60 prompts held-out) | 0.564 (SFT) | 0.680 (96.7% formato) |

Los benchmarks se han evaluado en el modelo original en `bf16`; no se publican resultados especificos por cuantizacion GGUF.

## Requisitos de hardware

- VRAM/almacenamiento estimados: F32 ~1.434 MiB, F16 ~718 MiB, Q8_0 ~382 MiB, Q5_0 ~248 MiB, Q4_0 ~203 MiB (los pesos caben en GPU, CPU o navegador segun cuantizacion).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM para Q8_0 o F16; para F32 se recomienda un minimo de 2 GB. No es necesario A100 ni H100.
- Compatibilidad con GPU de consumo: si, cabe holgadamente en RTX 3060, RTX 4090, portatiles con GPU integrada y GPUs de gama baja.
- Despliegue: `llama.cpp`, LM Studio, Ollama (`hf.co/edededdy/DeepKedi-376M-A149M-Instruct-GGUF:Q8_0`), WebAssembly via `@wllama/wllama@3.8.1`, y `transformers` con el repo safetensors.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos de la misma categoria en la informacion disponible.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepKedi-376M-A149M-Instruct-GGUF | 375,68M | 149,19M | no disponible | Apache 2.0 | GGUF + safetensors |
| Modelos similares de la misma escala | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el modelo esta entrenado solo en ingles, con lo que el sesgo linguistico hacia el ingles es estructural.
- Riesgo de alucinacion: alto, coherente con un tamano de 375M y puntuaciones cercanas a 30% en MMLU-Cloze y 17,1% en HumanEval.
- Limitaciones de contexto: la longitud de contexto maxima no esta documentada; el modelo esta destinado a prompts cortos y conversaciones muy acotadas.
- Limitacion idiomatica: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con las obligaciones habituales de atribucion.
- Caveat de produccion: el modelo declara explicitamente no estar afiliado a DeepSeek; la arquitectura y los tensores son una reimplementacion desde cero. Las cuantizaciones Q4_0 y Q5_0 no tienen evaluacion publicada de degradacion respecto a F16/F32. El repo base registra 0 descargas y 0 likes, por lo que su madurez en produccion no esta contrastada.
