# ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF

## Resumen

`ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF` es una cuantización en formato GGUF del modelo `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated`, a su vez derivado de `meta-llama/Meta-Llama-3.1-8B-Instruct` mediante una técnica de "abliteration" que elimina los mecanismos de rechazo del modelo original. Lo publica el usuario `ggufvault` con cuantizaciones no lineales del tipo `IQ4_NL` e `IQ4_XS` generadas con llama.cpp y calibradas con una matriz de importancia (imatrix).

El modelo cuenta con 8.030.261.312 parámetros (8,03 B) y una ventana de contexto de 131.072 tokens, y está pensado para despliegue local en entornos como Ollama, llama.cpp, LM Studio, Jan u Open WebUI. Su relevancia actual reside en que ofrece una alternativa sin filtros de contenido con un tamaño manejable en GPU de consumo (a partir de unos 6 GB de VRAM con las cuantizaciones de 4 bits incluidas en el repo).

El repositorio ocupa 10,0 GB e incluye únicamente dos ficheros GGUF (`IQ4_NL` de 5,10 GB e `IQ4_XS` de 4,89 GB); las cuantizaciones estáticas K-quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se distribuyen en un repositorio separado del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only denso) |
| Parametros totales | 8.030.261.312 (8,03 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw) e IQ4_XS (~4,25 bpw), calibradas con imatrix |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (generado con llama.cpp) |
| Modelo base | mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated |
| Linaje original | meta-llama/Meta-Llama-3.1-8B-Instruct |
| Plantilla de chat | Llama 3 (Jinja2 embebida, compatible con `--jinja`) |
| Tokens de parada | `<|eot_id|>`, `<|eom_id|>` |
| Defaults de muestreo | temperature=0.6, top_p=0.9 |
| Repo | 10,0 GB totales; 1.523 descargas; 0 likes |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y ventana de contexto extendida hasta 131.072 tokens. Sobre ese modelo original, `mlabonne` aplicó abliteration, una intervención en los pesos que suprime las direcciones de activación asociadas al rechazo, de modo que el modelo deja de declinar peticiones que el original rechazaría. El resultado conserva la arquitectura y el tamaño del modelo original (8,03 B parámetros) pero modifica su comportamiento.

