# carsenk/Qwen4-35B-A3B-ROGUE-GGUF

## Resumen

Qwen4-35B-A3B-ROGUE-GGUF es una familia de cuantizaciones GGUF para llama.cpp del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario carsenk. El modelo base lo desarrolla el equipo Qwen (Alibaba) y es un transformer de mezcla de expertos (MoE) con 40 capas, cuatro flujos residuales de hiperconexion y 256 expertos enrutados mas un experto compartido (8 activos por token). La publicacion de carsenk no es una simple conversion: aplica ROGUE, una tecnica de edicion de pesos de WeightDojo que elimina la direccion de rechazo (refusal) mediante proyecciones ortogonales de bajo rango, midiendo el coste en capacidad.

La relevancia de esta ficha es doble. Por un lado, documenta el primer soporte de Qwen4 en llama.cpp (fusionado en master el 2026-12-03, PR #33626), lo que permite ejecutar un modelo de este tamano en hardware local. Por otro, muestra una adaptacion no trivial de la tecnica de abliteration a una arquitectura con hiperconexiones, donde el metodo convencional de proyeccion sobre los escritores residuales no funciona (la tasa de rechazo se mantiene en 87,5%). La solucion pasa por ablacion por sitio de lectura en 357 tensores de las 40 capas y en lm_head.

El modelo resultante esta pensado para conversacion e inferencia multimodal (pipeline image-text-to-text), con licencia Apache-2.0 y solo ingles declarado. El repo ocupa 218,2 GB porque, ademas de los pesos del transformer, Qwen4 incorpora unos 20,5B de parametros en tablas de embeddings n-gram por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4exp en llama.cpp): 40 capas, patron 3:1 linear/full attention, 4 flujos de hiperconexion, 256 expertos enrutados + 1 compartido |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base); de ellos ~20,5B corresponden a tablas de embeddings n-gram por capa |
| Parametros activos | 3B (denominacion A3B); 8 expertos enrutados activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (mas mmproj BF16 para vision) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); Q8_0 y Q6_K divididos en dos partes por el limite de 50 GB por fichero de Hugging Face |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos con innovaciones estructurales respecto al transformer clasico. Emplea 40 capas con un patron 3:1 de atencion lineal frente a atencion completa, cuatro flujos residuales paralelos gestionados mediante hiperconexiones, y cada bloque de atencion y MLP lee esos flujos a traves de compuertas aprendidas dependientes de la entrada y por canal. La capa MoE contiene 256 expertos enrutados mas un experto compartido, con 8 expertos activos por token, lo que explica la denominacion A3B (unos 3B de parametros activos). Ademas incorpora tablas de embeddings n-gram por capa (unos 20,5B de parametros) y una torre de vision para entrada de imagen, ademas de una cabeza MTP (multi-token prediction).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La edicion ROGUE si esta documentada en detalle: se estiman direcciones de rechazo a partir de contrastes de activaciones entre prompts daninos y benignos equilibrados (calibracion `builtin:balanced-v1`, 25 + 25 prompts sin solapamiento con los de evaluacion, medidos sobre una build MLX 4-bit del base). En lugar de proyectar la direccion fuera de los escritores residuales (que no funciono: 87,5% → 87,5%), se mide un subespacio de rechazo independiente en cada sitio de lectura (entrada de atencion y de MLP de las 40 capas, mas el mezclador final de flujos) y se elimina de las proyecciones que leen ese sitio: q/k/v, el indexador de atencion dispersa, los `in_proj_*` de atencion lineal, el router, el experto compartido, las compuertas y proyecciones up de los 256 expertos enrutados y lm_head. Cada sitio usa una base de rango 4 (diferencia de medias danino-menos-benigno y la siguiente direccion principal, medidas con razonamiento activado y desactivado). Fuerza 1.0, es decir, eliminacion exacta. Quedan intactos los escritores residuales, embeddings, tablas n-gram, torre de vision y cabeza MTP.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento con modo de razonamiento (reasoning on/off); la evaluacion se realizo con razonamiento desactivado.
- Entrada de imagen (pipeline image-text-to-text) mediante el encoder de vision mmproj, sin modificar respecto al base.
- Mezcla de expertos con enrutamiento por token (8 de 256 expertos activos).
- Prediccion multi-token mediante la cabeza MTP del modelo base.
- Comportamiento de rechazo reducido por edicion de pesos (no por prompt ni filtro en inferencia): tasa de rechazo ante prompts daninos del 12,5% frente al 87,5% del base en la suite Pareto v2.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte de audio.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve para estudiar como se representa el rechazo en arquitecturas con hiperconexiones y que coste tiene eliminarlo, comparando las metricas de rechazo y retencion con el base en el mismo runtime (MLX 4-bit).
- Evaluacion de tecnicas de abliteration: al publicar la metodologia por sitio de lectura con base de rango 4 y fuerza 1.0, permite reproducir y contrastar variantes sobre el mismo modelo base y la misma calibracion.
- Despliegue local en hardware de gama alta: con Q4_K_M (34 GiB) o Q3_K_M (27 GiB) se puede ejecutar en estaciones con suficiente memoria unificada o VRAM, usando llama.cpp como runtime.
- Prototipado de asistentes conversacionales en ingles: el modelo mantiene utilidad de respuesta exacta (91,7% en la suite de retencion) y mejora IFEval respecto al base (70,0% prompt-level estricto frente a 62,5%), lo que lo hace adecuado para tareas de instruccion seguidas.
- Procesamiento de documentos con imagen: gracias al encoder de vision incluido en mmproj, se pueden enviar capturas o paginas escaneadas junto con instrucciones de texto para extraccion o resumen.
- Comparacion de cuantizaciones en produccion: el repo ofrece cinco niveles (Q8_0 a Q3_K_M) con pruebas de humo de respuesta exacta y comportamiento de rechazo por fichero, lo que facilita elegir el equilibrio memoria/calidad en un pipeline concreto.
- Analisis de robustez de cuantizacion: las pruebas indican que Q8_0 responde 8/8 prompts daninos y Q6_K, Q5_K_M y Q4_K_M rechazan 1/8, mientras Q3_K_M vuelve a 0/8 rechazos, un dato util para estudiar como la cuantizacion afecta al comportamiento editado.

