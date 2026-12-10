# aspect-ratio-scaling/mhc-muon-lr1e-2-llama-400M-L28-pretrain

## Resumen

`mhc-muon-lr1e-2-llama-400M-L28-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros, con 28 capas (L28), entrenado desde cero en fase de preentrenamiento. El nombre indica que forma parte de un estudio sobre escalado de proporciones arquitectónicas (aspect ratio scaling) y que emplea el optimizador Muon con una tasa de aprendizaje de 1e-2.

El repositorio no contiene un modelo listo para usar con `from_pretrained()`, sino los ficheros crudos de un checkpoint distribuido generado con OLMo-core, la librería de entrenamiento del Allen Institute for AI. Incluye únicamente el paso `step7600`, el tokenizador y 110 ficheros que suman 2,33 GiB. Está pensado para reproducibilidad y para su posterior conversión, no para despliegue directo.

Su relevancia es acotada: es material de investigación sobre recetas de entrenamiento (optimizador Muon, proporciones de aspecto, profundidad 28) más que un modelo de producción. No hay model card descriptiva, ni licencia declarada, ni idiomas especificados, ni resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), presumiblemente basada en Llama; 28 capas segun el nombre |
| Parametros totales | ~400M (segun el nombre del repositorio) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint crudo, sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (no safetensors ni GGUF estandar); requiere `load_model_and_optim_state()` |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo Llama con 28 capas y en torno a 400 millones de parámetros. El nombre del repositorio codifica la receta experimental: `mhc` (probablemente una variante de configuración de cabezas o de proporciones), `muon` como optimizador (Muon es un optimizador de segundo orden aproximado para matrices, alternativo a AdamW), `lr1e-2` como tasa de aprendizaje y `L28` como número de capas. El prefijo del autor, `aspect-ratio-scaling`, sugiere que el experimento estudia cómo escalar conjuntamente profundidad, anchura y número de cabezas.

El entrenamiento se realizó con OLMo-core y el checkpoint corresponde al paso 7600. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de SFT, RLHF o DPO. Tampoco se detalla ninguna innovación técnica adicional más allá del uso del optimizador Muon y de la configuración de proporciones de aspecto.

## Capacidades

- Generación de texto causal autoregresiva (objetivo `causal-lm`).
- No se documentan capacidades específicas de razonamiento, código o matemáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- No se documentan modos especiales (thinking mode, visión, audio).
- Al ser un checkpoint de preentrenamiento sin ajuste, sus capacidades prácticas son las de un modelo base sin alineación.

## Casos de uso

- Reproducción de experimentos de escalado: cargar el checkpoint con `load_model_and_optim_state()` de OLMo-core para continuar el entrenamiento o comparar recetas con y sin optimizador Muon.
- Estudio del optimizador Muon: analizar la dinámica de entrenamiento a `lr=1e-2` frente a AdamW en un transformer de 400M y 28 capas.
- Investigación sobre proporciones de aspecto: usar este modelo como punto de comparación en estudios que varían la relación profundidad/anchura.
- Base para fine-tuning experimental: partir de un checkpoint preentrenado de 400M para probar técnicas de ajuste en entornos con recursos limitados.
- Conversión y publicación de pesos: transformar el checkpoint crudo a safetensors para su uso con librerías estándar (transformers, vLLM), como paso previo a evaluación.
- Docencia y formación: ilustrar el flujo completo de entrenamiento con OLMo-core y el manejo de checkpoints distribuidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 0,8 GB solo para pesos, más memoria para activaciones y KV cache (dependiente de la longitud de contexto, no documentada).
- VRAM estimada en FP32: aproximadamente 1,6 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en precisión reducida; para entrenamiento o carga del checkpoint completo con estados del optimizador se recomienda una GPU de 24 GB o superior (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y similares, una vez convertido a un formato estándar.
- Opciones de despliegue: no hay pesos en formato estándar; para usarlo con vLLM, llama.cpp, Ollama o TGI sería necesaria una conversión previa desde el checkpoint de OLMo-core.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mhc-muon-lr1e-2-llama-400M-L28-pretrain | ~400M | no disponible | no disponible | Checkpoint crudo OLMo-core |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Pesos safetensors, amplia adopción |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Pesos safetensors, suite de investigación |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | Pesos safetensors, uso directo |

La comparación con TinyLlama, Pythia y SmolLM es solo orientativa por tamaño: los tres son modelos publicados con pesos listos para usar, licencia clara y documentación de evaluación, mientras que este checkpoint carece de todo ello. No se dispone de datos de rendimiento para comparar numéricamente.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint distribuido crudo que requiere utilidades de OLMo-core para cargarse.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido.
- No hay model card descriptiva: se desconocen datos de entrenamiento, composición del corpus e idiomas.
- Al ser un modelo base sin alineación, es esperable un riesgo elevado de alucinación y de generar contenido inapropiado; no se han aplicado salvaguardas documentadas.
- Sesgos conocidos: no documentados, pero previsibles los del corpus de preentrenamiento, que se desconoce.
- Limitaciones de contexto e idioma: no disponibles.
- Solo incluye el paso 7600; no hay checkpoints intermedios ni versión final publicada.
- El nombre sugiere un experimento de investigación, no un modelo validado; conviene tratarlo como material de reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/mhc-muon-lr1e-2-llama-400M-L28-pretrain
- OLMo-core (librería de entrenamiento): https://github.com/allenai/OLMo-core
- Optimizador Muon (referencia): https://github.com/KellerJordan/Muon
