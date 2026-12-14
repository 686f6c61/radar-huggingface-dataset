# macncrash/Qwen4-4B-Nano-40L-10E-TableFree-v0.1

## Resumen

Qwen4-4B-Nano-40L-10E-TableFree-v0.1 es un checkpoint experimental publicado por el usuario independiente macncrash en Hugging Face. Se trata de un submodelo podado quirúrgicamente a partir de Qwen/Qwen4-35B-A3B (Apache 2.0), del que se han eliminado los 137 tensores de Layer-2 Per-Layer Embedding (PLE, unos 20.5B de parametros) y 31 tensores MTP, conservando las 40 capas del transformer original. El resultado declarado por el autor es de 4.489.033.584 parametros totales (4.042B de lenguaje mas 0.447B de vision), con enrutamiento MoE 40x10 top-4.

El modelo se presenta como una prueba de concepto de "cirugia estructural" reproducible: demuestra que es posible eliminar la tabla PLE y reducir los expertos de 256 a 10 por capa sin perder profundidad, y exportar el resultado a GGUF (IQ4_XS de 2.42 GiB, Q4_K_M de 2.54 GiB) y a un formato propietario NVFP4 de 2.58 GiB. Se construye junto a blackfoldx.cpp, un motor de inferencia del propio autor, y apunta a ejecutarse en GPUs de 4-6 GB.