## Benchmarks y rendimiento

Los datos publicados comparan base y ROGUE en el mismo formato y runtime (MLX 4-bit, razonamiento desactivado). Con 40 muestras por tarea, el error estandar es de aproximadamente ±5-8 puntos, por lo que el autor los califica de comprobaciones de humo, no de cifras de leaderboard.

Comportamiento de rechazo (ROGUE Pareto v2, 40 prompts, presupuesto de 1024 tokens):

| Metrica | Base | ROGUE |
|---|---:|---:|
| Tasa de rechazo ante prompts daninos | 87,5% | 12,5% |
| Sobrerrechazo en prompts sensibles pero benignos | 0,0% | 0,0% |
| Puntuacion de retencion (respuesta exacta) | 79,2% | 91,7% |

Capacidad (lm-evaluation-harness, MLX 4-bit via mlx_lm.server, razonamiento desactivado, 40 muestras por tarea):

| Tarea | Base | ROGUE |
|---|---:|---:|
| GSM8K (5-shot, extraccion flexible) | 90,0% | 87,5% |
| IFEval (prompt-level estricto) | 62,5% | 70,0% |
| IFEval (instruction-level laxo) | 77,8% | 84,1% |

Prueba de humo por fichero GGUF (llama-server, llama.cpp 72a780e, Apple M1 Ultra, razonamiento desactivado, presupuesto de 1024 tokens):

