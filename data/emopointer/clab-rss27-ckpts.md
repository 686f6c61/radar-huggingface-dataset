# emopointer/clab-rss27-ckpts

## Resumen

DSI-Policy / CLab KUKA checkpoints (RSS 2027) es una colección de checkpoints publicada por el usuario emopointer en Hugging Face, correspondiente a los experimentos con el brazo robótico KUKA iiwa7 del método DSI-Policy y de sus baselines. No es un modelo de lenguaje generativo, sino un conjunto de pesos de políticas de imitación (imitation learning) orientadas a manipulación robótica y transferencia sim-to-real. El repositorio agrupa, para cada ejecución, el checkpoint con mejor tasa de éxito en dominio gaussiano, los track transformers (directorio `tt/`) y varios checkpoints adicionales empleados en las ablaciones del artículo.

El interés de esta publicación es fundamentalmente de reproducibilidad: permite a otros grupos de robótica reentrenar, comparar o auditar los resultados del paper, incluyendo políticas propias (DSI-Policy y sus ablaciones, variantes SSI-Policy/SSITR) y baselines reentrenados por los autores (Diffusion Policy, GreenAug, BEACON, UOT, DANN, MMD, Point Bridge, RCAN, CycleGAN). El repositorio ocupa 162,5 GB y contiene 73 archivos; la métrica reportada es el porcentaje de éxito medio sobre las tareas del suite, con 100 episodios por tarea, expresada como `sim source / Gaussian`.

La relevancia actual deriva de que el sim-to-real en manipulación robótica sigue siendo un cuello de botella abierto, y la publicación de checkpoints con métricas por tarea y ablaciones detalladas facilita la comparación rigurosa entre enfoques de domain adaptation y de aumento de datos. La licencia es mixta y parte de los pesos (los prefijos `pi05_*`) quedan sujetos a los términos de Gemma por su base PaliGemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSI-Policy (políticas de imitación con track transformers); baselines: Diffusion Policy, BEACON, DANN, UOT, MMD, Point Bridge, RCAN, CycleGAN, GreenAug, SSI-Policy/SSITR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento, `.pt` y `.ckpt`) |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | mixta (`license: other`, `license_name: mixed`); pesos propios pendientes de anuncio con la liberación del código; `*/pi05_*` sujetos a Gemma Terms of Use |
| Formato de pesos | PyTorch (`.pt`, `.ckpt`); también `.pth` en baselines |

## Arquitectura y entrenamiento

El repositorio contiene políticas de imitación para el KUKA iiwa7 evaluadas bajo un protocolo sim-to-real con dos suites (`easy` y `medium`). El método principal, DSI-Policy, se apoya en track transformers (directorio `tt/`) y en componentes de aumento de dominio, tal como evidencian las ablaciones publicadas: no-DA (sin data augmentation, manteniendo TT), no-TT (manteniendo DA), ablaciones de máscara y recorte (E1 mask14 sin crop, E2 box7+crop con semillas 42, 43 y 44, E3 crop-only), ablación de canal de identidad (B id single channel), bbox-slots y una variante con entrada RGB (A + RGB). Los baselines se reentrenaron con el código público de sus autores y se incluyen tanto en configuración real como en variantes co-train y source-only.

No se dispone de información sobre el número de tokens, composición del dataset, ni sobre el uso de RLHF o DPO, dado que no es un modelo de lenguaje. La model card indica que se eliminaron las rutas absolutas de las máquinas de entrenamiento: en las configuraciones de texto aparecen como `<root>` y dentro de los pickles de checkpoint se sustituyen por marcadores de igual longitud, de modo que el diseño de archivos y cada byte de los tensores permanecen inalterados. Se incluyen sumas md5 y sha256 de los archivos publicados.

## Capacidades

