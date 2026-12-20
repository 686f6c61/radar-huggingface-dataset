# Mauruk/welding-physics-ai-artifacts

## Resumen

`Mauruk/welding-physics-ai-artifacts` es un repositorio de artefactos (checkpoints de PyTorch, exportaciones ONNX listas para WebGPU y datasets 3D MLS-MPM) que acompana a cuatro manuscritos de investigacion sobre IA fisica aplicada a soldadura ("Welding Physics AI", Papers Tracks A v2, B v3, C v2 y D v1). No es un unico modelo generativo, sino un paquete de modelos especializados: operadores neuronales lineales para campos termicos y de distorsion elastoplastica, un transformer de chunking de acciones para control en tiempo real y un resumen de entrenamiento con RL de un Qwen2.5-7B.

Su relevancia radica en que cubre el ciclo completo de un gemelo digital de soldadura: simulacion 3D de elementos materiales (MLS-MPM), surrogates neuronales entrenados con PDE de Goldak, control diferenciable a 228,7 Hz e inferencia en navegador sin servidor mediante WebGPU. El repositorio ocupa 0,4 GB y contiene 23 archivos verificados con SHA-256 en la primera ola ("Wave 1").

El idioma declarado es ingles y la licencia es dual: Apache-2.0 para checkpoints y grafos ONNX, y CC BY 4.0 para datasets MPM, recortes termicos e informes de manifiesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: operadores neuronales lineales (LinearNO), transformer de chunking de acciones (Stage 4A v3), surrogates elastoplasticos LinearNO-3D, Conv3d-free ONNX |
| Parametros totales | Variable por artefacto: 8,33 M (Stage 4A v3), 30,9 M (Stage 4D LinearNO-3D), 80 M (ThermoForge v2.1, pendiente en Wave 2); Qwen2.5-7B referenciado en el resumen CI de WP-B4 |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje de contexto largo; entradas tensoriales de 12x10x8 en los crops termicos) |
| Tipos de cuantizacion | FP32 y FP16 en exportaciones ONNX; float16 en los crops termicos `.npz` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (checkpoints y ONNX) y CC BY 4.0 (datasets MPM, crops termicos e informes) |
| Formato de pesos | PyTorch `.pt`, ONNX (opset 17) y `.npz`/`.json` para datasets e informes |

## Arquitectura y entrenamiento

El repositorio agrupa varios modelos con enfoques distintos. En el Track B, `4B-LinearNO-Ens` es un ensamblado de operadores neuronales lineales entrenado en 5 folds (v1) y 3 folds (v2) sobre estaciones MLS-MPM de espesores multiples (3, 6 y 12 mm); la v2 amplia a 2.400 estaciones anadiendo 600 de chapa fina MIG y reporta 0,1040 mm de MAE OOF y 95,62 % de exactitud, con AUROC de 1,0000 en burn-through fuera de distribucion. `Stage 4A v3` es un transformer de chunking de acciones con cabeza DPC residual (8,33 M de parametros, 228,7 Hz, 100 % de exito en distribucion). `Stage 4D LinearNO-3D` (30,9 M) modela distorsion elastoplastica en 3D con 10,81 ms de inferencia, y su variante `c4c` incorpora cinetica de fases Koistinen-Marburger y Leblond-Devaux para acero S960QL.

El Track C documenta un benchmark de 4.000 trayectorias PDE 3D sobre cuatro aleaciones (S355, Al 2219, S960QL e Inconel 718), con 0 NaN y 0,0078 % de error energetico maximo, y un estudio PEFT de 16 disparos por aleacion (8/8 PASS, RMSE no vista de 31,33 +/- 2,09 K, Melt-IoU de 0,8784). El Track D exporta los modelos a ONNX sin operaciones `Conv3d` para ejecucion en WebGPU: el `4B-LinearNO` FP16 logra 7,74 ms por 12 estaciones en GPU Metal y el `Stage 4C` sin `Conv3d` corre en 18,62 ms en GPU y 38,80 ms en CPU. El resumen `WP-B4` reporta un entrenamiento RL de tres semillas con PocketRL ActGRA sobre Qwen2.5-7B (86,98 +/- 19,07 % Macro, pico de 99,06 % en la semilla 44, 0,21 % de teletransporte).

