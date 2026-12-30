# kmike84/deepseek-v4.1-1214-dspark-fitq-t3t4

## Resumen

`kmike84/deepseek-v4.1-1214-dspark-fitq-t3t4` es un borrador (draft) de decodificacion especulativa en formato FITQ v1.0.5 para el modelo DeepSeek-V4.1, publicado por el usuario kmike84 bajo licencia MIT. No es un modelo autonomo: se trata de un checkpoint complementario que se carga junto al modelo objetivo (target) para acelerar la generacion mediante decodificacion especulativa, reduciendo el numero de pasos de decodificacion necesarios.

El artefacto ocupa 5.576.606.592 bytes (aproximadamente 5,19 GiB) distribuidos en 862 registros dentro de un unico fichero `model.fitq`, con cuantizacion mixta: expertos enrutados en t3 y tensores densos, compartidos y de atencion en t4, manteniendo en BF16 exacto los tensores `wq_a` y `wkv` junto con otros tensores pequenos. Segun la model card, la validacion con Recipe B y K=5 paso en una configuracion de 4x CMP 170HX con TP2xPP2, con una tasa de aceptacion de 2.725 frente a 2.715 del borrador exacto.

Su relevancia es practica: permite reducir la huella de memoria del borrador (aproximadamente 1,69 GiB por tarjeta en PP1) y aumentar el numero de bloques KV disponibles de 9.911 a 25.835, lo que habilita contextos mas largos o mayor concurrencia en despliegues con vLLM y soporte de plugin FITQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa (`mtp`) para DeepSeek-V4.1; arquitectura base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (tamano del artefacto: 5.576.606.592 bytes, ~5,19 GiB, 862 registros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo objetivo DeepSeek-V4.1) |
| Tipos de cuantizacion | FITQ v1.0.5 con cuantizacion mixta: t3 para expertos enrutados, t4 para tensores densos/compartidos/atencion, BF16 exacto para `wq_a`/`wkv` y tensores pequenos |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | FITQ v1.0.5 (`model.fitq`); no es un checkpoint `safetensors` estandar de `transformers` |

## Arquitectura y entrenamiento

El artefacto corresponde a un borrador DSpark (`mtp`, multi-token prediction) disenado para acompanar al modelo objetivo DeepSeek-V4.1 en decodificacion especulativa. Segun la model card, deriva del checkpoint draft DSpark de DeepSeek-V4.1 sin modificar los pesos originales: el trabajo del autor consiste en la conversion y cuantizacion al formato FITQ v1.0.5, no en un reentrenamiento.

La cuantizacion emplea una asignacion por tipo de tensor: t3 para los expertos enrutados y t4 para los tensores densos, compartidos y de atencion, preservando en BF16 exacto los tensores `wq_a` y `wkv` y los tensores pequenos. La validacion reportada (Recipe B, K=5) se ejecuto en 4x CMP 170HX con TP2xPP2: paridad con el objetivo 32/32, comprobaciones de decode, needle, tool y contexto largo correctas, aceptacion de 2.725 frente a 2.715 del borrador exacto, reduccion de carga en PP1 de ~1,69 GiB por tarjeta y aumento de bloques KV de 9.911 a 25.835. No se dispone de datos sobre el dataset de entrenamiento original del borrador ni sobre el proceso de alineacion.

## Capacidades

