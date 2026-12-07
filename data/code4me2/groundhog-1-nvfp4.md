# Code4me2/groundhog-1-NVFP4

## Resumen

Groundhog-1 NVFP4 es un checkpoint experimental del modelo base `baselabs/groundhog-1`, cuantizado en formato NVFP4 (W4A4) mediante la libreria `compressed-tensors` y empaquetado para inferencia con vLLM. El autor de la cuantizacion es el usuario Code4me2, mientras que el modelo original procede de baselabs. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de tipo `gemma4` con aproximadamente 25.800 millones de parametros totales, disenado especificamente como modelo de decision (clasificacion sobre opciones) y no como endpoint generativo causal.

La relevancia de esta publicacion radica en que documenta de forma inusualmente detallada el proceso de cuantizacion NVFP4: calibracion sobre 5.465.846 tokens, 640 ramas completas y proteccion de tensores criticos (routers, embeddings atados, atencion, normas y componentes de vision). El checkpoint ha superado una prueba de perdida de precision en tareas de eleccion multiple (Banking77 y LEDGAR) con una degradacion de 0,85 puntos porcentuales respecto al BF16 original, dentro de un presupuesto predeclarado de 2 puntos.

No obstante, el propio autor advierte que el modelo no esta cualificado para produccion, no garantiza paridad numerica nativa y su alcance se limita a uso experimental de texto. La ventana de contexto configurada es de 2.048 tokens de admision, sin garantia para el contexto nativo de 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts tipo `gemma4` (transformer con MLPs enrutados/compartidos) |
| Parametros totales | 25.805.936.206 (~25,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens de admision configurados; contexto nativo de 131.072 tokens no garantizado en esta release |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos y activaciones a 4 bits) sobre 11.610 proyecciones MLP de texto; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT y Apache-2.0 (modelo base Apache-2.0, modificaciones del publicador MIT, glue del adaptador Apache-2.0) |
| Formato de pesos | safetensors (empaquetado para vLLM con `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de tipo `gemma4` con 25.800 millones de parametros totales. La cuantizacion NVFP4 se aplica exclusivamente a las 11.610 proyecciones MLP de texto (enrutadas y compartidas), dejando en BF16 los routers, los embeddings y el readout atados, la atencion, las normas, los componentes de vision y los proyectores. La calibracion se realizo con 256 grupos y 640 ramas completas, totalizando 5.465.846 tokens, incluyendo 64 ramas con imagenes, con una longitud maxima de calibracion de 124.186 tokens sin truncamiento ni submuestreo. El enrutamiento natural visito 3.838 de 3.840 pares capa-experto; los dos expertos no visitados recibieron calibracion forzada sobre todos los expertos.

La integridad del checkpoint se verifico mediante recarga independiente del modelo descomprimido: 11.610 pesos efectivos, 34.830 parametros de cuantizacion persistidos, 11.610 ceros implicitos, 864 tensores protegidos y siete buffers. Cinco canarios de preexportacion/recarga sobre el mismo motor mostraron diferencias de logits exactamente nulas, aunque el autor aclara que son comprobaciones de integridad en muestra y no evidencia de calidad fresca ni prueba de paridad nativa. El fichero empaquetado ocupa 18.019.341.068 bytes con SHA256 `133521252af769103febb7d319dfbc4a75297f674336063f6ae7f4ab60e08505`.

## Capacidades

- Clasificacion y decision sobre opciones multiples (choice tasks): el modelo esta disenado para seleccionar entre opciones proporcionadas, no para generacion causal libre.
- Razonamiento sobre tareas de intencion y clasificacion contractual: evaluado en Banking77 (768 tareas) y LEDGAR (768 tareas).
- Procesamiento multimodal: la calibracion incluyo ramas con imagenes y el modelo base conserva componentes de vision, aunque la calidad multimodal fresca no esta cualificada en esta release.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.
- Inferencia mediante adaptador dedicado `NativeAdapter(existing_llm)` con pooling empaquetado, CUTLASS W4A4 y atencion TRITON.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: el modelo puede asignar tickets o consultas a categorias predefinidas (estilo Banking77) seleccionando entre opciones, con una precision medida del 85,29 % en NVFP4 frente al 86,13 % en BF16.
- Clasificacion de clausulas contractuales: adecuado para tareas tipo LEDGAR donde se debe etiquetar fragmentos legales entre un conjunto cerrado de categorias, aprovechando el formato de eleccion multiple.
- Enrutamiento de documentos en pipelines de ingestion: seleccion de la categoria o cola correcta para cada documento antes de procesamiento posterior.
- Filtrado y triaje de formularios o solicitudes: decision entre opciones discretas en flujos de back-office con volumen alto y baja latencia, gracias a la cuantizacion W4A4.
- Evaluacion experimental de cuantizacion NVFP4: util como referencia para investigadores que quieran medir la perdida de precision de W4A4 en modelos MoE con calibracion representativa.
- Prototipado de sistemas de decision multimodal: aunque la ruta de imagen nativa no esta cualificada, el checkpoint conserva los componentes de vision y puede servir para experimentacion controlada.
- Investigacion sobre paridad numerica en cuantizacion: el repositorio incluye artefactos de evaluacion (`EVALUATION.md`, `evaluation-summary.json`, `quantization-summary.json`) utiles para reproducir el analisis.

## Benchmarks y rendimiento

| Benchmark fijo (texto) | Fuente HF BF16 | NVFP4 nativo |
|---|---:|---:|
| Precision, 1.536 tareas de eleccion genuina | 86,13281 % | 85,28646 % |
| Tareas correctas | 1.323 | 1.310 |

Diferencia nativa menos BF16: -0,84635 puntos porcentuales, IC 95 % pareado [-1,69271, -0,06510]. La concordancia modal fue del 97,07031 %. El intervalo respalda una perdida inferior al presupuesto predeclarado de 2 puntos bajo los supuestos de remuestreo de componentes indicados, pero no respalda perdida cero ni mejora. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero empaquetado ocupa 18,02 GB; se recomienda al menos 24 GB de VRAM para margen operativo con el adaptador y operaciones BF16 circundantes.
- GPU recomendadas: A100, H100 o GPUs con soporte de CUTLASS W4A4 y atencion TRITON; el autor no especifica un minimo oficial.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) por capacidad de memoria, aunque no hay validacion publicada por parte del autor.
- Opciones de despliegue: vLLM con el adaptador `runtime/` empaquetado y el pooling model/worker dedicado; no se admite generacion causal ordinaria ni sustitucion por pipelines estandar.
- Configuracion probada: TP/PP/DP = 1, sin EP, sin chunking, sin prefix cache, sin grafos, modo eager y batch uno.
- Latencia y throughput: no disponibles; el autor no publica metricas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Groundhog-1 NVFP4 (este) | ~25,8 B | 2.048 tokens de admision (131K no garantizado) | NVFP4 W4A4 | MIT + Apache-2.0 | Hugging Face (6 descargas) |
| baselabs/groundhog-1 (base) | ~25,8 B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Alternativas MoE ~25 B cuantizadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un endpoint generativo causal: requiere el adaptador `runtime/` y el pooling empaquetado; no debe usarse con generacion causal estandar.
- No esta cualificado para produccion ni para paridad numerica nativa; los fallos historicos de conversion numerica BF16 y nativo/descomprimido siguen sin resolverse.
- La calidad multimodal fresca y la ruta de imagen nativa de este checkpoint no estan cualificadas.
- La calidad en contexto largo no esta establecida: los canarios largos de calibracion/recarga no demuestran calidad en contexto largo nativo; no hay garantia para 131.072 tokens.
- La independencia a nivel de padre no esta establecida: los identificadores de cliente/conversacion y de contrato original no estan disponibles.
- La exposicion del benchmark publico en entrenamiento y los padres upstream faltantes son desconocidos.
- Las puntuaciones de confianza son probabilidades del modelo, no fiabilidad calibrada garantizada.
- Riesgo de alucinacion y sesgos: no documentados especificamente en la informacion disponible, pero aplicables a cualquier modelo de lenguaje.
- La licencia combina MIT y Apache-2.0 con porciones de OneJev (Apache-2.0) y Baseten (MIT); el uso comercial requiere revisar los avisos en `runtime/NOTICE` y `runtime/licenses/`.
- No hay afiliacion ni respaldo de Google ni de Baseten.
- El checkpoint tiene solo 6 descargas y 0 likes, lo que indica validacion externa practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Code4me2/groundhog-1-NVFP4
- Modelo base: https://huggingface.co/baselabs/groundhog-1
- Repositorio de evaluacion: `EVALUATION.md` y `evaluation-summary.json` dentro del repositorio de Hugging Face
- Resumen de cuantizacion: `quantization-summary.json` dentro del repositorio de Hugging Face
- Documentacion del adaptador: `runtime/README.md`, `runtime/NOTICE`, `runtime/LICENSE` y `runtime/licenses/` dentro del repositorio de Hugging Face
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
