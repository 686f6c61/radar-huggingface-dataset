# Avifenesh/Nemotron-3.5-Super-VL-120B-A12B-Tether

## Resumen

Tether es un cabezal de decodificación especulativa (speculative drafter) entrenado por el equipo de Avifenesh para el modelo base `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16`, un transformer híbrido Latent-MoE de 88 capas que combina 40 capas Mamba-2, 40 capas 512-expert top-22 Latent-MoE y 8 capas GQA. El drafter se ha desarrollado para la competición White Circle Halo Post-Training Competition (pista `ft-nemotron`).

El modelo resuelve un problema muy concreto: acelerar la inferencia del modelo base mediante decodificación especulativa sin consumir memoria adicional de caché KV o SSM. Con solo 92,39 millones de parámetros (176,24 MiB en BF16, 61 tensores), Tether es 31,4 veces más pequeño que el cabezal MTP de 2,9B que NVIDIA distribuye de serie, y aun así logra un throughput servido superior (813,18 frente a 755,96 tok/s, +7,57 %) y un 20,5 % más de capacidad de tokens en caché KV (2.180.352 frente a 1.810.176).

La relevancia del modelo radica en que demuestra que un drafter ligero, entrenado sobre política (on-policy) y con realimentación de tokens Top-64, puede superar a un cabezal MTP mucho mayor en un despliegue real con vLLM 0.32.0 y tensor parallelism de 4 sobre GPUs RTX PRO 6000 Blackwell. No es un modelo generativo autónomo, sino un componente de aceleración que debe emparejarse con el modelo base de NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa sobre transformer híbrido Latent-MoE (Mamba-2 + MoE + GQA); etiquetado como nemotron-h |
| Parámetros totales | 92.394.496 (92,39M) |
| Parámetros activos | no disponible (el drafter no es MoE; el modelo base sí es Latent-MoE top-22 sobre 512 expertos) |
| Longitud de contexto | no disponible (depende del modelo base; entrenado con secuencias empaquetadas de 4096 tokens) |
| Tipos de cuantización | BF16 (pesos publicados en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiqueta `license: other`) |
| Formato de pesos | safetensors (61 tensores, 176,24 MiB en BF16) |

## Arquitectura y entrenamiento

Tether es un drafter de decodificación especulativa que lee las cuatro cachés KV GQA superiores del modelo objetivo (índices `[47, 58, 69, 78]`) con 0,00 bytes de caché KV/SSM adicional. La variante se denomina `Zero-KV Target-GQA + Top-64 Token-Feedback (v4)` y se apoya en el modelo base de 88 capas (40 Mamba-2 + 40 Latent-MoE de 512 expertos top-22 + 8 GQA), revisión `fb0ee0bc6b3f70342afd8d84cb80dbadbaa8a1fe`.

El entrenamiento se realizó sobre 17.780 conversaciones greedy on-policy disjuntas por SHA-256, empaquetadas en 4.096 secuencias de 4K durante 12 épocas (~195M tokens). El proceso combinó extracción de características con tronco congelado mediante Halo `Pure ETP=4` y optimización D-PACE Soft-KL con DDP en 4 GPUs. El resultado es una aceptación greedy held-out de 6 slots de 0,5982, con solapamiento TV de 0,5407, un `tau` de bloque Top-64 de 3,4590 y aceptación por slot de `[0,7938, 0,7042, 0,6028, 0,5301, 0,4694, 0,4145]`.

## Capacidades

- Decodificación especulativa: propone tokens candidatos para que el modelo base los verifique, acelerando la generación.
- Lectura de cachés KV GQA del modelo objetivo sin coste adicional de memoria KV/SSM.
- Realimentación de tokens Top-64 para mejorar la aceptación de propuestas.
- Políticas de especulación configurables: `1-16:3,17-32:2,33-128:1`, `1-32:2,33-128:1`, `K=1` estático y `K=2` estático.
- Integración con vLLM 0.32.0 mediante el script `serve_vllm_zero_kv`.
- Soporte de tensor parallelism (TP=4 en los benchmarks publicados).
- No es un modelo generativo autónomo: no genera texto por sí solo, no soporta tool calling ni agentes de forma directa, y sus capacidades multilingües dependen del modelo base (no documentadas para el drafter).

## Casos de uso

- Aceleración de inferencia en producción del modelo Nemotron-3.5-Super-VL-120B-A12B: se despliega junto al modelo base con vLLM y TP=4 para elevar el throughput servido de 590,17 a 813,18 tok/s en el conjunto de 36 celdas evaluado.
- Optimización de coste por token en clústeres con RTX PRO 6000 Blackwell: al liberar memoria de caché KV (hasta 2.180.352 tokens con `K=1` estático frente a 1.810.176 del MTP de 2,9B), se pueden atender más peticiones concurrentes con el mismo hardware.
- Servicio de chat multi-turno con contexto largo: la mayor capacidad de caché KV permite retener conversaciones más largas en memoria sin recompresión, manteniendo latencia baja gracias a la especulación.
- Sustitución del cabezal MTP de NVIDIA en despliegues existentes: Tether ofrece +7,57 % de throughput y +20,5 % de capacidad KV con un 96,8 % menos de parámetros, lo que simplifica el empaquetado y reduce el espacio en disco.
- Investigación en decodificación especulativa: el modelo sirve como referencia reproducible para estudiar drafters Zero-KV con realimentación Top-64 y políticas de especulación adaptativas por rango de posición.
- Evaluación comparativa de cabezales MTP: los datos publicados (matriz de 36 celdas, `tau` medio, speedup a `C=1`) permiten reproducir la comparativa frente al MTP oficial en entornos con vLLM 0.32.0.
- Despliegue en pipelines de generación de código o razonamiento largo: cualquier carga que se beneficie de mayor throughput y contexto retenido puede usar Tether como acelerador transparente del modelo base.

