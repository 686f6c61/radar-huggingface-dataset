# Code0000/qwen3.8-next-flash-iqr-v4-control-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un paquete de vectores de control (control vectors) para el modelo `qwen3.8-next-flash-iqr-v4`, orientado a su uso con el runtime Radiance. Los vectores de control son direcciones de activacion que se suman a las representaciones internas del modelo durante la inferencia (activation steering) para modificar su comportamiento sin reentrenar los pesos. El autor, Code0000, publica un bundle multi-dominio con separacion por fases (fase de razonamiento y fase de respuesta) bajo licencia Apache 2.0.

El artefacto principal es `qwen3.8-next-flash-iqr-v4_universal.bin`, que actua sobre las capas 16 a 21 del modelo objetivo, con un enrutador de dominio en la capa 20 y una guarda de subespacio para entradas fuera de distribucion. Se distribuye tambien como `control-vector.gguf` acompanado de `control-vector.json` para su carga desde la configuracion de Radiance.

La relevancia es acotada pero concreta: el autor reporta una mejora media de +2,36 puntos porcentuales en una evaluacion de siete dominios frente al modelo sin modificar, a costa de un aumento del 1,6 % en tokens generados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB, por lo que debe tratarse como un artefacto experimental de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) para un transformer objetivo; no es un modelo autonomo |
| Parametros totales | 911.360 (conteo reportado en safetensors; corresponde a los tensores del bundle, no a un LLM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo `qwen3.8-next-flash-iqr-v4`) |
| Tipos de cuantizacion | GGUF para el fichero `control-vector.gguf`; binario nativo `.bin` para Radiance |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, `.bin` (nativo de Radiance) y JSON de configuracion |
| Modelo objetivo | `qwen3.8-next-flash-iqr-v4` |
| Perfil | `universal` |
| Banda de steering | Capas 16 a 21 |
| Capa de enrutador | Capa 20 (enrutador lineal de dominio + guarda de subespacio OOD) |
| `think_end_id` | -1 |
| `alpha_think` | 0,085 |
| `alpha_answer` | 0,024 |

## Arquitectura y entrenamiento

El bundle implementa activation steering clasico: en lugar de modificar los pesos del modelo, se calculan direcciones en el espacio de activaciones que, sumadas con un coeficiente alpha durante el forward pass, empujan el comportamiento hacia un estilo o dominio deseado. En este caso el autor aplica una separacion por fases: un coeficiente distinto para la fase de razonamiento (`alpha_think` = 0,085) y para la fase de respuesta (`alpha_answer` = 0,024), de modo que el efecto es mas intenso durante el pensamiento y mas suave en la salida final. El valor `think_end_id` = -1 indica que no se ha configurado un token de cierre de razonamiento especifico.

La innovacion declarada es el enrutamiento por dominio en la capa 20: un enrutador lineal selecciona el subconjunto de vectores adecuado segun el dominio detectado, con una guarda de subespacio que reduce la interferencia en entradas fuera de distribucion. La banda de actuacion se limita a las capas 16 a 21, lo que concentra la intervencion en la parte media del modelo. No se detallan en la informacion disponible el dataset de calibracion, el numero de tokens usados para estimar las direcciones ni si hubo optimizacion con RLHF o DPO; estos datos deben considerarse no disponibles.

## Capacidades

- Modificacion del estilo de respuesta del modelo objetivo, con mejora reportada en WildBench (anti-slop / estilo) de +14,02 pp.
- Mejora de seguimiento de instrucciones en IFEval (+12,50 pp) con reduccion de tokens del 5,1 %.
- Mejora ligera en GPQA (+5,00 pp) en la fase de razonamiento.
- Reduccion del 25,3 % en tokens en tareas de tool calling (BFCL), aunque con caida de 5,00 pp en precision.
- Enrutamiento por dominio con guarda OOD para limitar efectos colaterales.
- Separacion de coeficientes entre fase de razonamiento y fase de respuesta.
- No anade capacidades nuevas al modelo base: no aporta vision, audio ni tool calling propio; solo modula el comportamiento existente.
- Capacidades multilingues: no disponibles (dependen del modelo objetivo).

## Casos de uso

- Ajuste de estilo en asistentes conversacionales: aplicar el perfil `universal` sobre `qwen3.8-next-flash-iqr-v4` para reducir respuestas genericas o "slop" en produccion, apoyandose en la mejora de +14,02 pp en WildBench sin reentrenar el modelo.
- Cumplimiento de instrucciones en pipelines de extraccion: usar el vector en tareas donde el formato de salida es critico, aprovechando la mejora de +12,50 pp en IFEval y la reduccion de tokens, lo que abarata la inferencia.
- Razonamiento cientifico asistido: emplear la fase de pensamiento con `alpha_think` = 0,085 en consultas de dominio tecnico, donde se reporta +5,00 pp en GPQA.
- Reduccion de coste en tool calling: en escenarios donde la latencia y el coste por token pesan mas que la precision estricta, el recorte del 25,3 % en tokens de BFCL puede compensar la caida de 5,00 pp, siempre que se valide en el dominio concreto.
- Experimentacion en interpretabilidad: usar el bundle como caso de estudio de activation steering con enrutador por capas y separacion de fases, comparando el comportamiento con y sin vector sobre el mismo modelo base.
- Despliegue con Radiance: integrar `control-vector.gguf` y `control-vector.json` en la configuracion YAML del runtime para servir el modelo modulado sin tocar los pesos originales, lo que permite alternar perfiles en caliente.
- Filtrado de respuestas cortas de seguridad: el control Short-QA mantiene 1,0000 de puntuacion con y sin vector, por lo que puede usarse como salvaguarda sin degradar el comportamiento base en respuestas breves.

