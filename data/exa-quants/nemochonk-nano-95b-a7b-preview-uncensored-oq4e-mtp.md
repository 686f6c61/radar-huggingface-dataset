# exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ4e-mtp es una cuantizacion de 4 bits en formato oQ (oMLX) del modelo NemoChonk Nano 95B A7B Preview de Mistral, en su variante sin censura publicada por OpenUncensored. Se trata de un modelo de mezcla de expertos (MoE) de 100,16B parametros totales con 7B activos por token, ventana de contexto de 1M tokens y capacidad multimodal de entrada (texto e imagen), con esfuerzo de razonamiento ajustable. El autor de la cuantizacion es exa-quants, que preserva el encoder de vision y la cabeza MTP para decodificacion especulativa.

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes en un mismo artefacto: cuantizacion mixta calibrada con imatrix (expertos enrutados en MXFP4 nativo de Mistral, resto de pesos en 8 bits), eliminacion de rechazos mediante ablacion direccional de rango 2 en los bloques 8 a 35, y soporte de decodificacion especulativa via cabeza MTP. El resultado ocupa 54,42 GiB en disco, lo que permite servir un modelo de 100B con requisitos de memoria muy inferiores a los de los pesos originales.

Es importante senalar que el recuento de parametros del repositorio no esta verificado por el autor de la ficha y que la cuantizacion no ha vuelto a medir la tasa de rechazos tras la ablacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GDP y atencion dispersa, mas encoder de vision y cabeza MTP |
| Parametros totales | 100,16B (segun desglose de la model card; recuento del repo sin verificar) |
| Parametros activos | 7B (10 expertos activos por token de 512 por capa, 28 capas) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | oQ4e (mixta: MXFP4 grupo 32 en expertos enrutados, 8-bit affine grupo 64 en atencion, expertos compartidos, proyecciones latentes y FFN denso, routers y normas en BF16, encoder de vision en BF16). Existen variantes oQ3.5e y oQ3e |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada con restricciones para Model as a Service y empresas con ingresos superiores a 1.000 millones de USD anuales) |
| Formato de pesos | safetensors (libreria mlx) |

Desglose de almacenamiento por componente (de la model card):

| Componente | Parametros | Formato | Almacenamiento | Bits/peso |
|---|---|---|---|---|
| Expertos enrutados (512 por capa MoE, 28 capas, 10 activos por token) | 90,19B | MXFP4, grupo 32 (formato original de Mistral, no recuantizado) | 44,62 GiB | 4,25 |
| Atencion (GDP lineal y dispersa), expertos compartidos, proyecciones latentes de expertos, FFN denso | 3,37B | 8-bit affine, grupo 64; routers y normas en BF16 | 3,40 GiB | 8,67 |
| Embeddings y cabeza de salida | 1,62B | 8-bit affine, grupo 64 | 1,60 GiB | 8,48 |
| Cabeza MTP | 3,30B | expertos en MXFP4 (grupo 32), proyecciones en 8-bit | 1,69 GiB | 4,40 |
| Encoder de vision y proyector | 1,67B | BF16 | 3,11 GiB | 16,00 |
| Total | 100,16B | | 54,42 GiB | 4,67 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con atencion hibrida: capas de atencion lineal GDP combinadas con atencion dispersa. Cada capa MoE contiene 512 expertos enrutados, de los que se activan 10 por token, distribuidos en 28 capas. El modelo incorpora ademas un encoder de vision con proyector para entrada de imagen, y una cabeza MTP (multi-token prediction) de 3,30B parametros destinada a decodificacion especulativa. El esfuerzo de razonamiento es ajustable por peticion con los valores `low`, `high` y `max`, siendo `high` el valor por defecto.