- Decodificacion especulativa: genera tokens candidatos que el modelo objetivo DeepSeek-V4.1 verifica, acelerando la inferencia.
- Prediccion multi-token (`mtp`): el borrador predice varios tokens por paso para alimentar el bucle especulativo.
- Integracion con vLLM: requiere un plugin/loader FITQ que soporte checkpoints draft DSpark separados (`draft_load_config.load_format: fitq`).
- No es un modelo autonomo: no genera respuestas por si mismo ni soporta tool calling, agentes, vision o audio de forma independiente.
- Capacidades multilingues: no disponibles; heredadas del modelo objetivo, no documentadas para el borrador.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: cargar el borrador junto a DeepSeek-V4.1 con `draft_load_config.load_format: fitq` para reducir la latencia por token mediante decodificacion especulativa con K=5, manteniendo la tasa de aceptacion (~2.725 tokens aceptados por paso segun la validacion del autor).
- Servicio de chat con contexto largo: el aumento de bloques KV de 9.911 a 25.835 en PP1 permite servir conversaciones mas largas o mayor concurrencia sin cambiar el modelo objetivo, gracias a la menor huella de memoria del borrador (~1,69 GiB menos por tarjeta).
- Despliegue en hardware con memoria limitada: al ocupar ~5,19 GiB en lugar del borrador exacto, el artefacto encaja en configuraciones TP2xPP2 sobre GPUs como CMP 170HX, donde el borrador sin cuantizar no dejaria espacio suficiente para cache KV.
- Investigacion sobre decodificacion especulativa: sirve como referencia reproducible para evaluar el impacto de la cuantizacion FITQ (t3/t4) en la tasa de aceptacion frente al borrador exacto (2.725 vs 2.715).
- Pipelines de generacion de codigo o agentes con requisitos de latencia estrictos: al integrarse en vLLM, acelera cualquier tarea del modelo objetivo (generacion de codigo, tool calling, razonamiento multi-paso) sin modificar la logica de la aplicacion.
- Evaluacion de plugins FITQ: util para desarrolladores que implementan o prueban el soporte de checkpoints draft FITQ en vLLM, verificando paridad 32/32 con el objetivo y las comprobaciones de needle, tool y contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son los de validacion del autor:

| Metrica | Valor |
|---|---|
| Tasa de aceptacion (Recipe B, K=5) | 2.725 (borrador exacto: 2.715) |
| Paridad con el objetivo | 32/32 |
| Reduccion de carga en PP1 | ~1,69 GiB por tarjeta |
| Bloques KV en PP1 | 25.835 (antes: 9.911) |
| Configuracion de validacion | 4x CMP 170HX, TP2xPP2 |

## Requisitos de hardware

- VRAM estimada para el borrador: ~5,19 GiB (5.576.606.592 bytes) en formato FITQ, adicionales a la memoria del modelo objetivo DeepSeek-V4.1 y de la cache KV.
- GPU recomendadas: la validacion del autor se realizo en 4x CMP 170HX con TP2xPP2; no se documentan otras configuraciones.
- GPU de consumo: no disponible; el requisito real depende del modelo objetivo DeepSeek-V4.1, no solo del borrador.
- Despliegue: vLLM con plugin/loader FITQ que soporte checkpoints draft DSpark separados (`draft_load_config.load_format: fitq`). No es compatible con `transformers` estandar ni con llama.cpp/Ollama segun la informacion disponible.
- Latencia y throughput: no disponibles; la tasa de aceptacion de 2.725 tokens por paso (K=5) es el unico dato indirecto.

## Comparativa con modelos similares

| Modelo | Rol | Tamano | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| deepseek-v4.1-1214-dspark-fitq-t3t4 | Borrador especulativo DSpark | ~5,19 GiB | FITQ v1.0.5 | MIT | Cuantizacion mixta t3/t4; requiere plugin FITQ en vLLM |
| Borrador DSpark exacto de DeepSeek-V4.1 | Borrador especulativo DSpark | No disponible | No disponible | MIT (derivado) | Referencia de aceptacion 2.715; mayor huella de memoria (~1,69 GiB mas por tarjeta en PP1) |
| Otros borradores especulativos (p. ej. EAGLE/MTP) | Borradores especulativos | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo autonomo: no puede usarse para generar texto, codigo o responder preguntas por si solo; solo funciona como borrador de DeepSeek-V4.1.
- Dependencia de plugin: requiere una version de vLLM con plugin/loader FITQ que soporte checkpoints draft DSpark separados; el soporte publico puede ir por detras del artefacto.
- Formato no estandar: no es un checkpoint `safetensors` de `transformers`, por lo que no se carga con las herramientas habituales.
- Sin datos de idiomas, contexto ni benchmarks publicos: la evaluacion se limita a las comprobaciones del autor en una configuracion concreta (4x CMP 170HX, TP2xPP2).
- Riesgo de alucinacion y sesgos: no evaluados de forma independiente; dependen del modelo objetivo DeepSeek-V4.1.
- Licencia MIT: permisiva para uso comercial, pero el artefacto deriva de pesos de DeepSeek-V4.1; conviene verificar los terminos del modelo objetivo antes de un despliegue comercial.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/kmike84/deepseek-v4.1-1214-dspark-fitq-t3t4
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
