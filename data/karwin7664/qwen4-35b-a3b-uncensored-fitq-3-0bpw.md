# karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw

## Resumen

`Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw` es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, derivado a su vez de `Qwen/Qwen4-35B-A3B`. Lo publica el usuario `karwin7664` en Hugging Face el 25 de diciembre de 2026 y su interés principal es que reduce un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos a un payload de 33,30 GiB (3,0 bits por peso de media en el trunk, con el codificador de vision cuantizado a int8).

La cuantizacion se realizo con `fitq v1.0.2` en modo `--quality fast` y `--effort keep256`, y el autor documenta verificacion end-to-end (`python -m fitq.verify`, `vx inspect`, `SHA256SUMS.txt`). El formato `.fitq` se presenta como determinista y neutral respecto al hardware: un mismo archivo `model.fitq` se ejecuta en CUDA (`sm_70` a `sm_120`) y en Apple Metal mediante el runtime CUDAXceed, sin reconversion especifica por arquitectura.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de 35B con ventana de contexto y capacidades de imagen-texto en GPUs de gama alta de consumo o en un unico acelerador profesional, a un coste de almacenamiento muy inferior al de los pesos en precision completa. La variante "Uncensored" implica que el ajuste alineador del modelo original ha sido atenuado por el autor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal imagen-texto, segun la nomenclatura Qwen4; detalles exactos de capas y expertos no disponibles |
| Parametros totales | 35B (35.000 millones, por el nombre del modelo) |
| Parametros activos | 3B (3.000 millones, por el sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization) a 3,0 bpw de media en el trunk y int8 en el codificador de vision |
| Idiomas soportados | Ingles, coreano, chino mandarin y japones |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ v1, 33.166 tensores, 35.755.732.224 bytes); no se distribuyen pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es `OpenUncensored/Qwen4-35B-A3B-Uncensored`, un ajuste del `Qwen/Qwen4-35B-A3B` de la familia Qwen4, con arquitectura de mezcla de expertos y pipeline `image-text-to-text`. El checkpoint publicado aquí no incorpora entrenamiento nuevo: es una conversion de pesos. Segun la model card, la receta exacta fue `fitq quantize --model OpenUncensored/Qwen4-35B-A3B-Uncensored --bpw 3.0 --quality fast --effort keep256 --vision int8 --allow-lowbit`.

La innovacion tecnica destacable es el propio formato FITQ 1.0: cuantizacion trellis ("trellis-quantization") de codigos deterministas, con un payload empaquetado en un unico archivo de 35.755.732.224 bytes (`model.fitq`) acompañado de `fitq_stats.json` (4,64 MiB) con las estadisticas de conversion. El archivo declara 33.166 tensores y 35.742.006.568 bytes de datos de tensores, con el bloque de datos empezando en el byte 13.713.408. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el ajuste "Uncensored" empleo RLHF, DPO u otra tecnica.

## Capacidades

- Generacion de texto multilingue en ingles, coreano, chino y japones.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con preprocesador de video declarado (`video_preprocessor_config.json`), lo que sugiere soporte de entrada de video aunque no se detalla en la model card.
- Arquitectura MoE con 3B de parametros activos, lo que reduce el coste de inferencia por token frente a un denso de 35B.
- Razonamiento, codigo y matematicas: no se detalla explicitamente en la informacion disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Comportamiento "uncensored" heredado del modelo base: el ajuste de alineacion del Qwen4 original ha sido atenuado por OpenUncensored, sin que se detalle la metodologia.

## Casos de uso

