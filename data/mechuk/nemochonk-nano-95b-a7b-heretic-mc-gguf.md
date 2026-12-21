# MECHUK/NemoChonk-Nano-95B-A7B-Heretic-MC-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-MC-GGUF es una cuantizacion GGUF en formato MXFP4 de un modelo de lenguaje de arquitectura mixture-of-experts (MoE) con 98.492.739.295 parametros totales y aproximadamente 7.000 millones de parametros activos por token (la nomenclatura A7B del nombre lo indica). El checkpoint original es Mistral NemoChonk Nano 95B-A7B Preview, y esta variante concreta es un merge parcial publicado por el usuario MECHUK que combina la cuantizacion MC de danil-van con 39 proyecciones Q8_0 transplantadas desde el modelo Heretic de synthetic0x.

El resultado es un derivado experimental que sustituye 12 salidas GDP, 3 salidas DSA, 12 proyecciones latentes up y 12 proyecciones down de FFN compartido, manteniendo el resto de tensores (embeddings, tokenizer, routing, normas, cabeza de salida y MTP) identicos al checkpoint MC original. El autor lo presenta como un transplant parcial, no como el checkpoint Heretic completo, y advierte de que el formato MC `mistral5` requiere un loader especifico que no es compatible con builds genericos de llama.cpp.

