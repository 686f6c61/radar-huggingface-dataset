# Lewis31231/vfe-gemma270m-dualres-context177-step8800

## Resumen

El modelo `vfe-gemma270m-dualres-context177-step8800`, publicado por el usuario Lewis31231 en Hugging Face, es un checkpoint de entrenamiento completo (no solo un state dict de inferencia) para un estimador de función de valor (VFE, value-function estimation) orientado a robótica. Se construye sobre el backbone de lenguaje Gemma 3 270M y congela la torre de visión de Gemma 3 4B, combinando ambas rutas para procesar observaciones de tres cámaras (`zed`, `fish0`, `fish1`) en tareas del benchmark LIBERO.

El problema que resuelve es la estimación de valor en aprendizaje por imitación (ICL) con contexto multi-cámara y multi-paso: el modelo predice valores discretizados en 201 bins que cubren el rango `[-1, 0]`, con un objetivo de entrenamiento de entropía cruzada dura. El checkpoint incluye estado del optimizador AdamW, cursor de entrenamiento y estados RNG por rango, lo que permite reanudar el entrenamiento de forma exacta.

Es relevante para investigadores en robótica y aprendizaje por refuerzo que necesiten reproducir o continuar un experimento concreto de VFE sobre Gemma 3, aunque su naturaleza de artefacto de investigación (sin licencia declarada, sin idiomas declarados y con dependencias externas de datos) limita su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: backbone de lenguaje Gemma 3 270M + torre de visión Gemma 3 4B congelada; atención `independent_sliding_block_causal_full` |
| Parametros totales | no disponible (backbone 270M + torre de visión 4B congelada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 177 timesteps de contexto muestreados con stride 30 |
| Tipos de cuantizacion | no disponible (entrenamiento y checkpoint en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch `.pt` (`checkpoint_step_10000.pt`), BF16 |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de lenguaje Gemma 3 270M (entrenable, junto con adaptadores y una cabeza de valor) y una torre de visión Gemma 3 4B congelada. El modelo procesa tres observaciones de cámara (`zed`, `fish0`, `fish1`). Las imágenes de consulta (query) usan 256 tokens de detalle más 16 tokens de alineación por cámara, mientras que las imágenes de contexto usan 16 tokens por cámara. El contexto se compone de 177 timesteps muestreados con stride 30, y la atención empleada es `independent_sliding_block_causal_full`.

El objetivo de entrenamiento es una entropía cruzada dura sobre 201 bins de valor que cubren el intervalo `[-1, 0]`. No se emplea LoRA: el backbone de lenguaje y los adaptadores son entrenables, mientras que la torre de visión permanece congelada. El checkpoint registra un estado de continuación final con 8 rangos y batch local 40, es decir, batch global 320, y contiene ocho estados RNG. El nombre del directorio original del experimento indica `bs160_4gpu`, pero el estado real del checkpoint corresponde a 8 rangos x 40. Los datos de entrenamiento son artefactos externos (dataset ICL de LeRobot, anotaciones y caché de features visuales de Gemma 3 4B) que no se redistribuyen en el repositorio.

## Capacidades

- Estimación de función de valor para tareas robóticas del benchmark LIBERO.
- Procesamiento multimodal de tres cámaras simultáneas (`zed`, `fish0`, `fish1`).
- Razonamiento sobre contexto temporal de 177 timesteps con stride 30.
- Predicción de valores discretizados en 201 bins sobre el rango `[-1, 0]`.
- Reanudación exacta de entrenamiento: restaura modelo, optimizador AdamW, cursor de entrenamiento y estados RNG de los 8 rangos.
- Evaluación con protocolo de anotación continua sobre todos los contextos.
- No se documentan capacidades de tool calling, agentes, generación de texto libre ni multilingüismo; el modelo está especializado en VFE.

## Casos de uso

- Investigación en aprendizaje por imitación: usar el checkpoint como punto de partida para reproducir el experimento de VFE sobre LIBERO con las tres cámaras y el contexto de 177 timesteps.
- Reanudación de experimentos de entrenamiento: restaurar modelo, optimizador y estados RNG para continuar el entrenamiento exactamente donde se dejó, con 8 rangos y batch local 40.
- Evaluación comparativa de estimadores de valor: ejecutar el protocolo de evaluación con `scripts/evaluate_vfe_icl.py` y comparar métricas de Pearson, Spearman, MAE y MSE frente a otros estimadores.
- Estudio de congelación de torres de visión: analizar el efecto de mantener congelada la torre Gemma 3 4B mientras se entrena el backbone de 270M y los adaptadores.
- Ablación de resolución dual: investigar la contribución de los 256 tokens de detalle más 16 de alineación en query frente a los 16 tokens por cámara en contexto.
- Reproducibilidad de artefactos de investigación: verificar la integridad del checkpoint y del snapshot de código mediante `SHA256SUMS` y el archivo de fuentes `vfe-source-26c6051c.tar.gz`.
- Desarrollo de pipelines de robótica con LIBERO: integrar el estimador de valor en un bucle de planificación o selección de acciones basado en valores aprendidos.

## Benchmarks y rendimiento

La model card reporta una evaluación de referencia con protocolo de anotación continua sobre todos los contextos, con media no ponderada de métricas por trayectoria query/contexto, sobre 2.010 trayectorias query-contexto:

| Metrica | Valor |
|---|---|
| Pearson | 0,707761 |
| Spearman | 0,658077 |
| MAE | 0,148971 |
| MSE | 0,048503 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 5,7 GB; el checkpoint completo incluye modelo, optimizador AdamW y estados RNG, por lo que su tamaño en disco es considerable.
- La evaluación de referencia se ejecutó con `torchrun --nproc_per_node 4` y `--batch-size 40` por GPU; se recomienda un mínimo de 4 GPU para reproducir el protocolo.
- La continuación exacta del entrenamiento requiere 8 rangos (`--nproc_per_node 8`) y batch local 40.
- VRAM estimada por GPU: no disponible de forma explícita; el uso de BF16 y la torre de visión de 4B congelada sugieren GPUs de centro de datos (A100, H100) para el entrenamiento.
- No se documenta compatibilidad con GPU de consumo (RTX 4090 u otras) ni despliegue mediante vLLM, llama.cpp, Ollama o TGI; el artefacto es un checkpoint PyTorch para entrenamiento/evaluación con el código VFE.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de estimación de función de valor sobre Gemma 3 con contexto multi-cámara y benchmark LIBERO.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido.
- Los idiomas soportados no están declarados; el modelo está especializado en VFE y no en generación de texto general.
- El checkpoint depende de acceso a `google/gemma-3-270m` y `google/gemma-3-4b-pt`, sujetos a los términos upstream de Google.
- Los datasets y la caché de features visuales no se redistribuyen; sin ellos no se puede reproducir la evaluación ni continuar el entrenamiento.
- La continuación exacta exige el mismo split, longitud de dataset, caché de features, world size, batch local y configuración de muestreo; el entrenador rechaza discrepancias.
- El nombre del directorio original (`bs160_4gpu`) no coincide con el estado real del checkpoint (8 rangos x 40 = batch global 320), lo que puede inducir a error.
- El checkpoint es un artefacto de investigación con 0 descargas y 0 likes; no hay evidencia de validación externa.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, aunque al ser un estimador de valor especializado el riesgo principal es la extrapolación fuera de la distribución de LIBERO.
- No se documentan capacidades de tool calling, agentes ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/Lewis31231/vfe-gemma270m-dualres-context177-step8800
- Backbone de lenguaje: https://huggingface.co/google/gemma-3-270m
- Torre de visión: https://huggingface.co/google/gemma-3-4b-pt
- Snapshot de código VFE incluido en el repo: `vfe-source-26c6051c.tar.gz` (commit `26c6051ca66a9891e65b43e990b1bf9a2812b305`)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
