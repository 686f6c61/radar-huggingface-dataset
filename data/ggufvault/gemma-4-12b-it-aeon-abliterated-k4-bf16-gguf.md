# ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-GGUF

## Resumen

Gemma-4-12B-it-AEON-Abliterated-K4-BF16-GGUF es una conversión a formato GGUF del modelo AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16, una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas mediante edición de pesos) del Gemma-4-12B-it de Google. La cuantización la publica el usuario ggufvault y está pensada para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, incluyendo soporte explícito para arquitecturas ARM64/aarch64.

El modelo base tiene 11.907.350.576 parámetros (aproximadamente 11,96B) y emplea la arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`). Esta ficha se centra en la edición estática de K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generada con llama.cpp, cuyo repositorio ocupa 10,1 GB. El autor indica que también existe una edición de iQuants con iMatrix (IQ4_NL, IQ4_XS, IQ3_M) publicada aparte.

La relevancia práctica de esta publicación es que permite ejecutar un modelo de 12B con calidad cercana al BF16 en hardware doméstico o servidores ARM, manteniendo el chat template de Gemma 4 listo para `--jinja` y soporte de function calling. La licencia declarada es Apache 2.0, aunque conviene advertir que el modelo deriva de Gemma y que la edición "abliterated" elimina salvaguardas de rechazo, con las implicaciones éticas y de cumplimiento que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`) |
| Parametros totales | 11.907.350.576 (~11,96B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF estático K-Quant); iQuants IQ4_NL, IQ4_XS, IQ3_M en el repo `-i1-GGUF` |
| Idiomas soportados | Inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp); modelo base en BF16/safetensors |

Otros datos de la model card: formato de turno "Gemma 4 Turn Format" (plantilla Jinja2 de 17.466 caracteres, compatible con `--jinja`), tokens de parada `<turn|>` y `<eos>`, y muestreo por defecto en `generation_config.json`: `temperature=1.0`, `top_p=0.95`, `top_k=64`. Tamaño del repo: 10,1 GB. Descargas registradas: 1651; likes: 2. Creado el 2026-12-28 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, sobre el que AEON-7 aplicó una edición de pesos de tipo "abliterated" con la variante K4 (K=4) en BF16. La model card menciona una "biprojection" y una huella de edición de 48 matrices, en contraste con la variante TrevorJS K=1 que edita las mismas 48 matrices pero con un criterio distinto (drift de perplejidad en wikitext del -10,47 % frente al -4,22 % de K4). No se detalla en la información disponible el número de tokens de entrenamiento original, la composición del dataset de Gemma-4-12B-it ni la metodología exacta de alineamiento (RLHF/DPO) del upstream.

La cuantización se realizó con llama.cpp mediante conversiones estáticas K-Quant y un corpus de calibración híbrido llamado `bartowski_v6` (GGUFVault v6 Hybrid: chat + herramientas + código + cadena de pensamiento). Ese corpus combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es un mix estratificado multidominio que cubra conversación multiturno, tool calling, razonamiento matemático y fragmentos de código. La etiqueta `aarch64`/`arm64` sugiere que la build está orientada, entre otros, a ejecución en ARM.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de turno propia de Gemma 4.
- Instrucciones y seguimiento de formato: IFEval al 90,0 % en 10 tareas verificables según las cifras copiadas del modelo base.
- Razonamiento matemático y datos sintéticos de CoT en el corpus de calibración (gsm8k).
- Generación de código: HumanEval sintáctico al 100 % y funcional al 26,7 % en el base pre-cuantización (15 tareas).
- Tool calling / function calling: la plantilla Jinja2 incluye macros `format_parameters` para generar esquemas de herramientas; los tags incluyen `agentic`.
- Uso como agente y razonamiento multi-paso: etiqueta `agentic` declarada por el autor.
- Modo "abliterated": eliminación de direcciones de rechazo que altera el comportamiento ante peticiones sensibles.
- Compatible con endpoints y con `transformers` (librería declarada) además de runtimes GGUF.

## Casos de uso

- Asistente conversacional local en inglés: desplegado con Ollama o llama.cpp en un equipo doméstico o mini-servidor ARM; el modelo de 12B en Q6_K/Q5_K_M cabe en GPUs de 12–16 GB y ofrece respuestas coherentes con los parámetros de muestreo documentados.
- Automatización de agentes con herramientas: la plantilla Gemma 4 con macros para `properties`/`required` permite exponer funciones tipadas y que el modelo emita llamadas estructuradas en pipelines propios.
- Generación de código en ides y editores: integrado en LM Studio o Jan para autocompletado y explicación de fragmentos; el drift de perplejidad casi nulo en alpaca (+0,50 %) sugiere poca degradación por la cuantización.
- Laboratorios de alineamiento y red teaming: al tratarse de una variante abliterated, resulta útil para estudiar cómo cambia la negativa ante contenido sensible y medir diferencias frente al Gemma original en evaluaciones de seguridad.
- Despliegue en entornos ARM64 (Raspberry Pi 5 con RAM suficiente, servidores Ampere, Apple Silicon): las etiquetas `aarch64` y `arm64` indican builds previstas para estas plataformas vía llama.cpp/Ollama.
- Procesamiento por lotes en CPU con cuantización Q4_K_M: el repo de 10,1 GB permite ejecutar el modelo en memoria RAM convencional sin GPU, priorizando memoria sobre velocidad.
- Evaluación comparativa de cuantizaciones: el autor publica repos separados de K-Quants y de iQuants con iMatrix, lo que facilita reproducir estudios de calidad entre Q8_0, Q6_K y los IQ4.

