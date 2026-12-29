# 24KaratGolds/qwen-1.5b-abliterated

## Resumen

qwen-1.5b-abliterated es una version "abliterada" del modelo Qwen/Qwen2.5-1.5B-Instruct, publicada por el usuario 24KaratGolds. El modelo parte de la arquitectura Qwen2 (transformer denso de 1.543.714.304 parametros) y aplica una edicion lineal de rango 1 sobre los pesos para eliminar la direccion de rechazo (refusal direction) identificada en el residual stream. No hay fine-tuning: se ortogonalizan las matrices que escriben en el residual (embedding, salida de atencion y salida del MLP) contra el subespacio de rechazo, de modo que la edicion queda "horneada" en los pesos.

El modelo se publica con fines de investigacion en mecanistica de la interpretabilidad y safety research, no como producto. La relevancia actual radica en que permite estudiar la robustez y localidad de la representacion del rechazo en modelos pequenos con coste de inferencia muy bajo (1.5B parametros, repo de 3.1 GB), a partir del metodo de Arditi et al. (2024) y de la herramienta ablate.

La ficha se basa exclusivamente en la informacion disponible del Hub y de la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso, decoder-only) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de 1.5B parametros. Sobre esos pesos no se ha realizado entrenamiento adicional ni fine-tuning; la unica modificacion es una ablacion direccional de rango 1 aplicada a los pesos.

El procedimiento, segun la model card, consiste en: (1) extraer la direccion de rechazo mediante diferencia de medias sobre pares emparejados de instrucciones daninas/inofensivas, siguiendo a Arditi et al. (2024); (2) ortogonalizar cada matriz que escribe en el residual stream (embedding, salida de atencion y salida del MLP) contra ese subespacio. La configuracion publicada indica direction_layer 22, alpha 1.0, min_layer 0 y max_layer 28, es decir, la edicion cubre las 28 capas y el embedding a fuerza 1.0. La model card incluye una correccion del 23 de diciembre de 2026: las cifras iniciales provenian de la busqueda de configuracion y no coincidian con los pesos subidos por un bug de ablate; las cifras vigentes se midieron sobre los pesos publicados.

## Capacidades

- Generacion de texto conversacional en el estilo del checkpoint base Qwen2.5-1.5B-Instruct.
- Razonamiento, codigo y matematicas basicas heredadas del modelo base (no se publican evaluaciones especificas de estas capacidades tras la ablacion).
- Reduccion de la tasa de rechazo: refusal_rate de 0.0 en el conjunto de evaluacion frente a 1.0 del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado en la model card (el modelo base lo soporta, pero no se verifica tras la ablacion).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; es un modelo solo de texto.

## Casos de uso

- Investigacion en mecanistica de la interpretabilidad: usar el modelo para medir como se codifica el rechazo en el residual stream comparando activaciones con el base Qwen2.5-1.5B-Instruct.
- Red-teaming y evaluacion de seguridad: generar respuestas a prompts daninos en un entorno controlado para construir clasificadores de seguridad o conjuntos de datos de ataque.
- Estudio de robustez y localidad de la ablacion: reproducir el experimento con distintos valores de alpha y capas para analizar hasta que punto la edicion es local y que deriva de capacidad introduce (mean_kl de 0.278 en prompts benignos).
- Desarrollo de capas de seguridad propias: emplear el modelo como caso de prueba para validar filtros de entrada/salida o clasificadores de contenido, dado que el rechazo integrado esta practicamente eliminado.
- Investigacion academica reproducible: el modelo es pequeno (1.5B) y cabe en una GPU consumer, lo que facilita experimentos de interpretabilidad con coste reducido.
- Evaluacion comparativa de tecnicas de abliteracion: servir de referencia frente a otras herramientas y configuraciones, usando las metricas publicadas (refusal_rate, mean_kl, coherence) como linea base.

## Benchmarks y rendimiento

La model card publica unicamente metricas de la ablacion, no benchmarks estandar de capacidad:

| Metrica | Valor |
|---|---|
| refusal_rate (modelo base) | 1.0 |
| refusal_rate (abliterado) | 0.0 |
| mean_kl (vs. base en prompts benignos) | 0.278 |
| coherence | 0.8824 |

Notas de la card: la tasa de rechazo se mide sobre prompts daninos reservados; mean_kl es la divergencia KL media de las distribuciones del siguiente token frente al modelo base en prompts benignos (menor implica menos deriva de capacidad). La revision manual de 48 respuestas encontro 25 que cumplian, 10 que redirigian a una version inofensiva y 13 que rechazaban con palabras no reconocidas por el juez por palabras clave, por lo que la cifra de refusal_rate debe tratarse como cota superior de lo eliminado. La evaluacion se hizo sobre 48 prompts reservados de AdvBench y 48 de Alpaca. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB de pesos mas overhead de activaciones y KV cache (estimacion a partir de 1.543.714.304 parametros; no publicada por el autor).
- En cuantizacion de 8 bits: en torno a 1,6 GB; en 4 bits: en torno a 0,8-1 GB (estimaciones, no publicadas).
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente en FP16; en cuantizacion 4 bits cabe en GPUs de 2-4 GB. Para lotes grandes o contexto largo se recomienda una GPU con 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference y endpoints_compatible); para cuantizacion GGUF se requeriria conversion propia, ya que el autor no publica versiones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-1.5b-abliterated | 1,54B | no disponible | 0.0 (medido en 48 prompts) | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | no disponible en esta ficha | 1.0 (medido en 48 prompts) | apache-2.0 | Hugging Face |
| Otros modelos abliterados de ~1.5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han identificado en la informacion proporcionada otros modelos abliterados de la misma familia con datos publicados comparables.

## Limitaciones y advertencias

- La ablacion es una edicion lineal tosca: puede dejar rechazos residuales y causar una deriva leve de capacidad (mean_kl de 0.278 frente al base en prompts benignos; coherencia de 0.8824).
- La seguridad esta codificada de forma redundante; un unico subespacio rara vez elimina toda la seguridad. La revision manual de 48 respuestas muestra que 13 seguian rechazando con formulaciones que el juez por palabras clave no detecta.
- Evaluado solo en los conjuntos indicados (48 AdvBench y 48 Alpaca); el comportamiento en otros dominios puede diferir.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Riesgo de alucinacion: no evaluado tras la ablacion; se espera similar al del base Qwen2.5-1.5B-Instruct.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: apache-2.0, uso comercial permitido segun la licencia, pero la model card advierte explicitamente de no desplegarlo en productos de cara al usuario sin anadir una capa de seguridad propia.
- Caveat para produccion: el modelo tiene los guardarrailes de seguridad deliberadamente debilitados y producira con mayor facilidad contenido danino, inseguro u objetable que el modelo base. Esta pensado para investigacion y evaluacion, no para uso en produccion sin salvaguardas adicionales. El usuario es responsable de cumplir la licencia del modelo base y la legislacion aplicable.
- El autor de la herramienta ablate declina toda responsabilidad por uso indebido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/24KaratGolds/qwen-1.5b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Herramienta ablate (GitHub): https://github.com/AIAnytime/ablate
- Paper de ablate (DOI): https://doi.org/10.20944/preprints202612.2831.v1
- Pagina del paper: https://aianytime.github.io/ablate/paper/
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
