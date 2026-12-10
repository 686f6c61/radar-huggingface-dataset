# aspect-ratio-scaling/preln-muon-lr2e-3-llama-400M-L32-pretrain

## Resumen

`preln-muon-lr2e-3-llama-400M-L32-pretrain` es un checkpoint de investigación publicado por la organización `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal (causal-lm) de aproximadamente 400 millones de parámetros, con 32 capas (L32), entrenado con el optimizador Muon y una tasa de aprendizaje de 2e-3. El nombre sugiere una arquitectura tipo Llama con normalización Pre-LN y un estudio de escalado de aspect ratio (relación entre dimensiones de atención y feed-forward).

El repositorio no contiene un export estándar de Hugging Face listo para `from_pretrained()`, sino un checkpoint distribuido en crudo generado con la librería `olmo-core`. Incluye el directorio `step7600` como último paso de entrenamiento y el tokenizador asociado. Está pensado para reproducibilidad de experimentos y para su posterior conversión, no para uso directo en producción.

Por su naturaleza de checkpoint intermedio de investigación, la información pública es mínima: no se declaran licencia, idiomas, pipeline ni datos de benchmarks. Es relevante para quienes estudian dinámicas de entrenamiento con Muon, escalado de arquitecturas y recetas de preentrenamiento de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama con Pre-LN (inferido del nombre), implementación olmo-core |
| Parametros totales | ~400M (según nombre del modelo; no confirmado en model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en crudo, sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido nativo de olmo-core (no safetensors estándar ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal con 32 capas y normalización Pre-LN, según se deduce del identificador `preln-...-llama-400M-L32`. Se ha entrenado con el optimizador Muon (variante con ortogonalización de actualizaciones, popularizada para entrenamiento de LLMs) y una tasa de aprendizaje de 2e-3. El checkpoint corresponde al paso 7600 (`step7600`), lo que indica un preentrenamiento relativamente corto o un experimento controlado de escalado.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o SFT. Tampoco se detalla la innovación concreta del estudio de "aspect ratio scaling", aunque el nombre de la organización sugiere que el experimento varía la relación entre dimensión de modelo, número de cabezas y dimensión de feed-forward. El checkpoint está guardado en formato distribuido de olmo-core y debe cargarse con utilidades como `load_model_and_optim_state()`.

## Capacidades

- Generación de texto autoregresiva como modelo causal de lenguaje (capacidad base esperada, no verificada en model card).
- Razonamiento y conocimiento general limitados por su tamaño (~400M) y por un preentrenamiento corto (paso 7600).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- No incluye cabezal de instrucciones ni ajuste conversacional; es un checkpoint de preentrenamiento.

## Casos de uso

- Reproducción de experimentos de escalado: cargar el checkpoint con `load_model_and_optim_state()` de olmo-core para replicar curvas de entrenamiento y comparar recetas con Muon frente a AdamW.
- Investigación sobre optimizadores: analizar el efecto de Muon con lr=2e-3 en un transformer de 32 capas y ~400M de parámetros, midiendo estabilidad y convergencia.
- Estudio de aspect ratio: usar el modelo como punto de comparación en experimentos que varían la relación entre dimensiones de atención y feed-forward.
- Base para fine-tuning académico: partir de este preentrenamiento para tareas downstream de investigación (clasificación, generación controlada) tras convertir el checkpoint a un formato estándar.
- Benchmarking de infraestructura: emplear el checkpoint como carga de trabajo ligera (1.8 GB) para probar pipelines de conversión, sharding y carga distribuida en olmo-core.
- Docencia y formación: ilustrar el ciclo completo de un preentrenamiento a pequeña escala, desde el checkpoint en crudo hasta la conversión a safetensors y la evaluación.
- Análisis de tokenizador: estudiar el tokenizador incluido en `tokenizer/` para experimentos de tokenización comparada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,6 GB en FP16/BF16 para los ~400M parámetros; ~0,8 GB en cuantización de 8 bits (estimación teórica, no hay versiones cuantizadas publicadas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cargar el checkpoint en crudo; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para experimentos de entrenamiento o carga distribuida.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 6-8 GB o más, una vez convertido a un formato estándar.
- Opciones de despliegue: no hay soporte directo en vLLM, llama.cpp, Ollama o TGI porque el checkpoint no está en safetensors estándar ni GGUF. Requiere conversión previa mediante utilidades de olmo-core.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| preln-muon-lr2e-3-llama-400M-L32-pretrain | ~400M | no disponible | no disponible | checkpoint olmo-core | Hugging Face (repo de investigación) |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente soportado |
| GPT-2 (124M/355M) | 124M-355M | 1024 | MIT | safetensors, GGUF | Hugging Face, ecosistema maduro |
| Pythia-410M | 410M | 2048 | Apache 2.0 | safetensors | Hugging Face, EleutherAI |

La comparación es orientativa: el modelo de `aspect-ratio-scaling` es un checkpoint de investigación sin benchmarks publicados ni licencia declarada, por lo que no es directamente equiparable en madurez de ecosistema a TinyLlama, GPT-2 o Pythia.

## Limitaciones y advertencias

- No es un export estándar de Hugging Face: no funciona con `from_pretrained()` ni con la mayoría de frameworks de inferencia sin conversión previa.
- Licencia no declarada: no se puede asumir uso comercial; contactar con el autor antes de cualquier uso en producción.
- Idiomas no declarados: se desconoce la cobertura lingüística real del tokenizador y del preentrenamiento.
- Sin benchmarks: no hay evidencia pública de calidad en MMLU, HumanEval, GSM8K ni tareas similares.
- Riesgo de alucinación y salidas incoherentes: al ser un checkpoint de preentrenamiento corto (paso 7600) y sin ajuste de instrucciones, no está alineado ni calibrado para diálogo.
- Sesgos desconocidos: el dataset de entrenamiento no se documenta, por lo que no se pueden evaluar sesgos de género, raza o ideología.
- Contexto no especificado: no se conoce la longitud máxima de secuencia soportada, lo que limita su uso en tareas de contexto largo.
- Repositorio sin descargas ni likes: no hay comunidad que haya validado su funcionamiento; el soporte es nulo.
- El checkpoint preserva el layout original por reproducibilidad; cualquier conversión puede introducir discrepancias respecto al entrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr2e-3-llama-400M-L32-pretrain
- Repositorio olmo-core (referencia de la librería): https://github.com/allenai/OLMo-core
- Organización en Hugging Face: https://huggingface.co/aspect-ratio-scaling
