# ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF es una colección de cuantizaciones GGUF del modelo base Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un ajuste fino conversacional de Llama 3.1 8B "sin censura". El repositorio está publicado por el usuario ggufvault y su propósito es ofrecer versiones comprimidas del modelo listas para ejecutarse en entornos locales (llama.cpp, Ollama, LM Studio, Jan u Open WebUI) sin necesidad de GPU de datacenter.

Se trata de un transformer de 8.030.261.312 parámetros (arquitectura LlamaForCausalLM) con una ventana de contexto máxima de 131.072 tokens, derivado del Llama 3.1 8B original. Esta edición "i1" emplea cuantizaciones no lineales IQ (concretamente IQ4_NL e IQ4_XS) generadas con iMatrix y con protección de tensores de salida y embeddings en Q8_0.

Es relevante porque facilita el despliegue local de un modelo de 8B con contexto largo y comportamiento conversacional permisivo en hardware de consumo, algo especialmente demandado para prototipado, pruebas de red-teaming y aplicaciones de generación de texto en entornos sin restricciones de contenido.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizaciones no lineales iMatrix); tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | No disponible (heredado del base Llama 3.1; la model card no lo declara) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (también compatible con transformers/llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Llama 3.1 con 8,03B parámetros y atención de contexto largo de hasta 131.072 tokens. El ajuste "Lexi-Uncensored V2" proviene de Orenguteng y modifica el comportamiento del Llama 3.1 8B original para reducir rechazos y filtros de seguridad en la generación de texto.

Las cuantizaciones de este repositorio se generan con llama.cpp usando el método iMatrix. La calibración emplea el corpus "bartowski_v6" (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con ~20.480 tokens de calibración (40 chunks de 512). Este mix estratifica chat multi-turno, function/tool calling, razonamiento matemático y código. Además, el perfil de cuantización incluye protección de tensores (sota_protect) con referencia bartowski_v6 y protección Q8_0 para tensores de salida y embeddings. La plantilla de chat es la de Llama 3 con soporte para `--jinja`, tomada del modelo base.

No se proporciona información sobre el proceso de entrenamiento (RLHF, DPO, SFT, número de tokens) del ajuste original más allá de los benchmarks reportados por el autor del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en formato Llama 3.
- Soporte de function/tool calling mediante JSON en el formato de Llama 3.1 (bloque `Environment: ipython` y respuestas JSON con `name`/`parameters`).
- Razonamiento de cadena de pensamiento (el dataset de calibración incluye CoT).
- Generación de código, reforzada por el uso de python_code_instructions_18k_alpaca en la calibración.
- Razonamiento matemático (gsm8k incluido en el mix de calibración).
- Comportamiento "uncensored": rechaza menos contenidos que el Llama 3.1 original.
- Contexto largo de hasta 128K tokens (heredado del base).
- Capacidades multilingües: no declaradas explícitamente; el base Llama 3.1 soporta varios idiomas, pero la model card de este repositorio no lo confirma.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede ejecutarse en Ollama o LM Studio en un portátil o estación de trabajo, gestionando conversaciones multi-turno con la ventana de 128K tokens del base.
- Prototipado rápido de aplicaciones de generación de texto: las cuantizaciones IQ4 permiten cargar el modelo en GPUs de consumo (8-12 GB de VRAM) y probar prompts sin infraestructura cloud.
- Red-teaming y evaluación de seguridad: el carácter "uncensored" lo hace adecuado para estudiar respuestas del modelo ante prompts sensibles y comparar con el Llama 3.1 original.
- Generación de código en pipelines de desarrollo: soporta tool calling y puede integrarse con frameworks tipo LangChain o LlamaIndex para agentes que invocan funciones.
- Investigación sobre cuantización: el repositorio documenta el uso de iMatrix e IQ4_NL/IQ4_XS con protección de tensores, útil para comparar metodologías de compresión.
- Aplicaciones de escritorio offline (Jan, Open WebUI): el formato GGUF y la licencia llama3.1 permiten desplegar un chatbot local sin conexión.
- Razonamiento matemático y de código en entornos educativos o de I+D: el mix de calibración incluye gsm8k y código Python, lo que favorece tareas de resolución de problemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de esta cuantización en la información disponible. La model card reproduce los benchmarks reportados por el autor del modelo base (Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2):

| Benchmark | Puntuación |
|---|---:|
| IFEval (0-Shot, strict accuracy) | 77,92 |
| BBH (3-Shot, normalized accuracy) | 29,69 |
| MATH Lvl 5 (4-Shot, exact match) | 16,92 |
| GPQA (0-shot, acc_norm) | 4,36 |
| MuSR (0-shot, acc_norm) | 7,77 |
| MMLU-PRO (5-shot, accuracy) | 30,9 |

No hay comparativa de rendimiento entre los distintos niveles de cuantización (IQ4_NL vs IQ4_XS) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: con IQ4_XS (≈4,5-5 GB de pesos para 8,03B) el modelo cabe en GPUs de 8 GB; con IQ4_NL (≈5-5,5 GB) necesita 8-12 GB para contexto moderado.
- GPUs recomendadas: RTX 3060/4060 (12 GB), RTX 4070/4080, RTX 4090 para contextos largos; A100/H100 solo si se requiere alta concurrencia o contexto de 128K completo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, y en Apple Silicon con 16 GB unificados o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del nivel de cuantización.
- Tamaño del repo: 10,0 GB (incluye varios archivos de cuantización).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF (este) | 8,03B | 128K | llama3.1 | Cuantización iMatrix IQ4_NL/IQ4_XS |
| ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF | 8,03B | 128K | llama3.1 | Cuantizaciones estáticas K-quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8,03B | 128K | llama3.1 | Modelo base en formato transformers (sin cuantizar) |
| Meta Llama-3.1-8B-Instruct | 8,03B | 128K | llama3.1 | Versión oficial con filtros de seguridad estándar |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce los filtros y puede generar contenido sensible, ofensivo o ilegal según el prompt; no es adecuado para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación estándar en modelos de 8B; los benchmarks del base (MMLU-PRO 30,9; GPQA 4,36) son bajos para tareas de conocimiento avanzado.
- La cuantización IQ4 introduce pérdida de precisión frente al modelo en bf16/fp16; el rendimiento puede degradarse en tareas sensibles a la precisión numérica.
- La licencia llama3.1 impone restricciones (política de uso aceptable de Meta) que deben respetarse incluso con el ajuste uncensored.
- No se confirma el soporte multilingüe en esta model card; dependerá del base Llama 3.1.
- Los benchmarks reportados corresponden al modelo base sin cuantizar, no a esta edición IQ4.
- El repositorio no tiene likes (0) y descargas moderadas (2319), lo que indica poca validación comunitaria; conviene verificar la integridad de los archivos antes de uso en producción.
- No hay información sobre procesos de seguridad o evaluación de sesgos del ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Repositorio de cuantizaciones K-quant del mismo autor: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