Ahora bien, el propio autor califica el checkpoint como v0.1 experimental y advierte de que solo ha entrenado 1.200 micro-pasos con cross-entropy de etiquetas duras, sin logits de profesor. En sus propias evaluaciones held-out en BF16, el modelo obtiene 0/10 en codigo, 2/10 en respuesta final de matematicas, 3/10 en tool calling JSON estricto y una perplejidad de prosa inglesa de 301-354. Es, por tanto, un artefacto de investigacion sobre arquitectura y tooling, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (30 capas Gated DeltaNet + 10 capas QSA Full Attention), 40 capas totales, top-4 de 10 expertos por capa, sin tablas PLE |
| Parametros totales | 4.489.033.584 (4.042B LM + 0.447B vision) |
| Parametros activos | no disponible (top-4 sobre 10 expertos por capa, sin cifra oficial) |
| Longitud de contexto | no disponible como valor nominal; el autor reporta una recuperacion verbatim a 107.456 tokens en NIAH (1/3 de aciertos) |
| Tipos de cuantizacion | GGUF IQ4_XS, GGUF Q4_K_M, BLACKFOLDX NVFP4 (minimo 4.50 bits/param), proyector visual Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 empaquetado), GGUF (V3, variante qwen4exp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B y aplica una poda estructural en dos frentes. Primero elimina por completo los 137 tensores `*.ple.*` (Layer-2 Per-Layer Embedding), unos 20.5B de parametros, y 31 tensores MTP, dejando `ple_layer_ids = []`. Segundo, reduce los expertos MoE de 256 a 10 por capa mediante truncamiento top-K sin modificar (`--prune-mode truncate`) con un amortiguamiento de `0.20x` en `down_proj` en el paso 0. Se conservan las 40 capas (30 Gated DeltaNet y 10 QSA Full Attention) y los 40 bloques `shared_expert` siempre activos, con `embed_tokens` y `lm_head` sin atar.

El entrenamiento de este v0.1 consistio en solo 1.200 micro-pasos con cross-entropy de etiquetas duras (`kl=0.0`, sin logits de profesor), tras la eliminacion de los 20.5B de parametros PLE. Los pesos de vision (333 tensores `model.visual.*`) se mantuvieron congelados y se exportaron como GGUFs `mmproj` independientes. El autor declara que todos los binarios emitidos se auditaron a nivel de tensor y no contienen tensores por debajo de 3 bits: `lm_head` se protege en Q8_0 (GGUF) o W8 (NVFP4, 8.016 bits/param con escalas por fila), y routers, norms y parametros de decaimiento/conv1d de GDN se mantienen en F32/BF16. La entropia normalizada final del router MoE es de 0.962 en el rango [0,1].

## Capacidades

- Generacion de texto: funcional a nivel estructural, aunque con perplejidad de prosa inglesa muy alta (301-354) en evaluacion held-out.
- Razonamiento matematico: 2/10 de coincidencia en respuesta final, con solo 1/10 de razonamiento plenamente solido segun el autor.
- Generacion de codigo: 0/10 en las pruebas held-out reportadas.
- Tool calling / function calling: 3/10 en JSON estricto.
- Razonamiento multi-paso y agentes: no demostrado en este checkpoint.
- Capacidades multilingues: no disponibles ni evaluadas.
- Vision: los pesos visuales estan incluidos pero sin alinear; el autor reporta 1/3 de acierto en sondas de color solido por sesgo hacia el rojo.
- Recuperacion de contexto largo: 1/3 en NIAH, con fallo a 13.6K y 54.3K tokens y un unico acierto verbatim a 107.456 tokens.
- Modo de pensamiento explicito: no disponible.

## Casos de uso

- Investigacion sobre poda de modelos MoE: sirve como caso reproducible de eliminacion de tablas PLE y truncamiento de expertos (256 a 10) conservando las 40 capas, con telemetria completa en `benchmarks/*.json`.
- Estudio de formatos de cuantizacion: los artefactos GGUF IQ4_XS, Q4_K_M y NVFP4 permiten comparar tecnicas de empaquetado y auditar la presencia de tensores sub-3-bit a nivel de binario.
- Desarrollo y validacion de motores de inferencia: el modelo esta pensado para blackfoldx.cpp y llama.cpp (b13017+, variante qwen4exp), por lo que es util para probar parsers GGUF y kernels NVFP4 en GPUs Blackwell.
- Pruebas de ajuste a VRAM reducida: las proyecciones del autor apuntan a encajes en 4-6 GB nominales, utiles para validar estrategias de offload y gestion de memoria en GPUs de consumo.
- Base para iteraciones v0.2: el autor planea un siguiente checkpoint con KL de profesor intacto y una base TableFree, por lo que este v0.1 sirve como linea base de comparacion.
- Docencia y divulgacion sobre arquitecturas hibridas: la combinacion de Gated DeltaNet y QSA Full Attention con MoE top-4 es un caso didactico de arquitectura hibrida moderna.
- Evaluacion de sesgos en vision: el sesgo hacia el rojo detectado en las sondas de color es un ejemplo practico de desalineacion de un proyector visual congelado.

## Benchmarks y rendimiento

Datos reportados por el autor en evaluaciones held-out en BF16 (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| Codigo (held-out) | 0/10 |
| Matematicas (coincidencia respuesta final) | 2/10 |
| Matematicas (razonamiento plenamente solido) | 1/10 |
| Tool calling JSON estricto | 3/10 |
| Perplejidad prosa inglesa | 301-354 |
| NIAH (recuperacion en contexto largo) | 1/3 (fallo a 13.6K y 54.3K; acierto a 107.456) |
| Sondas de color en vision | 1/3 |
| Entropia normalizada del router MoE | 0.962 en [0,1] |
| Cross-entropy en entrenamiento | 0.38 |

Telemetria de silicio reportada: deltas de VRAM en `nvidia-smi` de 3.29-5.38 GiB (3.369-5.509 MiB) sobre una RTX PRO 6000 Blackwell Max-Q de 96 GB, con 50.207 MiB ya ocupados por otros procesos. El autor advierte que no se probo ninguna GPU fisica de 4 o 6 GB.

## Requisitos de hardware

- VRAM estimada: el autor reporta deltas medidos de 3.29-5.38 GiB en una RTX PRO 6000 Blackwell Max-Q; las proyecciones a 4 GB y 6 GB nominales no incluyen reservas del servidor de display del sistema operativo.
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q (unica placa en la que se midio); se apunta a GPUs Blackwell para el formato NVFP4. No se probo ninguna GPU de 4 o 6 GB.
- GPU de consumo: el autor proyecta encaje en 4-6 GB nominales, pero no lo ha verificado en silicio fisico; no hay datos para RTX 4090, RTX 4060 u otras.
- Opciones de despliegue: llama.cpp b13017+ (variante qwen4exp) y blackfoldx.cpp; el GGUF Q4_K_M esta auditado pero su runtime no se ha probado.
- Latencia y throughput: no disponibles.
- Formatos disponibles: IQ4_XS (2.42 GiB), Q4_K_M (2.54 GiB), mmproj Q8_0 (585.74 MiB), mmproj BF16 (861.00 MiB) y NVFP4 single-file (2.58 GiB, export verificado pero no ejecutado en silicio de 4 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-4B-Nano-40L-10E-TableFree v0.1 | 4.49B (4.04B LM + 0.45B vision) | no disponible (NIAH hasta 107K) | Apache 2.0 | Experimental, 0 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, A3B activos | no disponible | Apache 2.0 | Modelo original completo con tablas PLE |
| wolledotai/Qwen4-35B-A3B-TableFree | no disponible | no disponible | no disponible | Base TableFree mencionada por el autor, no usada en v0.1 |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental v0.1: solo 1.200 micro-pasos de entrenamiento con etiquetas duras y sin destilacion de profesor; no es apto para produccion.
- Rendimiento muy bajo en tareas practicas: 0/10 en codigo, 2/10 en matematicas, 3/10 en tool calling JSON y perplejidad de prosa inglesa de 301-354.
- Vision desalineada: 1/3 en sondas de color por sesgo hacia el rojo; el proyector visual se congelo durante el entrenamiento y la calidad del ViT empaquetado en NVFP4 no se ha evaluado.
- Contexto largo fragil: NIAH de 1/3 con fallos a 13.6K y 54.3K tokens pese a un acierto a 107.456 tokens.
- Riesgo elevado de alucinacion y salidas incoherentes dada la perplejidad reportada.
- Idiomas soportados no documentados; no hay evaluacion multilingue.
- Telemetria de hardware limitada: todas las medidas se tomaron en una unica RTX PRO 6000 Blackwell Max-Q con 50.207 MiB ya ocupados; no se probo ninguna GPU de 4 o 6 GB.
- El GGUF Q4_K_M, el mmproj BF16 y el bundle NVFP4 estan auditados pero no ejecutados en runtime.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el estado experimental y la calidad reportada desaconsejan cualquier despliegue real.
- El alcance del recuento de parametros figura como no verificado en la informacion de Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/macncrash/Qwen4-4B-Nano-40L-10E-TableFree-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor blackfoldx.cpp: https://github.com/macncrash/blackfoldx.cpp
- Base TableFree mencionada (no usada en v0.1): https://huggingface.co/wolledotai/Qwen4-35B-A3B-TableFree
- Telemetria y auditorias: `benchmarks/v2_final_eval.json`, `v1_final_eval.json`, `v2_silicon_bench.json`, `v2_tuned_vram.json`, `v2_gguf_audit.json`, `v2_nvfp4_export_manifest.json`, `v2_surgery_report.json` (incluidos en el repositorio del modelo)