La cuantización la realiza `ggufvault` con llama.cpp usando cuantizaciones no lineales `IQ*` y protección de tensores de salida y de embeddings en `Q8_0`. La calibración (imatrix) emplea el corpus `bartowski_v6`, definido como un híbrido de chat + tool + código + CoT que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración declarados son `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibración. No hay información en el repositorio sobre datos de entrenamiento propios, ajuste por RLHF/DPO adicional ni innovaciones técnicas más allá de la abliteration heredada del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en el formato de chat de Llama 3.
- Razonamiento y matemáticas, parcialmente reforzados por la composición del corpus de calibración (GSM8K) y por el formato CoT del modelo base.
- Generación y edición de código, con calibración específica sobre instrucciones de Python.
- Soporte de tool calling / function calling heredado del modelo Instruct original (los tokens `<|eom_id|>` y `<|eot_id|>` están presentes).
- Capacidad de agentes y razonamiento multi-paso, limitada por el tamaño de 8 B y por los benchmarks disponibles.
- Ventana de contexto larga de 131.072 tokens para documentos extensos y conversaciones prolongadas.
- Comportamiento "uncensored": al estar ablitterado, reduce los rechazos ante peticiones sensible; esto es una característica buscada, no una garantía de calidad.

## Casos de uso

- Asistente local sin filtros para investigación creativa: escritura de ficción, guiones o diálogos con temáticas adultas o controvertidas que otros modelos rechazarían, ejecutado en un portátil con GPU de 8 GB.
- Generación de código offline en un IDE local: integrado en Ollama o LM Studio, el modelo autocompleta y explica código con una latencia baja gracias a las cuantizaciones IQ4 (4,9–5,1 GB), sin enviar datos a la nube.
- Procesamiento de documentos largos en local: la ventana de 131.072 tokens permite resumir o extraer información de contratos, informes o transcripciones sin trocear el texto.
- Escenarios de red teaming y evaluación de seguridad: sirve como modelo "uncensored" de referencia frente al que comparar modelos con filtros, dentro de un entorno controlado y aislado.
- Chatbots conversacionales de nicho: personajes o asistentes con personalidades o temáticas que los modelos alineados rechazan; se ejecuta en CPU o GPU doméstica mediante llama.cpp u Open WebUI.
- Automatización de pipelines de datos sintéticos: generación masiva de diálogos y ejemplos para entrenamiento, sin restricciones de contenido, con throughput razonable en una GPU de consumo.

## Benchmarks y rendimiento

Los benchmarks disponibles en la model card son los reportados por el modelo base ablitterado (`mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated`), no mediciones de las cuantizaciones GGUF concretas.

| Benchmark | Resultado |
|---|---:|
| IFEval (0-shot, strict accuracy) | 73,29 |
| BBH (3-shot, normalized accuracy) | 27,13 |
| MATH Lvl 5 (4-shot, exact match) | 6,42 |
| GPQA (0-shot, acc_norm) | 0,89 |
| MuSR (0-shot, acc_norm) | 3,21 |
| MMLU-PRO (5-shot, accuracy) | 27,81 |

Estos resultados corresponden a un modelo de 8 B ablitterado, con caídas notables respecto al Llama 3.1 8B Instruct original en tareas de razonamiento (BBH, MMLU-PRO, GPQA). No se han publicado en este repositorio comparativas específicas entre `IQ4_NL` e `IQ4_XS` ni frente a las K-quants estáticas del repositorio hermano.

## Requisitos de hardware

- VRAM estimada: ~6,2 GB con `IQ4_NL` (5,10 GB de fichero) y ~6,0 GB con `IQ4_XS` (4,89 GB de fichero), según la model card.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y portátiles con 8 GB o más de VRAM; también en Mac con Apple Silicon (memoria unificada ≥ 8 GB) y en CPU con 8–10 GB de RAM.
- GPU de datacenter: A100, H100, L40S y similares, sobredimensionadas para este tamaño pero útiles para servicio concurrente con vLLM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM si se convierte el modelo al formato adecuado.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para contexto completo de 131.072 tokens se requiere memoria adicional considerable (varias veces el tamaño del fichero en KV cache); la model card no cuantifica esta memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF (este) | 8,03 B | 131.072 | IQ4_NL, IQ4_XS | llama3.1 | Cuantizaciones iMatrix, solo 4 bits |
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF | 8,03 B | 131.072 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | llama3.1 | Repo hermano con K-quants estáticas |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8,03 B | 131.072 | safetensors (FP16/BF16) | llama3.1 | Modelo de origen, sin cuantizar |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03 B | 131.072 | safetensors | llama3.1 | Modelo oficial alineado, sin abliteration |

No se dispone de datos de benchmark comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ablitterado: no aplica los mecanismos de rechazo del modelo original, por lo que puede producir contenido sensible, ofensivo o inseguro; debe desplegarse con control de acceso y, en uso público, con filtros y moderación externos.
- Los benchmarks del modelo base ablitterado muestran caídas apreciables en razonamiento (BBH 27,13; MMLU-PRO 27,81; GPQA 0,89) y matemáticas (MATH Lvl 5 6,42), por lo que no es adecuado para tareas que requieran razonamiento complejo.
- Riesgo de alucinación propio de un modelo de 8 B; no verifica hechos de forma fiable.
- La cuantización de 4 bits introduce pérdida adicional de precisión frente a los pesos originales; la model card no aporta métricas de esa pérdida.
- La licencia `llama3.1` es una licencia de la familia Llama Community con cláusulas y condiciones específicas; no es una licencia de código abierto estándar y su uso comercial está sujeto a los términos de Llama 3.1.
- El uso del modelo ablitterado puede entrar en conflicto con la política de uso aceptable de Llama 3.1, que prohíbe obtener o generar contenido prohibido; conviene revisar los términos antes de un despliegue comercial.
- No se especifican oficialmente los idiomas soportados; el modelo base de Llama 3.1 es principalmente inglés y el soporte multilingüe puede degradarse tras la abliteration y la cuantización.
- La memoria necesaria para aprovechar el contexto completo de 131.072 tokens es muy superior a la del propio fichero y puede superar la VRAM de GPUs de consumo.
- Las cuantizaciones IQ4 requieren versiones recientes de llama.cpp; toolchains antiguas pueden no cargar los tensores `IQ*`.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- Modelo base ablitterado: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Modelo original de Meta: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Repositorio hermano con K-quants estáticas: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF
- Fichero IQ4_XS: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-abliterated.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-abliterated.i1-IQ4_NL.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
