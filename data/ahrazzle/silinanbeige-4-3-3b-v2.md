# ahrazzle/SiliNanbeige-4.3-3B-v2

## Resumen

SiliNanbeige-4.3-3B-v2 es una variante cuantizada a 4 bits del modelo Nanbeige4.3-3B de Nanbeige, publicada por el usuario ahrazzle (Moissanite Labs / Foundation-0) bajo licencia Apache 2.0. Se construye sobre el checkpoint `ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit-mlabs` (v1) sin recuantizar sus pesos empaquetados, añadiendo dos mecanismos de estabilización orientados a transformers con bucles reutilizados ("looped transformer"), en los que los mismos 22 bloques de decodificador se ejecutan dos pasadas secuenciales (`num_loops = 2`).

El problema que aborda es la amplificación de perturbaciones fuera de la distribución de calibración a lo largo de la recurrencia Loop-1 / Loop-2. Para ello incorpora un proyector de entrada REM (factorizado, ortogonal al Hessiano, `eps=0.30`, `k=64`) en los 88 puntos de entrada de capas lineales del decodificador y un guardián en tiempo de ejecución sin parámetros (`SchmittMultiBandLoopGuard`) que vigila la frontera entre ambos bucles.

Es relevante por su tamaño reducido (2.652.404.736 parámetros, 3.7304 GB en disco), su bajo requisito de VRAM (3.4742 GiB) y su enfoque experimental en cuantización post-entrenamiento de modelos recurrentes. No es un modelo nuevo ni un benchmark generalista de razonamiento: es una línea de investigación sobre estabilidad de cuantización en transformers con bucles, con resultados mixtos (mejora en WikiText-2, empeora en C4 y en la suite de 16 prompts).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles reutilizados (looped transformer), 22 bloques físicos ejecutados en `num_loops = 2` pasadas; capas lineales cuantizadas `SymInt4Linear` |
| Parametros totales | 2.652.404.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit empaquetado en lineales del decodificador; embeddings, cabeza y normas en 16-bit; etiquetas del repo: 4-bit, 8-bit, post-training-quantization |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de Nanbeige/Nanbeige4.3-3B) |
| Formato de pesos | safetensors, con código personalizado (`trust_remote_code=True`), kernel Triton opcional |

## Arquitectura y entrenamiento

El modelo es un transformer con bucles: 22 bloques físicos de decodificador se aplican dos veces en secuencia (`num_loops = 2`). La cuantización a 4 bits de la versión v1 se realizó contra el Hessiano conjunto de Loop-1 y Loop-2 (`PC-WSC + DRQ`) en lugar de solo Loop-1, con 154 tensores `SymInt4Linear` (`qweight` y `scales`) empaquetados. En esta v2 esos tensores permanecen bit-idénticos a v1; no hay recuantización.

