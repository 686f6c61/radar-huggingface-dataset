# cocotofficial/cocot-archive

## Resumen

`cocotofficial/cocot-archive` es un repositorio de archivo creado el 20 de diciembre de 2026 que agrupa copias byte a byte de repositorios retirados del autor `cocotofficial`, verificadas mediante sha256 y git blob id. No es un modelo entrenado en si mismo, sino un contenedor de 140,7 GB que incluye once checkpoints derivados de la familia Qwen3.5 (variantes de 4B y 9B) y dos datasets de entrenamiento. Los checkpoints documentan un pipeline completo de ajuste: SFT, DPO y GSPO (una variante de optimizacion por politica para razonamiento), con nombres que reflejan configuraciones experimentales concretas (mascaras, pesos igualados, etapas de ventaja por objeto, mezclas de cadena de pensamiento).

La relevancia de este repositorio es fundamentalmente de trazabilidad: permite recuperar artefactos que el autor elimino de sus repositorios originales, algo poco habitual en el ecosistema de Hugging Face. Los modelos activos del autor se listan en la model card como `cocot-sft-final`, `cocot-dpo-4b-final`, `cocot-gspo-final`, `Qwen3.5-4B-CoCoT-SFT-final` y `Qwen3.5-4B-CoCoT-DPO-final`, por lo que este archivo debe considerarse material historico y no una release recomendada para produccion.

La informacion disponible no incluye detalles de arquitectura, contexto, tokenizador ni resultados de evaluacion de los checkpoints archivados; todo lo que se puede afirmar con rigor procede de los nombres de carpeta, los tamanos y la licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los checkpoints derivan de Qwen3.5, segun los nombres de carpeta) |
| Parametros totales | 4B y 9B segun la variante (indicado en el nombre de cada subcarpeta) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 140,7 GB en total |
| Subcarpetas de modelos | 11 checkpoints (4B y 9B) |
| Subcarpetas de datasets | 2 (`mmsi-hss-qwen4max-threejs-sft-v8`, `sim2real-qwenimage-single-10059`) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-20 |

Desglose de subcarpetas de modelos:

| Carpeta | Revision | Ficheros | Tamano |
|---|---|---:|---:|
| `models/Qwen3.5-4B-CoCoT-SFT-v7.2-mask-20261118` | `9b3a6638e5c0` | 8 | 10,4 GB |
| `models/Qwen3.5-4B-CoCoT-SFT-v8-equal-20261123` | `7b00f1761ca5` | 9 | 10,4 GB |
| `models/Qwen3.5-4B-CoCoT-SFT-v8.2-mask-20261123` | `9a08594edebf` | 9 | 10,4 GB |
| `models/Qwen3.5-9B-CoCoT-SFT-v8-equal-20261126` | `2e27d7233836` | 10 | 18,8 GB |
| `models/Qwen3.5-9B-CoCoT-GSPO-Step40` | `2a62c26c9b9b` | 10 | 18,8 GB |
| `models/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Scaled` | `8c4abf8e6c90` | 10 | 10,4 GB |
| `models/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02` | `34a274c7a740` | 10 | 10,4 GB |
| `models/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02-GSPO-Stage1-Step20-ObjectAdv` | `e7c7d026f3c2` | 10 | 10,4 GB |
| `models/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02-GSPO-Stage1-Step40-ObjectAdv` | `01f1ee62e440` | 10 | 10,4 GB |
| `models/Qwen3.5-4B-CoCoT-ObjectAdv-MixedCoT-SFT-Step20` | `bf5b04ea5980` | 10 | 10,4 GB |
| `models/Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step73` | `7dac95f9880a` | 9 | 10,4 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los checkpoints. Los nombres indican que todos parten de modelos base Qwen3.5 en variantes de 4B y 9B parametros, sobre los que el autor aplico etapas sucesivas de ajuste supervisado (SFT), optimizacion directa de preferencias (DPO) y GSPO, un algoritmo de optimizacion por politica orientado a tareas de razonamiento. Los sufijos `mask` y `equal` sugieren variantes de enmascarado de tokens y de ponderacion de ejemplos; `ObjectAdv` y `CodeObjAdv` apuntan a etapas con ventaja por objeto y por codigo; `MixedCoT` indica mezcla de cadenas de pensamiento en los datos de entrenamiento. No se documenta el numero de tokens de entrenamiento, la composicion de los datasets ni si hubo RLHF adicional.

El repositorio incluye dos datasets que probablemente alimentaron parte de ese pipeline: `mmsi-hss-qwen4max-threejs-sft-v8` (1,9 GB, 19 ficheros), orientado a generacion de codigo Three.js, y `sim2real-qwenimage-single-10059` (8,0 GB, 20 ficheros), orientado a imagen. La carga de un checkpoint concreto requiere descargar selectivamente una subcarpeta, por ejemplo con `snapshot_download("cocotofficial/cocot-archive", allow_patterns="models/<name>/*")`.

## Capacidades

