# ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF

## Resumen

Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF es una cuantización en formato GGUF `IQ4_XS` del modelo AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16, publicada por el usuario ggufvault. El modelo base deriva de google/gemma-4-12B-it y ha sido modificado mediante *abliteration* (eliminación selectiva de direcciones de rechazo en los pesos) y una técnica denominada K4/BF16 con "biprojection" sobre 48 matrices. El resultado es un modelo conversacional de 11,96B de parámetros con la arquitectura `Gemma4UnifiedForConditionalGeneration` (etiqueta `gemma4_unified`), orientado a uso agéntico y despliegue local.

La relevancia de esta publicación reside en que ofrece una build GGUF cuantizada con matriz de importancia (imatrix) calibrada sobre un corpus híbrido de chat, tool calling, código y razonamiento matemático (bartowski_v6), lista para ejecutarse con llama.cpp, Ollama, LM Studio, Jan u Open WebUI, incluyendo soporte declarado para ARM64/aarch64. El repositorio ocupa 7,1 GB e incluye la plantilla de chat Jinja de Gemma 4 Turn Format y el fichero `imatrix.dat` de calibración. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`); transformer (subtipo no detallado) |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `IQ4_XS` con imatrix (edición i1-GGUF); la familia estática `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` está en repositorio separado |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7,1 GB); el modelo base en BF16/bfloat16 |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), un transformer unificado de 11,96B de parámetros. El modelo no fue entrenado desde cero en este repositorio: es una cuantización GGUF del checkpoint AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16, que a su vez parte de google/gemma-4-12B-it. Los detalles de preentrenamiento, número de tokens y método de alineación (RLHF/DPO) del modelo original de Google no se especifican en la información disponible.

La innovación técnica del linaje AEON-7 consiste en una edición de 48 matrices con técnica de "biprojection" y etiquetado K4 en precisión BF16, documentada como "abliterated" (supresión de comportamientos de rechazo). Según la comparativa incluida, frente a la variante TrevorJS K=1 el drift de perplejidad en wikitext pasa de -10,47% a -4,22% y se describe una calidad generativa "más rica" en vocabulario técnico y narrativo. La cuantización GGUF emplea cuantización ponderada por matriz de importancia (imatrix) con protección de tensores (`sota_protect`) y calibración sobre el corpus bartowski_v6, compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El repositorio incluye la plantilla de chat de 17.466 caracteres compatible con `--jinja` y valores por defecto de generación `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Capacidades

- Generación de texto conversacional multi-turno con la plantilla Gemma 4 Turn Format (tokens de parada `<turn|>` y `<eos>`).
- Soporte de tool calling / function calling: la plantilla Jinja define macros para formatear parámetros y esquemas de funciones.
- Orientado a flujos agénticos y razonamiento multi-paso (etiqueta `agentic`), con calibración específica sobre ejemplos de chain-of-thought.
- Generación de código y matemáticas: el corpus de calibración incluye GSM8K y un conjunto de instrucciones de Python.
- Capacidades de razonamiento "thinking": la model card cita composición con CoT; no se confirma el formato exacto de etiquetas.
- Idiomas: solo inglés declarado en los metadatos.
- Comportamiento "abliterated": se ha reducido la tendencia a rechazar peticiones, lo que afecta al tono de las respuestas.
- Compatibilidad de despliegue con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte aarch64/ARM64.

## Casos de uso

- Asistente conversacional local sin conexión: el modelo de 11,96B en `IQ4_XS` cabe en GPUs de consumo con 8-16 GB y puede ejecutarse en Ollama o LM Studio para un chatbot privado de escritorio.
- Agente con tool calling: la plantilla Jinja formatea esquemas de funciones, lo que permite integrarlo en agentes que invocan APIs, calculadoras o herramientas de búsqueda mediante llama.cpp con `--jinja`.
- Generación de código asistida en entornos locales: la calibración incluye instrucciones de Python y HumanEval reporta 100% de corrección sintáctica, útil para autocompletado o revisión en un IDE con backend local.
- Automatización de tareas de razonamiento matemático: el corpus de calibración con GSM8K y CoT lo hace adecuado para resolver problemas paso a paso en pipelines educativos o de análisis.
- Despliegue en ARM64/aarch64: etiquetado explícitamente para servidores ARM y dispositivos como Raspberry Pi 5 o Apple Silicon mediante llama.cpp, útil para prototipos de borde.
- Evaluación de modelos "abliterated": investigadores que estudian *alignment* pueden comparar el comportamiento sin rechazos frente a google/gemma-4-12B-it original.
- Filtrado y reescritura de contenido en aplicaciones editoriales: la ausencia de rechazos permite procesar textos sensibles sin bloqueos, siempre asumiendo los riesgos de uso.

