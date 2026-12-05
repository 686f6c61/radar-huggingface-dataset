# mradermacher/Qwen4-35B-A3B-heretic-uncensored-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-heretic-uncensored-GGUF` es una redistribucion en formato GGUF de un modelo derivado de la familia Qwen, publicada por el usuario mradermacher el 5 de diciembre de 2026. El modelo base declarado es `aimeri/Qwen4-35B-A3B-heretic-uncensored`, que a su vez parte de un Qwen4 con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos (denominacion A3B). La variante "heretic-uncensored" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo (abliteration) para reducir las negativas del modelo ante peticiones que el alineamiento original bloquearia.

El repositorio contiene unicamente cuantizaciones estaticas generadas con llama.cpp, en un espectro que va de Q2_K a Q8_0 y F16, con un tamano total de 1,5 GB. Llama la atencion la discrepancia entre el nombre comercial (35B-A3B) y el recuento real de parametros reportado en la metadata de safetensors: 446.571.248 parametros, es decir, unos 0,45 mil millones. Esta cifra es incompatible con un modelo de 35B y sugiere que el identificador del repositorio no refleja fielmente el contenido, o que la metadata corresponde a un componente parcial (por ejemplo, un adaptador o un submodulo). El dato debe tratarse con cautela.

El interes de esta publicacion es fundamentalmente practico: ofrece pesos listos para ejecutar en llama.cpp y derivados (Ollama, LM Studio, KoboldCpp) sin necesidad de convertir el modelo original. Al no haber descargas ni likes en el momento de la consulta y no existir model card tecnica mas alla de los metadatos de cuantizacion, la informacion verificable es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun denominacion A3B del nombre); no confirmado en la model card |
| Parametros totales | 446.571.248 segun metadata de safetensors; el nombre indica 35B |
| Parametros activos | 3B segun la denominacion A3B; no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado con llama.cpp, quantize_version 2, output_tensor_quantised 1, convert_type hf) |

## Arquitectura y entrenamiento

La model card no incluye descripcion de arquitectura ni detalles de entrenamiento. Por el nombre del repositorio se infiere una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, patron habitual en la familia Qwen. No obstante, esta inferencia no esta respaldada por la documentacion disponible y contrasta con el recuento de parametros de la metadata.

El unico dato tecnico relevante procedente de la busqueda web es el metodo de modificacion aplicado al modelo base: "Heretic 2.1.0, magnitude-preserving orthogonal ablation", con 34 tensores de proyeccion alterados y conservacion de los pesos de vision y MTP (multi-token prediction). Se trata de una ablacion ortogonal que preserva la magnitud de los pesos, una variante de abliteration disenada para eliminar direcciones de rechazo minimizando el dano colateral en las capacidades del modelo. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo Qwen4 base.
- Razonamiento y matematicas, segun las capacidades del modelo original (no verificadas en esta publicacion).
- Generacion de codigo, presumiblemente presente en la familia Qwen4.
- Modo "uncensored": la ablacion reduce la probabilidad de rechazo ante peticiones sensibles, lo que amplia el rango de respuestas pero elimina buena parte de las salvaguardas de alineamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision: la busqueda web menciona que se conservaron los pesos de vision del modelo base, lo que sugiere un modelo multimodal, aunque no se confirma en la model card.
- MTP (multi-token prediction): los pesos se mantienen intactos segun la nota de ablacion, lo que permitiria decodificacion especulativa.

## Casos de uso

