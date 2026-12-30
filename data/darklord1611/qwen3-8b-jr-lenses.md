# darklord1611/qwen3-8b-jr-lenses

## Resumen

`darklord1611/qwen3-8b-jr-lenses` es un par emparejado de "lentes" (J-lens y R-lens) entrenadas sobre `Qwen/Qwen3-8B` para interpretabilidad mecanística. No es un modelo de lenguaje: son mapas lineales ajustados que permiten leer hacia qué palabras apunta la activación de una capa intermedia concreta del modelo base. El autor es `darklord1611` y el repositorio tiene 2,3 GB.

El interés radica en que aplica dos métodos publicados: el J-lens de Gurnee et al. (verbalizable representations / global workspace) y el R-lens de Blank, Bhatia y Nanda, que corrige el sesgo de las capas tempranas deteniendo gradientes en el backward pass (RMSNorm, SiLU, producto SwiGLU). La lente objetivo se sitúa en la capa 34 (`n_layers - 2`) con origen en las capas 0-33, sobre 25 textos de `NeelNanda/pile-10k` de 128 tokens.

Es relevante para investigadores que quieran inspeccionar representaciones internas de Qwen3-8B sin reajustar las lentes, aunque la muestra de ajuste es pequeña (25 textos frente a los 1.000, de los que ~100 son útiles, usados por los autores del J-lens) y las capas tempranas son sensibles a la receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas lineales ajustados sobre Qwen/Qwen3-8B (no es un modelo de lenguaje; se apoya en el transformer del base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible (artefactos en bf16, archivos `.pt`) |
| Idiomas soportados | no disponibles (heredados del base; no declarados) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`.pt`): `j-lens/lens.pt` y `r-lens/lens.pt` |

## Arquitectura y entrenamiento

Las lentes son mapas lineales que transforman activaciones residuales de capas 0-33 de Qwen3-8B hacia el espacio de la capa 34 (`n_layers - 2`), de modo que su proyección sobre el vocabulario (unembedding) indica qué palabras "apunta" una activación intermedia. El J-lens sigue la formulación de Gurnee et al. y se ajusta con `anthropics/jacobian-lens`. El R-lens cambia solo el backward pass: se detiene la escala del RMSNorm residual, el factor SiLU y el producto SwiGLU se parte por la mitad; la atención y las normas q/k no se modifican.

Datos de ajuste: primeros 25 textos de `NeelNanda/pile-10k`, 128 tokens cada uno, `skip_first=4`, modelo en bf16. El autor verifica la receta ejecutándola sobre Qwen3-14B y comparándola con el par público `bubskee/qwen3-14b-jr-lenses` (similitud coseno mediana 1,00 para R-lens y 0,99-1,00 para J-lens). El par de 8B no se ha contrastado con otro ajuste de la misma receta.

## Capacidades

- Interpretabilidad mecanística: lectura de palabras asociadas a activaciones de capas 0-33 mediante unembedding.
- Dos variantes emparejadas: J-lens (referencia) y R-lens (más fiel en capas tempranas).
- Compatibilidad con la librería `jlens` (`JacobianLens.from_pretrained`).
- No genera texto, no hace tool calling ni agentes: es un artefacto de análisis.
- Verificación frente a la J-lens de Neuronpedia para Qwen3-8B (WikiText, 461 prompts, objetivo de capa final).
- Integridad verificable mediante SHA-256 de ambos ficheros.

## Casos de uso

- Auditoría de representaciones intermedias: cargar `r-lens/lens.pt` con `jlens` y proyectar activaciones de la capa 34 de Qwen3-8B sobre el vocabulario para ver qué conceptos se activan en un prompt concreto.
- Estudio de la fidelidad de J-lens vs R-lens: ejecutar ambos mapas en las mismas activaciones y comparar la distribución de palabras candidatas por capa.
- Investigación de "global workspace" en Qwen3-8B: replicar análisis de Gurnee et al. sobre capas intermedias usando el objetivo `n_layers - 2`.
- Análisis de circuitos y mecanismos: localizar qué capas convergen hacia una palabra concreta antes de la capa final, usando la lente como sonda lineal.
- Comparación cruzada de modelos: aplicar la misma receta (referencia Qwen3-14B) para contrastar patrones entre tamaños del family Qwen3.
- Reproducibilidad y benchmarking de métodos: validar implementaciones de J-lens/R-lens frente a SHA-256 y frente a Neuronpedia.

