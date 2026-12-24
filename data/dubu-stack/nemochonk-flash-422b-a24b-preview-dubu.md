# dubu-stack/NemoChonk-Flash-422B-A24B-Preview-DUBU

## Resumen

NemoChonk-Flash-422B-A24B-Preview-DUBU es una cuantizacion nativa en formato `.dubu` del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario dubu-stack. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 422.000 millones de parametros totales y 24.000 millones activos por token, segun se deduce de la nomenclatura del identificador. La cuantizacion parte de los pesos GGUF `MXFP4` del repositorio ggml-org (217,32 GiB) y los reempaqueta en dos perfiles: uno de 180 GB para un solo nodo y otro de 200 GB con tensor parallelism de 2 nodos.

El modelo resuelve el problema de servir un MoE de gran tamano con requisitos de memoria reducidos y verificacion de integridad de los tensores. El perfil `200gb-2node` ha superado una auditoria en vivo (6/6 PASS) y ha sido evaluado con `lm-eval` en seis tareas (MMLU-Pro, IFEval, MATH-500, GSM8K, HumanEval+ y BBH CoT) con muestras pequenas (n entre 25 y 28). Es relevante para quienes necesitan desplegar modelos MoE de escala frontier en infraestructura multi-nodo con formatos propietarios optimizados para memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (inferida de la nomenclatura; no detallada en la model card) |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `.dubu` nativo con mezcla de `DQ3`, `DQ4`, `DQ5`, `DQ3X`, `Q8_0` y `F32` segun perfil; origen `MXFP4` |
| Idiomas soportados | no disponible |
| Licencia | other (ver LICENSE.md del repo; terminos upstream no detallados) |
| Formato de pesos | `.dubu` (formato propietario); origen GGUF `MXFP4` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, los datos de entrenamiento ni si hubo fases de RLHF o DPO. Por la nomenclatura del identificador (422B-A24B) se trata de un modelo Mixture-of-Experts con 422.000 millones de parametros totales y 24.000 millones activos por token, lo que implica enrutamiento disperso por token. La cuantizacion se realizo a partir de los pesos GGUF `MXFP4` publicados por ggml-org (217,32 GiB, 3 shards), reempaquetados en formato `.dubu` con verificacion de limites de plano de tensores (1.348 tensores, sin huecos en el perfil de 180 GB).

Los perfiles de cuantizacion presentan una mezcla de precisiones por bytes almacenados: el perfil `180gb` usa `DQ3` (58,81%), `DQ4` (39,58%), `Q8_0` (0,82%), `DQ3X` (0,48%) y `F32` (0,30%), con una media de 3,615 bits por elemento; el perfil `200gb-2node` usa `DQ4` (66,39%), `DQ3` (28,40%), `DQ5` (3,99%), `Q8_0` (0,75%) y `F32` (0,48%), con 3,965 bits por elemento. El perfil `200gb-2node` se reparte en dos shards de 97,66 GiB cada uno (TP2) y requiere ambos para servir.

## Capacidades

- Generacion de texto en tareas de razonamiento, matematicas y codigo, segun las evaluaciones declaradas (MMLU-Pro, MATH-500, GSM8K, HumanEval+).
- Seguimiento de instrucciones evaluado con IFEval (76,0% de precision estricta a nivel de prompt).
- Razonamiento de cadena de pensamiento evaluado con BBH CoT zero-shot (81,5% exact match).
- Capacidad matematica avanzada: 100,0% en MATH-500 con `math_verify` (72,0% exact match).
- Generacion de codigo funcional: 84,0% pass@1 en HumanEval+.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene 100,0% en MATH-500 con `math_verify` y 80,0% en GSM8K flex, por lo que es adecuado para resolver problemas de matematicas competitivas y aritmetica multi-paso en pipelines de evaluacion o tutoria automatica.
- Generacion de codigo en produccion: con 84,0% pass@1 en HumanEval+, puede integrarse en asistentes de programacion y revision de codigo, siempre que se valide en un entorno con los dos shards TP2 cargados.
- Seguimiento estricto de instrucciones: el 76,0% en IFEval strict lo hace util para tareas donde el formato de salida y las restricciones del prompt deben respetarse (generacion de informes estructurados, extraccion con formato fijo).
- Evaluacion comparativa de cuantizaciones: al existir un perfil `180gb` y otro `200gb-2node`, el modelo sirve como caso de estudio para medir la perdida de calidad entre mezclas de precision (3,615 vs 3,965 bits por elemento).
- Despliegue MoE de escala frontier en cluster multi-nodo: el perfil `200gb-2node` con TP2 permite servir 422B parametros repartidos en dos nodos de ~98 GiB por rank, util en entornos con GPUs de gran memoria.
- Razonamiento multi-paso con cadena de pensamiento: el 81,5% en BBH CoT zero-shot lo hace apropiado para tareas de logica y descomposicion de problemas en modo zero-shot.
- Investigacion sobre formatos de cuantizacion propietarios: el formato `.dubu` con verificacion de limites de plano de tensores y auditoria en vivo (6/6 PASS) es relevante para estudiar integridad de pesos cuantizados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), perfil `200gb-2node` (TP2), `seed=42`, `temperature=0.0`, KV cache `q8`, `max_gen_toks=768` chat / `512` HumanEval+:

