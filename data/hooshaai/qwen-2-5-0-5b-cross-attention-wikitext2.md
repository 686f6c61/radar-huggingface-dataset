# Hooshaai/qwen-2.5-0.5b-cross-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-cross-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se ha realizado una "cirugia de atencion": 18 de las 24 capas de atencion del decoder original se han sustituido por el operador `CrossAttention` de la libreria NeuralOps, manteniendo 6 capas nativas de Grouped-Query Attention (GQA) como anclas de recuperacion contextual. Sobre esa topologia hibrida 3:1 se aplico una destilacion de conocimiento en dos etapas sobre WikiText-2 para recuperar la calidad del modelo original.

El modelo lo publica el usuario Hooshaai dentro del proyecto NeuralOps (attention-zoo / attention-surgery), una iniciativa que estudia la sustitucion de operadores de atencion cuadraticos por alternativas subcuadraticas en modelos causales compactos. El checkpoint tiene 494 millones de parametros, 24 capas, dimension oculta de 896, 14 cabezas de consulta y 2 cabezas clave-valor, con contexto de 32.768 tokens heredado de Qwen2.5.

Su relevancia es principalmente de investigacion: documenta de forma empirica el coste de la cirugia (la perplejidad salta de 15,38 a 813.457 en zero-shot) y la recuperacion lograda mediante destilacion (97,96 tras dos etapas). No es un modelo listo para produccion, sino una referencia reproducible para quien estudia eficiencia de atencion y tecnicas de recuperacion tras modificar arquitecturas preentrenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder hibrido: 18/24 capas con `CrossAttention` (NeuralOps) + 6/24 capas nativas GQA de Qwen2 |
| Parametros totales | 494 M (modelo base Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 + adapter) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | Full FP16 (1021,34 MB) + adapter; libreria `neuralops` |
| Dimension oculta | 896 |
| Cabezas de atencion | 14 query / 2 key-value (GQA) |
| Dimension por cabeza | 64 |
| RoPE theta | 1.000.000 (gestionado por adapter) |
| Tamano del repo | 1,5 GB |
| Kernel dispatch | CUDA / Triton / PyTorch (3 niveles) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una topologia `hybrid_3_1`: de las 24 capas del decoder, 18 (indices 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22) se sustituyen por el operador `CrossAttention` (multi-head cross-attention con LoRA, con soporte causal cuando `context=None`) envuelto en `QwenAttentionAdapter`. Las 6 restantes (indices 3, 7, 11, 15, 19, 23) conservan la atencion GQA softmax original para mantener el enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y una unica `o_proj` sin duplicar.