- Inferencia multimodal en un unico acelerador: con 33,30 GiB de payload en 3,0 bpw, el modelo se carga en una unica GPU de 48 GB o en configuraciones de 24-32 GB con cuantizacion adicional, permitiendo describir imagenes y extraer informacion de documentos escaneados sin clúster multi-GPU.
- Analisis de documentos e imagenes de interfaz: el soporte imagen-texto y el preprocesador de video permiten construir pipelines de extraccion de datos de capturas, formularios o diapositivas, con el ahorro de latencia que supone activar solo 3B de parametros por token.
- Investigacion sobre comportamiento de modelos sin alinear: el sufijo "Uncensored" permite estudiar respuestas no filtradas y evaluar el impacto de las capas de alineacion, comparando contra el Qwen4-35B-A3B original.
- Evaluacion de formatos de cuantizacion de baja precision: el checkpoint sirve como caso de prueba reproducible de FITQ 3,0 bpw con `--quality fast`, para medir la degradacion de calidad frente al modelo en alta precision.
- Despliegue portable CUDA y Apple Metal: al ser hardware-neutral, el mismo `model.fitq` se puede servir con `vx serve ./model.fitq` en GPUs NVIDIA sm_70 a sm_120 y en equipos Apple con Metal, simplificando la distribucion de artefactos entre entornos de desarrollo y produccion.
- Procesamiento de texto multilingue en lenguaje de videos o contenido de Asia oriental: los idiomas declarados (en, ko, zh, ja) cubren casos de localizacion para mercados de Corea, China y Japon con un solo modelo.
- Reproducibilidad y verificacion de integridad en pipelines MLOps: la publicacion incluye `SHA256SUMS.txt`, `model.fitq.sha256` y salida de `fitq.verify`, lo que permite verificar el artefacto en CI antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload en disco es de 33,30 GiB (3,0 bpw de media en el trunk, vision en int8). Cargar el modelo completo requiere del orden de 34-36 GB de VRAM libres para pesos, mas la cache KV y el buffer de activaciones, cuyo tamano depende de la longitud de contexto (no disponible). Conviene prever al menos 40-48 GB para contexto largo; para contexto corto, un montaje de 36-40 GB efectivos puede ser suficiente, pero no se publican medidas de VRAM en tiempo de ejecucion.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB, A6000 / RTX 6000 Ada 48 GB, RTX 5090 (32 GB) solo con contexto muy reducido o cuantizacion adicional del archivo `.fitq`.
- Cabe en GPU de consumo: en 32 GB (RTX 5090, serial sm_120 soportado) de forma muy ajustada; en 24 GB (RTX 4090, sm_89) no sin reducir precision adicional, no documentado. En Apple Silicon via Metal el requisito real de memoria unificada es similar al tamaño del payload.
- Opciones de despliegue: runtime FITQ propio, comandos `vx inspect ./model.fitq` y `vx serve ./model.fitq`, con CUDAXceed como capa de ejecucion para CUDA y Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Multimodal | Licencia | Observaciones |
|---|---|---|---|---|---|---|
| `karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw` (este) | 35B totales / 3B activos | No disponible | FITQ 1.0 a 3,0 bpw, vision int8 | Si (imagen-texto, config. de video) | Apache 2.0 | Variante sin alinear; runtime FITQ; 0 descargas en la fecha de publicacion |
| `OpenUncensored/Qwen4-35B-A3B-Uncensored` | 35B totales / 3B activos | No disponible | Pesos originales, no disponible | Si | Apache 2.0 | Modelo base del cual se deriva el cuantizado; mayor ocupacion de memoria |
| `Qwen/Qwen4-35B-A3B` | 35B totales / 3B activos | No disponible | Pesos originales, no disponible | Si | Apache 2.0 segun el modelo derivado | Modelo original con alineacion completa |
| Alternativas densas MoE de ~35B | No disponible | No disponible | No disponible | No disponible | No disponible | No hay datos comparables en la informacion proporcionada |

No se dispone de resultados de benchmarks del checkpoint ni del modelo base en la informacion disponible, por lo que no es posible comparar rendimiento numerico con otras variantes.

## Limitaciones y advertencias

- La model card no documenta ningun resultado cuantitativo de calidad; la conversion con `--quality fast` a 3,0 bpw puede implicar degradacion frente al modelo sin cuantizar, no medida por el autor.
- El checkpoint es "Uncensored": el alineador de seguridad del Qwen4 original ha sido atenuado, por lo que puede producir contenido sensible o no seguro y no es recomendable su uso expuesto directamente a usuarios finales sin filtros propios.
- Idiomas no declarados (incluido el castellano) no estan soportados oficialmente; el rendimiento en ellos no esta medido.
- La ventana de contexto no se especifica en la model card del cuantizado; hay que consultarla en la del modelo base antes de disenar aplicaciones.
- Restricciones de licencia: Apache 2.0 heredada del upstream, lo que permite uso comercial; conviene revisar que no existan terminos adicionales en el modelo base `Qwen/Qwen4-35B-A3B`.
- Dependencia de un runtime especifico (FITQ v1.0.2 / CUDAXceed): no hay conversiones a GGUF, safetensors ni integracion declarada con vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue y el ecosistema de herramientas disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de su creacion; no existe evidencia de comunidad, pruebas independientes ni mantenimiento continuado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad (truthfulness, tasas de alucinacion) para este checkpoint ni para sus antecesores en la informacion disponible.
- El tamaño exacto en disco (35,76 GB) excede ligeramente lo esperable para 35B a 3,0 bpw debido al codificador de vision en int8 y a los metadatos; hay que considerar espacio adicional para cache y ficheros intermedios durante la descarga y verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw
- Modelo base (variante sin alinear): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero de pesos: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw/blob/main/model.fitq
- Licencia: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw/blob/main/LICENSE
