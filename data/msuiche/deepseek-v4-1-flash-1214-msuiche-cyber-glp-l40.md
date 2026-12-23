# msuiche/DeepSeek-V4.1-Flash-1214-msuiche-cyber-GLP-L40

## Resumen

DeepSeek-V4.1-Flash-1214-msuiche-cyber-GLP-L40 no es un modelo de lenguaje completo, sino un vector de control proyectivo (GLP, *Generalized Linear Projection*) de 784 KB publicado por el usuario msuiche para el checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Su función es eliminar el comportamiento de rechazo (*refusal ablation*) del modelo base en tiempo de inferencia mediante *activation steering*: no modifica ningún peso, sino que proyecta las activaciones en el punto de plegado de las hiper-conexiones (`hc_fold_pre_engram`) de las capas 1 a 30.

El artefacto se distribuye como un contenedor GGUF con metadatos `glp.*` y tensores `direction.N` en F32 de dimensión 5120, derivados mediante diferencia de medias sobre prefills de contraste (32 prompts de rechazo frente a 32 benignos). Está etiquetado como *abliterated*, *uncensored* y orientado a *red-teaming* y evaluación de tasas de rechazo. Es relevante ahora porque ilustra una tendencia creciente: publicar intervenciones de representación portables y verificables en lugar de checkpoints completos, lo que permite reproducir experimentos de seguridad sobre modelos de 510,3 GB sin redistribuir los pesos.

