# aspect-ratio-scaling/preln-muon-lr2e-3-llama-400M-L16-pretrain

## Resumen

El modelo `preln-muon-lr2e-3-llama-400M-L16-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal (causal-LM) de aproximadamente 400 millones de parámetros, entrenado con la librería `olmo-core` del ecosistema OLMo, y almacenado como checkpoint distribuido en bruto ("raw checkpoint"), no como un export listo para `from_pretrained()`.

El nombre del repositorio sugiere una configuración con normalización pre-LayerNorm (`preln`), optimizador Muon (`muon`), una tasa de aprendizaje de 2e-3 (`lr2e-3`), arquitectura tipo Llama (`llama`), 400M de parámetros y 16 capas (`L16`). El prefijo `depthbench` en la ruta de origen apunta a un experimento de estudio sobre profundidad y escalado de arquitecturas, probablemente parte de un trabajo que analiza cómo varía el rendimiento con la profundidad y la relación de aspecto del modelo.

Su relevancia es limitada fuera del contexto de investigación: no es un modelo de producción, no tiene model card con datos de entrenamiento, benchmarks ni licencia declarada, y solo contiene el paso `step7600` del entrenamiento. Resulta útil para reproducibilidad de experimentos, análisis de checkpoints intermedios y estudio de la dinámica de entrenamiento con el optimizador Muon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama con pre-LayerNorm (inferida del nombre; no confirmada en la model card) |
| Parametros totales | ~400M (inferido del nombre; no confirmado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bruto, no cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido nativo de OLMo-core (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, el dataset ni el procedimiento de entrenamiento. Por el nombre del repositorio y la ruta de origen (`depthbench/pretrain-llama-400M-L16-muon-lr2e-3`) se deduce que se trata de un transformer causal de estilo Llama con 16 capas y 400M de parámetros, entrenado desde cero (pretrain) con el optimizador Muon y una tasa de aprendizaje de 2e-3. El uso de `olmo-core` indica que el entrenamiento se realizó con la infraestructura de OLMo, lo que facilita la reproducibilidad y la carga mediante sus utilidades.

El checkpoint corresponde al paso 7600 del entrenamiento. No se especifica el número de tokens procesados, la composición del corpus, ni si se aplicaron fases de ajuste fino supervisado o RLHF/DPO. El repositorio conserva el diseño original del checkpoint distribuido (110 archivos, 1,75 GiB) para permitir la conversión posterior a otros formatos si fuese necesario.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un modelo causal-LM preentrenado.
- Razonamiento y generacion de codigo: no disponible (no se documentan capacidades especificas ni evaluaciones).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Al ser un checkpoint de preentrenamiento intermedio, es probable que no haya recibido alineacion ni instruccion, por lo que su uso conversacional directo es limitado.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el checkpoint con `load_model_and_optim_state()` de OLMo-core para replicar el estado del entrenamiento en el paso 7600 y continuar el estudio de escalado de profundidad.
- Analisis de dinamica de entrenamiento: comparar este checkpoint (Muon, lr 2e-3, 16 capas) con variantes del mismo estudio para evaluar el efecto del optimizador y la tasa de aprendizaje.
- Estudio de la relacion de aspecto y profundidad: el prefijo `aspect-ratio-scaling` y `depthbench` sugieren que el modelo forma parte de un barrido experimental; sirve como punto de comparacion en dichos analisis.
- Base para ajuste fino controlado: partir de un checkpoint preentrenado de 400M para experimentos academicos de fine-tuning con recursos limitados.
- Conversion y publicacion de formatos: usar las utilidades de OLMo-core para convertir el checkpoint distribuido a safetensors o GGUF y facilitar su uso en herramientas estandar.
- Docencia y formacion: ilustrar el flujo completo de entrenamiento y checkpointing con OLMo-core en un modelo de tamano manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~400M de parametros, en fp16/bf16 se requieren aproximadamente 0,8 GB solo para pesos; en fp32, unos 1,6 GB. El checkpoint en bruto incluye estado del optimizador y puede ocupar mas espacio en disco (1,75 GiB).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precision reducida; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: el checkpoint requiere OLMo-core para carga nativa; para inferencia estandar seria necesaria una conversion previa a safetensors y el uso de frameworks como transformers, vLLM o llama.cpp (tras conversion a GGUF). Ollama y TGI no soportan directamente el formato nativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| preln-muon-lr2e-3-llama-400M-L16-pretrain | ~400M | no disponible | no disponible | checkpoint OLMo-core | raw checkpoint, 0 descargas |
| OLMo 1B (AllenAI) | ~1B | 2048 | Apache 2.0 | safetensors, GGUF | publico, ampliamente usado |
| TinyLlama 1.1B | ~1,1B | 2048 | Apache 2.0 | safetensors, GGUF | publico, muy extendido |
| Pythia 410M (EleutherAI) | ~410M | 2048 | Apache 2.0 | safetensors | publico, orientado a investigacion |

La comparacion es aproximada: el modelo de `aspect-ratio-scaling` es un checkpoint de investigacion sin documentacion ni licencia, mientras que las alternativas son modelos publicados con soporte y formatos estandar. No se dispone de datos de rendimiento para comparar capacidades.

## Limitaciones y advertencias

- No es un export de Hugging Face: no se puede cargar con `from_pretrained()`; requiere utilidades de OLMo-core.
- Ausencia total de model card tecnica: sin datos de dataset, tokens de entrenamiento, benchmarks ni evaluaciones de sesgo.
- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier uso en produccion.
- Checkpoint intermedio (paso 7600): no representa necesariamente el mejor estado del entrenamiento ni un modelo finalizado.
- Probable falta de alineacion (sin SFT/RLHF documentado): riesgo elevado de respuestas incoherentes o inapropiadas en uso conversacional.
- Riesgo de alucinacion no evaluado.
- Idiomas y cobertura linguistica desconocidos.
- Repositorio sin descargas ni interaccion: sin comunidad ni soporte.
- El nombre del modelo sugiere configuracion experimental; no debe tratarse como una version estable de Llama.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr2e-3-llama-400M-L16-pretrain
- Repositorio OLMo-core (referencia de la libreria): no disponible en la informacion proporcionada
- Paper o blog del estudio `depthbench` / `aspect-ratio-scaling`: no disponible en la informacion proporcionada
