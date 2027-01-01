# ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF

## Resumen

`ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated`, una variante "abliterated" (sin rechazos) del Gemma 3 de 1.000 millones de parámetros de Google. Lo publica el usuario ggufvault el 23 de diciembre de 2026 y ofrece ficheros `IQ4_NL`, `IQ4_XS` e `IQ3_M` generados con llama.cpp e iMatrix para su uso en Ollama, LM Studio, Jan y Open WebUI.

El interés práctico está en tener un modelo conversacional de 1B, con ventana de 32.768 tokens y sin las restricciones de contenido habituales de la familia Gemma, empaquetado en pesos GGUF de menos de 1 GB que caben en cualquier GPU consumer o incluso en CPU. Es relevante porque permite experimentar con fine-tuning, red teaming o generación libre en entornos locales sin depender de APIs externas ni de filtros de seguridad.

La arquitectura subyacente es `Gemma3ForCausalLM` (texto puro, sin visión) y el repositorio se limita a la conversión a GGUF: no aporta datos nuevos de entrenamiento ni benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Gemma3ForCausalLM`, `gemma3_text`) |
| Parametros totales | 999.885.952 (≈1.000 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1-GGUF, con protección `Q8_0` en embeddings y output); las K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en otro repo |
| Idiomas soportados | No disponible en la información proporcionada (heredados de Gemma 3) |
| Licencia | `other` (licencia "other" del Hub; condiciones concretas no detalladas en el repo) |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat Gemma embebida en `tokenizer.chat_template` |
| Tamaño del repositorio | 2,1 GB |
| Tamaño del fichero recomendado | 0,72 GB (IQ4_XS) |
| Defaults de muestreo | top_p=0,95, top_k=64 |
| Token EOS | `<end_of_turn>` |

## Arquitectura y entrenamiento

El modelo base es una ablación ("abliterated") de `google/gemma-3-1b-it`, realizada por DavidAU. La arquitectura es la del Gemma 3 de 1B: un transformer decoder-only con atención y feed-forward estándar, sin mezcla de expertos, que procesa texto y usa la plantilla de chat Gemma con `<start_of_turn>`/`<end_of_turn>`. La ventana declarada en el repo es de 32.768 tokens. La técnica de "abliteration" consiste en aplicar ediciones en los pesos (típicamente proyecciones que eliminan la dirección asociada a los rechazos) sobre el modelo instructivo, lo que da lugar a una variante "heretic extreme uncensored" que reduce drásticamente las negativas.

El repositorio actual no entrena nada: es una cuantización de ggufvault con el método i1-GGUF, que usa una matriz importante (iMatrix) calibrada sobre un corpus híbrido `bartowski_v6` compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo de esa mezcla es preservar calidad en chat multi-turno, llamadas a herramientas, razonamiento matemático de cadena de pensamiento y código. Las capas de embedding y de salida se mantienen en `Q8_0` para limitar la degradación. No se documentan datos sobre el proceso de ablación ni sobre RLHF/DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno en inglés (idiomas oficiales no declarados en el repo).
- Razonamiento matemático básico y de cadena de pensamiento, según el corpus de calibración (GSM8K).
- Generación de código Python y snippets genéricos, según el corpus de calibración (Alpaca Python).
- Soporte de plantilla de chat Gemma con `--jinja`, compatible con Ollama, llama.cpp, LM Studio y Open WebUI.
- Comportamiento "uncensored"/"decensored": responde a solicitudes que el Gemma instructivo original rechazaría.
- No se documenta visión: `gemma3_text` es la variante de solo texto, aunque la plantilla Jinja contenga el token `<start_of_image>` por compatibilidad.
- No se documenta tool calling explícito ni modo de razonamiento ("thinking") en el repo.

## Casos de uso

- Experimentación con modelos sin filtros en local: usar el IQ4_XS de 0,72 GB en LM Studio o Ollama para estudiar el comportamiento de un modelo "abliterated" sin depender de APIs.
- Red teaming y evaluación de seguridad: generar respuestas sin censura para comprobar cómo se comporta una ablación de 1B y compararla con el Gemma original.
- Generación de texto creativo sin restricciones en entornos personales: con 32K de contexto se pueden encadenar capítulos o guiones largos en un portátil con 8 GB de RAM.
- Prototipado de chatbots conversacionales locales: la plantilla Gemma y el token `<end_of_turn>` permiten integrarlo en Open WebUI o Jan con historial largo.
- Fine-tuning y destilación de datos: servir como generador inicial de datos en dominios donde el modelo censurado se niega, siempre que se revise el contenido resultante.
- Pruebas de cuantización: el repo permite comparar IQ3_M, IQ4_NL e IQ4_XS sobre el mismo modelo para medir pérdida de calidad en un caso real de 1B.
- Educación sobre cuantización GGUF: el repo documenta la calibración iMatrix y la protección de tensores, y sirve como ejemplo práctico de pipeline llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repo solo documenta la composición del corpus de calibración (bartowski_v6, OpenHermes-2.5, GSM8K, Alpaca Python) y no incluye métricas de MMLU, HumanEval, GSM8K ni de perplejidad para las distintas cuantizaciones.

## Requisitos de hardware

- VRAM mínima estimada: ~1 GB para IQ3_M, ~0,8 GB para IQ4_XS, ~0,8-0,9 GB para IQ4_NL, más overhead de contexto (con 32K tokens conviene reservar 1-2 GB extra).
- GPU recomendadas: cabe en cualquier GPU consumer con ≥4 GB (GTX 1650, RTX 3060, RTX 4060, RTX 4090); en A100/H100 es un uso marginal y se puede ejecutar en CPU.
- CPU: totalmente viable con `llama.cpp` en CPU (modelo de 1B), aunque la latencia aumenta.
- Despliegue: `llama.cpp` (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, Open WebUI; la plantilla Gemma embebida es compatible con `--jinja`.
- Latencia y throughput: no disponibles en la información proporcionada; en una GPU consumer moderna se espera del orden de cientos de tokens/s, pero no hay mediciones publicadas en el repo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-3-1b-it-heretic... i1-GGUF (este) | 1.000 M | 32.768 | other | GGUF en HF (3.646 descargas) | Cuantización ablacionada; IQ4_XS 0,72 GB |
| google/gemma-3-1b-it | 1.000 M | 32.768 | Gemma (other) | HF, uso comercial con condiciones | Modelo original con filtros de seguridad |
| DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated | 1.000 M | 32.768 | other | HF | Fuente del repo (pesos sin cuantizar) |
| ggufvault/gemma-3-1b-it-heretic... -GGUF | 1.000 M | 32.768 | other | HF | Variante con K-quants estándar (Q4_K_M, etc.) |

No se dispone de benchmarks comparativos publicados que permitan afirmar diferencias de calidad entre estas variantes más allá del tamaño de fichero.

## Limitaciones y advertencias

- Al ser una ablación, elimina barreras de seguridad: puede generar contenido ilegal, dañino o sesgado sin advertencia; no debería desplegarse en producción orientada al público sin filtros externos.
- El proceso de ablación degrada típicamente capacidades del modelo base (razonamiento, coherencia, utilidad general) y no hay evaluaciones que cuantifiquen cuánto.
- Riesgo de alucinación alto por tamaño (1B) y por la propia cuantización IQ3_M/IQ4_XS.
- La licencia `other` no aclara si el uso comercial está permitido; hereda las condiciones de Gemma (licencia de Google), que exigen revisar los términos de uso.
- No se declaran idiomas soportados en el repo; probablemente se limita a inglés u otros idiomas principales de Gemma 3, pero no está verificado.
- La cuantización IQ3_M es agresiva para un 1B; para uso real se recomienda IQ4_XS o IQ4_NL.
- La ventana de 32K tokens no se ha verificado en las cuantizaciones; el contexto efectivo puede degradarse en los extremos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF
- Fichero IQ4_XS recomendado (0,72 GB): https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF/resolve/main/gemma-3-1b-it-heretic-extreme-uncensored-abliterated.i1-IQ4_XS.gguf
- Variante con K-quants estándar: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF
- Modelo base (pesos sin cuantizar): https://huggingface.co/DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated
- Gemma 3 1B instructivo original: https://huggingface.co/google/gemma-3-1b-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil de ggufvault: https://huggingface.co/ggufvault