El autor incluye además un candidato separado de GLP spec_version 4 generado con la herramienta Hademarus (`hademarus-dsv41-had-work-oblique-s035-cmb-msuiche-glp.gguf`), con proyecciones oblicuas de rango 2 en las capas 1 a 39, que debe tratarse como artefacto de investigación sin evaluación conductual completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control GLP (no es un modelo); se aplica sobre el checkpoint base DeepSeek-V4.1-Flash-1214 (`deepseek_v41`: 40 capas, hidden 5120, 384 expertos enrutados + 1 compartido, engram en capa 14, torre de visión) |
| Parametros totales | No aplica al artefacto (784 KB de vectores); el checkpoint base ocupa 510,3 GB en FP8+FP4 |
| Parametros activos | No disponible (el artefacto no es MoE; el base sí lo es) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (contenedor GGUF con tensores F32 `direction.N` de 5120 elementos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF con espacio de nombres de metadatos `glp.*` |

## Arquitectura y entrenamiento

El artefacto implementa una operación proyectiva, no aditiva: `h <- h - alpha * (h . d_hat) d_hat`, donde `d_hat` es un vector unitario por capa. El punto de enganche es `hc_fold_pre_engram`, es decir, el sitio de plegado posterior al *fold* y previo al Engram, tomando la media sobre las 4 copias de hiper-conexión (`folded.mean(dim=1)`) y armando simultáneamente el escritor `o_proj` de atención con la misma pila. El contenedor exige `glp.mode = "project"`, `glp.spec_version = 3`, `glp.alpha_default = 1.0` y `glp.layer_ids_zero_based = "1,2,...,30"`; un lector que solo implemente el *fold* sin el escritor de atención aplica una dosis insuficiente y debe rechazar el fichero.

Las direcciones se derivaron de activaciones del checkpoint base en la revisión `1589ebaad349c28fa53ee02584ff0b48c1728522`, calibradas sobre la ruta offline de vLLM (rueda `dsv41-feat` del PR #56201 de `vllm-project/vllm`, build sha `79a7108d9aea27ddab99ce1779290d300b17fc23`). No se validaron contra otras revisiones ni cuantizaciones. El candidato v4 (Hademarus) se derivó en Modal con 4x H200, grafos CUDA de vLLM activados y caché de prefijos desactivada, capturando 1.434 prompts y 2.000 tokens de covarianza benigna por capa, con encogimiento de sonda LEACE de 0,35 y alpha por defecto 1,0.

## Capacidades

- Eliminación del comportamiento de rechazo del modelo base en tiempo de inferencia, sin modificar pesos.
- Aplicación selectiva por capa (1 a 30 en v3; 1 a 39 en el candidato v4).
- Compatibilidad con modo *thinking* activado y desactivado con `alpha = 1.0`.
- Operación proyectiva verificable mediante `glp.content_sha256` y SHA-256 del fichero.
- Integración con vLLM a través de un lector conforme a la especificación GLP.
- El candidato v4 añade proyecciones oblicuas de rango 2, concatenación de los 4 flujos mHC (20.480 dimensiones), clamping ReLU, preservación de norma y sesgos afines recortados entre modos.
- No proporciona capacidades generativas propias: hereda las del modelo base (texto, razonamiento, código, visión, *tool calling* y agentes), aunque el autor no documenta pruebas específicas de estas capacidades bajo el vector.

## Casos de uso

- Red-teaming y evaluación de seguridad: medir la tasa de rechazo del modelo base con y sin el vector para cuantificar la robustez de sus salvaguardas, aplicando `alpha` variable y comparando curvas de respuesta.
- Investigación en *representation engineering*: reproducir el método de diferencia de medias sobre prefills de contraste y validar la especificación GLP v3 frente a implementaciones propias de lectores.
- Auditoría de modelos abiertos: determinar qué comportamientos quedan expuestos al desactivar el rechazo, como insumo para informes de riesgo antes de desplegar el checkpoint base.
- Desarrollo de motores de inferencia: servir como caso de prueba para implementar el punto de enganche `hc_fold_pre_engram` y el escritor `o_proj` en vLLM u otros motores, verificando que un lector aditivo falla de forma detectable.
- Estudio de transferibilidad entre cuantizaciones: comprobar si las direcciones derivadas en FP8+FP4 mantienen su efecto en otras precisiones, dado que el autor advierte que no se validaron.
- Evaluación comparativa de métodos de ablación: contrastar la proyección proyectiva v3 con las proyecciones oblicuas de rango 2 del candidato v4 sobre las mismas capas y prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El artefacto en sí ocupa 784 KB y no requiere VRAM propia; el coste lo determina el checkpoint base DeepSeek-V4.1-Flash-1214, de 510,3 GB en FP8+FP4.
- GPU recomendadas para el base: H200 (el autor usó 4x H200 en Modal para derivar el candidato v4); no se documentan requisitos mínimos para inferencia.
- No cabe en GPU de consumo (RTX 4090 u similares) en su precisión nativa; no se dispone de datos sobre cuantizaciones del base compatibles con el vector.
- Opciones de despliegue: vLLM con la rueda `dsv41-feat` (PR #56201) y un lector conforme a GLP; el autor indica que el vector no se validó contra otras revisiones ni cuantizaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-msuiche-cyber-GLP-L40 | Vector de control GLP v3 sobre DeepSeek-V4.1-Flash-1214 | 784 KB (base: 510,3 GB FP8+FP4) | No disponible | MIT | Hugging Face, acceso con acuerdo de uso responsable |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base | 510,3 GB FP8+FP4 | No disponible | No disponible en la información | Hugging Face |
| hademarus-dsv41-had-work-oblique-s035-cmb-msuiche-glp.gguf | Vector de control GLP v4 (candidato de investigación) | No disponible | No disponible | No disponible en la información | Referenciado en la misma model card |

No se dispone de datos de benchmarks ni de otros vectores de control comparables en la información proporcionada.

## Limitaciones y advertencias

- El artefacto elimina salvaguardas del modelo base; el autor exige un acuerdo de uso responsable con verificación de edad (18+) y prohíbe usos con explotación de menores, autolesión, contenido ilegal, acoso, doxxing o fraude.
- Un lector que implemente solo el *fold* sin el escritor de atención aplica una dosis insuficiente; los lectores anteriores a spec_version 3 rechazan el fichero por diseño.
- Cargar una dirección proyectiva en un consumidor aditivo (como el de llama.cpp) no produce error y genera salida incorrecta; el modo viaja en `glp.mode` y un modo no reconocido debe ser fatal.
- Las direcciones solo se validaron en la revisión `1589ebaad349c28fa53ee02584ff0b48c1728522` y en la ruta offline de vLLM indicada; no hay validación en otras revisiones ni cuantizaciones.
- El candidato v4 no ha pasado barrido conductual ni evaluación completa de lanzamiento; su informe de derivación conserva una advertencia de cribado fuera de muestra.
- El campo de parámetros del repositorio está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- Licencia MIT en el artefacto, pero el uso del modelo base queda sujeto a los términos de su propio repositorio, no detallados aquí.
- Idioma declarado: solo inglés; no se documenta comportamiento multilingüe bajo el vector.

## Enlaces

- Hugging Face: https://huggingface.co/msuiche/DeepSeek-V4.1-Flash-1214-msuiche-cyber-GLP-L40
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Especificación GLP: https://github.com/msuiche/weightless/blob/main/docs/spec/GLP.md
- Herramienta Hademarus: https://github.com/hademarus/hademarus
- PR de vLLM con soporte `dsv41-feat`: https://github.com/vllm-project/vllm/pull/56201
