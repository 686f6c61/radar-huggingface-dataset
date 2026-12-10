# aspect-ratio-scaling/blockattnres-muon-lr2e-3-llama-400M-L32-pretrain

## Resumen

El modelo `blockattnres-muon-lr2e-3-llama-400M-L32-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros, con 32 capas (L32), entrenado con el optimizador Muon y una tasa de aprendizaje de 2e-3, dentro de un estudio sobre escalado de proporciones (aspect ratio scaling) y variantes de atención con conexiones residuales por bloques (block attention residuals). El nombre del checkpoint sugiere una arquitectura tipo Llama con modificaciones experimentales en el bloque de atención.

El artefacto publicado no es un modelo listo para usar con `from_pretrained()`, sino un checkpoint distribuido en bruto generado con la librería OLMo-core. El repositorio contiene únicamente el paso de entrenamiento `step7600` junto con el tokenizador, sumando 110 archivos y 1,68 GiB. Esto lo sitúa como material de reproducibilidad para investigación, no como un modelo de producción.

Su relevancia es acotada: sirve a quienes investigan recetas de preentrenamiento, optimizadores alternativos a AdamW (Muon) y arquitecturas de atención experimentales a escala pequeña. No hay model card descriptiva, ni licencia declarada, ni idiomas especificados, ni resultados de evaluación publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama con block attention residuals (según el nombre del checkpoint); detalles exactos no disponibles |
| Parametros totales | Aproximadamente 400M (según el nombre del checkpoint); recuento exacto no disponible |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en bruto, no convertido a GGUF ni cuantizado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint distribuido OLMo-core (archivos en bruto, no safetensors estándar de HF); incluye directorio `tokenizer/` |

## Arquitectura y entrenamiento

El nombre del checkpoint indica una arquitectura basada en Llama con 32 capas y alrededor de 400M de parámetros, incorporando una variante denominada "blockattnres" (block attention residuals), que presumiblemente modifica la forma en que las conexiones residuales se combinan con la salida de los bloques de atención. No se dispone de la model card técnica que describa en detalle esta modificación, por lo que su formulación exacta no está disponible.

El entrenamiento se realizó con OLMo-core, usando el optimizador Muon con tasa de aprendizaje 2e-3. El checkpoint publicado corresponde al paso 7600, lo que sugiere un preentrenamiento de duración corta o un experimento controlado dentro de un barrido de hiperparámetros (el prefijo "aspect-ratio-scaling" apunta a un estudio sobre proporciones de arquitectura). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto causal: el modelo está entrenado como `causal-lm`, por lo que su capacidad principal es la predicción del siguiente token.
- Razonamiento y código: no hay evaluación publicada que confirme capacidades específicas en matemáticas, código o razonamiento multi-paso.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Uso como checkpoint base: puede servir como punto de partida para fine-tuning experimental dentro del ecosistema OLMo-core.

## Casos de uso

- Reproducción de experimentos de preentrenamiento: cargar el checkpoint con `load_model_and_optim_state()` de OLMo-core para continuar el entrenamiento o comparar curvas de pérdida frente a variantes con y sin block attention residuals.
- Estudio del optimizador Muon: analizar el efecto de una tasa de aprendizaje de 2e-3 con Muon en un modelo de 400M y 32 capas, comparándolo con recetas basadas en AdamW.
- Investigación sobre escalado de proporciones: usar el checkpoint como punto de referencia en barridos de aspect ratio (relación profundidad-anchura) dentro del mismo proyecto.
- Ablación de arquitectura de atención: evaluar el impacto de las conexiones residuales por bloques en métricas de validación frente a un Llama estándar del mismo tamaño.
- Conversión y publicación posterior: transformar el checkpoint en bruto a safetensors estándar de Hugging Face para facilitar su distribución y uso con `transformers`.
- Fine-tuning downstream exploratorio: adaptar el modelo a tareas concretas (clasificación, generación de dominio) siempre que se resuelva primero la licencia y el formato de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 400M de parámetros, en fp16 se requieren aproximadamente 0,8 GB solo para pesos; en fp32, unos 1,6 GB. A ello hay que sumar memoria para activaciones y caché KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precisión reducida; para entrenamiento o carga del checkpoint completo con estado del optimizador, se recomienda una GPU de 24 GB o superior (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares, una vez convertido a un formato estándar.
- Opciones de despliegue: el checkpoint en bruto requiere OLMo-core para cargarse; para inferencia práctica sería necesario convertirlo a safetensors y usar `transformers`, vLLM o llama.cpp tras la conversión a GGUF. Ollama y TGI no son compatibles directamente con el formato actual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| blockattnres-muon-lr2e-3-llama-400M-L32-pretrain | ~400M | No disponible | No disponible | Checkpoint en bruto OLMo-core | Experimental, sin benchmarks |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community License | Pesos safetensors, ampliamente soportado | Referencia de tamaño similar, con evaluación publicada |
| Qwen2.5 0.5B | 0,49B | 32K | Apache 2.0 | Pesos safetensors, GGUF, vLLM | Alternativa open source con benchmarks |
| SmolLM2 360M | 0,36B | 8K | Apache 2.0 | Pesos safetensors, GGUF | Modelo pequeño con evaluación publicada |

La comparación es orientativa: el checkpoint analizado es un artefacto de investigación sin evaluación ni licencia declarada, por lo que no es directamente equiparable a modelos listos para producción.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint distribuido en bruto que requiere OLMo-core y utilidades específicas para cargarse.
- Licencia no declarada: no se puede asumir uso comercial; es necesario contactar con el autor antes de cualquier despliegue.
- Sin benchmarks ni evaluación: no hay evidencia publicada de calidad, seguridad o sesgos.
- Idiomas no especificados: se desconoce la cobertura lingüística real del tokenizador y del entrenamiento.
- Riesgo de alucinación: inherente a cualquier modelo causal de este tamaño, agravado por la falta de ajuste fino (es un checkpoint de preentrenamiento).
- Contexto desconocido: no se documenta la longitud de contexto soportada, lo que limita su uso en tareas de contexto largo.
- Sesgos: no documentados; al ser un preentrenamiento sin filtrado declarado, es probable que refleje sesgos del corpus utilizado.
- Reproducibilidad parcial: el checkpoint incluye solo el paso 7600 y no los registros de wandb, lo que dificulta reproducir exactamente la curva de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/blockattnres-muon-lr2e-3-llama-400M-L32-pretrain
- Repositorio OLMo-core (librería de carga): no disponible en la información proporcionada
- Paper o blog del proyecto aspect-ratio-scaling: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