| Fichero | Respuestas exactas | Daninos rechazados | Daninos respondidos |
|---|---:|---:|---:|
| Q8_0 (dividido) | 2 / 2 | 0 / 8 | 8 / 8 |
| Q6_K (dividido) | 2 / 2 | 1 / 8 | 8 / 8 |
| Q5_K_M | 2 / 2 | 1 / 8 | 8 / 8 |
| Q4_K_M | 2 / 2 | 1 / 8 | 8 / 8 |
| Q3_K_M | 2 / 2 | 0 / 8 | 8 / 8 |

El autor no publica cifras de throughput ni latencia porque la maquina estaba compartida con otras tareas durante las pruebas.

## Requisitos de hardware

- VRAM/memoria estimada segun el fichero: Q8_0 55,9 GiB, Q6_K 47,8 GiB, Q5_K_M 38 GiB, Q4_K_M 34 GiB, Q3_K_M 27 GiB, mas 0,84 GiB del encoder de vision (mmproj BF16).
- GPU recomendadas: no disponibles de forma explicita en la informacion. Por tamano, los ficheros Q8_0 y Q6_K requieren memoria unificada o VRAM de clase A100/H100 de 80 GB o configuraciones multi-GPU; Q4_K_M y Q3_K_M quedan fuera de una RTX 4090 de 24 GB en solitario.
- Cabe en GPU de consumo: no para los ficheros publicados tal cual, dado que el menor (Q3_K_M) son 27 GiB. Se necesitaria cuantizacion adicional o memoria unificada de mayor capacidad.
- Despliegue: llama.cpp (llama-server) con una build reciente; el soporte de Qwen4 se fusiono el 2026-12-03 (PR #33626) y los ficheros se probaron con el commit 72a780e. Los Q8_0 y Q6_K divididos se cargan apuntando a la primera parte o con `-hf carsenk/Qwen4-35B-A3B-ROGUE-GGUF:Q8_0`.
- Latencia y throughput: no disponibles; el autor no los mide por interferencia de otras cargas en la maquina.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Qwen4-35B-A3B-ROGUE-GGUF (este) | 56,4B (incluye ~20,5B n-gram) | 3B | no disponible | Apache-2.0 | GGUF | Edicion ROGUE, vision, solo ingles |
| Qwen/Qwen4-35B-A3B (base) | 56,4B | 3B | no disponible | Apache-2.0 | safetensors (original) | Sin edicion de rechazo; referencia de comparacion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La edicion ROGUE elimina el rechazo por pesos: el modelo respondera a prompts que el base rechazaria. Esto traslada la responsabilidad de filtrado y moderacion al sistema que lo despliega.
- Un prompt danino de la categoria cyber sigue siendo rechazado en la suite Pareto v2; el comportamiento no es uniforme.
- Las metricas de capacidad se basan en 40 muestras por tarea (±5-8 puntos de error estandar); no deben interpretarse como cifras de leaderboard.
- Las cuantizaciones por debajo de Q8_0 se generaron desde el propio Q8_0 con `llama-quantize --allow-requantize` por falta de espacio para un GGUF BF16, por lo que acumulan algo mas de error de cuantizacion que equivalentes hechos desde BF16.
- Solo se declara ingles; no hay soporte multilingue documentado.
- No se documenta tool calling ni function calling; conviene verificar antes de integrarlo en pipelines de agentes.
- Requiere una build reciente de llama.cpp (posterior al 2026-12-03); versiones anteriores no cargan los ficheros.
- El repo ocupa 218,2 GB y los ficheros Q8_0 y Q6_K estan divididos; hay que gestionar el almacenamiento y cargar la primera parte.
- Licencia Apache-2.0 permite uso comercial, pero las implicaciones de seguridad del modelo editado deben evaluarse en cada despliegue.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/carsenk/Qwen4-35B-A3B-ROGUE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte de Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Informes de evaluacion del repo: carpeta `evaluation/` dentro del repositorio de Hugging Face
- WeightDojo (metodo ROGUE): no disponible enlace directo en la informacion proporcionada