## Benchmarks y rendimiento

Similitud coseno mediana de direcciones de palabra, 1.500 tokens aleatorios, frente a la J-lens de Neuronpedia para Qwen3-8B (WikiText, 461 prompts, objetivo de capa final):

| Capa | Esta J-lens | Esta R-lens |
|---|---|---|
| 0 | 0.43 | 0.23 |
| 8 | 0.43 | 0.32 |
| 18 | 0.61 | 0.50 |
| 24 | 0.87 | 0.84 |
| 33 | 0.94 | 0.93 |

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: los artefactos pesan ~2,3 GB en el repo (bf16); la inferencia de la lente en sí es ligera, pero requiere cargar Qwen3-8B (bf16 ~16 GB) para obtener activaciones.
- GPU recomendadas: A100/H100 para el base en bf16; RTX 4090 (24 GB) suficiente para Qwen3-8B en bf16.
- Consumer GPU: Qwen3-8B en bf16 cabe en RTX 4090; en cuantización 8-bit/4-bit cabe en GPUs de 8-12 GB, aunque la cuantización del base puede alterar las activaciones analizadas.
- Despliegue: `jlens` (PyTorch) para las lentes; vLLM/TGI/llama.cpp/Ollama para el base si se necesita servir Qwen3-8B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Capas objetivo | Licencia | HF |
|---|---|---|---|---|---|
| darklord1611/qwen3-8b-jr-lenses | Par J-lens + R-lens | Qwen3-8B | 34 (origen 0-33) | apache-2.0 | [enlace](https://huggingface.co/darklord1611/qwen3-8b-jr-lenses) |
| camilablank/workspace-lenses | Receta de referencia | no disponible | no disponible | no disponible | [enlace](https://huggingface.co/camilablank/workspace-lenses) |
| bubskee/qwen3-14b-jr-lenses | Par J-lens + R-lens | Qwen3-14B | no disponible | no disponible | [enlace](https://huggingface.co/bubskee/qwen3-14b-jr-lenses) |
| J-lens de Neuronpedia (Qwen3-8B) | J-lens | Qwen3-8B | objetivo capa final | no disponible | vía Neuronpedia |

## Limitaciones y advertencias

- Muestra de ajuste muy pequeña: 25 textos de 128 tokens, frente a los 1.000 (~100 útiles) usados por los autores del J-lens.
- Capas tempranas y medias dependen fuertemente de la receta; hay que citar qué lente (J o R) se usó y no mezclarlas.
- El par 8B no se ha verificado contra otro ajuste independiente de la misma receta (solo el par 14B).
- No es un modelo generativo: no debe usarse para tareas de PNL tradicionales.
- Los artefactos dependen de la versión exacta de Qwen3-8B y de la configuración bf16; cuantizar el base puede invalidar las activaciones.
- Licencia apache-2.0 en el repo; las obligaciones del modelo base Qwen3-8B (licencia propia de Qwen) aplican al uso combinado.
- Riesgo de alucinación: no aplica como modelo de lenguaje, pero las décadas por lente pueden interpretarse erróneamente si no se controla el sesgo del método.

## Enlaces

- Hugging Face: https://huggingface.co/darklord1611/qwen3-8b-jr-lenses
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repo de referencia: https://huggingface.co/camilablank/workspace-lenses
- Par comparable 14B: https://huggingface.co/bubskee/qwen3-14b-jr-lenses
- Paper J-lens (Gurnee et al.): https://transformer-circuits.pub/2026/workspace/index.html
- Código J-lens: https://github.com/anthropics/jacobian-lens
- Post R-lens: https://www.lesswrong.com/posts/nv8oedrnLXKRzNEL9/r-lens-making-j-lens-more-faithful-on-early-layers
- Paper RelP: https://arxiv.org/abs/2508.21258
- Dataset: https://huggingface.co/datasets/NeelNanda/pile-10k