| Tarea | Metrica | Valor | n |
|---|---|---:|---:|
| MMLU-Pro | exact_match | 82,1% | 28 |
| IFEval | prompt_level_strict_acc | 76,0% | 25 |
| Minerva MATH-500 | math_verify | 100,0% (72,0% EM) | 25 |
| GSM8K flex | exact_match_flexible | 80,0% | 25 |
| HumanEval+ | pass@1 | 84,0% | 25 |
| BBH CoT zero-shot | exact_match | 81,5% | 27 |

El perfil `180gb` (single-node) no tiene resultados de benchmarks: la model card indica "Pending 180+ GiB host". No existe repositorio GGUF de `unsloth` para este modelo base; la comparacion con el GGUF upstream `MXFP4` de ggml-org en `llama.cpp` esta pendiente de validacion RPC multi-nodo.

## Requisitos de hardware

- VRAM estimada: perfil `180gb` requiere 177,73 GiB en un solo nodo; perfil `200gb-2node` requiere 195,31 GiB repartidos en dos ranks de 97,66 GiB cada uno.
- GPU recomendadas: no especificadas en la model card; por tamano, el perfil single-node exige un host con mas de 180 GiB de memoria (por ejemplo, nodos con multiples A100/H100 de 80 GB). El perfil TP2 requiere dos nodos con al menos ~98 GiB cada uno.
- Cabe en consumer GPU: no; 177,73 GiB minimo excede cualquier GPU de consumo individual.
- Opciones de despliegue: el formato `.dubu` es propietario; la model card menciona un motor "Dubu" y comparacion pendiente con `llama.cpp`. No se indican soportes de vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-DUBU (200gb-2node) | 422B totales / 24B activos | no disponible | other | `.dubu` | 6/6 auditoria PASS, benchmarks declarados |
| NemoChonk-Flash-422B-A24B-Preview (base, mistralai) | 422B / 24B activos | no disponible | no disponible | safetensors (presumible) | modelo base |
| ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF | 422B / 24B activos | no disponible | no disponible | GGUF `MXFP4`, 217,32 GiB, 3 shards | comparacion pendiente en llama.cpp |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- Los benchmarks declarados usan muestras muy pequenas (n entre 25 y 28) y no estan verificados (`verified: false`), por lo que su valor estadistico es limitado y no deben extrapolarse a rendimiento en produccion.
- El perfil `180gb` no ha sido validado en ejecucion en vivo ("Pending 180+ GiB host"); solo se verifico la integridad de cabecera/pie y limites de plano de tensores.
- El formato `.dubu` es propietario y no hay soporte confirmado en motores estandar (vLLM, llama.cpp, Ollama, TGI); la comparacion con `llama.cpp` esta pendiente.
- La licencia es "other" y los terminos upstream no se detallan en la model card; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El modelo base es una "Preview", lo que sugiere que puede cambiar o retirarse.
- La cuantizacion mezcla precisiones (`DQ3`, `DQ4`, `DQ5`, `Q8_0`, `F32`) con medias de 3,615 y 3,965 bits por elemento, lo que implica perdida de precision respecto al modelo original; no se han publicado mediciones de esa perdida.
- No se han publicado datos de tool calling, agentes ni capacidades multimodales, por lo que no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/dubu-stack/NemoChonk-Flash-422B-A24B-Preview-DUBU
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- GGUF upstream (ggml-org): https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Manifest del repo: `manifest.json` (referenciado en la model card)
- Benchmarks del repo: `benchmarks.json` (referenciado en la model card)
- Checksums: `SHA256SUMS` (referenciado en la model card)
- Licencia: `LICENSE.md` (referenciado en la model card)
- Nota: los resultados de busqueda web devueltos (Liquipedia, YouTube, dubu.co, dubuphoto.fr, duburestaurant.com) no guardan relacion con este modelo y se descartan.
