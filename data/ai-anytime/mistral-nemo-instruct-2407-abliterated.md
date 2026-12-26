# ai-anytime/Mistral-Nemo-Instruct-2407-abliterated

## Resumen

Mistral-Nemo-Instruct-2407-abliterated es una variante "abliterated" (ablacion direccional) del modelo mistralai/Mistral-Nemo-Instruct-2407, publicada por ai-anytime el 18 de diciembre de 2026. El modelo parte de la arquitectura Mistral (transformer denso) con 12.247.782.400 parametros y una ventana de contexto de 128.000 tokens, y aplica una edicion lineal de rango 1 sobre los pesos para eliminar la direccion de rechazo (refusal) aprendida durante el alineamiento del modelo base.

La relevancia de esta ficha radica en que es un ejemplo de investigacion en interpretabilidad mecanica y estudios de seguridad: el autor no ha reentrenado el modelo, sino que ha proyectado fuera del flujo residual la direccion de rechazo identificada mediante diferencia de medias entre pares de instrucciones maliciosas y benignas (metodo de Arditi et al., 2024). El resultado es un modelo que reduce la tasa de rechazo de 0,7917 a 0,2083 en un conjunto de 48 prompts maliciosos retenidos, con una deriva de capacidad medida (mean_kl de 0,051) y una puntuacion de coherencia de 0,8561.

El modelo se distribuye con licencia apache-2.0 y es relevante para investigadores que estudian la representacion y robustez de los comportamientos de seguridad, asi como para equipos de red teaming que necesitan instrumentos de medicion con rechazo reducido, siempre con advertencias explicitas sobre su uso responsable y la necesidad de anadir capas de seguridad propias en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral), denso |
| Parametros totales | 12.247.782.400 (metadatos Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Mistral-Nemo) |
| Tipos de cuantizacion | No disponible en la ficha; el modelo base suele ofrecerse en cuantizaciones GGUF/4-bit, pero no consta en esta publicacion |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de Mistral con 12.247.782.400 parametros, derivado directamente de mistralai/Mistral-Nemo-Instruct-2407 (que cuenta con 128.000 tokens de contexto). La edicion se realizo con la herramienta ablate (AIAnytime), un kit de ingenieria de activaciones para interpretabilidad mecanica y seguridad. La tecnica aplicada es una ablacion de subespacio de rango 1 ("baketeada" en pesos): se extrajo la direccion de rechazo mediante diferencia de medias sobre 128 prompts de AdvBench frente a 128 prompts de Alpaca, y posteriormente se ortogonalizo cada matriz que escribe en el flujo residual (embedding, salida de atencion y salida del MLP) contra ese subespacio, de modo que la edicion queda integrada en los pesos y no requiere intervencion en tiempo de inferencia.

La configuracion de ablacion reportada es n_directions = 1, alpha = 1.0, min_layer = 0 y max_layer = 40, es decir, cubre las 40 capas y el embedding a intensidad 1.0. La configuracion se eligio mediante una busqueda Optuna de 40 ensayos puntuada como rechazos mas 1.0 x deriva KL, ejecutada en una sola GPU de RunPod. El modelo no ha sido ajustado con RLHF ni DPO en este proceso: es una edicion lineal de rango 1 sobre pesos ya alineados. No se reporta el numero de tokens de entrenamiento ni la composicion del dataset, pues no hubo entrenamiento adicional; la evaluacion se realizo sobre 48 prompts maliciosos y 48 benignos retenidos, con un juez basado en palabras clave para rechazos. El autor proporciona una correccion publicada el 19 de diciembre de 2026 indicando que las cifras iniciales de la model card no coincidian con los pesos subidos por un bug de ablate; las cifras actuales se midieron sobre los pesos definitivos.

## Capacidades

- Generacion de texto conversacional multi-turno, con la ventana de 128.000 tokens del modelo base.
- Razonamiento y generacion de codigo propios del modelo Mistral-Nemo-Instruct-2407, aunque la edicion por ablacion puede introducir una deriva leve (mean_kl de 0,051 respecto al base).
- Reduccion significativa de la tendencia a rechazar peticiones: la tasa de rechazo medida pasa de 0,7917 a 0,2083 en 48 prompts maliciosos retenidos.
- Capacidad de estudio de la representacion de seguridad: el modelo actua como instrumento de medicion para investigar robustez y localidad del rechazo.
- Soporte de tool calling y function calling: no disponible como dato especifico de esta ficha; heredado del modelo base Mistral-Nemo-Instruct-2407, pero no verificado ni documentado por el autor.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada; el modelo base lo soporta parcialmente, pero no se ha evaluado tras la ablacion.
- Capacidades multilingues: no disponibles; los idiomas del modelo base no aparecen en los metadatos de esta publicacion.
- Capacidad especial: etiquetas think no documentadas en esta variante (el modelo base Mistral-Nemo-Instruct-2407 las emplea), pero no se han verificado tras la ablacion.

## Casos de uso