## Benchmarks y rendimiento

Los datos copiados del modelo base AEON-7 (pre-cuantización) son los siguientes:

| Metrica | google/gemma-4-12B-it | K4 BF16 | Delta |
|---|---|---|---|
| wikitext PPL drift | — | -4,22% | más confiado |
| alpaca PPL drift | — | +0,50% | imperceptible |
| MMLU (60 preguntas) | 60,0% | 55,0% | -5,0 pp |
| HumanEval sintáctico (15) | 100,0% | 100,0% | 0 pp |
| HumanEval funcional (15) | 20,0% | 26,7% | +6,7 pp |
| IFEval (10 verificables) | 90,0% | 90,0% | 0 pp |

| Metrica | TrevorJS K=1 | K=4 (canónico) |
|---|---|---|
| wikitext PPL drift | -10,47% | -4,22% |
| alpaca PPL drift | +0,23% | +0,50% |
| Calidad generativa | funcional, plana | detalle más rico, vocabulario técnico |
| Huella de edición | 48 matrices | 48 matrices |

No se han publicado benchmarks propios de esta cuantización `IQ4_XS` respecto al modelo base BF16; las cifras anteriores corresponden al checkpoint K4-BF16 pre-cuantización.

## Requisitos de hardware

- VRAM estimada para `IQ4_XS`: en torno a 6-7 GB de pesos más overhead de contexto; el repo GGUF ocupa 7,1 GB en disco.
- GPU recomendada: RTX 3080 10 GB, RTX 4070 Ti, RTX 4090, A100/H100 para lotes grandes mediante vLLM no aplica a GGUF; llama.cpp escala bien en GPUs consumer.
- Compatibilidad consumer: cabe en GPUs de 8 GB con contexto moderado y en 12-16 GB sin problemas; también en Apple Silicon (M1 16 GB o superior).
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; la etiqueta `aarch64`/`arm64` indica soporte nativo en ARM.
- Latencia y throughput: no publicados para `IQ4_XS`; el linaje AEON documenta gráficas de throughput a c=1 y c=64 en BF16, FP8 y NVFP4 con `aeon-vllm-ultimate`, sin valores numéricos en el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este GGUF (`IQ4_XS`) | 11,96B | no disponible | Apache 2.0 | GGUF | Abliterated, calibrado con imatrix |
| AEON-7 K4 BF16 (base) | 11,96B | no disponible | Apache 2.0 | BF16/safetensors | Referencia pre-cuantización |
| Variante GGUF estática (ggufvault Q4_K_M etc.) | 11,96B | no disponible | Apache 2.0 | GGUF | Sin imatrix, cuantización estática |
| google/gemma-4-12B-it | ~12B | no disponible | Gemma License | Safetensors | Modelo original sin abliterar |
| TrevorJS K=1 abliterated | ~12B | no disponible | Apache 2.0 | BF16 | Variante con mayor drift de PPL (-10,47%) |

## Limitaciones y advertencias

- La "abliteration" elimina mecanismos de rechazo, por lo que el modelo puede producir contenido sensible o inapropiado sin filtros; no recomendado en aplicaciones expuestas a público sin salvaguardas adicionales.
- Solo se declara inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- La licencia Apache 2.0 declarada en este repositorio puede entrar en conflicto con la licencia Gemma del modelo original de Google; verificar el cumplimiento antes de uso comercial.
- El número de descargas y likes en el momento de la captura es 0, por lo que no hay evidencia de validación por la comunidad.
- Riesgo de alucinación estándar en modelos de 12B; los benchmarks propios del GGUF `IQ4_XS` no están publicados.
- La arquitectura `gemma4_unified` y la plantilla de chat requieren versiones recientes de llama.cpp; versiones antiguas pueden no cargar el GGUF.
- MMLU reporta una caída de -5,0 pp frente al original con margen de confianza de ±6 pp en una muestra de 60 preguntas, lo que limita la fiabilidad estadística de la comparación.
- No se proporciona la longitud de contexto, dato crítico para planificar despliegues.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF
- Modelo base AEON-7: https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16
- Modelo original: https://huggingface.co/google/gemma-4-12B-it
- Cuantizaciones estáticas: https://huggingface.co/ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero imatrix: https://huggingface.co/ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca: https://huggingface.co/datasets/ggufvault/brand-assets
