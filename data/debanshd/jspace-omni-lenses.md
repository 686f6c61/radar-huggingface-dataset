# debanshd/jspace-omni-lenses

## Resumen

`debanshd/jspace-omni-lenses` no es un modelo generativo, sino un repositorio de artefactos de interpretabilidad: lentes jacobianas (J-lenses, R-lens y J++ lens) ajustadas sobre la parte generadora de texto ("thinker") de tres modelos omni de Qwen: Qwen2.5-Omni-3B, Qwen2.5-Omni-7B y Qwen3-Omni-30B-A3B-Instruct. Las lentes permiten proyectar activaciones intermedias al espacio de vocabulario para inspeccionar qué representaciones internas están "listas para escribirse" en cada capa, una técnica de análisis de mecanismos ampliamente usada en interpretabilidad de transformers.

El repositorio incluye lentes en formato `jlens` (media del jacobiano de cada capa fuente a la capa final, con prompts de 128 tokens sobre WikiText-103 y posiciones anteriores a 16 excluidas), además de un par R-lens y J++ lens para Qwen2.5-Omni-7B en el formato del harness `safety-research/jpp_lens` (8 expertos k-means por capa, sumas jacobianas mediante el backward pass de LRP). El autor reporta métricas de readout (recall@10 y probe-swap top-1) que muestran mejoras sustanciales del J++ lens frente a logit lens y J-lens estándar.