- Experimentacion con modelos sin censura en entornos de investigacion controlados: util para estudiar el comportamiento de modelos abliterated y comparar respuestas frente al modelo original alineado, en un entorno aislado y con supervision.
- Evaluacion de robustez de filtros de seguridad: desplegar este modelo como adversario permite comprobar si los clasificadores de contenido de una plataforma detectan salidas no filtradas.
- Generacion creativa sin restricciones tematicas: escritura de ficcion con tematicas adultas o violentas donde el modelo base rechazaria la peticion, siempre que se cumplan los requisitos legales del pais de despliegue.
- Prototipado local en hardware de consumo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada, lo que facilita pruebas rapidas sin infraestructura cloud.
- Investigacion sobre abliteration: comparar las cuantizaciones Q4_K_M y Q8_0 del mismo modelo permite medir como la cuantizacion afecta a la tasa de rechazo y a la coherencia tras la ablacion.
- Fine-tuning ligero sobre el modelo cuantizado: usar las variantes Q4 o Q5 como base para LoRA en tareas de dominio especifico cuando no se dispone de los pesos completos en precision alta.
- Analisis de sesgos y toxicidad: generar grandes volumenes de texto con un modelo sin alineamiento para entrenar o validar clasificadores de toxicidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con fiabilidad, dada la discrepancia entre el nombre (35B-A3B) y la metadata (0,45B). Si el modelo real fuera de 35B en MoE con 3B activos, una cuantizacion Q4_K_M rondaria los 20-21 GB de VRAM, Q8_0 unos 37 GB y F16 unos 70 GB.
- Si el recuento de 446 millones de parametros fuera el correcto, la cuantizacion Q4_K_M cabria en menos de 1 GB y se ejecutaria en CPU sin problema.
- GPU recomendadas (escenario 35B): A100 40 GB o H100 para F16; RTX 4090 24 GB para Q4_K_M; RTX 3090 24 GB para Q4_K_M; RTX 4060 Ti 16 GB solo para Q3_K_M o inferiores.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070) unicamente en cuantizaciones Q3 o Q2 si el modelo es realmente de 35B.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa sin conversion a safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-heretic-uncensored-GGUF | 446M segun metadata; 35B-A3B segun nombre | no disponible | no disponible | GGUF | Abliterated, cuantizaciones estaticas |
| aimeri/Qwen4-35B-A3B-heretic-uncensored | 35B-A3B (segun nombre) | no disponible | no disponible | safetensors (presumible) | Modelo base del que deriva esta publicacion |
| Qwen4-35B-A3B (original, no verificado) | 35B-A3B | no disponible | no disponible | safetensors | Version alineada sin ablacion; no se ha localizado el repositorio oficial en la busqueda |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La discrepancia entre el nombre del repositorio (35B-A3B) y el recuento de parametros de la metadata (446M) impide confirmar el tamano real del modelo; verificar antes de cualquier despliegue.
- Modelo "uncensored": la ablacion elimina parte de las salvaguardas de alineamiento, lo que incrementa el riesgo de generar contenido danino, ilegal o sexualmente explicito. No apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no cuantificado; los modelos abliterated suelen mostrar mayor degradacion de coherencia que sus originales, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S).
- La ablacion puede degradar capacidades de razonamiento y seguir instrucciones; la nota de la busqueda indica 34 tensores modificados, un numero elevado que sugiere impacto no trivial.
- Licencia no declarada: no se puede asumir uso comercial permitido. Verificar la licencia del modelo base Qwen4 y del derivado `aimeri/Qwen4-35B-A3B-heretic-uncensored` antes de usarlo en produccion.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Sin descargas ni validacion de la comunidad en el momento de la consulta: no hay evidencia de que las cuantizaciones hayan sido probadas.
- La cuantizacion estatica de un modelo abliterated puede alterar la tasa de rechazo de forma impredecible; validar el comportamiento tras cada cuantizacion.
- Uso en la Union Europea: la generacion de contenido sin filtros puede incumplir el Reglamento de Servicios Digitales y la normativa de proteccion de menores si se expone a usuarios finales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-uncensored-GGUF
- Modelo base declarado: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-uncensored
- Hilo de Reddit sobre Qwen4-35B-A3B-Uncensored (abliterated): http://go/v1/AY_5C4Qq_j3daxPTCAF1bi1qTZlnIRdN1RsGsx5DgkP6QGJUijCxONe3LqISzvdBhNGhq2tvrB0-hYP2yE3nLuFSLYulzYJckSsTqvmextoe23SeM-4akOnQMjUDcnByQiYuwGRwu4mY2WAj0zJSHu-UbymouygulEp6OtCYdCiYGdLagbO0odoc3wiVJppostC8RefZaQlmpXouY8tBmsKMk_DRJF3rvKfuuyrTuqPw5dKMn41dxQ8phb1pCSN5Lx7LYvT6JS4Dk6UoTxqMLpzCrYae5QM
