# js99999/fs-cil-checkpoints

## Resumen

FS-CIL (Free-Slot Cache-in-the-Loop) es una familia de checkpoints de investigación publicados por el usuario js99999 en Hugging Face, asociados al repositorio GitHub `jaeseo-park/fs-cil`. El trabajo estudia si un modelo de mezcla de expertos (MoE) puede aprender a reutilizar expertos en caché durante el entrenamiento, manteniendo el enrutamiento top-2 estándar en inferencia. Para ello, el entrenamiento simula una caché LRU por capa con un número fijo de ranuras (6 u 8 expertos de 32 por capa).

El repositorio contiene 9 checkpoints en PyTorch FP32 (entre 0.54 y 1.40 GB cada uno, 10.9 GB en total) para dos tamaños: 135M (par seed 0) y 350M (pares seeds 0, 1 y 2), además de una variante de entrenamiento `fscil_b005_350m_s2`. Los resultados reportados muestran reducciones de la tasa de fallos de caché superiores al 50% en todos los pares de seeds, con incrementos de perplejidad (PPL) limitados en prosa y código.

La relevancia práctica está en la inferencia eficiente con expert offloading: almacenando los expertos en RAM de host y manteniendo una caché LRU en VRAM, el modelo reduce los bytes transferidos por token (1.99x con 6 ranuras y 2.28x con 8) y acelera la decodificación completa en una RTX 4060 Ti (1.42x y 1.47x respectivamente). Es, por tanto, un artefacto de investigación sobre enrutamiento y offloading, no un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), enrutamiento top-2, 32 expertos por capa |
| Parametros totales | 135M y 350M (según checkpoint) |
| Parametros activos | no disponible (top-2 de 32 expertos por capa) |
| Longitud de contexto | no disponible (evaluación con secuencias de 1.024 tokens) |
| Tipos de cuantizacion | no disponible (checkpoints publicados en FP32) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt` con diccionario `config`, `state_dict` y `meta`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos, con 32 expertos por capa y enrutamiento top-2 en inferencia. La innovación FS-CIL (Free-Slot Cache-in-the-Loop) simula durante el entrenamiento una caché LRU por capa con un número fijo de ranuras (6 expertos con caché nominal del 20% y 8 expertos con caché del 25%), de modo que el modelo aprende a reutilizar los expertos ya cargados sin modificar el mecanismo de enrutamiento en producción.

El entrenamiento usa los datasets `HuggingFaceFW/fineweb-edu` (prosa) y `codeparrot/codeparrot-clean` (código). No se dispone de información sobre el número de tokens, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La evaluación se realiza con un evaluador congelado (`rerun/eval_frozen.py`): cada secuencia de 1.024 tokens parte de una caché vacía y se cuentan los fallos por solicitud de experto tras el forward pass, ponderando por igual prosa, código y flujo mixto.

## Capacidades

- Generación de texto en inglés (modelo base preentrenado, sin ajuste instructivo documentado).
- Modelado de lenguaje sobre prosa y código, con evaluación de perplejidad en ambos dominios.
- Enrutamiento MoE top-2 con 32 expertos por capa.
- Reutilización de expertos en caché LRU aprendida durante el entrenamiento (FS-CIL), con tasa de fallos reducida.
- Compatibilidad con esquemas de expert offloading desde RAM de host hacia VRAM.
- Variante de enrutamiento sesgado hacia la caché en inferencia (δ = 0.5), documentada con su coste en PPL.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre enrutamiento MoE: el modelo permite estudiar cómo influye la simulación de caché LRU en la distribución de expertos activados, comparando pares baseline/FS-CIL con la misma seed.
- Evaluación de políticas de offloading de expertos: reproduce el banco `offload_bench.py` en GPUs con VRAM limitada (por ejemplo, RTX 4060 Ti de 8 GB) para medir bytes transferidos y latencia de decodificación.
- Diseño de sistemas de inferencia con memoria restringida: los checkpoints de 350M con caché de 6 u 8 ranuras sirven para dimensionar cachés LRU por capa y estimar el impacto en latencia (2,77 → 1,95 ms/token con 6 ranuras; 2,54 → 1,73 ms/token con 8).
- Reproducibilidad y auditoría de resultados: el repositorio incluye un script `audit_moe.py` ejecutable con Python 3.9+ sin GPU ni descarga de checkpoints, lo que facilita verificar las métricas publicadas.
- Experimentación académica sobre perplejidad en prosa y código: los pares permiten medir el coste en PPL de introducir conciencia de caché en el entrenamiento.
- Análisis de variabilidad entre seeds: los tres pares de 350M (seeds 0–2) permiten cuantificar la dispersión de la PPL de código (−0,055%, +1,573% y +1,222%) y evitar conclusiones basadas en una sola semilla.
- Base para desarrollo de modelos MoE pequeños en hardware de consumo: los 135M y 350M son adecuados para prototipado en GPUs de 8 GB o menos.

## Benchmarks y rendimiento

Resultados de la evaluación de FS-CIL frente al baseline del mismo tamaño:

| Modelo | Pares de seeds | Cambio tasa de fallos (6 ranuras) | Cambio tasa de fallos (8 ranuras) | Cambio PPL prosa | Cambio PPL código | Pares que cumplen todos los criterios |
|---|---:|---:|---:|---:|---:|---:|
| 135M | 5 | −52,44% | −59,67% | +0,04% | +0,38% | 4/5 |
| 350M | 3 | −53,54% | −60,18% | +0,32% | +0,91% | 1/3 |

Criterio de aprobación de un par: reducción de fallos de al menos 30% en cada capacidad, incremento de PPL de como máximo 1% en cada dominio y 0 expertos muertos. En 350M, el cambio de PPL de código por seed (0–2) fue de −0,055%, +1,573% y +1,222%. En el flujo mixto de 350M, los fallos cambiaron −51,7% / −57,9% a 6 y 8 ranuras; en prosa, −50,9% / −56,6%; en código, −58,9% / −67,6%.

Mediciones de offloading en RTX 4060 Ti (8 GB, PCIe 4.0 x8, Windows 11), media de seeds 0–2 en 350M, batch 1:

| Medición | Caché 20% (6 ranuras) | Caché 25% (8 ranuras) |
|---|---:|---:|
| Reducción de bytes transferidos por token | 1,99x | 2,28x |
| `offload_bench.py` original, replay solo MoE | 1,35x | 1,37x |
| Motor de bajo overhead, replay solo MoE | 1,69x | 1,83x |
| Motor de bajo overhead, decodificación completa | 1,42x (2,77 → 1,95 ms/token) | 1,47x (2,54 → 1,73 ms/token) |
| Motor dirigido por host, decodificación completa | 1,28x | 1,27x |
| FS-CIL con enrutamiento sesgado a caché (δ = 0,5) vs. baseline | 1,70x | 1,73x |

Con todos los expertos residentes en VRAM (540 MiB), la decodificación alcanza 1,04 ms/token, más rápida que cualquier configuración con offloading. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: los pesos están en FP32; el modelo de 135M ocupa aproximadamente 0,54 GB por checkpoint y el de 350M entre 1,0 y 1,40 GB. Los expertos del modelo de 350M suman 540 MiB, que caben íntegramente en VRAM.
- GPU recomendadas: RTX 4060 Ti (8 GB) es la plataforma de referencia de los benchmarks; también cabe en GPUs consumer de 6–8 GB y en cualquier GPU de datacenter (A100, H100) sin necesidad de offloading.
- Offloading: el modo de interés almacena expertos en RAM de host con paginación (pinned host RAM) y una caché LRU por capa en VRAM; requiere PCIe 4.0 para aproximarse a las cifras reportadas (PCIe 4.0 x8 en el banco).
- Despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI. El uso previsto es el código del proyecto (`rerun/model.py` y `rerun/eval_frozen.py`) con PyTorch.
- Latencia y throughput: decodificación con teacher forcing y batch 1 en RTX 4060 Ti: 1,04 ms/token sin offloading; entre 1,73 y 2,77 ms/token con offloading según configuración. No hay datos de throughput para lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FS-CIL 135M / 350M | 135M, 350M | no disponible (eval. 1.024 tokens) | MoE top-2 con caché LRU simulada en entrenamiento | no disponible | Hugging Face (js99999/fs-cil-checkpoints) |
| Baselines del mismo proyecto | 135M, 350M | no disponible | MoE top-2 sin conciencia de caché | no disponible | Hugging Face (mismas carpetas `baseline_*`) |
| Alternativas MoE pequeñas de propósito general | no disponible | no disponible | MoE estándar | no disponible | no disponible |

La comparación más directa disponible es interna al proyecto: los checkpoints `baseline_*` con la misma seed y tamaño, frente a los `fscil_*`. No se han identificado en la información proporcionada modelos externos comparables en la misma categoría (MoE de 135M–350M con offloading de expertos).

## Limitaciones y advertencias

- Es un artefacto de investigación: los checkpoints son diccionarios `model.pt` con `config`, `state_dict` y `meta`, no un modelo cargable con `transformers` sin el código del repositorio.
- No hay pipeline declarado ni licencia especificada; el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- Solo inglés: no hay soporte multilingüe documentado.
- Resultados frágiles en 350M: solo 1 de 3 pares cumple todos los criterios, y la PPL de código varía entre −0,055% y +1,573% según la seed; el promedio oculta esa dispersión.
- La referencia de comparación cambia qué runs se consideran aprobados en 135M (4/5 frente a baseline de la misma seed; 3/5 frente a la media de todas las seeds).
- El enrutamiento sesgado hacia la caché (δ = 0,5), que da las mayores aceleraciones (1,70x–1,73x), modifica el enrutamiento en inferencia y tiene un coste en PPL reportado en el informe original.
- El beneficio de offloading desaparece si todos los expertos caben en VRAM: en ese caso conviene mantener 540 MiB residentes (1,04 ms/token).
- Riesgo de alucinación no evaluado: no se reportan métricas de fidelidad ni de generación abierta, solo perplejidad.
- No se documentan sesgos, datos de entrenamiento completos ni número de tokens; no se recomienda su uso en producción sin una evaluación propia.
- Las cifras de latencia proceden de un único entorno (RTX 4060 Ti, PCIe 4.0 x8, Windows 11) y pueden no trasladarse a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/js99999/fs-cil-checkpoints
- Archivos de checkpoints: https://huggingface.co/js99999/fs-cil-checkpoints/tree/main
- Repositorio GitHub: https://github.com/jaeseo-park/fs-cil
- Checksums SHA-256: https://github.com/jaeseo-park/fs-cil/blob/main/checkpoints_final/README.md
- Benchmark en RTX 4060 Ti: https://github.com/jaeseo-park/fs-cil/blob/main/LOCAL_4060TI_BENCH.md
- Informe original: https://github.com/jaeseo-park/fs-cil/blob/main/record/REPORT.md
- Registros de evaluación: https://github.com/jaeseo-park/fs-cil/tree/main/record/runs
- Código del modelo: https://github.com/jaeseo-park/fs-cil/blob/main/rerun/model.py
- Evaluador congelado: https://github.com/jaeseo-park/fs-cil/blob/main/rerun/eval_frozen.py
