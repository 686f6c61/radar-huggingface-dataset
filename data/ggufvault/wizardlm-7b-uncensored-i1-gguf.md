# ggufvault/WizardLM-7B-Uncensored-i1-GGUF

## Resumen

WizardLM-7B-Uncensored-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo QuixiAI/WizardLM-7B-Uncensored, publicado por el usuario ggufvault. Se trata de una versión "descensurada" (uncensored) del WizardLM-7B original, afinada sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, lo que elimina las capas de rechazo y filtrado típicas de los asistentes comerciales.

El repositorio ofrece tres cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp mediante calibración iMatrix sobre un corpus híbrido de chat, tool calling, código y chain-of-thought. Con 6.738.423.808 parámetros (7B) y una ventana de contexto de 2.048 tokens, está pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia actual es limitada pero concreta: es una opción ligera (3,2-4,0 GB) para entornos con VRAM escasa que necesitan un modelo de chat sin restricciones de contenido, aunque su arquitectura Llama clásica de 2K de contexto y su licencia "other" lo sitúan por detrás de modelos más modernos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 6.738.423.808 (7B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); calibracion iMatrix con proteccion de tensores Q8_0 en output/embeddings |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Llama con 7B de parámetros, cuantizado a GGUF mediante llama.cpp. Las cuantizaciones IQ emplean cuantización no lineal con importancia por tensor (iMatrix), protegiendo las capas de embedding y output en Q8_0 para preservar precisión en los extremos de la red.

La calibración se realizó con el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibración). El modelo base fue afinado sobre WizardLM_alpaca_evol_instruct_70k_unfiltered, un dataset de instrucciones evolucionadas sin filtro de contenido. No se dispone de información sobre el número total de tokens de entrenamiento del modelo original, la composición completa del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno dentro de la ventana de 2.048 tokens.
- Razonamiento e instrucciones complejas heredadas del formato WizardLM (instrucciones evolucionadas).
- Generación de código y matemáticas básicas, reforzadas indirectamente por el corpus de calibración (aunque el modelo base no está específicamente entrenado para ello).
- Ausencia de filtros de contenido (uncensored): responde a peticiones que los asistentes alineados rechazarían.
- Compatibilidad con tool calling y function calling a nivel de formato, aunque no hay evidencia de entrenamiento explícito en la model card.
- Soporte multilingüe: no disponible (no se declara).
- No dispone de visión, audio, modo thinking ni decodificación especulativa documentada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar respuestas sin filtros para analizar sesgos, toxicidad y comportamientos no deseados en entornos controlados.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde los filtros comerciales resultan limitantes, con 2K de contexto suficiente para escenas cortas.
- Despliegue local en hardware modesto: con IQ3_M (3,23 GB) cabe en GPUs de 4-6 GB de VRAM, útil para prototipos offline en portátiles o equipos sin GPU dedicada.
- Chatbot de nicho autoalojado: integración en Ollama o LM Studio para asistentes personales sin dependencia de la nube, aprovechando la licencia "other" para uso interno.
- Evaluación comparativa de cuantizaciones: el repositorio permite comparar IQ4_NL, IQ4_XS e IQ3_M sobre el mismo modelo base para medir el impacto de la cuantización en calidad.
- Generación de código en pipelines locales: aunque no es su fuerte, puede usarse para autocompletado o explicación de fragmentos en entornos sin conexión con llama.cpp.
- Fine-tuning posterior: al estar disponible el modelo base en safetensors (QuixiAI/WizardLM-7B-Uncensored), se puede reentrenar y luego cuantizar con el mismo perfil iMatrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada: ~3,9 GB para IQ3_M, ~4,5 GB para IQ4_XS y ~4,9 GB para IQ4_NL (según la model card).
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM (RTX 2060, RTX 3060, RTX 4060); en A100/H100 funciona pero está sobredimensionada para 7B.
- Cabe en GPU de consumo: sí, en RTX 3060 6GB, RTX 4060 8GB, RTX 4070 y superiores con offload completo (`-ngl 99`).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput: no disponibles en la información proporcionada; se recomienda activar Flash Attention (`-fa auto`) y offload completo para maximizar velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WizardLM-7B-Uncensored-i1-GGUF | 7B | 2.048 | other | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantización iMatrix, uncensored |
| QuixiAI/WizardLM-7B-Uncensored | 7B | 2.048 | other | safetensors (base) | Modelo base sin cuantizar |
| ggufvault/WizardLM-7B-Uncensored-GGUF | 7B | 2.048 | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estándar del mismo autor |
| Mistral-7B-Instruct | 7B | 8.192 | Apache 2.0 | GGUF, safetensors | Contexto 4x mayor y licencia permisiva |

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido ofensivo, ilegal o peligroso; requiere supervisión humana y filtros externos en producción.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Riesgo elevado de alucinación por su tamaño (7B) y por la naturaleza del dataset de instrucciones sin filtro.
- Licencia "other": es necesario revisar los términos del modelo base (QuixiAI/WizardLM-7B-Uncensored) antes de uso comercial; no es una licencia permisiva estándar.
- Idiomas soportados no declarados; el rendimiento fuera del inglés no está garantizado.
- Cuantizaciones IQ3_M e IQ4_XS introducen pérdida de calidad frente al modelo en fp16, especialmente en tareas de razonamiento y código.
- No hay evidencia de entrenamiento específico en tool calling ni agentes; su uso en pipelines agénticos es experimental.
- El repositorio tiene pocas descargas (968) y 0 likes, lo que limita la validación comunitaria de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/QuixiAI/WizardLM-7B-Uncensored
- Cuantizaciones K-quants del mismo autor: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Dataset de entrenamiento: https://huggingface.co/datasets/ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered
- llama.cpp: https://github.com/ggml-org/llama.cpp