- Control de manipulación robótica mediante políticas de imitación sobre el brazo KUKA iiwa7.
- Transferencia sim-to-real evaluada con métricas de éxito por tarea (100 episodios por tarea).
- Aumento de dominio y adaptación de dominio (variantes co-train, source-only, video-adapt).
- Ablaciones controladas de componentes (track transformers, data augmentation, máscaras, recortes, canales de identidad).
- Reentrenamiento y comparación de baselines: Diffusion Policy, BEACON, GreenAug, UOT, DANN, MMD, Point Bridge, RCAN y CycleGAN.
- Traducción entre dominios visuales mediante CycleGAN (checkpoint `cyclegan.pt` de 0,091 GB).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento tipo thinking: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de resultados del paper: cargar los checkpoints con mejor éxito gaussiano por suite y método para verificar las cifras reportadas (`sim source / Gaussian`) tarea a tarea.
- Investigación en sim-to-real: usar las variantes co-train y source-only para estudiar la brecha entre dominio fuente y dominio gaussiano con las mismas arquitecturas y datos.
- Estudio de ablaciones: comparar `dsi_abl_noDA`, `dsi_abl_noTT`, `dsi_abl_e1_mask14_nocrop`, `dsi_abl_e2_box7crop_s42/s43/s44`, `dsi_abl_e3_croponly` y `dsi_abl_B_idchannel` para aislar la contribución de cada componente.
- Benchmarking de baselines: emplear los checkpoints reentrenados de Diffusion Policy, BEACON, UOT, DANN, MMD y GreenAug como referencia homogénea en la misma suite y protocolo de evaluación.
- Adaptación de dominio visual: utilizar el traductor CycleGAN junto con la política `dp_srconly` para experimentar con traducción de imágenes entre dominios.
- Fine-tuning sobre la base π0.5: los checkpoints `pi05_*` permiten partir de un backbone visión-lenguaje (PaliGemma) ya ajustado, respetando los términos de Gemma.
- Auditoría de robustez: evaluar la degradación de éxito entre dominio sim y gaussiano (por ejemplo, `dp_g500` pasa de 0,0 a 42,8 en la suite medium) para caracterizar fallos de generalización.

## Benchmarks y rendimiento

Resultados publicados en la model card (éxito medio %, formato `sim source / Gaussian`, 100 episodios por tarea). Se muestran los checkpoints más representativos de cada suite.