## Capacidades

- Prediccion de campos termicos 3D de soldadura mediante operadores neuronales lineales entrenados con la PDE de Goldak.
- Deteccion de burn-through en chapa fina (AUROC de 1,0000 en evaluacion fuera de distribucion).
- Prediccion de distorsion elastoplastica 3D con cinetica de fases para aceros de alta resistencia (S960QL).
- Control de robot en tiempo real a 228,7 Hz mediante transformer de chunking de acciones con cabeza DPC.
- Adaptacion few-shot por aleacion mediante PEFT (16 disparos, 8/8 PASS en el informe WP-C2b).
- Inferencia en navegador sin servidor mediante ONNX + WebGPU (estudio 3D en vivo).
- Generacion de datasets sinteticos MLS-MPM verificados con SHA-256.
- Capacidades de agente y razonamiento multi-paso: solo de forma indirecta a traves del resumen CI de Qwen2.5-7B en WP-B4; no es una capacidad del paquete de artefactos en si.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Gemelo digital de soldadura en navegador: cargar los ONNX del Track D en una aplicacion WebGPU para visualizar campos termicos y distorsion sin backend, con latencias de 7,74 ms (FP16 LinearNO) y 18,62 ms (Stage 4C).
- Control en tiempo real de celda robotica: usar `Stage 4A v3` (8,33 M de parametros, 228,7 Hz) como politica de chunking de acciones en un lazo de control de soldadura MIG.
- Deteccion temprana de burn-through en chapa fina: emplear `4B-LinearNO-Ens v2` sobre crops termicos 12x10x8 para disparar alarmas antes de la perforacion, dado su AUROC de 1,0000 fuera de distribucion.
- Prediccion de distorsion en componentes de acero de alta resistencia: aplicar `Stage 4D LinearNO-3D c4c` con cinetica Koistinen-Marburger y Leblond-Devaux para estimar distorsiones con MAE de 0,00997 grados en 10,94 ms.
- Adaptacion rapida a nuevas aleaciones: reentrenar adaptadores PEFT con 16 muestras por aleacion para incorporar materiales no vistos manteniendo RMSE de 31,33 K.
- Generacion de datasets sinteticos para entrenamiento: usar los 1.800 y 2.400 estaciones MLS-MPM y los crops termicos `.npz` como fuente de datos verificada para entrenar nuevos surrogates.
- Validacion de estrategias de soldadura por pasos (Pilgerschritt): emplear el informe WP-C4c (prueba FEM Hex8 J2 de 50 casos) para comparar reducciones de distorsion del 55 % medio y hasta el 75,39 % maximo.

## Benchmarks y rendimiento

