# Mike832/fwdit-anima-1.0

## Resumen

fwDiT on Anima Base v1.0 es un adaptador de investigación de Mike832 (cuyo README anuncia en inglés y japonés) sobre el modelo base circlestone-labs/Anima, orientado a generación de imágenes y publicado como loRA/adapter con pesos safetensors. Incorpora la técnica fwDiT (Cross-Step Feature Forwarding, arXiv:2612.02632) para propagar información entre pasos de denoising y combina un proceso de autodestilación guiada (CFG fuera de línea de 4,5 → 1,0) para eliminar el clasificador libre de guía en inferencia. El objetivo del autor es evaluar, con presupuesto de cómputo igualado, si la técnica fwDiT añade mejoras estructurales reales frente a un LoRA estándar autodestilado.

El repositorio incluye cinco experimentos controlados, un caso de fallo con arte real, un benchmark de 100 prompts × 7 configuraciones en 832×1248 y dos pares de pesos (fwDiT y Plain LoRA, en 1MP y 768px). El entrenamiento se realizó en una única GPU de consumo RTX 5070 Ti de 16 GB, sin acceso al dataset de preentrenamiento original de Anima. Es un lanzamiento de "preview de investigación" con descargas y likes nulos en el momento de la consulta, pensado para ComfyUI mediante un nodo propio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base Anima (DiT); adaptador fwDiT con feature forwarding entre pasos y proyector ψ, como LoRA sobre el base congelado |
| Parámetros totales | No disponible (el repo pesa 1,5 GB; pesos fwDiT 1MP de 624 MiB y Plain LoRA 1MP de 88 MiB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de condiciones no publicada) |
| Tipos de cuantización | No disponibles cifras oficiales; el autor recomienda uso en 8–12 GB de VRAM para la variante Plain LoRA |
| Idiomas soportados | No disponibles (generación de imagen; prompts presumiblemente en inglés, sin listado oficial) |
| Licencia | anima-derivative (sucesora de la licencia "other") |
| Formato de pesos | safetensors (librería safetensors) |

## Arquitectura y entrenamiento

El modelo extiende el Anima base con la técnica fwDiT, un mecanismo de Cross-Step Feature Forwarding que transporta características entre pasos consecutivos del proceso de denoising mediante un proyector ψ. El adaptador se inserta como LoRA (rango 32) sobre el modelo base congelado y se publica en dos variantes estructurales: una fwDiT que añade el proyector (624 MiB a 1MP) y una Plain LoRA de solo 88 MiB. El entrenamiento usa autodestilación fuera de línea de guía: se generaron 1.389 latentes de 1MP con CFG 4,5, filtrados por un VLM, para aprender una predicción de velocidad a CFG 1,0. El autor indica un currículo de dos fases (Stage 1 a 768px y Stage 2 a 1MP) de 12 épocas.

El entrenamiento real partió de un fracaso: el experimento 1 sobre 6.463 ilustraciones reales colapsó, motivando el cambio a un pipeline de destilación. Todo se ejecutó en una RTX 5070 Ti de 16 GB. Los deltas de MSE de velocidad son idénticos entre fwDiT 1MP y Plain LoRA 1MP (−1,36 %), con ventaja de fwDiT en ruido alto global (t=0,8) y ventaja mínima del Plain LoRA en detalle de bajo ruido (t=0,2). El propio autor reconoce que la mayor parte del beneficio (85–90 %) procede de la autodestilación, no de fwDiT.

## Capacidades

- Generación de imagen condicionada por texto en resolución 1MP y 768px, en formato comfyui.
- Funcionamiento a CFG 1,0 tras la destilación, con opción "Early-CFG 30 %" como mejor configuración según el benchmark del autor.
- Integración mediante el nodo ComfyUI-FwAnima (para la variante fwDiT) o un nodo Load LoRA estándar para la variante Plain LoRA.
- Ajuste por LoRA sobre el base para especialización de estilo o personaje.
- Reproducción de un caso de fallo y de una batería de compatibilidad T1–T7 y C1/P1/P2 publicada junto a los pesos.
- Soporte de razonamiento en 25 pasos con solver er_sde, 832×1248, según la configuración de evaluación del autor.

## Casos de uso

- **Generación de ilustraciones en ComfyUI**: sustituir el nodo base por fwDiT 1MP a CFG 1,0 o Early-CFG 30 % reduce el tiempo frente al baseline (9,5 s frente a ~12 s según el autor) manteniendo puntuaciones de preferencia competitivas.
- **Despliegue en GPU de consumo (8–12 GB)**: la variante Plain LoRA 1MP de 88 MiB y sin VRAM extra permite ejecutar generación 1MP en GPUs modestas; la inferencia a 6,2 s reportada en el README es ~1,95× más rápida que el base.
- **Investigación en destilación de guía**: el repo documenta un pipeline de autodestilación CFG 4,5 → 1,0 reproducible en una GPU de consumo, útil como línea base para nuevos experimentos de guía.
- **Estudio de Cross-Step Feature Forwarding**: los pesos fwDiT con proyector ψ, junto con el Plain LoRA de control y el benchmark de 100 prompts, sirven para comparar el impacto estructural de la reutilización de características entre pasos.
- **Evaluación de preferencia con métricas múltiples**: reproducción del benchmark del autor (HPS v2.1, PickScore v1, CLIP-ViT-L/14, Cafe Aesthetic, MSE de velocidad y juez VLM bidireccional) para auditar el impacto real de un adaptador sobre un modelo imagen.
- **Control de calidad de pesos destilados**: dado que el autor incluye un juez VLM AB+BA con sesgo de posición 0 % y un caso de fallo, el repositorio se puede usar como ejemplo de metodología de evaluación honesta para LoRA de difusión.

