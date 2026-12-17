# debanshd/olmo-3-7b-jpp-lenses

## Resumen

J++ lenses para OLMo 3 7B es un conjunto de artefactos de interpretabilidad (no un modelo de lenguaje en si) publicados por el usuario debanshd. Se trata de "lentes" de espacio de trabajo (workspace lenses) ajustadas sobre el modelo base `allenai/Olmo-3-1025-7B` y sobre el modelo post-entrenado `allenai/Olmo-3-7B-Think`, siguiendo el metodo J++ Lens de Ayonrinde y Lindsey (2026), que aplica filtrado jacobiano para obtener lentes mas fieles que el J-lens clasico de Neuronpedia.

El repositorio cubre cuatro checkpoints: el modelo liberado, el checkpoint de preentrenamiento al 50% (3,04T de 6,08T tokens), el final del mid-training (antes de la etapa de contexto largo) y el modelo Think. Para cada uno se incluyen dos lentes J++ (una ajustada con 64 prompts de WikiText-103 y otra convergida por la regla de convergencia de Neuronpedia) y, en tres de los checkpoints, una lente J clasica de comparacion. El objetivo es facilitar la investigacion de interpretabilidad mecanicista sobre la familia OLMo 3, permitiendo comparar la fidelidad de las lentes a lo largo del entrenamiento.

