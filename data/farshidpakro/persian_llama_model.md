# Farshidpakro/Persian_Llama_Model

## Resumen

Persian_Llama_Model es un modelo de lenguaje causal en persa (farsi) desarrollado por Farshidpakro y publicado en Hugging Face el 28 de diciembre de 2026. Se basa en la arquitectura LLaMA (transformer decoder-only) y se ha entrenado desde cero sobre un corpus exclusivamente en persa, con el objetivo de especializar toda su capacidad en patrones linguisticos persas en lugar de repartirla entre multiples idiomas.

El modelo se publica como modelo base (base language model): no ha recibido ajuste por instrucciones ni fine-tuning conversacional supervisado, por lo que su uso principal es como punto de partida para investigacion en PLN persa, preentrenamiento adicional y fine-tuning especifico de dominio. El repositorio ocupa 1,2 GB y contiene pesos en safetensors compatibles con la libreria transformers.

Es relevante ahora porque los modelos compactos especializados en idiomas con menos recursos, como el persa, permiten experimentar y desplegar en hardware modesto sin depender de modelos multilingues mucho mayores. Conviene senalar una discrepancia de documentacion: la model card indica "aproximadamente 500 millones de parametros", mientras que los metadatos del Hub registran 307.954.688 parametros en los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en LLaMA (llama-for-causal-lm) |
| Parametros totales | 307.954.688 segun metadatos del Hub; la model card declara "aproximadamente 500 millones" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; la model card usa fp16 en el ejemplo de inferencia) |
| Idiomas soportados | Persa (farsi, codigo `fa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia de arquitecturas LLaMA: un transformer decoder-only para modelado autorregresivo del lenguaje, que predice el siguiente token a partir de los tokens previos. La configuracion compacta (del orden de 300 a 500 millones de parametros segun la fuente) esta pensada como base ligera para experimentacion en persa. No se documentan innovaciones tecnicas adicionales como atencion lineal, decodificacion especulativa o modulos hibridos.

El entrenamiento se realizo desde cero con la libreria Hugging Face Transformers y PyTorch, sobre un corpus textual exclusivamente persa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; por tanto, esos datos se consideran no disponibles. Tampoco se aplico instruction tuning ni fine-tuning conversacional supervisado. El autor menciona una precision cercana a 1,0 sobre los datos de entrenamiento, cifra que el propio autor advierte que corresponde al conjunto de entrenamiento y no debe interpretarse como precision verificada en datos no vistos.

## Capacidades

- Generacion de texto en persa mediante modelado autorregresivo del lenguaje.
- Aprendizaje de vocabulario, gramatica, estructuras oracionales y relaciones contextuales del persa, segun la model card.
- Base para preentrenamiento adicional y fine-tuning en tareas o dominios especificos del persa.
- No dispone de instruction tuning ni de ajuste conversacional: no esta disenado para seguir instrucciones de forma fiable.
- Sin soporte documentado de tool calling, function calling ni comportamiento de agente.
- Sin capacidades multimodales (vision, audio) documentadas.
- Capacidad multilingue no disponible: el entrenamiento es exclusivamente en persa.

## Casos de uso

- Investigacion en modelado del lenguaje en persa: el modelo sirve como linea base compacta para estudiar perplexidad, vocabulario y estructuras gramaticales del persa en entornos academicos con recursos limitados.
- Preentrenamiento continuado (continued pretraining): al ser un modelo base entrenado solo en persa, puede seguir entrenandose con corpus adicionales (legal, medico, periodistico) para adaptarlo a dominios concretos.
- Fine-tuning para clasificacion o etiquetado de texto persa: partiendo de los pesos base se pueden anadir cabeceras de clasificacion para tareas como analisis de sentimiento o deteccion de temas en noticias persas.
- Generacion de texto persa en experimentos controlados: el ejemplo de la model card muestra generacion libre con muestreo (temperatura 0,7, top_p 0,9), util para prototipos de completado de texto en persa.
- Base para desarrollar un asistente conversacional en persa: requiere una fase posterior de instruction tuning o SFT, ya que el modelo actual no sigue instrucciones de forma fiable.
- Experimentacion docente y de laboratorio: con unos 300 millones de parametros y safetensors, es viable ejecutarlo en una unica GPU de consumo para practicas de carga de modelos, tokenizacion y generacion con Transformers.
- Evaluacion comparativa de tokenizadores y arquitecturas LLaMA aplicadas a alfabetos no latinos, como el arabe-persa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia de rendimiento es la precision cercana a 1,0 reportada por el autor sobre los datos de entrenamiento, que no constituye una evaluacion valida de generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,6 GB solo para pesos (307.954.688 parametros a 2 bytes); con cache KV y overhead del runtime, del orden de 1 a 2 GB para secuencias moderadas. Si se toma la cifra de 500 millones de la model card, serian unos 1 GB solo en pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, con holgura, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: Hugging Face Transformers (metodo documentado en la model card), text-generation-inference (el repo incluye el tag text-generation-inference) y endpoints compatibles del Hub. No se documentan conversiones a GGUF ni soporte verificado en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Farshidpakro/Persian_Llama_Model | 307.954.688 (Hub) / ~500M (model card) | No disponible | Persa | Apache 2.0 | Modelo base, sin instruction tuning, entrenado desde cero |
| Modelos LLaMA pequenos de Meta | No disponible en esta ficha | No disponible | Multilingue | Licencia propia de Meta | No comparables directamente por licencia y datos no verificados aqui |
| Otros modelos persas open source | No disponible | No disponible | Persa | No disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos verificados de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Al ser un modelo base sin instruction tuning, no seguira instrucciones de forma fiable y puede generar texto incompleto o repetitivo.
- Riesgo de alucinacion y de errores gramaticales o factuales en las salidas, segun admite la propia model card.
- La precision cercana a 1,0 reportada corresponde a los datos de entrenamiento; no hay evaluacion independiente de generalizacion.
- Discrepancia entre el tamano declarado en la model card (aproximadamente 500 millones) y los parametros de los pesos en el Hub (307.954.688); conviene verificar la configuracion real antes de planificar recursos.
- Solo soporta persa; no hay capacidades multilingues documentadas.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con contexto largo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre un corpus persa no especificado, pueden existir sesgos derivados de la composicion del dataset.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; aun asi, el modelo no esta listo para produccion conversacional sin fine-tuning previo.
- Repositorio con muy poca traccion (76 descargas, 1 like) y publicado pocos dias antes de esta ficha; no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Farshidpakro/Persian_Llama_Model
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
