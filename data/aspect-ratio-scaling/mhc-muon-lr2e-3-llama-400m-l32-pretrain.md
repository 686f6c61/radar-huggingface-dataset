# aspect-ratio-scaling/mhc-muon-lr2e-3-llama-400M-L32-pretrain

## Resumen

`mhc-muon-lr2e-3-llama-400M-L32-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de la salida cruda de un entrenamiento de tipo *pretrain* (preentrenamiento) de un modelo causal-LM de aproximadamente 400 millones de parámetros con arquitectura tipo LLaMA de 32 capas, entrenado con el framework OLMo-core y el optimizador Muon con una tasa de aprendizaje de 2e-3. El nombre sugiere un experimento sobre *aspect ratio scaling* (escalado de la relación de aspecto de la arquitectura) combinado con un esquema de atención o normalización etiquetado como "mhc".

El repositorio no es un modelo listo para usar con `from_pretrained()`: contiene los ficheros de checkpoint distribuido en formato nativo de OLMo-core, correspondientes al paso 7600 del entrenamiento, junto con el tokenizador. Está pensado para reproducibilidad y para una eventual conversión posterior, no para consumo directo por parte de aplicaciones.

Su relevancia es por tanto acotada al ámbito de la investigación en entrenamiento y escalado de modelos: sirve como artefacto auditable de un experimento concreto (optimizador Muon, learning rate 2e-3, 32 capas, ~400M de parámetros) y como base para estudiar cómo afecta la relación de aspecto arquitectónica al rendimiento en preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal-LM tipo LLaMA (32 capas), framework OLMo-core |
| Parametros totales | ~400M (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint crudo, no exportado a GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido nativo de OLMo-core (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal tipo LLaMA con 32 capas y aproximadamente 400 millones de parámetros, entrenado con OLMo-core. El nombre indica el uso del optimizador Muon con una tasa de aprendizaje de 2e-3, y una variante arquitectónica etiquetada como "mhc" dentro de un estudio de *aspect ratio scaling*. No se detalla en la model card la composición del dataset, el número de tokens de entrenamiento, ni si hubo fases de alineación (RLHF/DPO); el checkpoint corresponde únicamente a la fase de preentrenamiento en el paso 7600.

El artefacto es un checkpoint distribuido crudo que preserva el layout original del directorio de entrenamiento (110 ficheros, ~2,30 GiB), incluyendo el tokenizador. No incluye los logs de Weights & Biases por defecto. Para cargarlo es necesario usar utilidades de OLMo-core como `load_model_and_optim_state()`, y una conversión explícita si se quiere llevar a un formato estándar.

## Capacidades

- Generación de texto causal (modelo base de preentrenamiento, sin ajuste de instrucciones).
- Capacidad de continuación de texto y modelado de lenguaje autoregresivo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Reproducción de experimentos de escalado: sirve para replicar el entrenamiento con Muon y learning rate 2e-3 sobre una arquitectura de 32 capas y comparar curvas de pérdida frente a otras configuraciones de *aspect ratio*.
- Investigación sobre optimizadores: permite analizar el comportamiento de Muon frente a AdamW en modelos de ~400M de parámetros a partir del estado guardado en el paso 7600.
- Base para *fine-tuning* experimental: tras convertir el checkpoint a un formato estándar, puede servir como punto de partida para tareas downstream en laboratorio.
- Estudio de conversión de checkpoints OLMo-core: útil como caso práctico para desarrollar y validar scripts de conversión a safetensors o GGUF.
- Auditoría de artefactos de entrenamiento: permite inspeccionar el layout de un checkpoint distribuido real y su tokenizador asociado.
- Docencia y formación: ejemplo reproducible de un pipeline de preentrenamiento con OLMo-core para cursos sobre entrenamiento de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (~400M de parámetros) cabría en GPUs de consumo una vez convertido a fp16/bf16 (del orden de 1 GB de pesos) o cuantizado a 4 bits (del orden de 0,3-0,5 GB), pero son estimaciones a partir del número de parámetros, no datos del autor.
- GPU recomendadas: no disponible. Para cargar el checkpoint crudo con OLMo-core se requiere un entorno con el framework instalado; el tamaño de 2,30 GiB incluye estado del optimizador y otros ficheros, no solo pesos.
- Cabe en GPU de consumo: probablemente sí tras conversión, pero no está documentado.
- Opciones de despliegue: OLMo-core (`load_model_and_optim_state()`). No hay exportación a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mhc-muon-lr2e-3-llama-400M-L32-pretrain | ~400M | no disponible | no disponible | Checkpoint crudo OLMo-core | Experimento de investigación, sin benchmarks |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Pesos safetensors, ampliamente soportado | Modelo base listo para uso |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Pesos safetensors, suite de investigación | Familia reproducible con checkpoints intermedios |
| OLMo-1B | ~1.2B | 2048 | Apache 2.0 | Pesos safetensors + checkpoints OLMo-core | Mismo ecosistema (OLMo-core) |

La comparación es orientativa: el modelo de esta ficha no es un artefacto listo para producción y carece de benchmarks publicados, por lo que la comparación se limita a tamaño, formato y licencia.

## Limitaciones y advertencias

- No es un modelo utilizable directamente con `from_pretrained()`; requiere OLMo-core y scripts de carga específicos.
- No incluye ajuste de instrucciones ni alineación; no es adecuado para uso conversacional directo.
- Licencia no especificada: no se puede asumir uso comercial permitido.
- Sin benchmarks publicados: no hay evidencia de rendimiento frente a alternativas.
- Sin información sobre sesgos, datos de entrenamiento ni idiomas; riesgo de alucinación y sesgos no caracterizado.
- El checkpoint corresponde a un único paso (7600); no se documenta la convergencia ni la calidad final del entrenamiento.
- El tamaño del repositorio (2,5 GB) incluye estado del optimizador y otros ficheros, no solo pesos del modelo.
- Uso previsto: investigación y reproducibilidad, no producción.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/mhc-muon-lr2e-3-llama-400M-L32-pretrain
- Repositorio OLMo-core (framework de entrenamiento): no disponible en la informacion proporcionada
- Paper o blog del experimento *aspect ratio scaling*: no disponible en la informacion proporcionada
- Logs de Weights & Biases del entrenamiento: no incluidos en el repositorio
