# ggufvault/WizardLM-7B-Uncensored-GGUF

## Resumen

WizardLM-7B-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo QuixiAI/WizardLM-7B-Uncensored, un ajuste fino de tipo "uncensored" sobre la familia Llama de 7B parámetros. La cuantización la ha realizado el usuario ggufvault mediante llama.cpp, ofreciendo ficheros en cuatro niveles de compresión estática K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listos para su uso en entornos locales como llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

El modelo resuelve el problema de desplegar un LLM de 7B en hardware de consumo sin necesidad de GPU de gama alta, manteniendo un equilibrio razonable entre calidad y tamaño (desde 4,18 GB en Q4_K_M hasta 7,16 GB en Q8_0). La arquitectura es LlamaForCausalLM con una ventana de contexto máxima de 2.048 tokens, y los pesos completos del modelo base suman 6.738.423.808 parámetros. Es relevante ahora porque permite ejecutar un asistente conversacional sin filtros de contenido en portátiles o equipos con 8-16 GB de RAM/VRAM.

La licencia es "other", lo que exige revisar los términos del modelo base antes de cualquier uso comercial. El repositorio acumula 1.783 descargas y fue creado en diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parámetros totales | 6.738.423.808 (~7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (también pesos PyTorch en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM estándar, un transformer decoder-only con atención causal y normalización RMSNorm, propio de la familia Llama 1/2 de 7B parámetros. El modelo base QuixiAI/WizardLM-7B-Uncensored deriva de WizardLM-7B, un ajuste fino instruccional de Llama-7B entrenado con el dataset Evol-Instruct. La variante "Uncensored" se ha reentrenado sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, una versión sin filtrar del conjunto de instrucciones que elimina las capas de rechazo típicas de los modelos alineados.

La cuantización se ha realizado con llama.cpp mediante K-Quants estáticos. El corpus de calibración empleado por ggufvault es "bartowski_v6" (mezcla híbrida de chat, herramientas, código y cadena de pensamiento), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parámetros de calibración de 40 chunks de 512 tokens (~20.480 tokens). No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés (idiomas no confirmados).
- Instrucciones generales y razonamiento básico derivado del ajuste Evol-Instruct.
- Generación de código y resolución de problemas matemáticos sencillos (heredado del dataset de instrucciones).
- Modo "uncensored": menor probabilidad de rechazar peticiones que los modelos alineados estándar.
- No se ha documentado soporte de tool calling, function calling ni modo agente.
- No se ha documentado capacidad multimodal (visión, audio) ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Asistente conversacional local sin conexión: el modelo puede ejecutarse en portátiles con 8-16 GB de RAM usando Q4_K_M (4,18 GB) mediante Ollama o LM Studio, ofreciendo respuestas conversacionales sin depender de APIs externas.
- Generación de texto creativo sin filtros: útil para escritura de ficción, guiones o contenido donde los modelos alineados aplican rechazos excesivos, gracias a su ajuste sobre el dataset unfiltered.
- Prototipado de chatbots en investigación: permite estudiar el comportamiento de modelos sin capas de seguridad en entornos controlados, con contexto de 2.048 tokens suficiente para diálogos breves.
- Evaluación de cuantizaciones: el repositorio ofrece cuatro niveles (Q8_0 a Q4_K_M) que permiten comparar la degradación de calidad frente al coste de memoria en pipelines de benchmarking.
- Educación y experimentación con llama.cpp: sirve como ejemplo práctico de despliegue local con `llama-cli`, `llama-server` o `ollama run`, integrable en flujos de aprendizaje sobre inferencia cuantizada.
- Generación de código en entornos aislados: aunque no hay soporte documentado de tool calling, el modelo puede generar fragmentos de código Python (el corpus de calibración incluye python_code_instructions_18k_alpaca) para tareas de autocompletado offline.
- Despliegue en dispositivos con recursos limitados: la variante Q4_K_M (~5,1 GB de RAM/VRAM mínimos) cabe en GPUs consumer como RTX 3060 de 12 GB o incluso en CPU con suficiente RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada según cuantización: Q8_0 ~8,8 GB; Q6_K ~6,8 GB; Q5_K_M ~6,0 GB; Q4_K_M ~5,1 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 (cualquiera con ≥8 GB de VRAM para Q8_0); A100/H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, desde GPUs con 8 GB de VRAM para Q4_K_M/Q5_K_M; Q8_0 requiere ~9-10 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio completo: 21,8 GB (incluye todas las cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WizardLM-7B-Uncensored-GGUF (este) | ~7B | 2.048 | other | GGUF | Cuantizaciones K-Quant estáticas, sin filtros |
| QuixiAI/WizardLM-7B-Uncensored | ~7B | 2.048 | other | PyTorch/safetensors | Modelo base sin cuantizar |
| WizardLM-7B (original) | ~7B | 2.048 | other (Llama) | PyTorch | Versión alineada con filtros |
| Llama-2-7B-chat | ~7B | 4.096 | Llama 2 license | PyTorch/GGUF | Mayor contexto, alineado con RLHF |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Al ser un modelo "uncensored", puede generar contenido sensible, ofensivo o inapropiado; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación propio de un modelo de 7B con contexto corto (2.048 tokens).
- Ventana de contexto limitada a 2.048 tokens: insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no documentados; probablemente esté optimizado para inglés.
- Licencia "other": es obligatorio revisar los términos del modelo base (QuixiAI/WizardLM-7B-Uncensored) y de Llama antes de uso comercial.
- El modelo base tiene más de dos años de antigüedad en el momento de la ficha; su calidad está por debajo de modelos actuales de 7B.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- La cuantización introduce degradación de calidad respecto al modelo en BF16, más acusada en Q4_K_M.
- No se han publicado benchmarks que permitan verificar el rendimiento real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/QuixiAI/WizardLM-7B-Uncensored
- Cuantizaciones iMatrix (iQuants): https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