## Benchmarks y rendimiento

Evaluacion de siete dominios reportada por el autor, comparando el perfil `universal` con el modelo sin modificar:

| Dominio | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (seguimiento de instrucciones) | 0,6000 | 0,7250 | +12,50 pp | 920,5 | 873,5 | -5,1 % |
| GPQA (ciencia de posgrado) | 0,3000 | 0,3500 | +5,00 pp | 1.692,3 | 1.672,0 | -1,2 % |
| WildBench (anti-slop / estilo) | 0,2487 | 0,3889 | +14,02 pp | 1.872,8 | 1.848,8 | -1,3 % |
| BFCL (tool calling) | 0,8000 | 0,7500 | -5,00 pp | 258,4 | 192,9 | -25,3 % |
| SimpleQA (fundamento factual) | 0,2000 | 0,1000 | -10,00 pp | 900,1 | 1.155,0 | +28,3 % |
| Agentic-Long (uso de herramientas multi-paso) | 0,0400 | 0,0400 | +0,00 pp | 673,9 | 673,8 | -0,0 % |
| Short-QA Control (puerta de seguridad) | 1,0000 | 1,0000 | +0,00 pp | 35,3 | 37,5 | +6,2 % |
| Media macro | 0,4555 | 0,4791 | +2,36 pp | 907,6 | 922,0 | +1,6 % |

Las metricas completas se incluyen, segun el autor, en `benchmark_summary.json`. No hay comparacion con otros bundles de vectores de control ni con modelos alternativos en la informacion disponible.

## Requisitos de hardware

- El bundle pesa 911.360 parametros y el repositorio ocupa 0,0 GB, por lo que su huella en VRAM es despreciable frente al modelo objetivo.
- El requisito real de VRAM lo determina `qwen3.8-next-flash-iqr-v4`, cuyas especificaciones no estan disponibles en la informacion proporcionada.
- GPU recomendadas: no disponibles para el modelo objetivo; el bundle en si puede cargarse en cualquier GPU que ya sirva el modelo base.
- Despliegue: exclusivamente a traves de Radiance (PR #932 / CAST v3), colocando `control-vector.gguf` y `control-vector.json` en el mismo directorio y apuntando la clave `control-vector` de la configuracion YAML al GGUF.
- No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: el autor reporta un aumento del 1,6 % en tokens generados en la media macro, lo que sugiere un coste de inferencia marginalmente superior; no se aportan cifras absolutas de latencia.

## Comparativa con modelos similares

No se dispone de datos de otros bundles de vectores de control comparables en la informacion proporcionada. A continuacion se compara el efecto del propio bundle frente al modelo objetivo sin modificar:

| Criterio | `qwen3.8-next-flash-iqr-v4` stock | Con bundle `universal` |
|---|---|---|
| Media macro (7 dominios) | 0,4555 | 0,4791 |
| IFEval | 0,6000 | 0,7250 |
| WildBench | 0,2487 | 0,3889 |
| SimpleQA | 0,2000 | 0,1000 |
| BFCL | 0,8000 | 0,7500 |
| Tokens medios | 907,6 | 922,0 |
| Licencia | no disponible | Apache 2.0 |
| Formato | pesos del modelo base | GGUF / `.bin` / JSON |

Alternativas de la misma categoria (bundles de activation steering para modelos abiertos): no disponible.

## Limitaciones y advertencias

- El bundle degrada el fundamento factual: SimpleQA cae de 0,2000 a 0,1000 (-10,00 pp) y el consumo de tokens en ese dominio sube un 28,3 %, lo que indica mayor riesgo de alucinacion y verbosidad en preguntas factuales.
- El tool calling empeora en precision (-5,00 pp en BFCL) pese a generar menos tokens; no es recomendable en pipelines donde la exactitud de la llamada a funcion sea critica.
- En Agentic-Long el rendimiento es practicamente nulo (0,0400) tanto con como sin vector, por lo que el bundle no resuelve el uso de herramientas multi-paso.
- La evaluacion la reporta el propio autor, con 0 descargas y 0 likes; no hay validacion independiente.
- El artefacto esta ligado a un unico modelo objetivo (`qwen3.8-next-flash-iqr-v4`) y a un unico runtime (Radiance); no es portable a otros modelos ni frameworks sin recalibracion.
- `think_end_id` = -1 implica que no se ha definido token de fin de razonamiento, lo que puede limitar la separacion de fases en modelos con modo thinking explicito.
- Idiomas soportados: no disponibles; el comportamiento multilingue depende enteramente del modelo base.
- Licencia Apache 2.0 permite uso comercial del bundle, pero el modelo objetivo puede tener su propia licencia que debe verificarse por separado.
- El tamano del repositorio (0,0 GB) y el conteo de parametros (911.360) son coherentes con un conjunto de vectores, no con un modelo desplegable de forma autonoma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Code0000/qwen3.8-next-flash-iqr-v4-control-vectors
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Referencia Radiance PR #932 / CAST v3: no disponible como URL directa en la informacion proporcionada
- `benchmark_summary.json`: incluido en el repositorio, ruta relativa `./benchmark_summary.json`
- Modelo objetivo `qwen3.8-next-flash-iqr-v4`: no disponible como enlace en la informacion proporcionada
