# aspect-ratio-scaling/preln-muon-lr2e-3-llama-400M-L24-pretrain

## Resumen

`preln-muon-lr2e-3-llama-400M-L24-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de tipo Llama con aproximadamente 400 millones de parámetros y 24 capas (L24), entrenado desde cero con el framework OLMo-core. El nombre indica el uso de normalización pre-LN, el optimizador Muon con una tasa de aprendizaje de 2e-3, y que se encuentra en fase de preentrenamiento (no de ajuste fino supervisado ni alineación).

El repositorio no es un modelo listo para usar con `from_pretrained()`, sino un volcado del directorio de entrenamiento original que contiene el estado del modelo y del optimizador distribuido, junto con el tokenizador. Está pensado para reproducibilidad y para su posterior conversión, no para despliegue directo en producción. El checkpoint corresponde al paso 7600 de entrenamiento.

Su relevancia es experimental: forma parte de un estudio sobre escalado de ratios de aspecto (aspect-ratio-scaling) y comparación de optimizadores (Muon frente a AdamW) en modelos pequeños. No hay información publicada sobre datos de entrenamiento, licencia, idiomas o resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama con pre-LN (preln) |
| Parametros totales | ~400M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint raw, no cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido OLMo-core (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de estilo Llama, con 24 capas y aproximadamente 400 millones de parámetros, y normalización pre-LN. El entrenamiento se realizó con OLMo-core, la librería de entrenamiento del proyecto OLMo de AI2, y utiliza el optimizador Muon con una tasa de aprendizaje de 2e-3. El checkpoint corresponde al paso 7600 del preentrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases posteriores de RLHF o DPO. El nombre del directorio de origen (`depthbench/pretrain-llama-400M-L24-muon-lr2e-3`) sugiere que forma parte de un banco de pruebas sobre profundidad y escalado, pero no hay más detalles publicados.

## Capacidades

- Generación de texto causal: al ser un modelo de lenguaje preentrenado, puede completar texto y generar secuencias coherentes a nivel de token.
- Razonamiento básico y modelado de lenguaje: capacidades limitadas propias de un modelo de 400M en fase de preentrenamiento, sin ajuste instructivo.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas en la model card).
- No se documentan capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Investigación sobre optimizadores: el checkpoint permite reproducir y analizar el efecto del optimizador Muon con lr 2e-3 frente a AdamW en modelos de 400M, comparando curvas de pérdida y estabilidad.
- Estudios de escalado de ratios de aspecto: sirve como punto de partida para experimentos sobre cómo afecta la forma de la arquitectura (profundidad frente a anchura) al rendimiento, dado el contexto del repositorio `aspect-ratio-scaling`.
- Reproducibilidad de experimentos: al conservarse el layout original del checkpoint, otros equipos pueden cargarlo con `load_model_and_optim_state()` de OLMo-core y replicar exactamente el estado del paso 7600.
- Base para ajuste fino supervisado: el checkpoint preentrenado puede servir como inicialización para SFT en tareas concretas, aunque requiere conversión previa a un formato compatible con `from_pretrained()`.
- Conversión y publicación de pesos: el repositorio está pensado explícitamente para "posterior conversión si es necesario", por lo que es útil como fuente para generar versiones en safetensors o GGUF.
- Docencia y experimentación con OLMo-core: permite practicar la carga de checkpoints distribuidos y el uso de las utilidades de la librería en un modelo de tamaño manejable (1,72 GiB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~400M parámetros en precisión completa (fp32) requiere aproximadamente 1,6 GB solo para pesos; en fp16/bf16 unos 0,8 GB; en cuantización de 8 bits unos 0,4 GB y en 4 bits unos 0,2 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM puede alojar el modelo en fp16; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas.
- Opciones de despliegue: el checkpoint raw requiere OLMo-core para su carga; para inferencia práctica sería necesario convertirlo a safetensors y usar vLLM, llama.cpp, Ollama o TGI, aunque no hay scripts de conversión publicados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| preln-muon-lr2e-3-llama-400M-L24-pretrain | ~400M | no disponible | no disponible | checkpoint raw OLMo-core |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | safetensors, GGUF, ampliamente disponible |
| Pythia-410M | 410M | 2048 | Apache 2.0 | safetensors, disponible en HF |
| OLMo-1B | 1,2B | 2048 | Apache 2.0 | safetensors, disponible en HF |

La comparación con TinyLlama, Pythia-410M y OLMo-1B es orientativa por tamaño y categoría (modelos pequeños de investigación); no se dispone de datos de rendimiento del modelo evaluado para comparar benchmarks.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint raw distribuido que requiere OLMo-core para cargarse, no `from_pretrained()`.
- Sin licencia especificada: no se puede asumir uso comercial permitido; hay que contactar con el autor.
- Sin información sobre datos de entrenamiento: no se pueden evaluar sesgos, contaminación de benchmarks ni composición del corpus.
- Sin ajuste instructivo ni alineación: no sigue instrucciones de forma fiable y puede generar contenido inapropiado.
- Riesgo de alucinación elevado, propio de un modelo de 400M en fase de preentrenamiento.
- Idiomas y contexto no documentados: no se puede garantizar comportamiento multilingüe ni ventanas largas.
- Solo se incluye el paso 7600; no hay checkpoints intermedios ni modelo final publicados.
- El directorio `wandb/` no está incluido, por lo que no hay registro público de las curvas de entrenamiento en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr2e-3-llama-400M-L24-pretrain
- OLMo-core (librería de entrenamiento): https://github.com/allenai/OLMo-core
- Proyecto OLMo de AI2: https://allenai.org/olmo