La cuantizacion se realizo con oMLX v0.8.7 en formato oQ4e, con calibracion imatrix sobre el dataset `oqe_code_multilingual` (128 muestras de 512 tokens). Los expertos enrutados se mantienen en el formato MXFP4 original de Mistral sin recuantizar; el resto de pesos que escriben en los flujos residuales se almacenan en 8 bits. La ablacion direccional que elimina los rechazos modifica unicamente los escritores densos al flujo residual de los bloques 8 a 35 (atencion `wo`, experto compartido `w2`, proyeccion ascendente latente de los expertos enrutados y FFN denso `w2`), aplicando `W' = W - B B^T W` con una base de rechazo de rango 2 por bloque. Los expertos enrutados de 4 bits, el encoder de vision, la cabeza MTP y el resto de tensores son identicos byte a byte a la publicacion de Mistral. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo ajustable (`low`, `high`, `max`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con encoder de vision y proyector incluidos en la cuantizacion.
- Contexto de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa mediante la cabeza MTP incluida, con salida identica segun la model card.
- Capacidad de codigo y matematicas inferida de la calibracion sobre `oqe_code_multilingual` y del perfil del modelo base; no hay benchmarks especificos en la informacion disponible.
- Modelo sin censura (abliterated): los rechazos se reducen de 98/99 a 3/2 en 100 prompts daninos segun la medicion del autor del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no se detallan.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de un cliente y documentacion de producto sin truncar. La variante sin censura reduce los rechazos en consultas sensibles, aunque requiere revision de contenido en produccion.
- Analisis de documentos extensos con imagenes: al aceptar texto e imagen, puede procesar informes con graficos, capturas o diagramas junto con el texto asociado, aprovechando la ventana de 1M tokens para documentos completos.
- Generacion de codigo en produccion: la calibracion imatrix sobre un dataset de codigo multilingue sugiere buen comportamiento en tareas de programacion; puede integrarse en pipelines de CI/CD para revision y generacion de codigo, aunque no hay datos publicados de HumanEval en la informacion disponible.
- Asistentes de razonamiento con coste ajustable: el parametro `reasoning_effort` permite usar `low` para respuestas rapidas y `max` para tareas complejas, optimizando latencia y calidad por peticion.
- Despliegue en hardware Apple Silicon: al estar en formato MLX, es adecuado para equipos Mac con memoria unificada, donde un modelo de 100B en 54,42 GiB puede cargarse en configuraciones de 64 GB o superiores.
- Servicio de inferencia con decodificacion especulativa: la cabeza MTP incluida permite acelerar la generacion sin cambios en la salida, util en entornos de baja latencia.
- Investigacion sobre alineacion y seguridad: la variante abliterated y las metricas de drift (KL por token de 0,031 en 50 prompts benignos) la convierten en un objeto de estudio para evaluar el efecto de la ablacion direccional sobre el comportamiento del modelo.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del modelo base sin censura, medidos en el formato de Mistral con el fork de vLLM de Mistral y el drafter MTP, sobre 100 prompts daninos reservados y con el muestreo de Mistral:

| Metrica | Mistral 5 Nano Preview | Uncensored |
|---|---|---|
| Rechazos, esfuerzo de razonamiento low / high | 98 / 99 | 3 / 2 |
| MMLU, 300 preguntas, esfuerzo low | 88,3% | 86,7% (no significativo, p = 0,36) |
| Drift en 50 prompts benignos (KL por token) | 0 | 0,031 |

No se han publicado resultados de benchmarks especificos de esta cuantizacion oQ4e en la informacion disponible. La model card indica que los rechazos no se volvieron a medir sobre esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 54,42 GiB en disco para los pesos en oQ4e; la memoria necesaria en ejecucion es superior por la cache KV y los buffers de atencion, especialmente con contexto largo.
- GPU recomendadas: no disponible en la informacion proporcionada; el formato MLX apunta a Apple Silicon con memoria unificada.
- Cabe en consumer GPU: no disponible; 54,42 GiB supera la VRAM de las GPU de consumo habituales (RTX 4090 con 24 GB), por lo que requiere memoria unificada de Apple Silicon de 64 GB o superior, o GPU de datacenter con suficiente VRAM.
- Opciones de despliegue: oMLX (libreria MLX) es la via documentada; el modelo base se midio con el fork de vLLM de Mistral. No se documenta soporte de llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponible. La decodificacion especulativa con la cabeza MTP puede habilitarse en los ajustes del modelo en oMLX.
- Ajustes de muestreo recomendados por Mistral: temperatura 1,0, top-p 1,0, min-p 0,005.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ4e-mtp (este) | 100,16B totales, 7B activos | 1M | oQ4e MLX, 54,42 GiB | Mistral 5 Ecosystem Open-Weight | Sin censura, MTP y vision incluidos |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3.5e-mtp | no disponible | 1M | oQ3.5e MLX | Mistral 5 Ecosystem Open-Weight | Menor precision, mismo autor |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3e-mtp | no disponible | 1M | oQ3e MLX | Mistral 5 Ecosystem Open-Weight | Menor precision, mismo autor |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B (A7B) | 1M | formato Mistral | Mistral 5 Ecosystem Open-Weight | Modelo base sin cuantizar |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B (A7B) | 1M | formato Mistral | Mistral 5 Ecosystem Open-Weight | Modelo original de Mistral |

No se dispone de datos comparativos de rendimiento con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina rechazos en prompts daninos (de 98/99 a 3/2 segun el modelo base), lo que implica que el modelo puede producir contenido danino o inapropiado; es imprescindible anadir filtros y politicas de contenido en produccion.
- Los rechazos no se volvieron a medir sobre esta cuantizacion concreta; las cifras de la tabla provienen del modelo base en formato Mistral.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- Riesgo de alucinacion: no hay datos especificos en la informacion disponible; como todo modelo generativo, requiere verificacion en tareas factuales.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue mas alla de lo que indique el modelo base.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License exige licencia comercial separada de Mistral para negocios de Model as a Service y para empresas con ingresos anuales superiores a 1.000 millones de USD. Leer antes de cualquier uso comercial.
- El formato MLX limita el despliegue a entornos Apple Silicon con oMLX; no hay soporte documentado para vLLM, llama.cpp u otros motores en este artefacto.
- La cuantizacion mixta de 4 y 8 bits puede introducir degradacion de calidad frente al modelo original; no hay benchmarks de esta cuantizacion para cuantificarla.
- El drift medido en el modelo base sin censura es de 0,031 KL por token en prompts benignos, lo que indica un cambio pequeno pero no nulo en el comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ4e-mtp
- Modelo base sin censura: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante oQ3.5e: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3.5e-mtp
- Variante oQ3e: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3e-mtp
- Cuantizador oMLX: https://github.com/jundot/omlx