Sobre esa base se añaden dos mecanismos. Primero, REM (Rem-projection): en los 88 puntos donde una capa lee su entrada, una matriz fija de rango 64 resta el 30 % de la entrada a lo largo de 64 direcciones seleccionadas a partir de dónde diverge el segundo bucle respecto a los datos calibrados. Segundo, SchmittMultiBandLoopGuard: un guardián sin parámetros que compara los estados de Loop-1 y Loop-2 y detecta cuatro señales de aviso (crecimiento excesivo, cambio insuficiente, ángulos repetidos, pérdida de alineamiento), actuando solo tras varios bloques con señal mala y amortiguando el segundo bucle hacia el primero. Se probaron controles con bases de proyección aleatorias en el mismo complemento ortogonal, que empeoraron las métricas de deriva. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`).
- Inferencia de bajo consumo de VRAM (3.4742 GiB) mediante pesos 4-bit empaquetados.
- Decodificación acelerada con kernel Triton: 10.59 tok/s en GPU L4; 1.17 tok/s en PyTorch plano.
- Carga mediante `transformers` con `trust_remote_code=True` (código personalizado en el repo).
- Soporte experimental de estabilidad bajo perturbaciones inyectadas: el guardián se activa con perturbaciones groseras, pero no con perturbaciones leves dentro de la variedad de calibración.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigación sobre cuantización de transformers con bucles: el modelo permite comparar v1 y v2 manteniendo los pesos 4-bit bit-idénticos, aislando el efecto de REM y del guardián Schmitt sobre medidas de deriva (DreamAmp, AdvGain).
- Inferencia en entornos con VRAM muy limitada: con 3.4742 GiB de checkpoint cabe en GPUs de gama media y en GPUs de consumo con cuantización 4-bit, para generación de texto en inglés.
- Evaluación de robustez ante perturbaciones adversariales: el guardián detecta perturbaciones inyectadas groseras, útil en estudios de seguridad de modelos recurrentes.
- Prototipado de pipelines de generación de texto con `transformers` y código personalizado, siempre que se acepte `trust_remote_code`.
- Reproducción de experimentos de calibración Hessiana conjunta (PC-WSC + DRQ) para modelos con recurrencia de capas.
- Banco de pruebas de kernels Triton para decodificación 4-bit en GPUs modestas (por ejemplo, L4).

## Benchmarks y rendimiento

| Metrica | v2 | v1 | 16-bit |
|---|---|---|---|
| Perplejidad WikiText-2 | 31.1992 | 31.8153 | 31.7334 |
| Perplejidad C4 | 49.1356 | 48.1813 | no disponible |
| KL divergence (WikiText-2) | 0.190704 | 0.193105 | no disponible |
| Suite de 16 prompts (exactos) | 8/16 | 9/16 | 9/16 |
| DreamAmp (vs v1) | -9.53 % | referencia | no disponible |
| AdvGain (vs v1) | -17.17 % | referencia | no disponible |
| AdvPost (logit-facing, vs v1) | -5.34 % | referencia | no disponible |
| Velocidad de decodificación (L4) | 10.59 tok/s (Triton) / 1.17 tok/s (PyTorch) | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3.4742 GiB para el checkpoint 4-bit (tamaño en disco 3.7304 GB); el repo ocupa 3.8 GB.
- GPU recomendadas: L4 (medida de referencia con 10.59 tok/s usando Triton); por tamaño, cabe en GPUs de consumo con al menos 4-6 GiB de VRAM libre.
- Cabe en GPU de consumo: sí, con cuantización 4-bit empaquetada y al menos ~4 GiB disponibles.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; kernel Triton incluido para decodificación acelerada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10.59 tok/s en L4 con Triton; 1.17 tok/s en PyTorch plano (sin Triton).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliNanbeige-4.3-3B-v2 | 2.652.404.736 | no disponible | WikiText-2 PPL 31.1992; C4 PPL 49.1356; 8/16 prompts | Apache 2.0 | Hugging Face (131 descargas) |
| ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit-mlabs (v1) | no disponible | no disponible | WikiText-2 PPL 31.8153; C4 PPL 48.1813; 9/16 prompts | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (base) | no disponible | no disponible | WikiText-2 PPL 31.7334 (16-bit) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las ganancias no son uniformes: mejora WikiText-2 pero empeora C4 (48.1813 a 49.1356) y baja la suite de 16 prompts de 9/16 a 8/16.
- El guardián Schmitt se activa con perturbaciones inyectadas groseras, pero no con perturbaciones leves dentro de la variedad de calibración.
- Solo soporta inglés (`en`); no hay datos de multilingüismo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- Es un artefacto de investigación sobre estabilidad de cuantización, no un modelo generalista de razonamiento; no se recomienda como modelo de producción para tareas amplias.
- Licencia Apache 2.0 heredada; se debe verificar el archivo LICENSE del modelo base Nanbeige/Nanbeige4.3-3B para condiciones de uso comercial.
- Riesgo de alucinación no evaluado en la información disponible.
- Longitud de contexto no documentada.
- Solo 131 descargas y 0 likes en el momento de la consulta; ecosistema de soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliNanbeige-4.3-3B-v2
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- v1 parent: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit-mlabs
- Variante REMProjection-SchmittGuard: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-REMProjection-SchmittGuard-4bit-mlabs
- Colección: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7769
- Moissanite Quant: https://github.com/Moissanite-Labs/quant
- bi0: https://github.com/Foundation-0/bi0
- Aletheia: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-REMProjection-SchmittGuard-4bit-mlabs/blob/main/LICENSE
