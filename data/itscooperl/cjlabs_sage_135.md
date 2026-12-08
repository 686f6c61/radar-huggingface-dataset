# itscooperl/CJLabs_Sage_135

## Resumen

CJLabs_Sage_135 es un adaptador LoRA publicado por el usuario itscooperl sobre el modelo base unsloth/SmolLM2-135M. Se trata, por tanto, de un ajuste fino mediante PEFT (Parameter-Efficient Fine-Tuning) de un modelo transformer decoder-only de muy pequeno tamano (135 millones de parametros en el modelo base), orientado a generacion de texto y uso conversacional segun las etiquetas del repositorio.

El adaptador pesa 4.884.480 parametros segun los datos reales del archivo safetensors, lo que corresponde unicamente a los pesos entrenados del LoRA y no al modelo completo. El modelo base, SmolLM2-135M de Hugging Face (empaquetado por Unsloth), esta pensado para entornos con recursos muy limitados, prototipado rapido y experimentacion educativa.

La relevancia de esta ficha es limitada: el repositorio no incluye model card sustantiva (el README es la plantilla por defecto con marcadores "More Information Needed"), no declara licencia, idiomas ni datos de entrenamiento, y no cuenta con descargas ni evaluaciones publicadas. Debe tratarse como un experimento personal de ajuste fino, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M) con adaptador LoRA/PEFT |
| Parametros totales | 4.884.480 (pesos del adaptador LoRA); modelo base de 135M de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base SmolLM2-135M; el autor no la declara) |
| Tipos de cuantizacion | safetensors (adaptador); se incluye una variante GGUF en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado con PEFT 0.18.1 sobre el checkpoint unsloth/SmolLM2-135M. La arquitectura subyacente es la de SmolLM2-135M: un transformer decoder-only de 135 millones de parametros con atencion causal estandar. El adaptador introduce matrices de bajo rango en determinadas capas, y sus 4,88 millones de parametros entrenables representan una fraccion del modelo base.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos, si hubo RLHF/DPO ni los hiperparametros del ajuste. La model card no documenta el procedimiento, y las etiquetas solo indican el uso de LoRA, transformers y unsloth. No se puede confirmar ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base SmolLM2-135M.
- Uso conversacional segun la etiqueta "conversational" del repositorio, aunque no se documenta el formato de prompt ni la plantilla de chat.
- Capacidad multilingue: no disponible (el autor no la declara).
- Tool calling / function calling: no disponible; no se documenta soporte.
- Razonamiento multi-paso o modo agentico: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado educativo de ajuste fino: sirve para demostrar el flujo completo de entrenamiento LoRA con PEFT y Unsloth sobre un modelo de 135M, util en cursos y talleres donde el coste computacional debe ser minimo.
- Pruebas de concepto en dispositivos de bajos recursos: al partir de un modelo de 135M, puede ejecutarse en CPU o en GPUs integradas para validar pipelines de inferencia antes de escalar a modelos mayores.
- Experimentacion con tecnicas de cuantizacion: la presencia de una variante GGUF permite probar flujos de conversion y despliegue con llama.cpp en entornos sin GPU.
- Generacion de texto muy acotada: tareas de completado corto o respuestas breves en demos internas, siempre con revision humana y sin expectativas de calidad alta.
- Base para comparativas de adaptadores: util como referencia en estudios que comparen distintos LoRA sobre el mismo modelo base.
- Evaluacion de riesgos en modelos pequenos: sirve para analizar como se comportan modelos de 135M en tareas de seguridad, sesgo y alucinacion antes de desplegar sistemas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para el modelo base de 135M; el adaptador LoRA anade unos pocos megabytes.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con PEFT, llama.cpp u Ollama mediante la variante GGUF, y potencialmente vLLM para el modelo base fusionado.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CJLabs_Sage_135 (este) | 4,88M (adaptador) sobre base de 135M | no disponible | no disponible | Hugging Face |
| SmolLM2-135M (base) | 135M | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Modelos de 135M comparables (p. ej., variantes de la familia SmolLM2) | 135M | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Model card practicamente vacia: el README es la plantilla por defecto, sin datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no declarada: no se puede confirmar el uso comercial; debe consultarse la licencia del modelo base antes de cualquier despliegue.
- Riesgo elevado de alucinacion: los modelos de 135M tienen capacidad limitada de razonamiento y factualidad.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos.
- Idiomas no declarados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Sin evaluaciones publicadas: no hay benchmarks que respalden su calidad.
- Cero descargas y un solo like: no hay evidencia de uso comunitario ni validacion externa.
- No apto para produccion sin una evaluacion exhaustiva previa.

## Enlaces

- [Hugging Face: itscooperl/CJLabs_Sage_135](https://huggingface.co/itscooperl/CJLabs_Sage_135)
- [Modelo base: unsloth/SmolLM2-135M](https://huggingface.co/unsloth/SmolLM2-135M)
- [Paper de referencia sobre impacto ambiental: Lacoste et al. (2019)](https://arxiv.org/abs/1910.09700)
