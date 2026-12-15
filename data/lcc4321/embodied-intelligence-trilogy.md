# Lcc4321/embodied-intelligence-trilogy

## Resumen

Phoron es una familia de checkpoints de política robótica (policy) publicada por el usuario Lcc4321 bajo el paraguas de "The Embodied Intelligence Trilogy", un proyecto de investigación abierto centrado en inteligencia encarnada y modelos del mundo. El repositorio contiene una escalera de capacidades (capacity ladder) de siete tamaños, desde 0,22 M hasta 47,67 M de parámetros, entrenados desde cero para resolver tareas de manipulación 7-DoF del benchmark LIBERO.

El modelo no es un LLM: es una política visuomotora que, a partir de observaciones RGB (vistas `agentview` y `eye_in_hand`) y del estado del efector final, predice acciones de 7 grados de libertad. Su relevancia radica en que demuestra una ley de escalado muy marcada en un rango de parámetros extremadamente pequeño (0,22 M a 48 M), pasando de un 45,85 % a un 96,00 % de tasa de éxito macro en LIBERO-130, y todo con checkpoints en `safetensors` verificados numéricamente frente a MuJoCo 3.3.3.

El entrenamiento se realizó estrictamente desde cero sobre el dataset público `yifengzhu-hf/LIBERO-datasets` y el codificador de texto público `google/siglip-base-patch16-224`. El repo ocupa 0,6 GB y se distribuye con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visuomotora (PhoronPolicy / ScaledWorldPolicy); detalles internos no disponibles |
| Parámetros totales | 7 escalones: 0,22 M / 0,38 M / 1,09 M / 3,08 M / 6,74 M / 22,48 M / 47,67 M |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación no especificada) |
| Tipos de cuantización | No disponible (checkpoints en safetensors de precisión nativa; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de robótica; el condicionamiento textual usa SigLIP) |
| Licencia | MIT |
| Formato de pesos | safetensors (zero-pickle), con `MANIFEST.sha256` de checksums |

## Arquitectura y entrenamiento

La model card identifica dos clases de política: `PhoronPolicy` y `ScaledWorldPolicy`, evaluadas en el pipeline `robotics` de Hugging Face y ejecutadas mediante `PhoronPolicyRunner` desde el paquete `embodied_trilogy.cognition`. No se detalla la topología interna (número de capas, atención, mecanismo de fusión multimodal), por lo que ese dato queda como no disponible. Se sabe que el condicionamiento de tarea se apoya en el codificador de texto `google/siglip-base-patch16-224` y que la entrada visual son imágenes RGB de las cámaras `agentview` y `eye_in_hand`, junto con el estado del efector final (vector de 7 componentes).

El entrenamiento se realizó desde cero sobre `yifengzhu-hf/LIBERO-datasets`, sin datos propietarios ni inicialización desde modelos preentrenados de terceros. La evaluación es de bucle cerrado en MuJoCo 3.3.3: 1.300 episodios por modelo en LIBERO-130 (10 episodios por tarea) y 800 episodios por modelo en LIBERO-40 (20 episodios por tarea). Se anuncia trabajo futuro con SDXL-VAE congelado, píxel crudo (`Phoron-Large`), humanoides de 40-DoF (`PhoronHumanoid`) y un proyector tangente VLM, todos pendientes de publicación.

## Capacidades

- Control robótico de manipulación 7-DoF en tareas de LIBERO (`libero_spatial`, `libero_object`, `libero_goal`, `libero_10`, `libero_90`).
- Política visuomotora condicionada por tarea en lenguaje natural (vía SigLIP) y por estado del efector final.
- Predicción de acciones a partir de dos vistas RGB simultáneas (`agentview` y `eye_in_hand`).
- Escalado controlado de capacidad: siete presets intercambiables con la misma interfaz de inferencia.
- Evaluación reproducible en bucle cerrado con MuJoCo 3.3.3 y scripts de descarga/verificación incluidos.
- No dispone de generación de texto, razonamiento simbólico, tool calling, agentes multi-paso ni capacidades multilingües: es un modelo de acción, no un LLM.

## Casos de uso

- **Benchmarking de leyes de escalado en robótica**: usar los siete presets (0,22 M a 47,67 M) para reproducir la curva de éxito frente a parámetros en LIBERO-130 y estudiar el punto de saturación (el salto grande ocurre entre 1 M y 3 M, de 83,54 % a 91,62 %).
- **Prototipado rápido en CPU o GPU de gama baja**: el preset `atto_220k` ocupa 0,9 MB y alcanza 45,85 % en LIBERO-130, suficiente para validar pipelines de simulación antes de invertir en modelos mayores.
- **Investigación en manipulación con presupuesto reducido**: `nano_3m` (12,4 MB) logra 96,62 % en LIBERO-40, lo que permite iterar experimentos de forma masiva en una única GPU consumer.
- **Evaluación reproducible de políticas**: los scripts `eval_libero_scaling.py` y el `MANIFEST.sha256` permiten montar suites de regresión que verifiquen que un cambio en el entorno MuJoCo no altera las métricas publicadas.
- **Base para transferencia a tareas propias**: al estar entrenado sobre LIBERO y expuesto mediante `PhoronPolicyRunner.from_pretrained(...)`, sirve como punto de partida para fine-tuning en conjuntos de manipulación propios con la misma interfaz de observación.
- **Docencia y divulgación de inteligencia encarnada**: la escalera de capacidades y los tres volúmenes PDF del proyecto permiten ilustrar conceptos de política visuomotora y modelos del mundo con modelos que caben en menos de 200 MB.
- **Comparación de políticas en un mismo harness**: la API común (`reset` + `predict`) facilita enfrentar los distintos presets bajo idénticas condiciones de evaluación sin reescribir el código de integración.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación en bucle cerrado con MuJoCo 3.3.3):