| Metrica | Valor reportado | Artefacto |
|---|---|---|
| MAE OOF (v1) | 0,1141 mm | `4B-LinearNO-Ens v1` |
| Exactitud DVS (v1) | 93,83 % | `4B-LinearNO-Ens v1` |
| MAE OOF (v2) | 0,1040 mm | `4B-LinearNO-Ens v2` |
| Exactitud (v2) | 95,62 % | `4B-LinearNO-Ens v2` |
| AUROC burn-through OOD | 1,0000 | `4B-LinearNO-Ens v2` |
| Inferencia Stage 4A v3 | 228,7 Hz | `Stage 4A v3` |
| MAE distorsion | 0,0058 grados | `Stage 4D LinearNO-3D` |
| MAE distorsion c4c | 0,00997 grados (3 semillas) | `Stage 4D c4c` |
| Inferencia Stage 4D | 10,81 ms / 10,94 ms | `Stage 4D` / `c4c` |
| Paridad ONNX FP32 | 0,000005 mm | `stage4b_linearno_fold0.onnx` |
| Paridad ONNX FP16 | 0,00321 mm | `stage4b_linearno_fold0_fp16.onnx` |
| Latencia ONNX FP16 | 7,74 ms / 12 estaciones (Metal GPU) | `stage4b_linearno_fold0_fp16.onnx` |
| Latencia Stage 4C | 18,62 ms GPU / 38,80 ms CPU | `stage4c_conv3d_free.onnx` |
| RMSE no vista PEFT | 31,33 +/- 2,09 K | `WP-C2b` |
| Melt-IoU PEFT | 0,8784 +/- 0,0095 | `WP-C2b` |
| Error energetico maximo | 0,0078 % | `WP-C1` |
| Macro RL Qwen2.5-7B | 86,98 +/- 19,07 % (pico 99,06 %) | `WP-B4` |

## Requisitos de hardware

- VRAM estimada: los modelos son pequenos (8,33 M a 30,9 M de parametros; los ONNX pesan entre 3,45 MiB y 6,88 MiB), por lo que caben en cualquier GPU consumer con menos de 1 GB de VRAM disponible.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Apple Silicon/Metal, RTX serie 30/40, integradas modernas) para los ONNX del Track D; para entrenamiento de `Stage 4D` o del Qwen2.5-7B de WP-B4 se recomienda una GPU de datacenter (A100, H100) o una RTX 4090 en el caso del 7B.
- Cabe en GPU consumer: si, los ONNX y checkpoints de 8-31 M de parametros caben en GPUs integradas y consumer; el Qwen2.5-7B referenciado en WP-B4 requiere ~14-16 GB en FP16.
- Opciones de despliegue: ONNX Runtime Web (WebGPU) para el Track D, PyTorch para los checkpoints `.pt`, y despliegue en navegador sin servidor segun el estudio en vivo.
- Latencia y throughput: 7,74 ms por 12 estaciones en Metal GPU (FP16), 18,62 ms GPU / 38,80 ms CPU (Stage 4C), 228,7 Hz (Stage 4A v3), 10,81 ms (Stage 4D).

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Los modelos de este repositorio son surrogates especificos de dominio (soldadura y mecanica de solidos) sin equivalentes directos identificados en la documentacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo de lenguaje: no debe usarse para generacion de texto, codigo ni conversacion general.
- Solo soporta ingles en los metadatos; los modelos son numericos y no tienen capacidades linguisticas reales.
- El rendimiento reportado (AUROC 1,0000, exactitud 95,62 %) corresponde a evaluaciones internas del autor; no hay validacion independiente.
- Varios artefactos de la Wave 2 (ThermoForge v2.1 80M, adaptadores PEFT aislados, shards `.npz` de 4.000 trayectorias y checkpoints WP-A3c de 10 semillas) no estan publicados en el repo y residen en un workstation local del autor.
- El entrenamiento RL de Qwen2.5-7B reporta una desviacion estandar alta (19,07 % en Macro) entre semillas, lo que indica variabilidad considerable.
- La licencia dual (Apache-2.0 para pesos y CC BY 4.0 para datasets) exige atribucion en el caso de los datasets; revisar terminos antes de uso comercial de los datos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de adopcion o mantenimiento por parte de la comunidad.
- Los modelos estan entrenados para aleaciones y espesores concretos (S355, Al 2219, S960QL, Inconel 718; 3/6/12 mm); su generalizacion a otros materiales o geometrias no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Mauruk/welding-physics-ai-artifacts
- Codigo fuente y scorecards JSON: https://github.com/mauruk/welding-physics-ai
- Estudio WebGPU 3D en vivo: https://www.maurer-christoph.de/ai/viz/welding/welding-twin-v2.html