## Benchmarks y rendimiento

Datos publicados por el autor (N=100 prompts, 25 pasos er_sde, 832×1248). No se han contrastado de forma independiente.

| Configuración | HPS v2.1 | PickScore v1 | Tiempo |
|---|---|---|---|
| fwDiT 1MP + Early-CFG 30 % | 29,72 | 20,332 | 9,5 s |
| Base CFG=4,5 (referencia) | 29,09 | 20,332 (mismo dato que el anterior en el extracto) | ~12 s (deducido de "22 %") |
| Base Early-CFG 30 % (sin pesos) | 27,06 | No disponible | ~9,5 s |
| Base CFG=1,0 (sin adaptar) | 21,89 | 18,889 | No disponible |
| Plain LoRA 1MP | No disponible en el extracto | No disponible | 6,2 s (~1,95× vs base) |

Comparativas emparejadas citadas:

| Enfrentamiento | Métrica | Resultado | p |
|---|---|---|---|
| fwDiT Early-CFG 30 % vs Base CFG=4,5 | HPS v2.1 | 61–39 | 0,0012 |
| fwDiT 1MP vs Plain LoRA 1MP | HPS v2.1 | 66–34 | 0,0051 |
| fwDiT 1MP vs Plain LoRA 1MP | PickScore v1 | 69–31 | 0,0021 |
| fwDiT 1MP vs Plain LoRA 1MP | Juez VLM AB+BA | 18–25 en pares consistentes; 54/97 empates | 0,36 |
| fwDiT 1MP vs Base CFG=1,0 | Preferencia | 99–1 | No disponible |
| fwDiT Early-CFG 30 % vs Base Early-CFG 30 % | Preferencia | 9–91 (el extracto es ambiguo: en otro párrafo se indica que fwDiT Early-CFG 30 % es la mejor configuración) | No disponible |

MSE de velocidad (1 paso, 1MP): fwDiT 1MP −1,36 %, Plain LoRA 1MP −1,36 % (empate). En t=0,8: −2,49 % vs −2,24 %; en t=0,2: −0,60 % vs −0,80 %.

## Requisitos de hardware

- Entrenamiento documentado en una RTX 5070 Ti de 16 GB; el autor indica que la variante Plain LoRA funciona con 8–12 GB en inferencia.
- No se publican cifras de VRAM de inferencia por configuración más allá de la recomendación 8–12 GB para Plain LoRA.
- GPU recomendadas: RTX 5070 Ti (entrenamiento), cualquier GPU con ≥8 GB para Plain LoRA; fwDiT 1MP requiere más VRAM por el proyector (no cuantificada). No hay datos para A100, H100 o RTX 4090 en la información disponible.
- Despliegue vía nodo ComfyUI-FwAnima (fwDiT) o Load LoRA estándar (Plain LoRA) en ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia reportada: fwDiT 1MP Early-CFG 30 % 9,5 s; Plain LoRA 1MP 6,2 s; Base ~12 s. A 768px no hay cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Licencia | Contexto/Formatos | Rendimiento |
|---|---|---|---|---|---|
| fwDiT Anima 1MP (este) | Adaptador LoRA + proyector sobre Anima | 624 MiB de pesos extra | anima-derivative | safetensors, ComfyUI | HPS v2.1 29,72 con Early-CFG 30 % |
| Plain LoRA Anima 1MP | Adaptador LoRA estándar | 88 MiB | anima-derivative | safetensors, ComfyUI | 66–34 a favor de fwDiT en HPS; 6,2 s |
| Anima Base | Modelo base difusión | No disponible | No disponible | safetensors | HPS v2.1 29,09 (CFG 4,5), 21,89 (CFG 1,0) |

No se dispone de comparables externos (SDXL, Flux, etc.) en la información proporcionada; no se incluyen por falta de datos.

## Limitaciones y advertencias

- El propio autor reconoce que la ganancia de fwDiT frente a Plain LoRA es sutil: un juez VLM bidireccional da 54/97 empates y 18–25 (p=0,36) en pares consistentes.
- El 85–90 % del beneficio de calidad a CFG 1,0 proviene de la autodestilación, no de la técnica fwDiT.
- El experimento inicial con arte real colapsó; el modelo se entrenó solo con 1.389 latentes sintéticos filtrados por un VLM, por lo que el dominio de estilos reales puede estar sesgado.
- Licencia "anima-derivative": sus condiciones comerciales no están detalladas en la información disponible; conviene revisar los términos del modelo base antes de producción.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta; sin validación independiente.
- En el extracto hay una inconsistencia en la afirmación sobre fwDiT Early-CFG 30 % vs Base Early-CFG 30 % (9–91 frente a "mejor configuración"), y una repetición de PickScore 20,332 para dos configuraciones; deben contrastarse con el paper.
- El tamaño de los pesos fwDiT (624 MiB) frente al Plain LoRA (88 MiB) hace que, según el autor, sea "sobrepeso" en conjuntos pequeños.
- Los resultados de MSE de velocidad son idénticos entre fwDiT y Plain LoRA (−1,36 %), lo que limita la evidencia a favor de fwDiT a métricas de preferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Mike832/fwdit-anima-1.0
- Paper: https://arxiv.org/abs/2612.02632
- GitHub: https://github.com/MikeAl832/ComfyUI-FwAnima
- Civitai: https://civitai.com/user/Mike_832
- Boosty (financiación): https://boosty.to/mike_832
- Modelo base: https://huggingface.co/circlestone-labs/Anima