| Checkpoint | Parámetros | Tamaño | LIBERO-130 Macro SR | Episodios |
|---|---:|---:|---:|---:|
| `libero130/atto_220k` | 0,22 M | 0,9 MB | 45,85 % | 596/1300 |
| `libero130/femto_380k` | 0,38 M | 1,6 MB | 69,00 % | 897/1300 |
| `libero130/pico_1m` | 1,09 M | 4,4 MB | 83,54 % | 1086/1300 |
| `libero130/nano_3m` | 3,08 M | 12,4 MB | 91,62 % | 1191/1300 |
| `libero130/tiny_7m` | 6,74 M | 27,0 MB | 94,85 % | 1233/1300 |
| `libero130/small_22m` | 22,48 M | 89,9 MB | 95,85 % | 1246/1300 |
| `libero130/medium_48m` | 47,67 M | 190,5 MB | 96,00 % | 1248/1300 |

| Checkpoint | Parámetros | Tamaño | LIBERO-40 Macro SR | Episodios |
|---|---:|---:|---:|---:|
| `libero40/nano_3m` | 3,08 M | 12,4 MB | 96,62 % | 773/800 |
| `libero40/tiny_7m` | 6,74 M | 27,0 MB | 96,63 % | 773/800 |
| `libero40/medium_48m` | 47,67 M | 190,5 MB | 96,00 % | 768/800 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas frente a políticas de terceros.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; por tamaño de checkpoint, todos los presets caben holgadamente en cualquier GPU consumer (el mayor, `medium_48m`, pesa 190,5 MB en disco y requiere además el codificador SigLIP base para el condicionamiento textual).
- **GPU recomendadas**: cualquier GPU NVIDIA con CUDA; la API de ejemplo usa `device='cuda:0'`. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- **GPU consumer**: sí, todos los presets caben en GPU consumer e incluso es plausible su ejecución en CPU, aunque no se documentan tiempos.
- **Opciones de despliegue**: el proyecto proporciona su propio runner (`embodied_trilogy.cognition.PhoronPolicyRunner`) y scripts de descarga y evaluación; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponibles. La evaluación se describe en episodios de MuJoCo, no en métricas de inferencia por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observación | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoron-48M (`medium_48m`) | 47,67 M | RGB dual + estado 7-DoF | 96,00 % en LIBERO-130 y LIBERO-40 | MIT | Público en Hugging Face |
| Phoron-3M (`nano_3m`) | 3,08 M | RGB dual + estado 7-DoF | 91,62 % en LIBERO-130; 96,62 % en LIBERO-40 | MIT | Público en Hugging Face |
| Políticas LIBERO de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos numéricos de políticas comparables (por ejemplo, enfoques tipo diffusion policy o VLA) para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- **Dominio restringido**: el modelo está entrenado y evaluado exclusivamente en tareas LIBERO de manipulación 7-DoF en simulación; no se ha validado su transferencia a robots físicos ni a entornos fuera de LIBERO.
- **Tamaño muy reducido**: los presets de menor escala (0,22 M a 1,09 M) tienen tasas de éxito bajas (45,85 % a 83,54 % en LIBERO-130); no son adecuados para producción sin seleccionar un preset mayor.
- **Riesgo de sobreajuste al benchmark**: entrenamiento y evaluación sobre el mismo dataset público (`yifengzhu-hf/LIBERO-datasets`) y el mismo simulador (MuJoCo 3.3.3); el rendimiento fuera de esa distribución no está caracterizado.
- **Dependencia del simulador**: los resultados están verificados frente a MuJoCo 3.3.3; cambios de versión o de parámetros físicos podrían alterar las métricas.
- **Sesgos**: no se documentan análisis de sesgo, robustez a cambios de iluminación, oclusión o variaciones de cámara.
- **Licencia MIT**: permite uso comercial y modificación sin restricciones, pero no existe garantía ni soporte del autor; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- **Documentación incompleta**: no se especifican arquitectura interna, hiperparámetros de entrenamiento, número de tokens/pasos ni detalles de la fusión multimodal; la reproducibilidad completa depende del código en GitHub, no de la model card.
- **Checkpoints anunciados pero no publicados**: `Phoron-Large`, `PhoronHumanoid` y los proyectores VLM están marcados como "coming soon" y no deben asumirse disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Lcc4321/embodied-intelligence-trilogy
- Página del proyecto: https://lcc4321b-cpu.github.io/embodied-intelligence-trilogy-web/
- Repositorio de código y evaluación: https://github.com/lcc4321b-cpu/embodied-intelligence-trilogy
- Principios (inglés): https://github.com/lcc4321b-cpu/embodied-intelligence-trilogy/blob/main/THE_THREE_PRINCIPLES.md
- Principios (chino): https://github.com/lcc4321b-cpu/embodied-intelligence-trilogy/blob/main/THE_THREE_PRINCIPLES_ZH.md
- Dataset de entrenamiento: https://huggingface.co/datasets/yifengzhu-hf/LIBERO-datasets
- Codificador de texto: https://huggingface.co/google/siglip-base-patch16-224