## Benchmarks y rendimiento

Los datos disponibles proceden del modelo base pre-cuantización (AEON-7 K4 BF16) frente a `google/gemma-4-12B-it`. No se han publicado benchmarks específicos del GGUF cuantizado en la información disponible; las cifras siguientes sirven como referencia del modelo base.

| Metrica | google/gemma-4-12B-it | Modelo base K4 BF16 | Delta |
|---|---|---|---|
| Drift PPL wikitext | — | -4,22 % | mejor (más confiado) |
| Drift PPL alpaca | — | +0,50 % | imperceptible |
| MMLU (60 preguntas) | 60,0 % | 55,0 % | -5,0 pp (dentro de IC ±6 pp) |
| HumanEval sintáctico (15) | 100,0 % | 100,0 % | 0 pp |
| HumanEval funcional (15) | 20,0 % | 26,7 % | +6,7 pp |
| IFEval (10 verificables) | 90,0 % | 90,0 % | 0 pp |

Comparativa interna entre variantes del modelo base:

| Metrica | TrevorJS K=1 | K=4 (canónico) |
|---|---|---|
| Drift PPL wikitext | -10,47 % | -4,22 % |
| Drift PPL alpaca | +0,23 % | +0,50 % |
| Calidad generativa | funcional, plano | más detalle, nombres de personajes, vocabulario técnico |
| Huella de edición | 48 matrices | 48 matrices |

Además, la model card del base incluye gráficas SVG de throughput en streaming único y agregado con concurrencia hasta c=64 para BF16, FP8, NVFP4 y NVFP4-FP8 mixto sobre `aeon-vllm-ultimate:latest`, pero no se ofrecen cifras numéricas en texto.

## Requisitos de hardware

- VRAM estimada: una cuantización Q6_K de 12B ronda los 10 GB de pesos; Q5_K_M aproximadamente 8,5–9 GB; Q4_K_M en torno a 7–7,5 GB (cálculo orientativo según el tamaño del repo de 10,1 GB y la práctica habitual de llama.cpp).
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K con contexto amplio; RTX 4070 Ti / 4080 (16 GB) para Q5_K_M y Q6_K ajustado; A100/H100 solo si se busca concurrencia alta mediante vLLM u otro servidor.
- Cabe en GPU de consumo: sí; Q4_K_M encaja en GPUs de 8 GB y Q6_K en GPUs de 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y, con el modelo base BF16, vLLM (mencionado en las gráficas del autor). El formato GGUF no es el ideal para vLLM.
- Plataformas ARM64/aarch64 explícitamente contempladas por los tags.
- Latencia y throughput: no se detallan cifras numéricas del GGUF; solo gráficas de rendimiento del base BF16/FP8/NVFP4 sobre vLLM, sin valores leíbles en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-GGUF (este) | 11,96B | no disponible | Referencias heredadas del base K4: MMLU 55 %, IFEval 90 %, HumanEval funcional 26,7 % | Apache 2.0 (declarada; upstream Gemma) | GGUF en HF; runtimes llama.cpp/Ollama/LM Studio |
| AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16 (base) | 11,96B | no disponible | Mismas cifras pre-cuantización que la tabla anterior | Apache 2.0 | BF16 safetensors en HF |
| google/gemma-4-12B-it | 11,96B | no disponible | MMLU 60 %, IFEval 90 %, HumanEval funcional 20 % | Licencia de Gemma (no Apache) | Modelo oficial en HF |
| ggufvault/...-i1-GGUF (iQuants con iMatrix) | 11,96B | no disponible | sin benchmarks en la información disponible | Apache 2.0 | GGUF en HF |

## Limitaciones y advertencias

- El modelo está entrenado y documentado únicamente en inglés; el uso en castellano no está soportado de forma explícita.
- La edición "abliterated" elimina mecanismos de rechazo: aumenta la probabilidad de generar contenido inapropiado o peligroso y presenta riesgos legales y reputacionales en producción.
- La licencia Apache 2.0 declarada convive con un upstream de Google (Gemma); conviene revisar los términos reales del modelo base antes de uso comercial.
- Riesgo de alucinación: como todo modelo de 12B, y especialmente tras la edición de pesos, puede inventar referencias o hechos; no se documentan evaluaciones anti-alucinación.
- Los benchmarks son de muestras pequeñas (15–60 preguntas), por lo que el intervalo de confianza es amplio (el propio autor cita ±6 pp en MMLU).
- No se especifica la ventana de contexto; no debe asumirse ninguna longitud concreta sin probarla en el runtime.
- La cuantización estática degrada la calidad frente al BF16, aunque el drift de perplejidad reportado sea bajo.
- El repo tiene 2 likes y 1651 descargas: es una publicación reciente y de validación limitada por la comunidad.
- La plataforma de despliegue recomendada es llama.cpp/Ollama, no vLLM ni TGI, por el formato GGUF.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-GGUF
- Modelo base (AEON-7, BF16): https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16
- Upstream original (Google): https://huggingface.co/google/gemma-4-12B-it
- Repositorio de iQuants con iMatrix: https://huggingface.co/ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- Dataset de calibración citado: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibración citado: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibración citado: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