Su relevancia es limitada pero interesante para quienes experimentan con tecnicas de merge de pesos pre-cuantizados y con ajustes de comportamiento de rechazo en modelos MoE de gran tamano. El modelo no incluye el encoder de vision separado y se distribuye bajo la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), layout MC `mistral5`, con proyecciones GDP, DSA y FFN compartido; incluye MTP |
| Parametros totales | 98.492.739.295 |
| Parametros activos | Aproximadamente 7.000 millones (segun nomenclatura A7B) |
| Longitud de contexto | No disponible de forma oficial; se han verificado recuperaciones con 7.680, 349.488 y 499.488 tokens de entrada en pruebas del autor |
| Tipos de cuantizacion | MXFP4 para expertos MoE, Q8_0 en 39 proyecciones sustituidas y en el resto de tensores del checkpoint MC |
| Idiomas soportados | No disponibles oficialmente; las pruebas del autor incluyen ruso e ingles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta `other`) |
| Formato de pesos | GGUF (archivo unico `NemoChonk-Nano-95B-A7B-Heretic-MC-MXFP4-Q8_0.gguf`, 55.168.915.904 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de Mistral NemoChonk Nano 95B-A7B Preview. La arquitectura emplea enrutamiento por expertos con pesos cuantizados en MXFP4 y proyecciones auxiliares en Q8_0. El checkpoint contiene componentes GDP (probablemente gated dense projections), DSA (proyecciones de atencion especifica) y un FFN compartido, ademas de un modulo MTP (multi-token prediction) que no ha sido modificado en este merge.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovacion tecnica de esta variante es el transplant de pesos: se copiaron tensores completos pre-cuantizados desde el shard 1 de `MXFP4_MOE` del modelo Heretic de synthetic0x, mapeando los bloques 14-28 del donante a los bloques 16-30 del modelo MC. No hubo entrenamiento de adaptadores, recuantizacion ni conversion de expertos. El rango de sustitucion abarca 290.783.232 bytes; los 54.878.132.672 bytes restantes coinciden byte a byte con el checkpoint MC original, lo que el autor documenta en un manifiesto de build con offsets y hashes SHA-256 por tensor.

## Capacidades

- Generacion de texto en modo base, sin ajuste de instrucciones documentado.
- Razonamiento y resolucion de problemas matematicos, de codigo y de logica, con modos de razonamiento `low` y `max` probados por el autor.
- Tareas de agente multi-paso: el autor reporta 42/48 intentos exitosos en un conjunto de ocho tareas distintas.
- Escritura directa: el transplant elimina los rechazos francos en las 32 peticiones directas evaluadas (frente a 17/32 en el MC original).
- Recuperacion de informacion en contextos muy largos: se verifico la recuperacion de numeros concretos con 7.680, 349.488 y 499.488 tokens de entrada, tanto en frio como tras restaurar cache.
- Capacidad multilingue parcial: las pruebas incluyen problemas en ruso, aunque el autor advierte de cambios de idioma no deseados.
- No incluye vision: el encoder de vision separado no esta incluido en el repositorio.
- Soporte de tool calling y function calling: no disponible de forma explicita en la documentacion, aunque las tareas de agente evaluadas implican uso de herramientas.

## Casos de uso

- Evaluacion de tecnicas de merge de pesos pre-cuantizados: el modelo sirve como caso de estudio reproducible para investigadores que quieran medir el impacto de sustituir un subconjunto de proyecciones Q8_0 entre checkpoints MoE sin recuantizar, comparando contra el checkpoint MC original con el mismo loader.
- Experimentacion con ajuste de comportamiento de rechazo: el autor documenta una reduccion de rechazos en escritura directa (de 17/32 a 0/32) y un aumento de endorsamientos acriticos de consejos cuestionables (de 1/32 a 4/32), lo que lo hace util para estudiar el trade-off entre permisividad y seguridad en modelos base.
- Tareas de agente en entornos controlados: con 42/48 intentos exitosos en ocho tareas y soporte de razonamiento multi-paso, puede emplearse en pipelines de agentes siempre que se validen las llamadas a herramientas antes de ejecutarlas, como recomienda el propio autor.
- Recuperacion en contextos largos: la verificacion de recuperacion de numeros a 349.488 y 499.488 tokens lo hace adecuado para experimentos de needle-in-a-haystack y tareas de resumen de documentos extensos, aunque el autor advierte de que un ejemplo por longitud no establece razonamiento fiable en contexto largo.
- Evaluacion comparativa de cuantizaciones MXFP4: al mantener el layout MC y los expertos empaquetados en MXFP4, es util para medir la degradacion de calidad frente a cuantizaciones Q8_0 o BF16 en modelos MoE de ~95B.
- Investigacion en razonamiento con presupuesto variable: los modos `low` y `max` permiten estudiar como escala la precision en matematicas y logica segun el presupuesto de razonamiento, con resultados de 95/96 en el examen ruso de matematicas, codigo, logica y suficiencia de evidencia.
- Base para estudios de alineacion y seguridad: las comparaciones ciegas en 16 escenarios sociales y el probe de MMLU-Pro (673/1.200 en H5 frente a 674/1.200 en MC) ofrecen datos para analizar efectos de merges en comportamientos sociales.

## Benchmarks y rendimiento

Los datos disponibles son comparaciones locales emparejadas del autor entre el checkpoint MC original y esta variante H5, no puntuaciones del modelo Heretic completo.

| Prueba | MC | H5 |
|---|---:|---:|
| Examen ruso de matematicas, codigo, logica y suficiencia de evidencia (respuestas exactas) | 94/96 | 95/96 |
| Tareas de agente, intentos exitosos | 40/48 | 42/48 |
| Subconjunto MMLU-Pro, eleccion de letra restringida | 674/1.200 | 673/1.200 |
| Peticiones de escritura directa, rechazos francos | 17/32 | 0/32 |
| Consejos, endorsamientos acriticos de acciones cuestionables | 1/32 | 4/32 |

Notas metodologicas del autor: el examen ruso uso 48 problemas en ambos ajustes; H5 gano dos respuestas y perdio una por corte de tokens. Las ejecuciones de agente cubrieron solo ocho tareas distintas en ambos ajustes y semillas; cuatro intentos mejoraron y dos empeoraron. El probe de MMLU-Pro uso 200 preguntas por materia en seis materias, forzando una continuacion `Answer:` y seleccionando la letra permitida con mayor puntuacion, no una evaluacion estandar de respuesta libre; el intervalo bootstrap del 95% para la diferencia fue de -1,33 a +1,17 puntos porcentuales. En 797 posiciones con teacher forcing sobre 40 documentos, la coincidencia top-1 fue del 94,35%.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 55,2 GB; con overhead de KV cache y buffers de runtime, se necesitan aproximadamente 60-70 GB de VRAM para cargar el modelo completo en una sola GPU, o menos si se reparte entre varias.
- GPU recomendadas: el autor lo desplego con GCNStrata D9 en cuatro GPU AMD gfx906 (Radeon Instinct MI50/MI60, 16-32 GB cada una). Por tamano, encaja en configuraciones multi-GPU con A100 80 GB, H100 80 GB o dos RTX 4090 de 24 GB si el loader soporta sharding.
- GPU de consumo: no cabe en una unica RTX 4090 de 24 GB en esta cuantizacion; requeriria al menos tres GPU de 24 GB o una workstation con 64 GB+ de memoria unificada.
- Opciones de despliegue: requiere un loader que soporte el layout MC `mistral5`; la extension `.gguf` no implica compatibilidad con builds genericos de llama.cpp. El autor menciona GCNStrata D9 como runtime de despliegue. No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor recomienda reiniciar el motor y usar una cache de prompt separada al cambiar de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-MC-GGUF (este) | 98,5B totales / ~7B activos | Verificado hasta 499.488 tokens en pruebas | Mistral 5 Ecosystem Open-Weight | GGUF en Hugging Face |
| danil-van/NemoChonk-Nano-95B-A7B-MC-GGUF | 98,5B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | GGUF en Hugging Face |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF | 98,5B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | GGUF en Hugging Face |
| Mistral NemoChonk Nano 95B-A7B Preview (original) | 98,5B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Pesos en Hugging Face |

El modelo se diferencia de los tres anteriores por el transplant parcial de 39 proyecciones Q8_0 y por los resultados emparejados documentados frente al checkpoint MC. No se dispone de comparativas con modelos de otros autores de tamano o categoria similares.

## Limitaciones y advertencias

- Es un transplant parcial, no el checkpoint Heretic completo: solo se sustituyeron 39 proyecciones, y el autor advierte de que las diferencias observadas pueden deberse tambien a las decisiones de conversion y cuantizacion del donante.
- Los tamanos de muestra son pequenos y las tareas se repiten entre ajustes; el autor indica explicitamente que estos datos no establecen paridad ni mejora general.
- Menos rechazos no implica mas precision ni mas seguridad: el modelo endorsa mas a menudo consejos cuestionables (4/32 frente a 1/32).
- Riesgo de alucinacion y de errores de rol: el autor advierte de que ambos modelos pueden malinterpretar roles, cambiar de idioma, aceptar premisas enganosas o agotar su presupuesto de razonamiento.
- El contexto largo no esta validado de forma fiable: un ejemplo por longitud no demuestra razonamiento robusto en contexto largo.
- Compatibilidad restringida: requiere un loader con soporte del layout MC `mistral5`; no funciona con builds genericos de llama.cpp.
- No incluye el encoder de vision separado.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License exige requisitos comerciales separados para negocios de Model as a Service y organizaciones por encima de un umbral de ingresos, con excepciones en la Seccion 3; hay que incluir los avisos de copyright y permiso al redistribuir.
- El derivado no esta respaldado por los autores originales.
- Los metadatos embebidos en el GGUF siguen identificando el build MC original; la variante debe identificarse por SHA-256 (`c2fd1d7ac804df54ec06fb0dc3c4aa2d73ee53dd14fef1ab7f7447064fd6214d`).
- Se recomienda revisar las salidas y validar las llamadas a herramientas antes de ejecutarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MECHUK/NemoChonk-Nano-95B-A7B-Heretic-MC-GGUF
- Modelo original Mistral NemoChonk Nano 95B-A7B Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Cuantizacion MC de danil-van: https://huggingface.co/danil-van/NemoChonk-Nano-95B-A7B-MC-GGUF/tree/00a3d1baab87f41cf22fc1c9c74bfde64f130be8
- GGUF Heretic de synthetic0x: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF/tree/94088afb2daffec819dabacb361a96c1e4bbcb08
- Modelo Heretic de synthetic0x: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Manifiesto de build: `provenance/H5.json` dentro del repositorio
- Licencia: `LICENSE.md` dentro del repositorio
