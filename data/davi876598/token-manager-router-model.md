# Davi876598/token-manager-router-model

## Resumen

Token-manager-router-model es un clasificador de texto basado en un encoder DeBERTa-v3-small (141 millones de parametros) desarrollado por Davi876598. Su funcion es leer una peticion de programacion en ingles y predecir el nivel de modelo Claude mas economico que puede resolverla, en una escala ordinal de cuatro niveles (1 Haiku, 2 Sonnet, 3 Opus, 4 Fable). Forma parte del proyecto toben, una herramienta de enrutamiento local de peticiones para Claude Code.

El modelo combina el encoder con 11 cabezas de regresion ordinal que puntuan de 1 a 5 aspectos como alcance, ambiguedad, profundidad de razonamiento, planificacion, contexto necesario, riesgo o dificultad. Una regresion logistica ordinal convierte esas puntuaciones en probabilidades por nivel y se elige el nivel mas bajo cuya probabilidad de ser insuficiente sea como maximo 0,40. La validacion sobre 486 mensajes reporta una tasa de infraenrutamiento de 0,117, sobreenrutamiento de 0,107 y precision de 0,776.

Es relevante porque propone un enfoque ligero y local (0,3 GB de repositorio) para optimizar costes en flujos agenticos con modelos comerciales, evitando enviar peticiones triviales a los niveles mas caros. El modelo esta limitado a peticiones de programacion en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DeBERTa-v3-small con 11 cabezas de regresion ordinal y regresion logistica ordinal |
| Parametros totales | 141 millones (encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (encoder_fp16.pt); no se documentan otras |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (encoder_fp16.pt), joblib (tier_lr.joblib), JSON y tokenizer de Hugging Face |

## Arquitectura y entrenamiento

El modelo se construye sobre microsoft/deberta-v3-small, un encoder transformer con atencion desenredada y embedding de posiciones relativas, afinado para la tarea. Sobre la representacion del encoder se anaden 11 cabezas que predicen puntuaciones ordinales de 1 a 5 para los campos scope, ambiguity, investigation, reasoning depth, planning, context needed, domain expertise, risk, hard to verify, scale y difficulty. Esas puntuaciones esperadas alimentan una regresion logistica ordinal (tier_lr.joblib) que estima P(tier 1..4); la regla de decision selecciona el nivel mas bajo con probabilidad de ser demasiado debil inferior o igual a 0,40.

No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO, algo esperable en un clasificador. Los prompts de entrenamiento incluyen el dataset LMArena Arena Human Preference 140k y DevGPT (Xiao, Treude, Hata y Matsumoto, MSR 2024), ambos bajo CC-BY-4.0. El repositorio conserva versiones anteriores (v1.1 a v1.7) basadas en embeddings de frases, TF-IDF, caracteristicas manuales y puntuaciones del clasificador nvidia/prompt-task-and-complexity-classifier combinadas con regresion logistica multinomial u ordinal.

## Capacidades

- Clasificacion de peticiones de programacion en cuatro niveles de capacidad de modelo (Haiku, Sonnet, Opus, Fable).
- Regresion ordinal multi-campo: estima 11 dimensiones de complejidad de la tarea.
- Enrutamiento local y determinista con umbral configurable (0,40 por defecto) para equilibrar infraenrutamiento y sobreenrutamiento.
- Integracion con Claude Code a traves del paquete pip toben, que descarga el modelo una sola vez.
- Inferencia en CPU o GPU con PyTorch (carga del state dict en fp16 con weights_only=True).
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido; es un clasificador, no un generador.

## Casos de uso

- Enrutamiento de costes en Claude Code: antes de enviar una peticion al modelo principal, toben ejecuta este clasificador y asigna el nivel mas barato con riesgo controlado, reduciendo el gasto en tareas triviales como renombrar variables o corregir un typo.
- Control de presupuesto en pipelines agenticos: en un bucle de varios pasos, el router decide dinamicamente que pasos requieren Opus o Fable y cuales bastan con Haiku o Sonnet, manteniendo la calidad en las fases criticas.
- Filtrado previo en plataformas de desarrollo asistido: clasificar solicitudes entrantes de usuarios para dirigirlas al modelo adecuado segun su complejidad estimada, con una latencia baja al ser un encoder de 141M.
- Analisis de cargas de trabajo: agregar las predicciones de nivel sobre un historico de peticiones para estimar que porcentaje del trafico podria migrarse a modelos mas economicos.
- Investigacion sobre enrutamiento de LLM: servir como linea base reproducible (codigo, datos y versiones v1.1 a v2.1 documentadas) para comparar metodos de clasificacion ordinal aplicados a seleccion de modelos.
- Despliegue en entornos con restricciones de red: al ejecutarse localmente tras una descarga unica, permite enrutar peticiones sin enviar el prompt a un servicio externo de clasificacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son de validacion sobre 486 mensajes:

| Metrica | Valor |
|---|---|
| Precision (accuracy) | 0,776 |
| Tasa de infraenrutamiento | 0,117 |
| Tasa de sobreenrutamiento | 0,107 |
| Tamano de validacion | 486 mensajes |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 para el encoder de 141M, mas overhead de PyTorch; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier RTX o GPU de datacenter (A100, H100) es sobredimensionada para esta carga.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con al menos 1 GB de VRAM libre.
- Opciones de despliegue: PyTorch directo (torch.load con weights_only=True), paquete pip toben, o exportacion a ONNX si se desea; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI (son orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del encoder se espera inferencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| token-manager-router-model (este) | 141M (encoder) | No disponible | Clasificacion ordinal de complejidad para enrutamiento Claude | MIT | Hugging Face, pip toben |
| nvidia/prompt-task-and-complexity-classifier | No disponible | No disponible | Clasificacion de tarea y complejidad de prompt | No disponible | Hugging Face (usado como feature extractor en v1.4-v1.7) |
| microsoft/deberta-v3-small | 141M | 512 tokens (segun documentacion del modelo base) | Modelo base encoder, sin cabezas de tarea | MIT | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa peticiones de programacion en ingles; no se ha validado en otros idiomas ni dominios.
- Precision de validacion de 0,776 sobre 486 mensajes: existe un 11,7% de infraenrutamiento, es decir, peticiones enviadas a un nivel insuficiente, con el coste de calidad que ello implica.
- Los archivos v1.x son pickles de joblib/scikit-learn que pueden ejecutar codigo al cargarse; solo deben cargarse si se confia en el repositorio. La version v2.1 usa torch.load con weights_only=True para el encoder.
- El modelo no genera texto ni resuelve tareas: solo asigna un nivel; cualquier evaluacion de calidad depende del sistema enrutado.
- La longitud de contexto del encoder no esta documentada en la ficha; debe consultarse la del modelo base DeBERTa-v3-small.
- Licencia MIT permisiva para uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre sesgos derivados de los datasets de entrenamiento (LMArena y DevGPT).
- Repositorio con solo 23 descargas y 2 likes: ecosistema de validacion muy reducido y sin soporte comunitario contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davi876598/token-manager-router-model
- Repositorio toben: https://github.com/davistrash425-source/toben
- Documentacion de datos de entrenamiento: https://github.com/davistrash425-source/toben/blob/main/history/DATA.md
- Historial de versiones: https://github.com/davistrash425-source/toben/tree/main/history
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Clasificador de complejidad de NVIDIA: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier
