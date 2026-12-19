# kyaky/NemoChonk-Flash-422B-A24B-Preview-NVFP4

## Resumen

NemoChonk-Flash-422B-A24B-Preview-NVFP4 es una cuantizacion comunitaria en formato NVFP4 (FP4 de 4 bits con escalas E4M3 por bloque de 16 valores) del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, tambien conocido como Mistral 5 Flash Preview. Lo publica el usuario kyaky en Hugging Face y no constituye una release oficial de Mistral. El modelo es un Mixture of Experts (MoE) multimodal de tipo image-text-to-text con 422.000 millones de parametros totales y 24.000 millones activos por token, disenado para tareas de razonamiento, generacion de texto y comprension de imagenes.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion extremo a 4 bits sobre pesos de expertos ya cuantizados en MXFP4 en el modelo original, con calibracion de escalas de activacion y evaluacion frente al modelo fuente. El checkpoint ocupa 271,36 GB (252,7 GiB) en 13 shards de safetensors en formato consolidado de Mistral, con el tronco en BF16, atencion e indexer en FP8 y los expertos enrutados en NVFP4. Se valido en una unica GH200 (96 GB HBM) con el fork de vLLM de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal image-text-to-text, transformer con atencion FP8, indexer y KV cache FP8; tronco BF16 |
| Parametros totales | 422B (422.000 millones) |
| Parametros activos | 24B (24.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, W4A16, W4A8 en emulacion); expertos enrutados en FP4 E2M1 con escala E4M3 por bloque de 16 valores y escala FP32 por matriz; resto de tensores en BF16/FP8 segun el modelo fuente |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada del modelo fuente) |
| Formato de pesos | Mistral consolidated checkpoint: 13 shards safetensors, params.json con bloque de cuantizacion, tekken.json |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts multimodal de Mistral con 422B parametros totales y 24B activos. La arquitectura consta de 36 capas de expertos enrutados con 512 expertos por capa, mas una capa MTP (multi-token prediction) adicional con 512 expertos. Cada experto tiene matrices w1 de forma [7168, 1536] y w2 de [1536, 7168]. El tronco, la torre de vision, los embeddings, la cabeza de salida, el router y las normas se mantienen en BF16; la atencion, el indexer y la KV cache estan en FP8. La fuente ya almacenaba los expertos enrutados en MXFP4 (codigos E2M1 con una escala E8M0 por cada 32 entradas).

Esta cuantizacion comunitaria convierte los expertos de MXFP4 a NVFP4 copiando los bytes de codigo donde la ventana de escala E4M3 lo permite y aplicando clamp en los bloques por debajo de la ventana (6,47% de los bloques, con un error maximo de 4,77e-7 respecto al maximo de la matriz). Se anaden escalas de activacion calibradas por proyeccion (`input_scale = amax / 2688`) obtenidas sobre 33 buckets de datos, 1.968 filas y 4,23 millones de tokens de calibracion interna, con una puerta de cobertura que exige al menos 256 tokens enrutados y 8 filas distintas por experto (18.690 de 18.944 expertos la superan). La evaluacion se hizo con KL exacta teacher-forced sobre 31.238 posiciones de prompt, comparando contra el modelo fuente en el mismo fork de vLLM (Mistral5-NemoChonk-Preview) sobre una GH200 SM90. El autor declara que la puerta de evaluacion preregistrada no se cumplio con W4A4 en emulacion y que W4A16 queda en un no-pass borderline. No se dispone de datos sobre el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text (pipeline declarado).
- Comprension de imagenes combinada con texto, segun el pipeline image-text-to-text y la presencia de torre de vision.
- Capacidades multilingues en 50 idiomas, incluido espanol.
- Soporte de cuantizacion NVFP4 con kernels W4A4, W4A16 y W4A8 (los dos ultimos en emulacion sobre GH200).
- Compatible con vLLM mediante el fork Mistral5-NemoChonk-Preview.
- No se ha documentado en la informacion disponible soporte explicito de tool calling, function calling, modo agente, modo thinking ni audio.

## Casos de uso