La relevancia es metodologica: los resultados muestran que las lentes J++ superan sistematicamente a la logit lens y al J-lens clasico en tareas de readout (recall@10) y en probe-swap, con una ventaja especialmente marcada en la tarea de errores tipograficos. El repositorio ocupa 18,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes de interpretabilidad (Jacobian / J++ lens) ajustadas sobre un transformer OLMo 3 de 7B; no es un modelo generativo |
| Parametros totales | No disponible para las lentes; el modelo base OLMo 3 7B tiene aproximadamente 7B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para las lentes; prompts de ajuste de 128 tokens con las primeras 16 posiciones omitidas |
| Tipos de cuantizacion | No disponible (los artefactos son pesos de lente, no pesos de modelo cuantizables) |
| Idiomas soportados | No disponibles (los prompts de ajuste son WikiText-103, en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato de lente del harness J++ (no `jlens`); se cargan con `workspace_lens.utils.load_lens_file` |

## Arquitectura y entrenamiento

Las lentes J++ se ajustan con el harness `safety-research/jpp_lens` (commit `d7efc0d`). La receta emplea 8 expertos k-means por capa (router entrenado sobre 1000 prompts), sumas jacobianas a traves del pase backward de LRP, prompts de 128 tokens con las primeras 16 posiciones omitidas, capas fuente 0-30 y pesos de experto ajustados sobre el split `fit:0` de los items de readout. Cada lente se evalua unicamente sobre items que sus pesos no han visto.

El repositorio incluye cuatro checkpoints con revisiones fijadas: `released/` (`main` en `a81bae4`), `stage1-step725000/` (50% del preentrenamiento, 3,04T de 6,08T tokens, en `6bfdeb0`), `stage2-step47684/` (final del mid-training, antes de la etapa de contexto largo, en `c3c800d`) y `think/` (`allenai/Olmo-3-7B-Think`, en `d97e442`). Cada checkpoint tiene dos lentes J++: `jpp_n64/` (64 prompts) y `jpp_conv650/` o `jpp_conv625/` (convergida segun la regla de Neuronpedia, cambio por prompt inferior a 0,002). Ademas, `stage1-step725000/jlens_conv950/`, `stage2-step47684/jlens_conv1000/` y `think/jlens_conv1000/` anaden lentes J clasicas ajustadas en el mismo harness con el pase backward estandar (sin LRP), sumas agrupadas en un jacobiano promedio por capa y sin pesos de experto. Cada carpeta incluye un `meta.json` con revisiones fijadas, ajustes, sha256 de la lente y puntuaciones.

## Capacidades

- Extraccion de representaciones internas (workspace) de OLMo 3 7B en cuatro momentos del entrenamiento.
- Evaluacion de readout en cinco tareas con recall@10 en la mejor de siete capas y Readout Filtering.
- Evaluacion de probe-swap (top-1 en la mejor escala) para medir fidelidad de la lente.
- Comparacion directa entre logit lens, J-lens clasico y J++ lens sobre los mismos items held-out.
- Soporte de lentes para el modelo post-entrenado de razonamiento (Think), con grading de correccion y router compartidos entre J-lens y J++.
- No es un modelo generativo: no realiza generacion de texto, codigo, tool calling ni razonamiento por si mismo.

## Casos de uso

- Investigacion de interpretabilidad mecanicista: usar las lentes para inspeccionar que caracteristicas del espacio de trabajo de OLMo 3 7B se activan ante prompts concretos, comparando la fidelidad de J++ frente a J-lens y logit lens.
- Analisis de evolucion durante el entrenamiento: comparar las lentes del checkpoint al 50%, el final del mid-training y el modelo liberado para estudiar como cambia la estructura del espacio de trabajo con los tokens de entrenamiento.
- Estudio del efecto del post-entrenamiento: usar la lente `think/` para analizar como el post-entrenamiento de razonamiento altera las representaciones internas respecto al modelo base.
- Validacion de metodos de interpretabilidad: reproducir los resultados de recall@10 y probe-swap del post de Ayonrinde y Lindsey sobre OLMo 3 7B usando los mismos items held-out y la misma regla de convergencia.
- Auditoria de modelos: aplicar las lentes en pipelines de safety research para localizar caracteristicas asociadas a comportamientos concretos antes de desplegar variantes de OLMo 3.
- Desarrollo de herramientas de interpretabilidad: integrar el formato de lente del harness J++ en flujos propios mediante `workspace_lens.utils.load_lens_file` y comparar con el formato `jlens` de Neuronpedia.

## Benchmarks y rendimiento

Resultados de readout (recall@10 en la mejor de siete capas, con Readout Filtering) y probe-swap (top-1 en la mejor escala) sobre items held-out de cada checkpoint:

| Checkpoint | Lente | recall@10 (%) | probe-swap top-1 |
|---|---|---|---|
| released | logit lens | 33,0 / 33,7 | 7/43 |
| released | Neuronpedia J-lens (568 prompts) | 37,6 / 37,7 | 17/43 |
| released | J++, 64 prompts | 53,4 | 23/43 |
| released | J++, convergida (650 prompts) | 52,2 | 21/43 |
| 50% | logit lens | 28,1 / 27,9 | 4/41, 4/43 |
| 50% | J++, 64 prompts | 39,5 | 20/41 |
| 50% | J-lens, convergida (950 prompts) | 30,5 | 19/43 |
| 50% | J++, convergida (625 prompts) | 39,7 | 18/43 |
| final del mid-training | logit lens | 27,6 | 7/38 |
| final del mid-training | J-lens (1000 prompts) | 34,6 | 21/38 |
| final del mid-training | J++, convergida (625 prompts) | 43,5 | 21/38 |
| Think | logit lens | 29,3 | 4/39 |
| Think | J-lens (1000 prompts, tope) | 32,4 | 11/39 |
| Think | J++, convergida (625 prompts) | 42,1 | 13/39 |

Los pares de numeros corresponden a la ejecucion de 64 prompts y a la convergida, que puntuaron sobre conjuntos held-out ligeramente distintos (220 y 221 items en el modelo liberado; 198 en el checkpoint al 50%, con 41 y 43 ensayos de probe-swap elegibles). Las filas del final del mid-training comparten un conjunto de 215 items y 38 ensayos; las de Think, uno de 211 items y 39 ensayos. En ambos, la ventaja de J++ proviene principalmente de la tarea de errores tipograficos (recall@10 92,2% frente a 55,8% del J-lens y 36,4% de la logit lens al final del mid-training; 89,6%, 57,1% y 36,4% en Think), y el J-lens iguala a J++ en probe-swap al final del mid-training. La carpeta `results/` contiene todas las columnas, rangos, ensayos de probe-swap, pesos de experto y logs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para las lentes en si; el modelo base OLMo 3 7B requiere aproximadamente 14-16 GB en FP16/BF16 y 4-6 GB en cuantizacion de 4 bits, aunque el repositorio no proporciona estimaciones.
- GPU recomendadas: el autor ajusto las lentes en RunPod con H200 (lentes de 64 prompts), RTX PRO 6000 Blackwell (lentes convergidas y J-lens de Think) y H100 (J++ de Think).
- Cabe en GPU de consumo: si, para ejecutar el modelo base con cuantizacion; el ajuste de lentes requiere GPUs de datacenter.
- Opciones de despliegue: no disponible para las lentes; el modelo base OLMo 3 7B se puede servir con vLLM, llama.cpp, Ollama o TGI, pero el repositorio no documenta despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | J++ lenses OLMo 3 7B | Neuronpedia J-lens (OLMo 3 7B) | Logit lens |
|---|---|---|---|
| Tipo | Lentes J++ de interpretabilidad | Lentes J clasicas | Baseline sin ajuste |
| Checkpoints cubiertos | 4 (released, 50%, mid-training, Think) | 1 (released) | No aplica |
| recall@10 (released) | 53,4% (64 prompts) / 52,2% (convergida) | 37,6% / 37,7% | 33,0% / 33,7% |
| probe-swap top-1 (released) | 23/43 (64 prompts) / 21/43 (convergida) | 17/43 | 7/43 |
| Licencia | Apache 2.0 | No disponible | No aplica |
| Disponibilidad | Hugging Face (debanshd/olmo-3-7b-jpp-lenses) | Neuronpedia | Implementacion estandar |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo produce representaciones internas para analisis.
- Las lentes se ajustaron con prompts de WikiText-103 en ingles; su comportamiento en otros idiomas no esta documentado.
- Los conjuntos held-out varian ligeramente entre ejecuciones (220/221 items en released, 198 en el 50%, 215 en mid-training, 211 en Think), por lo que las comparaciones entre filas deben hacerse con cautela.
- La lente J-lens de Think no alcanzo la regla de convergencia (0,0034 por prompt al final) y se detuvo en el tope de 1000 prompts; la de mid-training la alcanzo en el ultimo bloque (0,00186 por prompt).
- El checkpoint al 50% carece de la etapa de contexto largo y del escalado YaRN rope, por lo que difiere del modelo liberado en mas que en tokens de entrenamiento.
- El formato de lente es el del harness J++ y no es compatible directamente con `jlens`; requiere `workspace_lens.utils.load_lens_file`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base OLMo 3 puede tener sus propias condiciones que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/debanshd/olmo-3-7b-jpp-lenses
- Post de Ayonrinde y Lindsey sobre J++ Lens: https://www.lesswrong.com/posts/nc9dHfcB22JdMzGbr/j-lens-jacobian-filtering-enables-more-faithful-workspace
- Harness J++: https://github.com/safety-research/jpp_lens
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Modelo Think: https://huggingface.co/allenai/Olmo-3-7B-Think
- Repositorio de evaluacion citado: debanshd/jspace-horizons-copy (PR 18)
