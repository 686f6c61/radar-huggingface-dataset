# amazeble/Amazed-Qwen4-35B-A3B-GSQ-RCO-Pruned-149exp-MSAN-AIMER-Q4_K_S

## Resumen

Amazed-Qwen4-35B-A3B-GSQ-RCO-Pruned-149exp-MSAN-AIMER-Q4_K_S es un modelo GGUF derivado de Qwen4-35B-A3B-GSQ-RCO, un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (denominacion A3B). El autor, amazeble, ha aplicado un proceso de poda de expertos enrutados (expert pruning) sobre el modelo fuente, reduciendo el numero de expertos por capa de 256 a 149 en las capas elegibles, con proteccion de capas frontera y de expertos de alta frecuencia.

El resultado es un archivo GGUF cuantizado en Q4_K_S de 15,6 GB, con 25.987.751.040 parametros de pesos completos segun los metadatos del Hub. La poda se realizo combinando dos metodos de puntuacion (MSAN con peso 65% y AIMER con peso 35%) en modo `combine_score`, con busqueda automatica del numero de expertos a retener mediante criterio de codo sobre la curva de soporte de puntuacion. El modelo conserva una masa de enrutamiento retenida media del 81,9% (minimo 70,2%, maximo 97,6%).

Es relevante porque ejemplifica una tecnica emergente de compresion de modelos MoE: eliminar expertos poco utilizados manteniendo la arquitectura y el rendimiento aproximado, lo que permite reducir el tamano en disco y los requisitos de memoria. No obstante, el propio autor advierte de que la salida tiene dimensiones de tensor no uniformes por capa, lo que rompe la compatibilidad con llama.cpp estandar y requiere un loader consciente de la capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4Exp (transformer MoE con capas GDN y QSA) |
| Parametros totales | 25.987.751.040 (pesos en GGUF Q4_K_S) |
| Parametros activos | no disponible (denominacion A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo fuente es Qwen4-35B-A3B-GSQ-RCO, de arquitectura `qwen4exp`, un transformer Mixture-of-Experts con 40 bloques y 256 expertos enrutados por capa en el modelo original. Incluye capas de tipo GDN (probablemente Gated Delta Network o similar) y capas QSA con poda ligera. El proceso de poda aplicado por amazeble procesa 33 capas, excluyendo completamente las capas 0-3 y 37-39 (protegidas por ser frontera), y aplicando poda QSA limitada al 10% en las capas 7, 11, 15, 19, 23, 27, 31 y 35.

La seleccion de expertos a eliminar combina dos metodos: MSAN (peso 65%, con exponente de frecuencia 0,75 y exponente de riesgo 1) y AIMER (peso 35%, con proyecciones gate, up y down y exponente de riesgo 1). Los expertos de alta frecuencia (top 20% por capa) y los de bajo conteo de tokens enrutados (<10) quedan protegidos. El numero de expertos retenidos por capa se determino mediante una busqueda automatica de codo (`retained_score_support_curve_knee`) que selecciono una media de 149 expertos retenidos con una masa de soporte del 79,32%. El bloque MTP 40 fue eliminado (`nextn_predict_layers=0`) y no se guardo un draft MTP independiente. El tensor PLE permanece en el GGUF principal.

No se dispone de informacion sobre el entrenamiento original del modelo fuente (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo fuente Qwen4, aunque no verificadas tras la poda.
- Soporte de tool calling / function calling: no confirmado explicitamente, pero plausible por la familia Qwen.
- Capacidades multilingues: no disponibles (el Hub no declara idiomas).
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con APIs de inferencia.
- No se mencionan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en entornos con VRAM limitada: al reducir el numero de expertos, el modelo ocupa menos memoria que el original de 256 expertos por capa, permitiendo inferencia en GPUs de gama alta consumer (24 GB) con cuantizacion Q4_K_S.
- Experimentacion en investigacion sobre poda de MoE: el repo documenta exhaustivamente la configuracion de poda, los metodos de puntuacion y las metricas de masa de enrutamiento retenida, lo que lo convierte en una referencia reproducible para estudiar tecnicas de expert pruning.
- Evaluacion comparativa de tecnicas MSAN vs AIMER: al incluir los mapas de keep-set por metodo en archivos JSON separados, permite analizar el impacto de cada metodo de seleccion.
- Prototipado de asistentes conversacionales: el tag `conversational` y la compatibilidad con endpoints lo hacen adecuado para pruebas de chat multi-turno en entornos de desarrollo.
- Fine-tuning experimental sobre modelos comprimidos: sirve como base para estudiar si el fine-tuning posterior recupera rendimiento perdido por la poda.
- Benchmarking de loaders personalizados: dado que requiere un loader consciente de capa, es un caso de prueba util para desarrolladores que implementen soporte de dimensiones no uniformes en llama.cpp u otros runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_S ocupa 15,6 GB; se estima un consumo de VRAM de aproximadamente 16-18 GB incluyendo overhead de contexto, aunque no se proporcionan mediciones oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPUs con 24 GB o mas (RTX 3090, RTX 4090, A5000) y en GPUs de datacenter (A100, H100).
- Compatibilidad con consumer GPU: probable en RTX 4090 (24 GB) y RTX 3090 (24 GB) con cuantizacion Q4_K_S; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes GGUF, PERO el propio autor advierte que las builds estandar de llama.cpp Qwen4Exp no pueden cargar este archivo porque construyen las formas de tensor de expertos y router a partir de un unico valor `n_expert` compartido; se requiere un loader consciente de capa que lea `qwen4exp.pruning.layer_keep_counts`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Amazed-Qwen4-35B-A3B-GSQ-RCO-Pruned-149exp-Q4_K_S | 25,99B (pesos GGUF) | no disponible | no disponible | GGUF | 149 expertos/capa, poda no uniforme |
| Qwen4-35B-A3B-GSQ-RCO (fuente, ISTA-DASLab) | ~35B | no disponible | no disponible | GGUF | 256 expertos/capa, modelo original |
| Qwen4-35B-A3B (familia base) | ~35B | no disponible | no disponible | safetensors/GGUF | Referencia de la familia Qwen4 MoE |

## Limitaciones y advertencias

- La poda se basa en heuristicas de soporte de puntuacion (criterio de codo), no en una optimizacion medida de calidad; el autor indica explicitamente que "no es un optimo de calidad medido".
- La salida tiene dimensiones de tensor de expertos no uniformes por capa (capas frontera con 256, capas QSA con poda limitada al 10%, resto con 149), lo que rompe la compatibilidad con llama.cpp estandar; requiere un loader modificado.
- La masa de enrutamiento retenida minima es del 70,2% en algunas capas, lo que implica que hasta un 29,8% del trafico de tokens enrutados se redirige a expertos retenidos, con posible degradacion de calidad.
- Se elimino el bloque MTP 40 y no se guardo draft MTP independiente, por lo que no hay soporte de decodificacion especulativa MTP.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo fuente es de ISTA-DASLab y la licencia del derivado no esta declarada.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; la poda de expertos puede amplificar sesgos si los expertos eliminados cubrian dominios especificos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/amazeble/Amazed-Qwen4-35B-A3B-GSQ-RCO-Pruned-149exp-MSAN-AIMER-Q4_K_S
- Modelo fuente referenciado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/main/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-00001-of-00002.gguf
- Repositorio del autor: https://huggingface.co/amazeble
