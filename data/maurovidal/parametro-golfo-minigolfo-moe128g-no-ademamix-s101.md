# maurovidal/parametro-golfo-minigolfo-moe128g-no-ademamix-s101

## Resumen

`parametro-golfo-minigolfo-moe128g-no-ademamix-s101` es un checkpoint de un modelo de lenguaje de arquitectura MoE (mixture of experts) con 128 expertos, desarrollado por el usuario maurovidal dentro de la familia "parametro-golfo/minigolfo". Se trata de la variante M1 de una ablación sistemática: emplea el optimizador `normuon_w7` sin componente AdEMAMix auxiliar, y se compara directamente con la variante M0 (`moe128g-sobre-alberti-v4`). La semilla de entrenamiento es la 101.

El modelo está orientado a las cuatro lenguas del Estado español (castellano, catalán, gallego y euskera), con especial foco en regiones con escasa cobertura en modelos multilingües generalistas. La model card reporta un BPB (bits-per-byte) ponderado de 0,9490 en el checkpoint final (`ck_100`, criterio EMA), una métrica de compresión que permite comparar calidad entre lenguas de forma normalizada.

Su relevancia es fundamentalmente experimental: documenta los resultados de una ablación sobre el optimizador en un MoE de 128 expertos, con checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) que permiten estudiar la dinámica de entrenamiento. El repo ocupa 14,3 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Gen27W7ForCausalLM`, `modeling_w7.py`), derivada de `alberti-v4` de Iznardo (`@f2c477a`) y byte a byte idéntica a `Neorichi/parametro-golfo@f8849b39`; 128 expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica pesos en safetensors; el BPB reportado se midió en FP32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Semilla de entrenamiento | 101 |
| Checkpoints incluidos | `ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100` (criterio EMA) |
| Tamano del repositorio | 14,3 GB |

## Arquitectura y entrenamiento

El modelo usa la clase `Gen27W7ForCausalLM`, definida en `modeling_w7.py`, un fichero que el autor declara idéntico byte a byte al de `Neorichi/parametro-golfo` en el commit `f8849b39`, a su vez derivado de `alberti-v4` de Iznardo (`@f2c477a`). La arquitectura es un transformer con capa MoE de 128 expertos (denotado `moe128g` en el nombre del checkpoint). No se detallan en la información disponible el número de capas, la dimensión oculta, el número de cabezas de atención ni el número de expertos activos por token.

El entrenamiento sigue el esquema de familia "minigolfo" con cinco checkpoints intermedios seleccionados por criterio EMA y la semilla 101. La diferencia respecto a M0 es el uso del optimizador `normuon_w7` sin el componente AdEMAMix auxiliar, es decir, una ablación limpia para aislar el efecto del AdEMAMix. El nombre del repo (`no-ademamix`) confirma esta configuración. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o instruction tuning.

La métrica de evaluación reportada es BPB ponderado con `lm-eval 0.4.13` en precisión FP32 y con `prefix_token_id=1`. Los valores por lengua en el checkpoint final `ck_100` son: castellano 0,8662, catalán 0,9391, gallego 0,9980 y euskera 1,0755, con una media ponderada de 0,9490.

## Capacidades

- Generación de texto causal en cuatro lenguas: castellano, catalán, gallego y euskera.
- Modelado de lenguaje de referencia (el caso de uso validado por el autor es la evaluación mediante BPB).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: entrenado específicamente para las cuatro lenguas cooficiales del Estado español.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de ablaciones de optimizadores en MoE: el checkpoint permite reproducir la comparación M1 (`normuon_w7` sin AdEMAMix) frente a M0 (`moe128g-sobre-alberti-v4`) usando la métrica BPB con `lm-eval 0.4.13` y `prefix_token_id=1`, aislar el efecto del AdEMAMix auxiliar en el entrenamiento de un MoE de 128 expertos.
- Investigación sobre dinámica de entrenamiento con EMA: los cinco checkpoints (`ck_010` a `ck_100`) permiten trazar curvas de pérdida y BPB a lo largo del entrenamiento y comparar el criterio de selección EMA frente a selección por paso final.
- Experimentos de modelado de lenguaje en euskera: el modelo ofrece un punto de partida entrenado específicamente en `eu`, una lengua con cobertura limitada en modelos abiertos generalistas, evaluable mediante BPB (1,0755 en `ck_100`).
- Punto de partida para fine-tuning en lenguas peninsulares: al publicarse bajo Apache-2.0 y en safetensors, puede servir como base para ajuste supervisado en tareas downstream de `es`, `ca`, `gl` y `eu` sin restricciones de licencia comercial.
- Reproducibilidad de resultados de la familia "parametro-golfo": la semilla 101 y la trazabilidad de commits (`@f8849b39`, `@f2c477a`) permiten replicar el experimento y verificar la reproducibilidad de las métricas reportadas.
- Benchmarking interno de modelos de 14 GB: el tamaño del repo y el formato safetensors facilitan su inclusión en comparativas de modelos abiertos de este orden de magnitud en tareas de modelado lingüístico.
- Estudio de especialización multilingüe: las diferencias de BPB entre lenguas (0,8662 en castellano frente a 1,0755 en euskera) permiten analizar el grado de especialización del modelo por lengua.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es el BPB ponderado del checkpoint `ck_100` (EMA) evaluado con `lm-eval 0.4.13`, FP32 y `prefix_token_id=1`:

| Metrica | Valor |
|---|---|
| BPB ponderado (`ck_100`, EMA) | 0,9490 |
| BPB castellano | 0,8662 |
| BPB catalan | 0,9391 |
| BPB gallego | 0,9980 |
| BPB euskera | 1,0755 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El repositorio ocupa 14,3 GB en safetensors; en FP32 el peso de los pesos sería aproximadamente el doble que en BF16, y la cuantización a 8 bits o 4 bits reduciría el requisito a la mitad o a un cuarto, respectivamente, aunque no se publican cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repositorio, una GPU con 24 GB o más (RTX 4090, A6000, A100, H100) es la opción natural para cargar los pesos en precisión completa sin cuantizar.
- Cabe en GPU de consumo: no hay confirmación oficial. Con 14,3 GB de pesos en disco, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) podrían cargarlos si el formato en memoria se mantiene en 16 bits, pero el autor no lo documenta.
- Opciones de despliegue: no disponible en la información proporcionada. El fichero `modeling_w7.py` requiere código personalizado (`trust_remote_code`), lo que descarta a priori su uso directo con servidores que no admitan código remoto; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `parametro-golfo-minigolfo-moe128g-no-ademamix-s101` (M1) | MoE, 128 expertos | no disponible | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| `maurovidal/parametro-golfo` (M0, `moe128g-sobre-alberti-v4`) | MoE, 128 expertos | no disponible | no disponible | Apache-2.0 (probable, no confirmado) | Mencionado en la model card |
| `Neorichi/parametro-golfo` | MoE, 128 expertos (mismo `modeling_w7.py`) | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| `alberti-v4` de Iznardo | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card |

La comparativa se limita a los modelos de la misma familia citados en la model card; no hay datos suficientes para comparar con modelos externos de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta. El modelo no declara instruction tuning ni RLHF, por lo que no debe asumirse un comportamiento alineado en diálogo.
- Limitaciones de idioma: el modelo está entrenado para `es`, `ca`, `gl` y `eu`; no hay datos sobre su comportamiento en otras lenguas. El BPB de euskera (1,0755) es notablemente peor que el de castellano (0,8662), lo que indica menor calidad en esa lengua.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con atribución. Al ser una obra derivada, conviene revisar las licencias de `Neorichi/parametro-golfo` y de `alberti-v4` por si imponen condiciones adicionales.
- Dependencia de código remoto: `modeling_w7.py` es código personalizado y requerirá `trust_remote_code=True`, lo que implica revisar y auditar el fichero antes de ejecutarlo en producción.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, repositorio creado y actualizado el 2026-12-31; es un checkpoint experimental sin validación por parte de terceros.
- Sin datos de contexto: se desconoce la longitud máxima de secuencia entrenada, lo que impide garantizar su uso en tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/maurovidal/parametro-golfo-minigolfo-moe128g-no-ademamix-s101
- `Neorichi/parametro-golfo` (referencia de `modeling_w7.py`, commit `f8849b39`): https://huggingface.co/Neorichi/parametro-golfo
- `alberti-v4` de Iznardo (referencia, commit `f2c477a`): no disponible (el enlace exacto no aparece en la información proporcionada)
- `lm-eval 0.4.13` (herramienta de evaluación citada): no disponible
