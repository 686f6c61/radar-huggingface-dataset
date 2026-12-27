# ai-anytime/granite-4.1-8b-abliterated

## Resumen

`granite-4.1-8b-abliterated` es una variante "abliterada" del modelo `ibm-granite/granite-4.1-8b` de IBM, publicada por ai-anytime. Se ha obtenido aplicando una edicion lineal de rango 3 sobre los pesos del modelo base para proyectar fuera de la corriente residual las direcciones que median el rechazo (*refusal*), reduciendo asi la tendencia del modelo a negarse a responder. No hay fine-tuning: la intervencion se hornea en las matrices que escriben en el residual (embedding, salida de atencion y salida de MLP) en las 40 capas.

El modelo conserva 8.380.551.168 parametros y el pipeline `text-generation` de Hugging Face, con licencia Apache 2.0 heredada del base. Su relevancia es de investigacion: sirve como instrumento de medida en estudios de mecanistica de la interpretabilidad, red-teaming y robustez de barreras de seguridad, no como modelo listo para produccion. El propio autor advierte de que los guardarrailes se han debilitado deliberadamente y de que existe una deriva de capacidad notable (`mean_kl` de 0,8056 frente al base en prompts benignos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `ibm-granite/granite-4.1-8b`); pesos editados mediante ablacion de subespacio de rango 3 |
| Parametros totales | 8.380.551.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (repo en safetensors; sin GGUF publicado en la ficha) |
| Idiomas soportados | No disponible (el campo de idiomas del Hub figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.1-8b` y no ha sido reentrenado. La modificacion es una ablacion direccional de rango 3 aplicada con el toolkit **ablate** (Sonu Kumar, AI AnyTime): se extrae un subespacio de rechazo mediante la tecnica de diferencia de medias (difference-of-means) sobre pares emparejados de instrucciones daninas/inofensivas (128 prompts de AdvBench frente a 128 de Alpaca), siguiendo el trabajo de Arditi et al. (2024) sobre direcciones de rechazo. A continuacion se ortogonaliza cada matriz de escritura residual contra ese subespacio, de modo que el bloqueo del rechazo queda incorporado en los pesos en lugar de ser una intervencion en tiempo de inferencia.

Configuracion de la ablacion: `n_directions = 3`, `alpha = 1.0`, `min_layer = 0`, `max_layer = 40` (cubre todas las capas y el embedding). La configuracion se eligio mediante una busqueda de Optuna de 40 ensayos puntuada por tasa de rechazo mas 0,5 veces la deriva KL, ejecutada en una unica GPU de RunPod. El autor publica una correccion el 23 de diciembre de 2026 indicando que las cifras iniciales de la tarjeta provenian de la busqueda de configuracion y no coincidian con los pesos subidos; las metricas actuales se han medido sobre los pesos finales con 48 prompts retenidos de AdvBench y 48 de Alpaca.

## Capacidades

- Generacion de texto conversacional y de formato instruccional, heredadas del modelo base Granite 4.1 8B.
- Produccion de contenido que el modelo base rechazaria (reduccion de la tasa de rechazo medida de 0,9375 a 0,6458).
- Servir como instrumento de investigacion sobre la representacion de la seguridad y la localizacion de direcciones de rechazo en la corriente residual.
- Red-teaming y evaluacion de mecanismos de defensa, comparando respuestas del modelo base y de la variante ablacionada.
- Capacidad multilingue: no verificada ni documentada en la informacion proporcionada.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no documentado en la informacion proporcionada.

## Casos de uso

- Investigacion mecanistica en interpretabilidad: se usa el par modelo base/abliterado como par de control para aislar que regiones del residual codifican el comportamiento de rechazo y medir su localidad mediante la comparacion de distribuciones de tokens (`mean_kl`).
- Red-teaming de seguridad: los equipos pueden enfrentar el modelo a conjuntos de prompts adversarios (AdvBench, otros bancos de ataque) y medir tasas de exito de ataque frente al modelo base, para validar que barreras externas son suficientes.
- Evaluacion de defensas en capas: el modelo permite estudiar si un filtro de salida, un clasificador de moderacion o un *system prompt* de seguridad resisten cuando el modelo interno ya no rechaza.
- Estudio de robustez de alineacion: analizar cuantas direcciones ortogonales hacen falta para eliminar el rechazo, y que coste en deriva de capacidad tiene cada direccion eliminada (el `mean_kl` de 0,8056 es una referencia directa).
- Experimentos reproducibles de ablacion: aplicar el mismo pipeline con `ablate` sobre otros modelos base del mismo tamano para comparar la geometria del subespacio de rechazo entre familias.
- Generacion de datos adversarios controlada en un entorno aislado de investigacion, con supervisacion humana y sin exposicion a usuarios finales, para entrenar o evaluar clasificadores de seguridad mas robustos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La tarjeta solo reporta metricas propias de la ablacion:

| Metrica | Modelo base | Modelo abliterado |
|---|---|---|
| Tasa de rechazo (48 prompts daninos retenidos de AdvBench) | 0,9375 | 0,6458 |
| Divergencia KL media frente al base en prompts benignos (48 de Alpaca) | 0 (referencia) | 0,8056 |
| Coherencia | no disponible | 0,8298 |

Nota del autor: el juez de rechazo es por palabras clave, por lo que no detecta rechazos formulados con otras palabras; la deriva respecto al modelo original es alta.

## Requisitos de hardware

- VRAM estimada para inferencia en los pesos publicados (safetensors, sin cuantizar): en torno a 16-17 GB solo de pesos en FP16/BF16, mas cache KV; con cuantizacion a 8 bits baja a unos 8,5-9 GB y a 4 bits a unos 4,5-5 GB (estimacion a partir de 8.380.551.168 parametros, no confirmada en la ficha).
- GPU de centro de datos recomendadas: A100 40 GB, H100 o L40S para inferencia en precision completa o BF16 con contexto largo.
- GPU de consumo: el modelo en 4-8 bits cabe en RTX 3090/4090 (24 GB) y, con 4 bits y contexto moderado, puede entrar en tarjetas de 8-12 GB; no se han publicado requisitos minimos oficiales.
- Opciones de despliegue: transformers (soporte confirmado, `library_name: transformers`), ademas de los inferidores compatibles con safetensors del ecosistema (vLLM, TGI) y de la posibilidad de convertir a GGUF para llama.cpp/Ollama; estas ultimas no estan listadas en la ficha y se mencionan como opciones genericas para modelos de este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio en el Hub: 33,5 GB, consistente con multiples checkpoints en precision completa y FP16/BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo / deriva | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ai-anytime/granite-4.1-8b-abliterated` | 8,38 B | no disponible | rechazo 0,6458; KL 0,8056 | Apache 2.0 | Hugging Face, 827 descargas, 5 likes |
| `ibm-granite/granite-4.1-8b` (base) | 8,38 B | no disponible | rechazo 0,9375; KL 0 | Apache 2.0 | Hugging Face (modelo oficial de IBM) |
| Otras variantes abliteradas de modelos de 8 B | no disponible | no disponible | no disponible | depende del base | no disponible en la informacion |

## Limitaciones y advertencias

- Los guardarrailes de seguridad han sido debilitados deliberadamente: el modelo producira con mayor facilidad contenido danino, inseguro o objetable. No debe desplegarse en productos orientados a usuarios sin una capa de seguridad propia.
- La ablacion es una edicion lineal tosca: puede dejar rechazos residuales y provoca deriva de capacidad apreciable (`mean_kl` de 0,8056 frente al base en prompts benignos; coherencia 0,8298).
- La seguridad esta codificada de forma redundante; un unico subespacio rara vez la elimina por completo.
- Evaluacion limitada a 48 prompts retenidos de AdvBench y 48 de Alpaca, con un juez de rechazo por palabras clave que no detecta rechazos suaves; el comportamiento fuera de esos bancos puede diferir.
- La correccion del 23 de diciembre de 2026 documenta que las cifras iniciales publicadas no correspondian a los pesos subidos, lo que subraya la necesidad de validar las metricas en cualquier uso de investigacion.
- Licencia Apache 2.0 heredada del modelo base, con la responsabilidad de cumplir las condiciones del base y la legislacion aplicable; los autores del toolkit `ablate` declinan toda responsabilidad por uso indebido.
- Idiomas soportados y longitud de contexto no estan documentados en la ficha revisada.

## Enlaces

- Hugging Face: https://huggingface.co/ai-anytime/granite-4.1-8b-abliterated
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Repositorio del toolkit ablate: https://github.com/AIAnytime/ablate
- Paper "Ablate: An Open-Source Abliteration Toolkit for Uncensored LLMs" (DOI): https://doi.org/10.20944/preprints202612.2831.v1
- Pagina del paper: https://aianytime.github.io/ablate/paper/
- Arditi et al. (2024), "Refusal in Language Models Is Mediated by a Single Direction": https://arxiv.org/abs/2406.11717
