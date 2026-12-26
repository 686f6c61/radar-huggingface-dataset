# ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo `gemma-3-1b-it-heretic-extreme-uncensored-abliterated`, una variante "abliterada" y sin censura del Gemma 3 1B Instruct de Google, publicada originalmente por el usuario DavidAU y cuantizada aquí por ggufvault. El modelo base pertenece a la familia Gemma 3 de Google, con arquitectura `Gemma3ForCausalLM` (variante `gemma3_text`), 1000 millones de parámetros y una ventana de contexto de 32 768 tokens.

La particularidad de esta variante es que ha sido sometida a un proceso de "abliteration" y ajuste fino orientado a eliminar los mecanismos de rechazo del modelo original, de modo que responde a peticiones que el Gemma 3 estándar rechazaría. El repositorio ofrece cuantizaciones no lineales del tipo `IQ*` (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp y con protección de tensores de salida/embedding en Q8_0, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia radica en que permite ejecutar un modelo conversacional de 1B parámetros con contexto de 32K en hardware muy modesto (menos de 1 GB de RAM/VRAM para la cuantización IQ4_XS), lo que lo hace útil para experimentación local con modelos sin filtros de contenido, aunque con caveats importantes de licencia y de calidad derivados del proceso de abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3ForCausalLM (gemma3_text), transformer decoder-only |
| Parametros totales | 999 885 952 (~1000M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 1B Instruct de Google, un transformer decoder-only de la familia `gemma3_text` con 1000M de parámetros y ventana de contexto de 32 768 tokens. Sobre esa base, DavidAU aplicó un proceso de abliteration (eliminación de direcciones de rechazo en los pesos) combinado con ajuste fino ("heretic extreme uncensored"), lo que altera el comportamiento de alineación del modelo original.

Las cuantizaciones de este repositorio se generaron con llama.cpp usando el método iMatrix (i1-GGUF) con perfil de protección de tensores `sota_protect` y corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid). El dataset de calibración combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático y código. Los tensores de salida y embedding se mantienen en Q8_0 para preservar precisión. La plantilla de chat es la plantilla Gemma estándar (con etiquetas `start_of_turn`/`end_of_turn` y token EOS `<end_of_turn>`), compatible con `--jinja` en llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Gemma.
- Contexto largo de 32 768 tokens, adecuado para conversaciones extensas y documentos medianos.
- Capacidad de razonamiento matemático y generación de código, reforzada por el corpus de calibración (GSM8K y Python code instructions).
- Soporte de tool calling / function calling implícito en la plantilla de chat (la plantilla incluye manejo de contenido estructurado y la calibración incluye ejemplos de tool calling).
- Comportamiento "uncensored": al estar abliterado, no aplica los filtros de rechazo del Gemma 3 original.
- Capacidades multimodales: la plantilla de chat incluye manejo de `image` y `<start_of_image>`, pero el modelo es de la variante `gemma3_text` (solo texto); no se confirma soporte de visión en esta variante.
- Modo thinking: no disponible en esta variante.

## Casos de uso

- Experimentación local con modelos sin filtros de contenido: el modelo puede ejecutarse en portátiles o equipos de gama media con menos de 1 GB de RAM/VRAM usando IQ4_XS, lo que permite probar comportamiento de modelos abliterados sin infraestructura dedicada.
- Chat conversacional multi-turno en local: con 32K de contexto y plantilla Gemma, puede gestionar conversaciones largas en Ollama o LM Studio para uso personal o prototipado.
- Generación de código en entornos de desarrollo locales: la calibración incluye instrucciones de código Python, por lo que puede usarse como asistente de código ligero integrado en editores o pipelines locales con llama.cpp.
- Razonamiento matemático de problemas escolares: el corpus de calibración incluye GSM8K, lo que lo hace adecuado para resolver problemas aritméticos de nivel básico en aplicaciones educativas o de prueba.
- Evaluación de seguridad y red-teaming: al ser una variante abliterada, es útil para estudiar cómo cambia el comportamiento de un modelo al eliminar mecanismos de rechazo, comparándolo con el Gemma 3 1B original.
- Integración en Open WebUI o Jan como modelo de chat local: el repositorio está preparado para estas interfaces, lo que facilita desplegar un asistente conversacional privado sin dependencia de la nube.
- Prototipado de agentes con tool calling: la plantilla de chat y la calibración con ejemplos de function calling permiten probar flujos de agentes simples en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada: IQ4_XS ~0,72 GB; IQ4_NL e IQ3_M ligeramente menores o similares (el repo completo ocupa 2,1 GB con todos los ficheros).
- GPU recomendadas: cualquier GPU consumer con ≥1 GB de VRAM es suficiente (RTX 3060, RTX 4060, GTX 1660, incluso iGPU); para mayor velocidad, RTX 4090 o A100/H100 son innecesarias pero aceleran la inferencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna y en CPU con RAM ≥1 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo incluye plantilla Jinja compatible con `--jinja`.
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño (1B parámetros y cuantización IQ4), se espera alta velocidad en CPU y GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gemma-3-1b-it-heretic-extreme-uncensored-abliterated (este repo, GGUF) | 1000M | 32 768 | other | GGUF en HF | Variante abliterada sin censura |
| google/gemma-3-1b-it | 1000M | 32 768 | Gemma Terms of Use | HF (safetensors, GGUF oficial) | Modelo original con alineación estándar |
| DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated | 1000M | 32 768 | other | HF (safetensors) | Modelo base sin cuantizar de este repo |
| ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF | 1000M | 32 768 | other | HF (GGUF K-quants) | Mismo modelo con cuantizaciones Q8_0/Q6_K/Q5_K_M/Q4_K_M |

## Limitaciones y advertencias

- Modelo abliterado y "uncensored": no aplica los filtros de seguridad del Gemma 3 original, por lo que puede generar contenido sensible, ofensivo o inapropiado; no debe usarse en producción orientada a usuarios sin capas de moderación externas.
- Riesgo de alucinación: al ser un modelo de 1B parámetros, la precisión factual es limitada y el proceso de abliteration puede degradar aún más la coherencia.
- Limitaciones de idioma: los idiomas soportados no están documentados en la información disponible; el modelo base Gemma 3 es multilingüe, pero no se confirma el rendimiento de esta variante abliterada en castellano u otros idiomas.
- Licencia "other": no se especifican los términos exactos en la información proporcionada; el modelo base Gemma 3 tiene términos de uso propios de Google, y el proceso de abliteration puede entrar en conflicto con ellos. Verificar antes de cualquier uso comercial.
- Calidad de cuantización: las cuantizaciones IQ3_M e IQ4_XS son agresivas; para tareas sensibles a precisión se recomienda IQ4_NL o las K-quants del repo separado.
- Contexto: aunque la ventana es de 32 768 tokens, en modelos de 1B la calidad degrada con contextos muy largos; no hay benchmarks que confirmen el rendimiento efectivo a 32K.
- Visión: el modelo es `gemma3_text` (solo texto); la plantilla menciona imágenes pero no hay confirmación de soporte multimodal en esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-3-1b-it
- Repositorio de K-quants del mismo modelo: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