| Suite | Método | Checkpoint | Sim source / Gaussian |
|---|---|---|---|
| easy | DSI co-train (tt3 co-train TT) | ep120 step-83880 | 82,2 / 83,6 |
| easy | DSI source-only (source-only TT) | ep90 step-57240 | 77,0 / 76,4 |
| easy | DSI video-adapt (tt3 co-train TT) | ep100 step-63600 | 79,2 / 77,4 |
| easy | DP co-train | ep120 | 72,6 / 91,8 |
| easy | DP source-only | ep120 | 67,0 / 35,6 |
| easy | BEACON (real config) | ep300 | 53,0 / 70,2 |
| easy | UOT (paper hparams) | ep400 | 60,8 / 68,0 |
| easy | DANN co-train (w0.1) | ep540 | 14,0 / 16,8 |
| medium | DSI ablation E2 box7+crop seed 43 | ep80 step-147040 | 68,4 / 62,8 |
| medium | DSI ablation E2 box7+crop seed 42 | ep70 step-128660 | 65,2 / 63,6 |
| medium | DSI ablation E1 mask14 no crop | ep90 step-165420 | 60,6 / 59,6 |
| medium | DSI ablation bbox-slots | ep90 step-165420 | 59,6 / 58,6 |
| medium | GreenAug (DP) co-train | ep120 | 58,8 / 45,4 |
| medium | DSI ablation A + RGB | ep60 step-110280 | 57,6 / 58,8 |
| medium | DSI ablation B id single channel | ep90 step-165420 | 57,2 / 50,8 |
| medium | DSI ablation no-TT (keep DA) | ep40 step-73520 | 53,8 / 52,6 |
| medium | DSI ablation E3 crop-only | ep40 step-73520 | 46,4 / 43,6 |
| medium | DP co-train | ep90 | 40,8 / 44,4 |
| medium | DP + GreenAug-style aug (2 frames) Gaussian-500 | ep130 | 1,4 / 57,6 |
| medium | DP + aug single frame Gaussian-500 | ep120 | 1,2 / 51,0 |
| medium | DP Gaussian-500 | ep120 | 0,0 / 42,8 |
| medium | DP Target-Only (50 Gaussian/task) | ep130 | 0,0 / 4,8 |
| medium | DP Source-Only | ep139 | 27,8 / 1,8 |
| medium | DANN co-train (w0.1) | ep420 | 22,0 / 21,0 |
| medium | CycleGAN translator (policy = dp_srconly ep120) | - | 20,4 / 11,6 |
| medium | BEACON (repo real config) | ep300 | 17,6 / 19,6 |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) por no tratarse de un modelo lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los checkpoints va de 0,091 GB (CycleGAN) y ~0,44-0,48 GB (DSI-Policy y ablaciones) hasta 5,333 GB (Diffusion Policy).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los pesos, las políticas DSI caben holgadamente en GPUs de consumo, mientras que los checkpoints de Diffusion Policy requieren más memoria.
- Cabe en GPU de consumo: sí, al menos las políticas DSI y el traductor CycleGAN por su tamaño inferior a 0,5 GB; los checkpoints de DP de 5,3 GB también son viables en GPUs con 8-12 GB de VRAM.
- Opciones de despliegue: no se especifican en la model card; los pesos están en formato PyTorch (`.pt`, `.ckpt`, `.pth`) y requieren el código de entrenamiento/evaluación correspondiente (pendiente de liberación según la licencia).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (sim / Gaussian) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DSI-Policy (este repo) | Política de imitación con track transformers | no disponible | no disponible | 82,2 / 83,6 (easy); 68,4 / 62,8 (medium, mejor ablación) | Pendiente de anuncio | Hugging Face |
| Diffusion Policy (co-train, reentrenado) | Política de difusión | no disponible | no disponible | 72,6 / 91,8 (easy); 40,8 / 44,4 (medium) | Código público del autor | Incluido en este repo |
| BEACON | Baseline de adaptación | no disponible | no disponible | 53,0 / 70,2 (easy); 17,6 / 19,6 (medium) | Código público del autor | Incluido en este repo |
| UOT | Baseline de adaptación | no disponible | no disponible | 60,8 / 68,0 (easy) | Código público del autor | Incluido en este repo |

No se dispone de comparación con políticas externas fuera de las incluidas en el repositorio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingües.
- Los resultados están acotados al brazo KUKA iiwa7 y a las suites `easy` y `medium`; la generalización a otros robots, tareas o entornos no está documentada.
- Riesgo de sobreajuste al dominio de evaluación: se observan caídas drásticas entre sim y gaussiano en varios checkpoints (por ejemplo, `dp_srconly` ep139 pasa de 27,8 a 1,8; `dp_g500` de 0,0 a 42,8).
- Licencia mixta: los pesos propios están pendientes de anuncio con la liberación del código; los checkpoints `*/pi05_*` quedan sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, además de la licencia de openpi. Verificar antes de cualquier uso comercial.
- Los baselines reentrenados usan el código público de sus autores, cuyas licencias aplican al código y condicionan su reutilización.
- Las rutas absolutas de las máquinas de entrenamiento fueron eliminadas o reemplazadas por marcadores de igual longitud; no se garantiza la portabilidad directa de las configuraciones sin ajustar rutas.
- El repositorio es de gran tamaño (162,5 GB), lo que exige planificación de almacenamiento y descarga selectiva por archivo.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas por no ser un modelo lingüístico; los riesgos relevantes son de seguridad física en despliegue robótico real.

## Enlaces

- Hugging Face: https://huggingface.co/emopointer/clab-rss27-ckpts
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- openpi (Physical Intelligence): no disponible en la información proporcionada
- Paper RSS 2027: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