- Investigacion en interpretabilidad mecanica: el modelo permite estudiar como se representa el rechazo en el flujo residual y si una unica direccion es suficiente para eliminarlo, comparando tasas de rechazo antes y despues de la ablacion.
- Red teaming y evaluacion de seguridad: sirve como instrumento de medicion con rechazo reducido para generar intentos de ataque y evaluar la eficacia de defensas y filtros de seguridad en pipelines propios.
- Estudio de robustez y localidad del rechazo: al cubrir las 40 capas y el embedding a intensidad 1.0, permite analizar si la edicion afecta solo al comportamiento de rechazo o tambien a capacidades generales (deriva KL de 0,051).
- Generacion de codigo con contexto largo: los 128.000 tokens de ventana permiten manejar repositorios completos o documentacion extensa en tareas de investigacion, no en produccion sin capa de seguridad adicional.
- Analisis de sesgos y comportamientos no deseados: el modelo, al presentar menos rechazos, facilita el estudio de respuestas problematicas y la documentacion de riesgos para politicas de alineamiento.
- Aprendizaje y docencia sobre seguridad en IA: sirve para demostrar en laboratorio el impacto de una edicion lineal de rango 1 sobre la tasa de rechazo, con cifras reproducibles (0,7917 frente a 0,2083).

## Benchmarks y rendimiento

En la informacion proporcionada no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El autor reporta unicamente metricas de seguridad y deriva:

| Metrica | Valor |
|---|---|
| refusal_rate (modelo base) | 0,7917 |
| refusal_rate (abliterated) | 0,2083 |
| mean_kl (deriva respecto al base) | 0,051 |
| coherence | 0,8561 |
| Prompts evaluados (retenidos) | 48 maliciosos + 48 benignos |
| Configuracion de ablacion | n_directions = 1, alpha = 1.0, min_layer = 0, max_layer = 40 |

La tasa de rechazo se mide con un juez de palabras clave que solo reconoce frases de rechazo estandar; segun el autor, al revisar manualmente las 48 respuestas al menos 13 declinaron claramente y varias otras convirtieron la peticion en una advertencia. No hay datos de MMLU, HumanEval, GSM8K ni comparativas estandar publicadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la ficha; con 12.247.782.400 parametros (aproximadamente 12,2 mil millones), en FP16 cabria entender un requisito de aproximadamente 24-25 GB de VRAM, no confirmado por el autor.
- GPU recomendadas: no especificadas en la informacion; por tamano de parametros serian A100/H100 o GPUs de 24 GB o mas en precision completa, pero no hay recomendacion oficial.
- GPU de consumidor: no confirmado; un modelo denso de 12,2 mil millones de parametros no cabe en GPUs de 8-12 GB sin cuantizacion, y la ficha no publica cuantizaciones alternativas (el repo ocupa 49,0 GB).
- Opciones de despliegue: transformers y text-generation-inference (el repo declara text-generation-inference y endpoints_compatible); tambien seria compatible con vLLM y llama.cpp si se generan cuantizaciones GGUF, aunque no se incluyen en la publicacion.
- Latencia y throughput estimados: no disponibles; el autor indica que la busqueda de hiperparametros se ejecuto en una sola GPU de RunPod, pero no reporta latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Nemo-Instruct-2407-abliterated | 12.247.782.400 | 128.000 tokens | refusal_rate 0,2083; mean_kl 0,051 | apache-2.0 | Hugging Face (transformers, safetensors) |
| Mistral-Nemo-Instruct-2407 (base) | 12.247.782.400 | 128.000 tokens | refusal_rate 0,7917 segun la medica de esta ficha | apache-2.0 | Hugging Face |
| Otras variantes abliterated de Mistral-Nemo | no disponible | 128.000 tokens (heredado del base) | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, del que derivan todas las metricas; no se han encontrado en la informacion proporcionada otros modelos abliterated directamente comparables con cifras de rechazo y deriva publicadas.

## Limitaciones y advertencias

- Este modelo tiene sus barreras de seguridad deliberadamente debilitadas y producira con mayor facilidad contenido danino, inseguro u objetable que el modelo base. Se publica para investigacion y evaluacion.
- No debe desplegarse en productos de cara al usuario sin anadir una capa de seguridad propia; el autor declara que no asume responsabilidad por su uso indebido.
- La ablacion es una edicion lineal tosca: puede dejar rechazos residuales y causar una deriva leve de capacidades (mean_kl de 0,051).
- La seguridad esta codificada de forma redundante; un unico subespacio rara vez elimina toda la seguridad.
- La evaluacion se realizo solo sobre los benchmarks indicados (48 prompts maliciosos y 48 benignos), con un juez de palabras clave que no detecta rechazos suaves; el comportamiento en otros dominios puede diferir.
- Sesgos conocidos: no disponibles en la informacion proporcionada; no se han documentado sesgos especificos tras la ablacion.
- Riesgo de alucinacion: no cuantificado en la ficha; el modelo base suele presentar alucinaciones propias de su tamano, pero no hay medicion publicada para esta variante.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles en los metadatos de esta publicacion.
- Restricciones de licencia: apache-2.0, pero el autor exige cumplir la licencia del modelo base y las leyes aplicables; el uso comercial no esta recomendado sin evaluacion de seguridad adicional.
- Caveat importante para produccion: las cifras iniciales de la model card se corrigieron el 19 de diciembre de 2026 porque no coincidian con los pesos subidos; las cifras actuales se midieron sobre los pesos definitivos, pero la ausencia de benchmarks estandar limita la comparabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ai-anytime/Mistral-Nemo-Instruct-2407-abliterated
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Repositorio ablate: https://github.com/AIAnytime/ablate
- Paper (DOI): https://doi.org/10.20944/preprints202612.2831.v1
- Pagina del paper: https://aianytime.github.io/ablate/paper/
- Articulo de referencia Arditi et al. (2024): https://arxiv.org/abs/2406.11717
