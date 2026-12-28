# ggufvault/WizardLM-7B-Uncensored-GGUF

## Resumen

WizardLM-7B-Uncensored-GGUF es una redistribución en formato GGUF del modelo QuixiAI/WizardLM-7B-Uncensored, un ajuste fino de tipo "uncensored" sobre WizardLM-7B. La publica el repositorio ggufvault, que se dedica a convertir pesos originales en cuantizaciones estáticas K-Quant mediante llama.cpp para su uso en entornos locales. El modelo tiene 6.738.423.808 parámetros (unos 7B) y una arquitectura LlamaForCausalLM con una ventana de contexto máxima de 2.048 tokens.

La aportación de esta ficha no es un modelo nuevo, sino la disponibilidad de cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M listas para ejecutar en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con tamaños que van de 7,16 GB a 4,18 GB. El modelo base fue ajustado con el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, un conjunto de instrucciones sin filtro de contenido, lo que elimina las capas habituales de rechazo.

Es relevante ahora por su carácter práctico: permite desplegar un asistente de instrucciones de 7B en hardware de consumo con un único archivo GGUF, sin depender de infraestructura en la nube. La licencia se declara como "other", sin más detalle publicado, y no se indican idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 6.738.423.808 (~7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (static K-Quants); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (repo de 21,8 GB con las cuatro cuantizaciones); el modelo base en PyTorch/transformers |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 1 (LlamaForCausalLM), un transformer decoder-only estándar de 7B parámetros con atención causal tradicional. No emplea mezcla de expertos, attention lineal ni mecanismos híbridos SSM. La ventana de contexto es de 2.048 tokens, un valor limitado frente a los modelos actuales.

El modelo base QuixiAI/WizardLM-7B-Uncensored se entrenó, según los metadatos del autor, sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, una versión sin filtrado de instrucciones evolutivas de WizardLM. No hay información publicada sobre número total de tokens, composición exacta del dataset ni uso de RLHF o DPO.

La innovación de esta publicación está en la cuantización: conversión estática K-Quant vía llama.cpp con una metodología de calibración propia ("bartowski_v6", GGUFVault v6 Hybrid), que mezcla el corpus de calibración de bartowski con OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca, ejecutada con `--chunks 40 --chunk 512` (en torno a 20.480 tokens de calibración). El objetivo declarado es un mix estratificado de chat multi-turno, tool calling, razonamiento matemático y código.

## Capacidades

- Generación de texto e instrucciones en un solo turno, con estilo de respuesta tipo WizardLM.
- Razonamiento y matemáticas básicas, sin modo de razonamiento explícito ni "etiquetas think".
- Generación de código, beneficiada por la calibración del mix que incluye Python.
- Conversación multi-turno limitada por la ventana de 2.048 tokens.
- Respuestas sin filtro de contenido por el ajuste "uncensored".
- Soporte de tool calling o function calling: no disponible de forma declarada (el calibrado utilza datos de herramientas, pero el modelo no documenta formato específico).
- Capacidades de agentes y multi-step reasoning: no disponibles de forma documentada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (visión, audio, thinking mode): no disponibles.
- Compatibilidad de endpoints OpenAI a través de `llama-server` y Ollama.

## Casos de uso

- Asistente de instrucciones local sin conexión: con Q4_K_M (4,18 GB) se puede ejecutar por completo en una GPU de 8 GB o en CPU con AVX2, usando `llama serve` o Ollama, adecuado para entornos con requisitos de privacidad.
- Prototipado de prompts y generación creativa sin restricciones: el modelo no aplica filtros de rechazo, útil para pruebas de red teaming, redacción de ficción o corpus de evaluación.
- Automatización de tareas de texto cortas: clasificación, reformulación, resúmenes de documentos breves, aprovechando la ventana de 2.048 tokens y el bajo coste de inferencia.
- Generación de código asistida en editores locales (VS Code con Continue o LM Studio) para completar funciones o explicar fragmentos, viable en GPUs de 8-12 GB.
- Integración con Open WebUI para chat interno de un equipo pequeño, exponiendo el endpoint con `llama-server -c 2048 --port 8080`.
- Calibración y evaluación de pipelines de cuantización: los repositorios ggufvault con método `bartowski_v6` sirven como referencia reproducible para comparar calidad de K-Quants frente a BF16.
- Fine-tuning posterior (QAT o LoRA) sobre el modelo base en PyTorch, usando esta cuantización como punto de partida para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo declara características cualitativas por cuantización: Q8_0 "casi indistinguible de BF16", Q6_K con "retención casi perfecta de razonamiento y código", Q5_K_M "calidad alta con huella equilibrada" y Q4_K_M "mejor relación velocidad/calidad" (unos 4,85 bpw). No hay puntuaciones numéricas de MMLU, HumanEval, GSM8K ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM/RAM mínima por cuantización según la model card: Q8_0 ~8,8 GB, Q6_K ~6,8 GB, Q5_K_M ~6,0 GB, Q4_K_M ~5,1 GB.
- GPU recomendadas: RTX 4090, RTX 3090 o A10 para Q8_0 y Q6_K; RTX 4070/3070 (8-12 GB) para Q5_K_M y Q4_K_M; H100 o A100 no son necesarias salvo para servicio de alto throughput.
- Cabe en GPU de consumo: sí, cualquier tarjeta con 8 GB o más (RTX 3060 12 GB, RTX 4060 8 GB, GTX 1070 8 GB); también en Apple Silicon unificado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/WizardLM-7B-Uncensored-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI. vLLM y TGI no soportan GGUF de forma directa.
- Latencia y throughput: no disponibles. Los comandos recomendados usan `-ngl 99 -fa auto` (descarga completa en GPU con Flash Attention).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WizardLM-7B-Uncensored-GGUF (este) | ~7B | 2.048 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | other | Hugging Face, ~1.724 descargas |
| QuixiAI/WizardLM-7B-Uncensored (base) | ~7B | 2.048 | PyTorch/transformers | other | Hugging Face |
| ggufvault/WizardLM-7B-Uncensored-i1-GGUF | ~7B | 2.048 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M) | other | Hugging Face |
| WizardLM-7B original (Microsoft) | ~7B | 2.048 | PyTorch/transformers | no disponible en las fuentes | Hugging Face |