- Generacion de texto y razonamiento: los checkpoints derivan de Qwen3.5 y las etapas GSPO y CoT apuntan a tareas de razonamiento multi-paso; no hay evaluacion publicada que lo cuantifique.
- Generacion de codigo: el sufijo `CodeObjAdv` y el dataset `threejs-sft-v8` sugieren especializacion en codigo, en particular JavaScript y Three.js.
- Cadena de pensamiento: los nombres `MixedCoT` y las etapas GSPO indican entrenamiento con trazas de razonamiento; no se detalla el formato de las etiquetas.
- Procesamiento de imagen: el dataset `sim2real-qwenimage-single-10059` apunta a un flujo de imagen, pero no se especifica si los checkpoints archivados son multimodales.
- Tool calling y function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Recuperacion de artefactos retirados: descargar una subcarpeta concreta para reproducir un experimento previo del autor, verificando la integridad mediante los hashes sha256 y git blob id documentados en la model card.
- Investigacion sobre pipelines de alineacion: comparar los checkpoints SFT, DPO y GSPO de un mismo modelo base (4B) para estudiar el efecto de cada etapa sobre el comportamiento del modelo.
- Estudio de GSPO frente a DPO: los checkpoints `Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02` y sus continuaciones GSPO con `ObjectAdv` permiten aislar el efecto de la etapa de optimizacion por politica.
- Analisis de mezcla de cadenas de pensamiento: el checkpoint `ObjectAdv-MixedCoT-SFT-Step20` sirve para evaluar como afecta la mezcla de trazas CoT al rendimiento en tareas de razonamiento.
- Generacion de escenas Three.js: el dataset `mmsi-hss-qwen4max-threejs-sft-v8` puede reutilizarse para ajustar o evaluar modelos en generacion de codigo de escenas 3D.
- Reentrenamiento de flujos sim2real de imagen: el dataset `sim2real-qwenimage-single-10059` (8,0 GB, 10.059 muestras segun el nombre) es util como corpus para experimentos de generacion o edicion de imagen.
- Auditoria de licencias: al estar bajo Apache 2.0, los checkpoints pueden inspeccionarse y reutilizarse en entornos corporativos, siempre que se respete la atribucion y se verifique el origen de los datos de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los checkpoints de 4B y 17-19 GB para los de 9B, segun el tamano de los ficheros safetensors (10,4 GB y 18,8 GB respectivamente).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5 GB (4B) y 10 GB (9B), calculada a partir del numero de parametros; no se distribuyen pesos cuantizados.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 3 GB (4B) y 6 GB (9B), requiriendo cuantizacion en el momento de la carga.
- GPU recomendadas: A100 40/80 GB o H100 para los 9B en BF16 con lotes grandes; RTX 4090 (24 GB) suficiente para los 9B en BF16 y para los 4B con margen amplio; RTX 3090/4080 (16-24 GB) adecuadas para los 4B.
- GPU de consumo: los 4B caben en GPUs de 8 GB en cuantizacion de 4 bits y en 12-16 GB en BF16; los 9B requieren al menos 12 GB en 4 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp son compatibles con safetensors de Qwen; Ollama requeriria conversion a GGUF. No se documenta compatibilidad verificada con estos servidores para estos checkpoints concretos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `cocotofficial/cocot-archive` (checkpoints 4B/9B) | 4B y 9B | No disponible | Apache 2.0 | Archivo de repos retirados, 0 descargas | Copias byte a byte verificadas por sha256 |
| Qwen3.5 4B / 9B (modelos base) | 4B y 9B | No disponible | Apache 2.0 (segun Qwen) | Publicados por el equipo Qwen | Base sobre la que se ajustaron los checkpoints archivados |
| `cocot-sft-final`, `cocot-dpo-4b-final`, `cocot-gspo-final` | 4B (segun nombre) | No disponible | Apache 2.0 | Repos activos del autor | Releases vigentes frente a las archivadas |
| `Qwen3.5-4B-CoCoT-SFT-final`, `Qwen3.5-4B-CoCoT-DPO-final` | 4B | No disponible | Apache 2.0 | Repos activos del autor | Versiones finales de las variantes archivadas |

La comparativa se limita a los modelos mencionados en la propia model card, ya que no hay datos de rendimiento que permitan contrastar con alternativas externas.

## Limitaciones y advertencias

- El repositorio es un archivo de modelos retirados, no una release mantenida; los modelos activos del autor son otros y no hay garantia de soporte ni de correccion de errores.
- Descargas y likes a cero: no existe evidencia publica de uso ni de validacion por parte de la comunidad.
- No hay benchmarks, evaluaciones de seguridad ni analisis de sesgos publicados.
- No se documenta el dataset de ajuste completo; los dos datasets incluidos cubren solo parte del pipeline, por lo que no se puede verificar la procedencia de los datos de SFT, DPO y GSPO.
- Los checkpoints derivan de Qwen3.5 y heredan las limitaciones del modelo base, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; al ser modelos ajustados con CoT y sin evaluacion publicada, debe asumirse el riesgo habitual de los modelos de su tamano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar de forma independiente las condiciones de los modelos base Qwen3.5 y de los datasets de terceros que pudieran haberse usado en el ajuste.
- El repositorio ocupa 140,7 GB; la descarga selectiva por subcarpeta es imprescindible para evitar transferencias innecesarias.
- Los nombres de carpeta indican configuraciones experimentales (mascaras, pesos igualados, etapas de ventaja); no hay documentacion que explique la diferencia funcional entre ellas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cocotofficial/cocot-archive
- Perfil del autor: https://huggingface.co/cocotofficial
- Dataset `mmsi-hss-qwen4max-threejs-sft-v8`: https://huggingface.co/datasets/cocotofficial/mmsi-hss-qwen4max-threejs-sft-v8
- Dataset `sim2real-qwenimage-single-10059`: https://huggingface.co/datasets/cocotofficial/sim2real-qwenimage-single-10059
- Repos activos mencionados en la model card: `cocot-sft-final`, `cocot-dpo-4b-final`, `cocot-gspo-final`, `Qwen3.5-4B-CoCoT-SFT-final`, `Qwen3.5-4B-CoCoT-DPO-final` (bajo https://huggingface.co/cocotofficial)