## Benchmarks y rendimiento

Datos publicados por el autor con `halo:vllm-0.32.0`, TP=4 sobre 4× RTX PRO 6000 Blackwell, matriz de 36 celdas:

| Brazo de servicio | Params | Geomean 36 celdas (tok/s) | vs vLLM plano | Speedup C=1 | vs MTP 2,9B | `tau` medio | Tokens KV en GPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tether (`1-16:3,17-32:2,33-128:1`) | 92,4M | 813,18 | 1,378x (36/36) | 1,766x | 1,076x (26/36) | 2,499 | 1.320.960 |
| Tether (`K=2` estático) | 92,4M | 806,51 | 1,367x (36/36) | 1,604x | 1,067x (34/36) | 2,585 | 1.640.740 |
| Tether (`1-32:2,33-128:1`) | 92,4M | 796,80 | 1,350x (36/36) | 1,623x | 1,054x (26/36) | 2,262 | 1.641.910 |
| MTP 2,9B oficial de NVIDIA (`K=1`) | 2.900M | 755,96 | 1,281x (36/36) | 1,424x | 1,000x | 1,934 | 1.810.176 |
| Tether (`K=1` estático) | 92,4M | 739,75 | 1,254x (36/36) | 1,346x | 0,979x (11/36) | 1,883 | 2.180.352 (+20,5 %) |
| vLLM plano (sin especulación) | — | 590,17 | 1,000x | 1,000x | 0,781x | 1,000 | 3.258.554 |

Aceptación held-out de 6 slots: 0,5982 (solapamiento TV 0,5407, `tau` Top-64 3,4590). No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K para el drafter, ya que no es un modelo generativo autónomo.

## Requisitos de hardware

- VRAM del drafter: 176,24 MiB en BF16 (61 tensores), sin caché KV/SSM adicional (0,00 bytes).
- El modelo base requiere un despliegue multi-GPU; los benchmarks usan TP=4 sobre 4× RTX PRO 6000 Blackwell con `--gpu-memory-utilization 0.88`.
- No cabe en una GPU de consumo junto al modelo base de 120B; el drafter por sí solo sí es trivial en cualquier GPU moderna, pero no funciona sin el modelo objetivo.
- GPUs recomendadas: RTX PRO 6000 Blackwell (configuración validada); A100/H100 no están documentadas en la información disponible.
- Opciones de despliegue: vLLM 0.32.0 mediante `scripts.inference.serve_vllm_zero_kv`; no se documentan llama.cpp, Ollama ni TGI.
- Throughput estimado: 813,18 tok/s (geomean de 36 celdas) con la política `1-16:3,17-32:2,33-128:1`; speedup de 1,766x a concurrencia 1 frente a vLLM plano. Latencia absoluta por petición no disponible.

## Comparativa con modelos similares

| Modelo | Params | Tipo | Throughput (tok/s) | Tokens KV en GPU | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Tether (Avifenesh) | 92,4M | Drafter Zero-KV Top-64 | 813,18 | 1.320.960 | nvidia-open-model-license | Hugging Face |
| MTP 2,9B de NVIDIA | 2.900M | Cabezal MTP oficial | 755,96 | 1.810.176 | nvidia-open-model-license | Incluido con el modelo base |
| vLLM plano (sin especulación) | — | Sin drafter | 590,17 | 3.258.554 | — | vLLM estándar |

No se dispone de información sobre otros drafters comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: requiere el modelo base `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16` en la revisión `fb0ee0bc6b3f70342afd8d84cb80dbadbaa8a1fe` para funcionar.
- Los benchmarks se han validado únicamente con vLLM 0.32.0 y TP=4 sobre RTX PRO 6000 Blackwell; el rendimiento en otras configuraciones no está documentado.
- La licencia `nvidia-open-model-license` impone condiciones específicas para uso comercial; es necesario revisar el acuerdo de NVIDIA antes de desplegar en producción.
- La aceptación decae con la posición del slot (de 0,7938 en el primer slot a 0,4145 en el sexto), lo que reduce la ganancia en generaciones largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado el 9 de diciembre de 2026; se trata de un artefacto de competición sin validación independiente.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática del drafter; estos dependen del modelo base.
- El uso de `K=1` estático reduce el throughput por debajo del MTP oficial (0,979x), por lo que la política de especulación debe elegirse con cuidado.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Nemotron-3.5-Super-VL-120B-A12B-Tether
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/Avifenesh/nemotron-tether-onpolicy-multidomain
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Repositorio vLLM: https://github.com/vllm-project/vllm
