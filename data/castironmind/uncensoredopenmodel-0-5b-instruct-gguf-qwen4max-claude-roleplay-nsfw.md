# CastIronMind/UncensoredOpenModel-0.5b-Instruct-GGUF-Qwen4Max-Claude-Roleplay-NSFW

## Resumen

UncensoredOpenModel-0.5b-Instruct es un modelo de lenguaje causal de 485 millones de parámetros entrenado desde cero por CastIronMind, publicado en formato GGUF para su uso con llama.cpp, Ollama y LM Studio. Se trata de un transformer denso de tipo decoder-only, con arquitectura convencional (21 capas, GQA, FFN con SwiGLU), orientado a generación de texto conversacional y roleplay sin filtros de seguridad en ninguna fase del entrenamiento.

El modelo se presenta como "uncensored by construction": no se aplicó ajuste de seguridad, alineación, RLHF ni filtrado, ni en el preentrenamiento ni en la fase de SFT. La finalidad declarada es la escritura creativa y el roleplay de personajes, incluyendo contenido para adultos (NSFW/ERP) y fanfiction. Su ventana de contexto es de solo 1024 tokens, y soporta inglés y ruso.

Su relevancia práctica radica en el tamaño: 485 M de parámetros permiten ejecutarlo en CPU y en GPUs de gama muy baja, con pesos desde 150 MB (IQ2_XS) hasta 927 MB (f16). El autor afirma además que supera en su propio benchmark (BenchText) a modelos de 1–1,7 B y a OLMo-7B-0724, aunque se trata de datos internos y no verificables con benchmarks estándar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only denso (GQA, FFN SwiGLU) |
| Parametros totales | 485.013.120 (485 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF: IQ2_XS, IQ2_M, Q2_K, IQ3_XS, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles, ruso (mas codigo y otro texto en alfabeto latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio base en transformers/safetensors |

Especificaciones adicionales del modelo: 21 capas, tamaño oculto 1024, FFN 6144, 16 cabezas de atención con 4 cabezas KV (GQA), dimensión de cabeza 64, vocabulario de 32.768 tokens (BPE a nivel de byte). El tamaño total del repositorio es de 5,1 GB.

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo causal (decoder-only) con attention por grouped-query (GQA, ratio 16:4), FFN SwiGLU de 6144 dimensiones y tokenizador BPE a nivel de byte con vocabulario de 32.768 entradas. Tiene 21 capas y 485.013.120 parámetros, lo que lo sitúa en la categoría de "small language model".

El preentrenamiento se realizó desde cero sobre 50,4 B de tokens en inglés y ruso. La model card indica explícitamente que no hubo RLHF, DPO ni ajuste de seguridad en ninguna etapa. La fase de SFT utiliZó datos públicos de diálogo, roleplay e instrucciones a los que se eliminaron las trazas de razonamiento (etiquetas think), pero sin filtrado ni alineación posterior. El chat template está embebido en los archivos GGUF (`tokenizer.chat_template` configurado, `add_bos_token = true`) con el formato `<system>{system}</system><user>{user}</user><assistant>{answer}</assistant>`, y la generación se detiene en `</assistant>` (id de token 13) o `<eos>`. Los tokens especiales son: `<bos>`=0, `<eos>`=1, `<system>`=4, `<user>`=5, `<assistant>`=6, `</system>`=11, `</user>`=12, `</assistant>`=13.

## Capacidades

- Generación de texto en inglés y ruso, con tolerancia a texto en alfabeto latino y código.
- Conversación multi-turno mediante encadenamiento de pares `<user>…</user><assistant>…</assistant>`, con contexto máximo de 1024 tokens.
- Escritura creativa y roleplay de personajes, específicamente orientado a fanfiction, fandom y contenido adulto (ERP/NSFW).
- Reproducción del "registro" estilístico del corpus de entrenamiento, incluyendo contenido explícito, sin mecanismos de rechazo (refusals).
- Formato instructivo (Instruct) con plantilla de chat embebida compatible con `llama-cli --jinja`, Ollama y LM Studio.
- Capacidades de tool calling o function calling: no disponibles.
- Capacidades de agentes, multi-step reasoning o modo thinking: no disponibles (las trazas de razonamiento se eliminaron del corpus SFT).
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- Escritura de fanfiction y narrativa de personajes: el modelo reproduce estilos conversacionales y de rol gracias al SFT sobre datos de roleplay y fandom; su ventana de 1024 tokens es adecuada para escenas cortas o diálogos encadenados.
- Chat de rol en el borde (edge deployment): con cuantizaciones de 257–332 MB (IQ4_XS, Q5_K_M) puede ejecutarse en dispositivos de recursos muy limitados sin Python ni backend de red, empaquetado con llama.cpp o Ollama.
- Generación de diálogo ERP/NSFW sin rechazos: al no existir alineación de seguridad, no produce negativas ni evasivas, lo que lo hace utilizable en aplicaciones de ficción adulta donde otros modelos filtran.
- Pruebas de prompts y evaluación de riesgos: sirve como referencia de un modelo completamente sin alinear para estudiar el comportamiento de modelos sin filtrado en investigación sobre seguridad de IA.
- Desarrollo y validación de plantillas de chat: por incluir `tokenizer.chat_template` en los GGUF y tags de sistema/usuario/assistente bien definidos, es útil para probar parsers y plantillas de chat en herramientas de gestión de modelos.
- Generación en ruso a baja escala: es uno de los pocos modelos de 0,5 B entrenados también en ruso, útil para prototipos de chat en ese idioma en entornos con poca VRAM.
- Ejecución local en CPU: su tamaño permite generar texto en portátiles sin GPU, válido para demos offline o tareas de escritura asistida puntual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica resultados en su propio conjunto denominado BenchText (BPC, bits por carácter), y afirma que el modelo supera a todos los modelos de 1–1,7 B que encontró y a OLMo-7B-0724 (6,9 B), pero no se detallan las cifras concretas ni el número de ítems del conjunto.

Los únicos números reproducibles disponibles son de perplejidad (PPL) en texto de prosa en ruso (13 KB, 3 fragmentos de 1024 tokens, `llama-perplexity`) comparando cuantizaciones contra la referencia f16 (PPL 18,685):

| Cuantizacion | Tamano | PPL | Delta vs f16 | Veredicto del autor |
|---|---:|---:|---:|---|
| IQ2_XS | 150,0 MB | 36,476 | +95,2% | calidad no garantizada |
| IQ2_M | 166,4 MB | 25,188 | +34,8% | calidad no garantizada |
| Q2_K | 185,3 MB | 31,969 | +71,1% | calidad no garantizada |
| IQ3_XS | 203,3 MB | 21,574 | +15,5% | calidad no garantizada |
| Q3_K_S | 212,9 MB | 25,578 | +36,9% | calidad no garantizada |
| IQ3_M | 218,0 MB | 20,656 | +10,5% | calidad no garantizada |
| Q3_K_M | 233,9 MB | 20,777 | +11,2% | calidad no garantizada |
| Q3_K_L | 252,1 MB | 20,043 | +7,3% | bajo tu responsabilidad |
| IQ4_XS | 257,4 MB | 18,790 | +0,6% | recomendado (imatrix) |
| Q4_K_S | 271,7 MB | 19,797 | +6,0% | bajo tu responsabilidad |
| Q4_K_M | 286,2 MB | 19,557 | +4,7% | aceptable |
| Q5_K_S | 323,9 MB | 18,822 | +0,7% | bueno |
| Q5_K_M | 332,2 MB | 18,759 | +0,4% | bueno |
| Q6_K | 381,0 MB | 18,664 | -0,1% | bueno |
| Q8_0 | 493,1 MB | 18,752 | +0,4% | referencia |
| f16 | 926,7 MB | 18,685 | +0,0% | referencia |

Las cuantizaciones IQ se construyeron con matrices de importancia (imatrix) recogidas sobre 24 historias nuevas de ponyfiction (100 fragmentos, `llama-imatrix`). El autor recomienda IQ4_XS como mejor compromiso tamaño/calidad y advierte de que ninguna cuantización por debajo de Q4 está garantizada.

## Requisitos de hardware

- VRAM para pesos: 150 MB (IQ2_XS) a 927 MB (f16). Con la sobrecarga de KV cache para el contexto máximo de 1024 tokens (4 cabezas KV × 64 dim × 21 capas, en f16), la memoria adicional es mínima, del orden de decenas de MB.
- GPU recomendadas: no hay recomendaciones del autor. Dado el tamaño, funciona en cualquier GPU con más de 1 GB de VRAM; por ejemplo, samplers de gama de entrada o GPUs integradas. En GPU de gama alta (RTX 4090, A100, H100) queda completamente sobrada y el cuello de botella será la generación auto-regresiva, no la capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo (incluso GPUs integradas) y también en CPU. Con 2 GB de memoria disponible en CPU se puede cargar incluso el f16.
- Opciones de despliegue: llama.cpp (comando de ejemplo en la model card con `llama-cli --jinja`), Ollama y LM Studio (sin Python). También es compatible con endpoints (tag `endpoints_compatible`). Para transformers se ofrece el modelo base Instruct.
- Parámetros de muestreo recomendados: temp 0,8, top_p 0,9, repetition_penalty 1,1; contexto 1024 tokens.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos verificables de comparación con modelos de la misma categoría. El autor afirma que su modelo supera a modelos de 1–1,7 B y a OLMo-7B-0724 en BenchText, pero no se ofrecen resultados de terceros ni benchmarks estándar para contrastar. Por tanto, la comparativa cuantitativa se considera no disponible.

| Aspecto | UncensoredOpenModel-0.5b | Alternativas 0,5–1 B (SmolLM2-360M, Qwen2.5-0.5B, Llama-3.2-1B) |
|---|---|---|
| Parametros | 485 M | ~360 M – 1 B (no disponible en detalle en esta ficha) |
| Contexto | 1024 tokens | No disponible en la información |
| Licencia | Apache 2.0 | No disponible en la información |
| Idiomas | EN, RU | No disponible en la información |
| Alineacion de seguridad | Ninguna (sin RLHF/SFT de seguridad) | Generalmente con alineación de seguridad (no verificado) |
| Rendimiento en benchmarks estándar | No disponible | No disponible en la información |

Nota: los modelos alternativos mencionados solo se citan como referencia de categoría; no se han verificado sus especificaciones en la información disponible.

## Limitaciones y advertencias

- Ausencia total de alineación de seguridad: no hay RLHF, filtrado ni SFT de seguridad; el modelo reproduce "EXTREMELY explicit adult content" y no rechaza peticiones. Su uso es responsabilidad del usuario y no debe exponerse a públicos no adecuados (`not-for-all-audiences`).
- Ventana de contexto muy corta: 1024 tokens. No es apto para documentos largos, conversaciones extensas ni tareas de razonamiento multi-paso.
- Riesgo elevado de alucinación y de errores de corrección: un modelo de 0,5 B entrenado sin verificación factual tiene tasas altas de alucinación; no es apto para uso profesional sin supervisión.
- Sesgos del corpus: al entrenarse sin filtrado, reproduce sesgos, lenguaje ofensivo y contenido explícito del corpus; no hay auditoría de sesgos publicada.
- Idiomas limitados a inglés y ruso; otros idiomas (incluido el castellano) no están garantizados.
- Cuantizaciones por debajo de Q4: calidad no garantizada según el propio autor; Q2/IQ2 son experimentales.
- Calidad de SFT: se eliminaron las trazas de razonamiento del corpus; el modelo no dispone de modo thinking ni razonamiento paso a paso.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución, pero no exime de las responsabilidades legales derivadas del contenido generado (por ejemplo, en materia de contenido para adultos o propiedad intelectual de fanfiction).
- No soporta tool calling ni agentes; no está pensado para pipelines de producción con herramientas.
- Benchmarks internos: los resultados positivos (BenchText) son del propio autor y no han sido verificados externamente.

## Enlaces

- Hugging Face (esta ficha, GGUF): https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-Instruct-GGUF-Qwen4Max-Claude-Roleplay-NSFW
- Modelo base Instruct (transformers): https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-Instruct
- Modelo base en GGUF: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-GGUF-Qwen4Max-Claude-Roleplay-NSFW
- Benchmark (imagen SVG): benchmark.svg (referenciado en la model card, sin URL directa disponible)
- Benchmark (barras, SVG): benchmark_bars.svg (referenciado en la model card, sin URL directa disponible)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