Es relevante ahora porque las lentes jacobianas se han consolidado como una herramienta práctica para auditar el espacio de trabajo residual de modelos multimodales, y este repositorio ofrece artefactos listos para usar sobre modelos omni de Qwen, además de evidencia cuantitativa de que el filtrado jacobiano (J++) mejora la fidelidad del readout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos de interpretabilidad (lentes jacobianas) sobre el "thinker" de modelos Qwen omni |
| Parametros totales | No aplica (el repo pesa 8.3 GB; las lentes heredan el tamaño de los modelos base) |
| Parametros activos | No disponible (los modelos base son Qwen2.5-Omni-3B, 7B y Qwen3-Omni-30B-A3B) |
| Longitud de contexto | No disponible (prompts de ajuste de 128 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `lens.pt` + `meta.json` (formato `jlens`); `omni7b_rlens_n64.pt` y `omni7b_jpp_n64.pt` (formato del harness `jpp_lens`) |

## Arquitectura y entrenamiento

Las lentes se ajustan con `jlens.fit` sobre WikiText-103 en bruto (`Salesforce/wikitext`, revisión `b08601e0`), siguiendo los ajustes de las lentes de Neuronpedia: media del jacobiano desde cada capa fuente hasta la capa final, prompts de 128 tokens y exclusión de las posiciones anteriores a 16. Cada carpeta de modelo contiene `lens.pt` y `meta.json` con la revisión fijada del modelo, el corpus y su sha256, el número de prompts, los ajustes, el tiempo de ajuste y un informe de readout.

Para Qwen2.5-Omni-7B se añaden un R-lens y un J++ lens en `Qwen2.5-Omni-7B/jpp_n64/`, ajustados con la receta de Ayonrinde & Lindsey ("J++ Lens: Jacobian Filtering Enables More Faithful Workspace Lenses", 2026) en el harness `safety-research/jpp_lens` (commit `d7efc0d`): 8 expertos k-means por capa con router entrenado sobre 1000 prompts, sumas jacobianas a través del backward pass de LRP sobre 64 prompts de WikiText-103 de 128 tokens, y pesos de experto ajustados en el split `fit:0` de los ítems de readout del harness. Existe además una variante ajustada hasta convergencia (`jpp_conv550/`) con bloques de 25 prompts hasta cumplir la regla de convergencia de Neuronpedia (máximo 1000), que se detuvo en 550 prompts.

## Capacidades

- Proyección de activaciones intermedias al espacio de vocabulario para inspeccionar representaciones latentes en cada capa.
- Readout fiel de tokens y conceptos en el espacio de trabajo residual del "thinker" de modelos omni.
- Evaluación de fidelidad mediante recall@10 (mejor de siete capas) y probe-swap top-1 sobre ítems held-out.
- Soporte de dos formatos: `jlens` (`lens.pt`) y formato del harness `jpp_lens` (cargable con `workspace_lens.utils.load_lens_file`).
- Aplicable a tres modelos base de distinto tamaño (3B, 7B y 30B-A3B).
- No es un modelo generativo: no realiza generación de texto, tool calling ni razonamiento por sí mismo.

## Casos de uso

- Auditoría de representaciones internas: cargar `lens.pt` sobre Qwen2.5-Omni-3B/7B para inspeccionar qué tokens son recuperables desde capas intermedias durante la generación, útil para depurar comportamientos anómalos.
- Investigación en interpretabilidad mecanicista: comparar J-lens, R-lens y J++ lens sobre el mismo modelo para medir el efecto del filtrado jacobiano en la fidelidad del readout.
- Detección de conceptos latentes: usar el readout con recall@10 para identificar conceptos que el modelo "piensa" pero no verbaliza, como paso previo a análisis de seguridad.
- Validación de recetas de ajuste de lentes: reproducir el pipeline de `safety-research/jpp_lens` y verificar los números publicados (recall@10 de 48.2 % para J++ frente a 18.9 % de logit lens).
- Análisis de convergencia: usar `jpp_conv550/convergence.csv` para estudiar cómo evoluciona la lente con bloques de 25 prompts y calibrar presupuestos de cómputo.
- Experimentos de audio (jspace-horizons): integrar las lentes en los experimentos para los que fueron ajustadas, analizando la parte "thinker" de modelos omni en tareas de audio.
- Benchmarking metodológico: emplear los ítems de readout y el probe-swap como referencia para comparar nuevas técnicas de lentes.

## Benchmarks y rendimiento

Resultados de readout del J++ lens de 64 prompts sobre 273 ítems held-out (mejor de siete capas):

| Lente | recall@10 (%) | probe-swap top-1 |
|---|---|---|
| logit lens | 18.9 | 2/51 |
| J-lens, 250 prompts (`lens.pt`) | 35.4 | 18/51 |
| J-lens, 500 prompts (`n500/lens.pt`) | 35.5 | 20/51 |
| R-lens, 64 prompts | 39.0 | 15/51 |
| J++ lens, 64 prompts | 48.2 | 18/51 |

Resultados de la variante ajustada a convergencia (550 prompts), sobre 275 ítems held-out:

| Lente | recall@10 (%) | probe-swap top-1 |
|---|---|---|
| logit lens | 17.4 | 2/51 |
| J-lens, 250 prompts | 34.2 | 18/51 |
| J-lens, 500 prompts | 34.1 | 19/51 |
| R-lens, 550 prompts | 37.3 | 15/51 |
| J++ lens, 550 prompts | 47.3 | 20/51 |

Los resultados completos (recall@1, cada tarea y puntuaciones de vocabulario completo) están en `results/jpp_evals_omni7b_results.md` y `results/jpp_evals_omni7b_conv550_results.md`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 8.3 GB en disco y las lentes se aplican sobre los modelos base (3B, 7B y 30B-A3B), por lo que el requisito dominante es el del modelo base elegido.
- GPU recomendadas: no disponible. Para el modelo base de 7B se requiere al menos una GPU con ~16 GB en fp16; para el 30B-A3B, hardware de mayor capacidad.
- Cabe en GPU consumer: no disponible de forma explícita; el ajuste de lentes J++ se realizó sobre 64 prompts de 128 tokens, lo que sugiere requisitos moderados, pero el autor no publica la GPU usada (menciona "another GPU" para la corrección de grading).
- Opciones de despliegue: carga de lentes con `jlens` y con `workspace_lens.utils.load_lens_file` del harness `safety-research/jpp_lens`; no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | J-lens (`jlens`) | R-lens | J++ lens | Logit lens |
|---|---|---|---|---|
| recall@10 (%) | 35.4 | 39.0 | 48.2 | 18.9 |
| probe-swap top-1 | 18/51 | 15/51 | 18/51 | 2/51 |
| Prompts de ajuste | 250 | 64 | 64 | 0 |
| Formato | `jlens` | harness `jpp_lens` | harness `jpp_lens` | n/a |

No se dispone de comparativas con lentes de otros autores o modelos fuera del repositorio.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generación de texto, razonamiento, código ni tareas de visión/audio por sí mismo.
- Las lentes están ajustadas exclusivamente sobre WikiText-103 en inglés; su fidelidad en otros idiomas o dominios no está evaluada.
- Los prompts de ajuste son de 128 tokens y se excluyen las posiciones anteriores a 16, lo que limita el análisis de contextos muy cortos o muy largos.
- Las métricas de readout se calcularon sobre conjuntos held-out pequeños (273 y 275 ítems), con diferencias de grading entre ejecuciones en dos de 298 ítems.
- Los archivos J++ y R-lens usan un formato distinto al de `jlens` y requieren el harness `safety-research/jpp_lens`; no son intercambiables sin conversión.
- La licencia Apache 2.0 aplica al repositorio de lentes; el uso de los modelos base Qwen está sujeto a sus propias licencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/debanshd/jspace-omni-lenses
- Harness J++ lens: https://github.com/safety-research/jpp_lens
- Modelo base Qwen2.5-Omni-3B: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Modelo base Qwen2.5-Omni-7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Modelo base Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Corpus WikiText-103: https://huggingface.co/datasets/Salesforce/wikitext