El entrenamiento consistio en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cache offline de representaciones de NeuralOps (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 130 pasos) congela el backbone y entrena solo modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, gradient clipping 1.0), pesos maestros FP32 con AMP FP16 y `GradScaler`, minimizando una perdida por capa de MSE mas 0,25 por (1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 296 pasos) realiza destilacion end-to-end de representaciones con el coeficiente coseno elevado a 0,50 y lr=6 (el valor queda truncado en la documentacion disponible).

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la destilacion sobre WikiText-2.
- Soporte de atencion causal con GQA y RoPE (theta 1.000.000) a traves del adapter.
- Operador `CrossAttention` con doble modo: self-attention causal cuando `context=None` y cross-attention cuando se proporciona contexto.
- Capacidad de recibir contexto externo (K/V) en las capas transplantadas, lo que abre la puerta a recuperacion aumentada en esas capas.
- No dispone de tool calling, function calling, modo thinking, vision ni audio documentados.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion en eficiencia de atencion: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion cuadratica por operadores subcuadraticos en un modelo causal de 0,5B, comparando la perplejidad antes y despues de la cirugia y de la destilacion.
- Estudio de tecnicas de recuperacion post-modificacion: la curva documentada (15,38 de profesor, 813.457 zero-shot, 97,96 tras destilacion) permite evaluar protocolos de destilacion de representaciones ocultas y ajustar presupuestos de pasos y coeficientes de perdida.
- Prototipado de atencion hibrida: la topologia 3:1 con anclas GQA en las capas 3, 7, 11, 15, 19 y 23 es un patron reutilizable para experimentar con ratios de mezcla en modelos compactos antes de escalar a tamanos mayores.
- Banco de pruebas de adapters: al usar `QwenAttentionAdapter` con herencia de proyecciones y expansion de cabezas KV de 2 a 14, sirve para validar la correccion de adaptadores de atencion en pipelines de cirugia de modelos.
- Experimentos de cross-attention con contexto externo: las 18 capas transplantadas aceptan K/V de un contexto distinto, lo que permite probar variantes de atencion a documentos o memoria externa sin reentrenar el modelo completo.
- Docencia y divulgacion: ejemplo didactico de destilacion en dos etapas, con telemetria completa de perplejidad y detalles de hiperparametros, util para explicar knowledge distillation a nivel de representaciones ocultas.
- Evaluacion de despliegue ligero: con 494 M de parametros y pesos FP16 de aproximadamente 1 GB, es viable en GPU de consumo para pruebas de inferencia y comparativas de latencia entre operadores de atencion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), medidos sobre la particion de validacion de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, `batch_size=8` y `grad_accum=4` en una RTX 3090 de 24 GB.

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante zero-shot tras cirugia | 813.457,09 | Inmediatamente despues de transplantar 18/24 capas |
| Perplejidad del estudiante tras destilacion | 97,96 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -813.359,13 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,99% | Recuperacion desde el pico zero-shot |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,0 GB de pesos mas overhead de activaciones y cache KV; el repo ocupa 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el autor uso una NVIDIA GeForce RTX 3090 (24 GB) para la destilacion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares; tambien en GPUs integradas o Apple Silicon con cuantizacion, aunque no se publican pesos cuantizados.
- Opciones de despliegue: la libreria `neuralops` es el entorno previsto, con dispatch de kernels CUDA/Triton/PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados el despliegue en esos motores no es directo.
- Latencia y throughput estimados: no disponible. El operador `CrossAttention` declara complejidad subcuadratica, pero no se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `Hooshaai/qwen-2.5-0.5b-cross-attention-wikitext2` | 494 M | 32.768 | 97,96 (validacion, seq 512) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | 32.768 | 15,38 (validacion, seq 512) | Apache 2.0 (Qwen) | Hugging Face, transformers |
| `Qwen/Qwen2.5-1.5B` | 1.540 M | 32.768 | no disponible | Apache 2.0 (Qwen) | Hugging Face, transformers |
| `meta-llama/Llama-3.2-1B` | 1.240 M | 131.072 | no disponible | Llama 3.2 Community | Hugging Face, transformers |

La comparativa directa mas informativa es con su propio modelo base: el checkpoint destilado queda 6,4 veces por encima en perplejidad (97,96 frente a 15,38), lo que cuantifica el coste residual de la cirugia de atencion tras la destilacion. Frente a modelos de tamano similar de otras familias no hay datos de perplejidad comparables en la informacion disponible.

## Limitaciones y advertencias

- La perplejidad en WikiText-2 (97,96) sigue siendo muy superior a la del modelo base (15,38), por lo que la calidad de generacion es sustancialmente inferior a la de Qwen2.5-0.5B original.
- El modelo se ha destilado exclusivamente sobre WikiText-2, un corpus enciclopedico en ingles; es previsible un sobreajuste al dominio y un rendimiento pobre fuera de el.
- Solo se declara soporte de ingles; no hay evaluacion multilingue.
- No se han publicado evaluaciones de sesgo, toxicidad, alucinacion ni de capacidades de codigo o matematicas; no hay evidencia de que estas se conserven tras la cirugia.
- El checkpoint depende de la libreria `neuralops` y de kernels CUDA/Triton propios; no es directamente cargable en transformers, vLLM o llama.cpp sin trabajo adicional de conversion.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden del propio autor.
- La licencia MIT se aplica al artefacto publicado, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0) que conviene revisar antes de cualquier uso comercial.
- La documentacion de la etapa 2 de destilacion aparece truncada en el learning rate (`lr=6`), por lo que el protocolo no es completamente reproducible tal como se publica.
- No es un modelo recomendado para produccion: se trata de un artefacto de investigacion con 136 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-cross-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `CrossAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/cross_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