No se dispone de datos de rendimiento que permitan comparar calidad entre estos modelos.

## Limitaciones y advertencias

- Sesgos: al ser un ajuste "uncensored" sin filtrado, es probable que reproduzca contenido sesgado, ofensivo o inseguro sin aplicar rechazo; no se han auditado sesgos en la documentación disponible.
- Riesgo de alucinación: alto, típico de modelos de 7B sin técnicas de mitigación; no hay modo de razonamiento ni citas verificadas.
- Ventana de contexto muy corta (2.048 tokens): inviable para documentos largos, conversaciones extensas o agentes con mucha memoria.
- Idiomas: no declarados; es probable que el entrenamiento esté dominado por inglés y el rendimiento en castellano no esté garantizado.
- Licencia "other": no se han publicado los términos, por lo que el uso comercial exige contactar con el autor del modelo base antes de desplegarlo en producción.
- El ajuste sobre datos sin filtrar puede generar contenido inapropiado, lo que impide usar el modelo en aplicaciones orientadas al público sin filtros adicionales.
- Al ser una cuantización estática, puede perder capacidad de razonamiento matemático y de código en Q4_K_M y Q5_K_M; para tareas sensibles a precisión se recomienda Q8_0 o Q6_K.
- Sin soporte documentado de tool calling, agentes ni capacidades multimodales: no es apto para pipelines que dependan de function calling estructurado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/QuixiAI/WizardLM-7B-Uncensored
- Variantes iQuant: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF/resolve/main/WizardLM-7B-Uncensored-Q4_K_M.gguf
- Archivo Q5_K_M: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF/resolve/main/WizardLM-7B-Uncensored-Q5_K_M.gguf
- Archivo Q6_K: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF/resolve/main/WizardLM-7B-Uncensored-Q6_K.gguf
- Archivo Q8_0: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF/resolve/main/WizardLM-7B-Uncensored-Q8_0.gguf
