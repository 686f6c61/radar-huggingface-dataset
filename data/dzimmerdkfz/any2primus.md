# dzimmerdkfz/any2primus

## Resumen
Any2Primus es una familia de modelos fundacionales de imagen medica 3D (TC de torax) desarrollada por dzimmerdkfz. Destila profesores vision-lenguaje 2D basados en cortes (`AnyMC3D-CLIP`) en transformers nativos 3D `PrimusV3-S` de aproximadamente 73 M de parametros, manteniendo espacios de embedding alineados con `CXR-BERT` para recuperacion abierta, clasificacion zero-shot y transferencia 3D.

El repositorio publica tres checkpoints (`base_192`, `base_160` y `joint3`) en formato `.pt` de solo inferencia con pesos fp32. La innovacion principal es la destilacion cross-dimensional: convertir docenas de cabezas visuales 2D en una representacion volumetrica compacta que compite con baselines como COLIPRI y RadFinder en recuperacion cross-modal sobre CT-RATE.

Es relevante porque demuestra que un encoder 3D de ~73 M de parametros puede obtener un Mean R@1 de 30,12 % en recuperacion I2T/T2I sobre CT-RATE (1.493 volumenes) y AUROC zero-shot de 0,7649 en 18 hallazgos, con licencia Apache 2.0 y pesos distribuidos publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 3D `PrimusV3-S` (vision-language, destilacion) con torre de texto `CXR-BERT` acoplada |
| Parametros totales | ~73 M (encoder 3D) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, sin contexto secuencial de texto definido) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponibles (dominio: informes radiologicos en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (PyTorch, fp32, solo inferencia) |

## Arquitectura y entrenamiento
Any2Primus emplea un backbone 3D nativo `PrimusV3-S` de ~73 M de parametros que procesa volumenes de TC como tensores `(B, C, D, H, W)`. Las variantes `base_192` y `base_160` usan 3 canales correspondientes a tres ventanas de Hounsfield (pulmon, mediastino y hueso) con normalizacion ImageNet, mientras que `joint3` usa 1 canal con reescalado isotropo de 2 mm, recorte/relleno a 160³ a -1000 HU y recorte a `[-1000, 200]` normalizado a `[-1, 1]`.

El entrenamiento combina destilacion desde profesores 2D basados en cortes (`AnyMC3D-CLIP`) hacia el estudiante 3D, con una torre de texto `CXR-BERT` que alinea ambos embeddings en un espacio compartido de 512 dimensiones normalizado en L2. Los datos provienen del conjunto Joint4 (CT-RATE, Merlin, CancerVerse y nnU-Net) para `base_192`/`base_160`, y solo CT-RATE con tres cabezas de profesor (DINOv2, DINOv3 y PE-336) para `joint3`. `joint3` incorpora un checkpoint `p2_09` "norm-fixed" que mejora +0,56 pp el Mean R@1 respecto al checkpoint `p2_07` del paper.

## Capacidades
- Codificacion de volumenes TC 3D a embeddings de 512 dimensiones normalizados L2.
- Alineacion cross-modal imagen-texto para recuperacion abierta (I2T y T2I) contra informes radiologicos.
- Clasificacion zero-shot de 18 hallazgos sobre CT-RATE mediante similitud de embeddings.
- Transferencia a clasificacion supervisada (cabeza lineal, LoRA o ajuste completo) y segmentacion densa de 117 clases.
- Soporte de tres torres de texto en `joint3` (`dinov2`, `dinov3`, `pe336`).
- Extraccion solo-vision mediante `load_pretrained(..., with_text=False)` para evitar descargar la torre de texto.
- No dispone de tool calling, agentes, generacion autoregresiva ni multimodalidad general (audio, vision 2D fuera de CT).

## Casos de uso
- Recuperacion de informes similares en archivo radiologico: usar `encode_image` sobre TC 3D y comparar contra embeddings de informes con `CXR-BERT` para localizar estudios previos anotados, aprovechando el Mean R@1 de 30,12 % sobre CT-RATE.
- Triaje zero-shot de hallazgos: clasificar 18 patologias sin etiquetas especificas del centro mediante prompts textuales y similitud coseno, con AUROC 0,7649 en `joint3`.
- Preentrenamiento para segmentacion densa 3D: inicializar un cabezal de segmentacion de 117 clases con `joint3` o `base_192` y ajuste fino, alcanzando Dice 0,6797-0,7488 en `base_192`.
- Busqueda semantica abierta de cohortes: indexar embeddings de miles de TC y consultar en lenguaje natural para seleccionar casos de investigacion, con soporte de prompts libres en ingles.
- Clasificacion multi-etiqueta en produccion clinica asistida: congelar el encoder + LoRA, como demuestra el AUROC 0,8589 de `joint3` (benchmark oficial, deduplicacion por paciente).
- Integracion en pipelines PyTorch hospitalarios: cargar `model.pt` directamente con el paquete `any2primus` y ejecutar en una GPU con menos de 2,7 GB de disco y ~73 M de parametros de inferencia.
- Destilacion adicional: emplear los checkpoints como profesor 3D alineado con `CXR-BERT` para entrenar modelos mas pequenos en dominios especificos.

## Benchmarks y rendimiento

Recuperacion cross-modal (CT-RATE, 1.493 volumenes, Recall@1 %):

| Modelo | I2T R@1 | T2I R@1 | Mean R@1 [IC 95 %] | R@5 / R@10 |
|---|---:|---:|---:|---:|
| `base_192` | 30,61 | 29,62 | 30,12 [28,05, 32,25] | 53,33 / 62,85 |
| `joint3` / PE-336 | 22,84* | 25,34* | 24,09* [22,14, 26,04] | 46,57 / 58,06* |
| `joint3` / DINOv2 | 24,51* | 24,93* | 24,72* [22,74, 26,74] | 47,24 / 57,72* |
| `joint3` / DINOv3 | 22,04* | 22,25* | 22,14* [20,26, 24,05] | 45,36 / 55,24* |
| COLIPRI (checkpoint autor) | 26,93 | 27,21 | 27,07 | 50,92 / 60,70 |
| RadFinder (reproducido) | 12,73 | 12,94 | 12,83 | 31,26 / 40,94 |
| Jolia (reproducido) | 5,36 | 2,68 | 4,02 | 13,16 / 18,96 |

Clasificacion 18 hallazgos y segmentacion 117 clases:

| Modelo | Zero-shot AUROC / AUPRC (n=1.516) | Cls Linear AUROC | Cls LoRA AUROC | Cls Full FT AUROC | Seg Dice (Lin / LoRA / Full) |
|---|---:|---:|---:|---:|---:|
| `base_192` | 0,7141 / 0,3923 | 0,8391 | 0,8521 | 0,8683 | 0,2471 / 0,6797 / 0,7488 |
| `joint3` (p2_09, PE-336) | 0,7649 / 0,4561 | 0,8586 | 0,8589 | 0,8667 | 0,2914 / 0,6488 / 0,7308 |
| PrimusV3-S init aleatoria | no disponible | 0,6157 | 0,6628 | 0,7799 | 0,1006 / 0,5961 / 0,7431 |

\* Valores oficiales de `joint3` corresponden al checkpoint `p2_07` del articulo; el repo publica el `p2_09` con +0,56 pp medios en recuperacion sobre n=1.516.

## Requisitos de hardware
- VRAM estimada: pesos en fp32 de ~73 M de parametros (~292 MB) mas activaciones de volumen `(1, 3, 192, 192, 192)`; con batch 1 la inferencia cabe en 4-6 GB de VRAM aproximadamente (estimacion propia, no publicada por el autor).
- GPU recomendadas: RTX 4090, A100 o H100 para mayor throughput; el modelo tambien es apto para GPUs consumer de gama media-alta con al menos 6 GB.
- Despliegue: el autor publica un paquete Python `any2primus` con `load_pretrained` y `preprocess_ct_volume`. No se mencionan integraciones vLLM, llama.cpp, Ollama ni TGI (modelo de embeddings, no autoregresivo).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano en disco: 2,7 GB para todo el repositorio (multiples checkpoints y torres de texto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Mean R@1 CT-RATE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Any2Primus `base_192` | ~73 M | 192³, 3 canales | 30,12 | Apache 2.0 | Hugging Face |
| COLIPRI (autor) | no disponible | 192³ | 27,07 | no disponible | no disponible en la informacion |
| RadFinder (reproducido) | no disponible | 3D CT | 12,83 | no disponible | no disponible en la informacion |
| Jolia (reproducido) | no disponible | 3D CT | 4,02 | no disponible | no disponible en la informacion |

## Limitaciones y advertencias
- Evaluación restringida al dominio CT-RATE (torax); no se han documentado resultados fuera de imagen toracica.
- `base_160` no ha sido evaluado en los benchmarks oficiales (marcado como "not yet evaluated").
- Los valores oficiales de `joint3` en la tabla de recuperacion corresponden al checkpoint `p2_07` del artigo y no al `p2_09` publicado, lo que puede confundir comparaciones directas.
- El sesgo clinico y demografico del entrenamiento (CT-RATE mayoritariamente hospitalario) no se documenta en la model card.
- Riesgo de alucinacion en recuperacion texto-imagen: R@1 moderado (~30 %) implica que la mayoria de consultas no devuelven el informe correcto en primera posicion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta certificaciones regulatorias (CE, FDA) ni recomendaciones de validacion clinica.
- Idiomas y cobertura de informes limitados al ingles radiologico; no se declara soporte multilingue.
- Pesos en fp32 sin cuantizaciones oficiales publicadas; la integracion en entornos con VRAM reducida requiere cuantizacion propia no validada.
- El paquete `any2primus` se distribuye desde el repositorio del articulo; estabilidad y compatibilidad de versiones no estan garantizadas fuera de ese canal.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dzimmerdkfz/any2primus
- Articulo, repositorio y paquete `any2primus`: no se proporcionan enlaces explicitos en la informacion disponible.