- Atencion al cliente multilingue: el modelo cubre 50 idiomas, incluido espanol, y puede gestionar conversaciones con entrada de imagen (por ejemplo, capturas o fotos de producto) gracias al pipeline image-text-to-text. La longitud de contexto no esta disponible, por lo que habria que validarla antes de fijar politicas de ventana.
- Analisis de documentos con imagenes: al combinar vision y texto, es adecuado para extraer informacion de facturas, formularios o capturas y resumirla en castellano u otros idiomas soportados.
- Generacion de codigo y asistencia tecnica: el modelo base de 24B activos esta orientado a tareas de razonamiento y generacion; se usaria como asistente en IDE o pipelines, aunque la cuantizacion a 4 bits exige validar la calidad frente al modelo fuente antes de produccion.
- Razonamiento multi-paso en investigacion: util para prototipos de agentes o cadenas de razonamiento en entornos con GPU de datacenter (GH200), donde el ahorro de memoria del NVFP4 permite cargar 422B en 96 GB HBM.
- Evaluacion de tecnicas de cuantizacion: este checkpoint sirve como caso de estudio reproducible para medir el impacto de NVFP4 sobre un MoE ya cuantizado, con metricas de KL y comparacion bit-exacta de matrices.
- Despliegue en infraestructura Blackwell: el formato NVFP4 esta pensado para kernels nativos en GPUs Blackwell, por lo que es candidato para servir el modelo con menor huella de memoria cuando esos kernels esten disponibles.
- Traduccion y localizacion: con 50 idiomas soportados, se puede usar para traduccion de contenido tecnico o de soporte, validando la calidad en los idiomas menos representados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion frente al modelo fuente:

| Metrica | Resultado |
|---|---|
| Matrices bit-exactas | 24.863 de 37.888 |
| Bloques bit-exactos | 12.193.011.427 de 13.035.896.832 |
| Bloques con clamp (fuera de ventana E4M3) | 842.889.908 de 13.035.896.832 (6,47%) |
| Error maximo de clamp | 4,77e-7 del maximo de la matriz |
| Peor L2 relativa (dequantizacion FP32) | 1,61e-6 (media 6,9e-8) |
| Expertos que superan la puerta de cobertura | 18.690 de 18.944 |
| Ablacion sin calibracion (input_scale = 1.0) | KL exceso 0,122; top-1 0,911 |
| Con escalas calibradas | KL exceso 0,032; top-1 0,936 |
| Ruido del fork (dos pasadas del original) | KL media 0,0104; mediana 0,00039 |
| Veredicto W4A4 (emulacion GH200) | puerta preregistrada no cumplida |
| Veredicto W4A16 | no-pass borderline |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 271,36 GB (252,7 GiB) en 13 shards, por lo que se necesita al menos esa cantidad de memoria para cargarlo completo; el autor lo valido en una unica GH200 de 96 GB HBM, lo que implica que el runtime usa carga distribuida o por capas no detallada en la informacion disponible.
- GPU recomendadas: GH200 (SM90) es la plataforma validada; para kernels NVFP4 nativos se apunta a Blackwell, que no se probo en esta release.
- Cabe en consumer GPU: no, el tamano del checkpoint (271,36 GB) excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: vLLM con el fork Mistral5-NemoChonk-Preview; no se documentan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-NVFP4 (este) | 422B totales / 24B activos | no disponible | NVFP4, 271,36 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, comunidad |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | MXFP4/BF16/FP8 (fuente) | mistral-5-ecosystem-open-weight-license | Hugging Face, oficial |
| Otros MoE de ~400B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria, no una release oficial de Mistral; el autor lo indica explicitamente.
- La puerta de evaluacion preregistrada no se cumplio con W4A4 en emulacion y W4A16 queda en no-pass borderline; la calidad puede degradarse frente al modelo fuente en tareas sensibles.
- Los kernels nativos NVFP4 para Blackwell no se ejecutaron; el rendimiento real en produccion sobre esa plataforma no esta validado.
- 254 expertos no alcanzaron la cobertura minima de calibracion y reciben una escala conservadora (maximo de los expertos observados de su capa y tensor).
- 51 matrices w2 no son bit-exactas en filas activas; el impacto medido es minimo (peor L2 relativa 3,1e-9 en activaciones reales), pero existe.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible; aplican los del modelo base.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache.
- La longitud de contexto no esta disponible, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- El fork de vLLM no es determinista en este modelo (dos pasadas del original difieren en practicamente todas las posiciones), lo que afecta a la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/kyaky/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md en el repositorio del modelo
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
